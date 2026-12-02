"""Guarded raw/cache audit, resumable by shard; never a data-preparation runner."""

import argparse
import json
import time
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np

from dmvmat_ecg.phase4.safety import new_json, project_json, sha
from dmvmat_ecg.phase7.code_signals import GuardedHDF, index_exam_ids
from dmvmat_ecg.phase7.patients import RowGuard
from dmvmat_ecg.preprocessing.signals import normalize

from .inputs import CACHE_NAME, CODE, DEV, RAW, ROOT, RUN, Scope, prepare
from .metrics import model_metrics, raw_metrics

RAW_KEYS = (
    "finite",
    "legacy_eligible",
    "legacy_native",
    "zero_left",
    "zero_right",
    "nonzero_left",
    "nonzero_right",
    "ulp_left",
    "ulp_right",
    "native_zero",
    "native_constant",
    "native_ulp",
    "nominal_low_left",
    "nominal_low_right",
    "native_nominal_low",
    "nominal_high_left",
    "nominal_high_right",
    "native_nominal_high",
)
MODEL_KEYS = ("joint_left", "joint_right", "joint_edge", "joint_internal", "any_lead_internal")


def guarded_row(dataset, index, rid, role, guard):
    guard.check([rid], role)
    if rid not in index:
        raise PermissionError("Missing allowed HDF row")
    return dataset[index[rid]]


def part(number):
    scope = Scope()
    scope.install()
    folder = RUN / f"part_{number:02d}"
    meta_path = RUN / "METADATA.json"
    if sha(meta_path) != json.loads((RUN / "METADATA.sha.json").read_text())["sha256"]:
        raise PermissionError("Audit identity bundle changed")
    meta = json.loads(meta_path.read_text())
    code = {
        str(p.relative_to(ROOT)): sha(p)
        for p in sorted((ROOT / "src/dmvmat_ecg/phase9f_padding").glob("*.py"))
        if p.name != "report.py"
    }
    if (folder / "COMPLETE.json").exists():
        old = json.loads((folder / "COMPLETE.json").read_text())
        if (
            old["code"] != code
            or old["metadata_sha256"] != sha(meta_path)
            or any(sha(folder / n) != h for n, h in old["files"].items())
        ):
            raise PermissionError("Completed audit shard changed; preserve evidence")
        return number
    if folder.exists():
        raise RuntimeError("Partial audit shard preserved; no overwrite")
    folder.mkdir(mode=0o700)
    new_json(
        folder / "STARTED.json",
        dict(code=code, plan_sha256=meta["plan_sha256"], metadata_sha256=sha(meta_path)),
    )
    tick = time.monotonic()
    guard = RowGuard(meta["assignment"])
    old_folder = CODE / CACHE_NAME / str(number)
    old = project_json(
        old_folder / "COMPLETE.json",
        [(n,) for n in ("input_sha256", "files", "actual_keys", "signal_dtype", "signal_shape")],
    )
    path = RAW / f"exams_part{number}.hdf5"
    if path not in scope.exact or sha(path) != old[("input_sha256",)]:
        raise PermissionError("Opaque raw HDF hash changed")
    print("PADDING_RAW_HASH_VERIFIED", number, flush=True)
    role_info, cache, eligible = {}, {}, {}
    for role in ("ssl", "pool"):
        for name in (role + "_records.json", role + "_x.npy"):
            if sha(old_folder / name) != old[("files",)][name]:
                raise PermissionError("Historical physical cache changed")
        r = json.loads((old_folder / (role + "_records.json")).read_text())
        if r["role"] != role or r["valid_prefix_rows"] != len(r["records"]):
            raise PermissionError("Physical cache valid-prefix metadata differs")
        guard.check(r["records"], role)
        role_info[role] = r
        cache[role] = np.load(old_folder / (role + "_x.npy"), mmap_mode="r", allow_pickle=False)
        allowed_index = {r["exam_id"]: r for r in meta["eligible"][role] if r["part"] == number}
        for i, rid in enumerate(r["records"]):
            if allowed_index[rid]["index"] != i:
                raise PermissionError("Eligible cache mapping differs")
            eligible[rid] = (role, i)
    dev = {r["exam_id"]: r for r in meta["development"]}
    devwave = np.load(DEV / "features/wave.npy", mmap_mode="r", allow_pickle=False)
    reader = GuardedHDF(path, guard, {})
    assignment_rows = [r for r in meta["assignment"]["rows"] if r["trace_file"] == path.name]
    expected = {r["exam_id"] for r in assignment_rows}
    role_by = {rid: role for role in ("ssl", "pool") for rid in guard.allowed[role]}
    out, examples = [], []
    with h5py.File(path, "r") as f:
        dataset = f[reader.wave_key]
        if dataset.chunks is not None and dataset.chunks[0] != 1:
            raise PermissionError("Multi-record HDF chunks could decode locked signals")
        index, unassigned = index_exam_ids(f[reader.id_key][:], expected)
        selected = sorted((position, rid) for rid, position in index.items() if rid in role_by)
        for step, (position, rid) in enumerate(selected):
            role = role_by[rid]
            v = guarded_row(dataset, index, rid, role, guard)
            r = raw_metrics(v, meta["nominal_steps"])
            in_cache = rid in eligible
            if r["legacy_eligible"] != in_cache:
                raise PermissionError("Historical eligibility disagrees with unchanged detector")
            record = {k: int(r.get(k, -1)) for k in RAW_KEYS}
            record.update(
                role=0 if role == "ssl" else 1,
                cache_eligible=int(in_cache),
                dev_split=-1,
                dev_equal=-1,
            )
            record |= {"model_" + k: -1 for k in MODEL_KEYS}
            record |= {"dev_" + k: -1 for k in MODEL_KEYS}
            if in_cache:
                _, i = eligible[rid]
                physical = np.array(cache[role][i], copy=True)
                model = normalize(physical, meta["normalization"])
                record |= {"model_" + k: int(value) for k, value in model_metrics(model).items()}
                if rid in dev:
                    d = dev[rid]
                    guard.check([rid], d["role"])
                    actual = np.array(devwave[d["index"]], copy=True)
                    record["dev_split"] = 0 if d["split"] == "train" else 1
                    record["dev_equal"] = int(np.array_equal(actual, model))
                    record |= {"dev_" + k: int(value) for k, value in model_metrics(actual).items()}
                long_edge = max(
                    r["nonzero_left"],
                    r["nonzero_right"],
                    r["ulp_left"],
                    r["ulp_right"],
                    r["nominal_low_left"],
                    r["nominal_low_right"],
                    r["nominal_high_left"],
                    r["nominal_high_right"],
                )
                if (
                    len(examples) < 5
                    and long_edge >= 200
                    and min(
                        r["native_constant"],
                        r["native_ulp"],
                        r["native_nominal_low"],
                        r["native_nominal_high"],
                    )
                    < 4000
                ):
                    examples.append(
                        dict(
                            part=number,
                            position=position,
                            role=role,
                            dev_split=record["dev_split"],
                            raw_first=v[:20].tolist(),
                            raw_last=v[-20:].tolist(),
                            metrics=r,
                        )
                    )
            elif rid in dev:
                raise PermissionError("Frozen development ID outside eligible cache")
            out.append(record)
            if (step + 1) % 2000 == 0:
                print("PADDING_PART_PROGRESS", number, step + 1, "/", len(selected), flush=True)
    arrays = {k: np.array([r[k] for r in out], dtype=np.int16) for k in out[0]}
    with (folder / "metrics.npz").open("xb") as stream:
        np.savez_compressed(stream, **arrays)
    new_json(folder / "EXAMPLES.private.json", examples)
    new_json(
        folder / "COMPLETE.json",
        dict(
            part=number,
            rows=len(out),
            raw_signal_rows_read=len(out),
            locked_test_signal_rows_read=0,
            labels_outcomes_covariates_decoded=False,
            unassigned_ID0_rows_not_read=unassigned,
            input_HDF_sha256=old[("input_sha256",)],
            metadata_sha256=sha(meta_path),
            code=code,
            files={n: sha(folder / n) for n in ("metrics.npz", "EXAMPLES.private.json")},
            seconds=time.monotonic() - tick,
        ),
    )
    print("PADDING_PART_COMPLETE", number, len(out), round(time.monotonic() - tick, 2), flush=True)
    return number


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("prepare", "parts", "report"))
    args = p.parse_args()
    if args.stage == "prepare":
        prepare()
    elif args.stage == "parts":
        with ProcessPoolExecutor(max_workers=2) as executor:
            list(executor.map(part, range(18)))
    else:
        from .report import main as report

        report()


if __name__ == "__main__":
    main()
