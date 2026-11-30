"""Inspect actual CODE HDF keys, then decode SSL/pool signal rows only."""

import argparse
import hashlib
import json
import os
import time
import zipfile
import zlib
from collections import Counter

import h5py
import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha

from .code_signals import GuardedHDF, PhysicalInvalid, convert, index_exam_ids
from .contract import CODE, RAW
from .csv_projection import pool_label, project
from .patients import RowGuard, pool_roles
from .units import CACHE_NAME, STORED_TO_MV


def check_extraction(part):
    name = f"exams_part{part}"
    entry = RAW / (name + ".zip.verified.json")
    if not entry.exists() or not (RAW / (name + ".hdf5")).exists():
        raise FileNotFoundError("Verified archive/extraction not yet available")
    archive = RAW / (name + ".zip")
    path = RAW / (name + ".hdf5")
    receipt = json.loads(entry.read_text())
    if sha(archive) != receipt["local_sha256"]:
        raise PermissionError("Verified archive changed")
    with zipfile.ZipFile(archive) as f:
        info = f.getinfo(name + ".hdf5")
        if path.stat().st_size != info.file_size:
            raise ValueError("Extracted length mismatch")
    checksum = 0
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024**2), b""):
            checksum = zlib.crc32(chunk, checksum)
            h.update(chunk)
    if checksum != info.CRC:
        raise PermissionError("Extracted CRC differs; preserve file")
    return path, h.hexdigest()


def prepare(part):
    os.umask(0o077)
    if part not in range(18):
        raise ValueError("Unknown release shard")
    path, file_sha = check_extraction(part)
    assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
    guard = RowGuard(assignment)
    rows = [r for r in assignment["rows"] if r["trace_file"] == path.name]
    expected = {r["exam_id"] for r in rows}
    folder = CODE / CACHE_NAME / str(part)
    manifest = folder / "COMPLETE.json"
    if manifest.exists():
        old = json.loads(manifest.read_text())
        if old["input_sha256"] != file_sha or any(
            sha(folder / k) != v for k, v in old["files"].items()
        ):
            raise PermissionError("Completed physical shard differs")
        return old
    if folder.exists():
        raise FileExistsError("Partial physical shard preserved; no overwrite")
    folder.mkdir(mode=0o700, parents=True)
    started = time.monotonic()
    # Constructor inspects names/shapes only. IDs are the sole payload permitted
    # before physical role gating; no whole signal or diagnosis array is read.
    reader = GuardedHDF(path, guard, {})
    with h5py.File(path, "r") as f:
        attrs = {
            k: f.attrs[k]
            for k in f.attrs
            if str(k).lower() in ("unit", "units", "scale", "sampling_rate", "fs")
        }
        if attrs:
            raise PermissionError(
                "HDF physical scale attributes require explicit reviewed agreement"
            )
        raw_ids = f[reader.id_key][:]
    reader.index, unassigned = index_exam_ids(raw_ids, expected)
    ids = list(reader.index)
    record_by = {r["exam_id"]: r for r in rows}
    new_json(
        folder / "STARTED.json",
        dict(
            input_sha256=file_sha,
            assignment_sha256=sha(CODE / "ASSIGNMENT.json"),
            keys=list(reader.keys),
            wave_key=reader.wave_key,
            id_key=reader.id_key,
            shape=reader.shape,
            dtype=reader.dtype,
            unassigned_id_zero_rows=unassigned,
            physical_factor_to_mv=STORED_TO_MV,
            labels_read=False,
        ),
    )
    parts = {}
    for role in ("ssl", "pool"):
        selected = [r for r in ids if r in guard.allowed[role]]
        values = np.lib.format.open_memmap(
            folder / (role + "_x.npy"), mode="w+", dtype=np.float32, shape=(len(selected), 12, 1000)
        )
        eligible = []
        excluded = []
        invalid = []
        flat = 0
        for start in range(0, len(selected), 64):
            batch = selected[start : start + 64]
            waves = reader.read(batch, role)
            for rid, raw in zip(batch, waves, strict=True):
                try:
                    wave, audit = convert(raw)
                except PhysicalInvalid as error:
                    invalid.append(dict(exam_id=rid, reason=str(error)))
                    continue
                if wave is None:
                    excluded.append(rid)
                    continue
                values[len(eligible)] = wave
                eligible.append(rid)
                flat += audit["flat_lead"]
        values.flush()
        record_info = dict(
            role=role,
            records=eligible,
            patients=[record_by[r]["patient_id"] for r in eligible],
            allocated_rows=len(selected),
            valid_prefix_rows=len(eligible),
            short_excluded=excluded,
            physically_invalid=invalid,
            flat_records_retained=flat,
        )
        legacy = CODE / "shards_v2" / str(part) / (role + "_records.json")
        if legacy.exists() and json.loads(legacy.read_text()) != record_info:
            raise PermissionError("Units-only rebuild changed physical eligibility or row order")
        new_json(folder / (role + "_records.json"), record_info)
        parts[role] = dict(
            assigned=len(selected),
            eligible=len(eligible),
            short_excluded=len(excluded),
            physically_invalid=len(invalid),
            flat_retained=flat,
        )
    files = {p.name: sha(p) for p in folder.iterdir() if p.is_file()}
    report = dict(
        input_sha256=file_sha,
        files=files,
        part=part,
        actual_keys=list(reader.keys),
        signal_shape=reader.shape,
        signal_dtype=reader.dtype,
        unassigned_id_zero_rows=unassigned,
        roles=parts,
        test_signal_rows_read=0,
        labels_read=False,
        reserved_columns_read=False,
        physical_factor_to_mv=STORED_TO_MV,
        runtime_seconds=time.monotonic() - started,
    )
    new_json(manifest, report)
    print("CODE_ALLOWED_PHYSICAL_SHARD_COMPLETE", part, json.dumps(parts), flush=True)
    return report


def finalize():
    assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
    guard = RowGuard(assignment)
    manifests = []
    roles = {role: [] for role in ("ssl", "pool")}
    for part in range(18):
        folder = CODE / CACHE_NAME / str(part)
        p = folder / "COMPLETE.json"
        if not p.exists():
            raise FileNotFoundError("All18 verified physical shards required")
        m = json.loads(p.read_text())
        if m.get("physical_factor_to_mv") != STORED_TO_MV:
            raise PermissionError("Physical shard uses a different units rule")
        if any(sha(folder / n) != h for n, h in m["files"].items()):
            raise PermissionError("Physical cache changed")
        manifests.append(m)
        for role in roles:
            rows = json.loads((folder / (role + "_records.json")).read_text())
            roles[role].extend(
                dict(exam_id=r, patient_id=g, part=part, index=i)
                for i, (r, g) in enumerate(zip(rows["records"], rows["patients"], strict=True))
            )
    for role, rows in roles.items():
        guard.check([r["exam_id"] for r in rows], role)
        new_json(CODE / (role + "_ELIGIBLE_INDEX.json"), rows)
    pool_ids = {r["exam_id"] for r in roles["pool"]}
    labels = {
        r["exam_id"]: dict(y=pool_label(r), age=r["age"], is_male=r["is_male"])
        for r in project(RAW / "exams.csv", pool_ids=pool_ids, guard=guard)
    }
    if set(labels) != pool_ids:
        raise ValueError("Missing pool-only diagnostic rows")
    new_json(CODE / "POOL_LABELS.json", labels)
    split = pool_roles(roles["pool"])
    new_json(CODE / "POOL_ROLES.json", split)
    summary = dict(
        partitions={
            role: dict(
                assigned_exams=len(assignment["exams"][role]),
                assigned_patients=len(assignment["patients"][role]),
                eligible_exams=len(rows),
                eligible_patients=len({r["patient_id"] for r in rows}),
                short_excluded=sum(m["roles"][role]["short_excluded"] for m in manifests),
                physically_invalid=sum(m["roles"][role]["physically_invalid"] for m in manifests),
                flat_retained=sum(m["roles"][role]["flat_retained"] for m in manifests),
            )
            for role, rows in roles.items()
        },
        locked_test=dict(
            assigned_exams=len(assignment["exams"]["test"]),
            assigned_patients=len(assignment["patients"]["test"]),
            physical_eligibility="NOT_ACCESSED",
        ),
        pool_label_counts=dict(Counter(v["y"] for v in labels.values())),
        A_records=500,
        B_records=500,
        all_patient_overlaps=0,
        actual_hdf_keys=sorted({tuple(m["actual_keys"]) for m in manifests}),
        test_signals_or_labels_read=False,
        reserved_columns_read=False,
        cache_version=CACHE_NAME,
        physical_factor_to_mv=STORED_TO_MV,
    )
    new_json(
        CODE / "ADAPTATION_AND_SSL_READY.json",
        dict(
            summary=summary,
            files={p.name: sha(p) for p in CODE.iterdir() if p.is_file() and p.suffix == ".json"},
        ),
    )
    print("CODE_SSL_AND_POOL_READY", json.dumps(summary), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("part", "finalize"))
    p.add_argument("--part", type=int)
    a = p.parse_args()
    if a.stage == "part":
        prepare(a.part)
    else:
        finalize()


if __name__ == "__main__":
    main()
