"""ID-only Chapman allocation, then pool-only signal/label access."""

import json
import time

import numpy as np

from dmvmat_ecg.phase3.signals import header, physical_wave, to_100hz_first10
from dmvmat_ecg.phase3b_eval_v2.decoder import decode_labels
from dmvmat_ecg.phase3b_real.boundary import MAPPING_HASH
from dmvmat_ecg.phase4.safety import (
    RecordGuard,
    digest,
    exclusion_hash,
    new_json,
    project_json,
    sha,
)
from dmvmat_ecg.phase4c_confirm.provider import signal_only_mat
from dmvmat_ecg.phase5.geometry_split import allocate, episodes, validation

from .safety import CHAPMAN, MEMBERS, RAW, ROOT, Scope


def build():
    started = time.monotonic()
    scope = Scope(builder=True)
    scope.install()
    if CHAPMAN.exists() or MEMBERS.exists():
        raise FileExistsError("Existing or partial Chapman allocation preserved")
    parent = ROOT / "data/manifests/phase3a_v1/Chapman-Ningbo_split.json"
    mapping = ROOT / "results/phase3a/LABEL_MAPPING.json"
    wanted = [
        ("domains", "Chapman-Ningbo", key)
        for key in ("FEAS_records", "RESERVED_records", "split_sha256")
    ]
    metadata = project_json(ROOT / "results/phase3a/SPLIT_SUMMARY.json", wanted)
    prefix = ("domains", "Chapman-Ningbo")
    if sha(parent) != metadata[(*prefix, "split_sha256")] or sha(mapping) != MAPPING_HASH:
        raise PermissionError("Historical Chapman membership/mapping differs")
    index = project_json(ROOT / "results/phase3a/DATASET_AUDIT.json", [("publisher_index_sha256",)])
    if sha(RAW / "SHA256SUMS.txt") != index["publisher_index_sha256",]:
        raise PermissionError("Historical publisher index differs")
    old = project_json(parent, [("FEAS",), ("RESERVED",)])
    survey, remainder = old["FEAS",], old["RESERVED",]
    if (
        len(survey) != metadata[(*prefix, "FEAS_records")]
        or len(remainder) != metadata[(*prefix, "RESERVED_records")]
    ):
        raise PermissionError("Historical canonical counts differ")
    pool, test = allocate(survey, remainder)
    if any(
        not r.startswith(("training/chapman_shaoxing/", "training/ningbo/")) for r in pool + test
    ):
        raise PermissionError("Unexpected Chapman raw namespace; no fallback traversal")
    MEMBERS.mkdir(mode=0o700)
    assignment = dict(
        schema="phase6-chapman-label-blind-v1",
        pool=pool,
        test=test,
        survey=survey,
        pool_sha256=digest(pool),
        test_sha256=digest(test),
        parent_sha256=sha(parent),
        seed=79101,
        label_blind=True,
        signals_or_labels_used_to_allocate=False,
        known_groups="Experiment3 canonical native-duplicate representatives; patient linkage unknown",
    )
    new_json(MEMBERS / "assignment.json", assignment)
    CHAPMAN.mkdir(mode=0o700)
    guard = RecordGuard(pool, [exclusion_hash(r) for r in test])
    new_json(CHAPMAN / "records.json", pool)
    new_json(CHAPMAN / "exclusion_hashes.json", sorted(guard.exclusions))
    ep = episodes(pool)
    new_json(CHAPMAN / "episodes.json", ep)
    scope.pool_paths = {RAW / (r + suffix) for r in pool for suffix in (".hea", ".mat")}
    publisher = {}
    for line in (RAW / "SHA256SUMS.txt").read_text().splitlines():
        h, name = line.split(maxsplit=1)
        publisher[name.lstrip(" *").removeprefix("./")] = h
    frozen = json.loads(mapping.read_text())
    waves = np.lib.format.open_memmap(
        CHAPMAN / "signals.npy", mode="w+", dtype=np.float32, shape=(len(pool), 12, 1000)
    )
    y = np.full((len(pool), 2), np.nan, np.float32)
    observed = np.zeros(y.shape, bool)
    for i, rid in enumerate(pool):
        guard.check([rid])
        hp, mp = RAW / (rid + ".hea"), RAW / (rid + ".mat")
        if sha(hp) != publisher.get(rid + ".hea") or sha(mp) != publisher.get(rid + ".mat"):
            raise PermissionError("Pool publisher checksum differs")
        yy, oo = decode_labels(hp.read_bytes(), frozen)
        meta = header(hp)
        if meta["duration"] < 10 or hp.parent / meta["signal_file"] != mp:
            raise PermissionError("Historical eligibility changed; never silently exclude")
        signal_only_mat(mp)
        waves[i] = to_100hz_first10(physical_wave(RAW / rid, meta), meta["fs"])
        y[i], observed[i] = yy, oo
        if (i + 1) % 1000 == 0:
            print(f"CHAPMAN_POOL_PROGRESS {i + 1}/{len(pool)}", flush=True)
    waves.flush()
    np.save(CHAPMAN / "labels.npy", y, allow_pickle=False)
    np.save(CHAPMAN / "observed.npy", observed, allow_pickle=False)
    split = validation(pool, y, ep)
    lookup = {r: i for i, r in enumerate(pool)}
    used = {r for e in ep.values() for role in ("F", "G") for r in e[role]}
    guard.check(split["A"] + split["B"] + list(used))
    if not np.isin(y[[lookup[r] for r in used]], [0, 1]).all():
        raise PermissionError("Unknown training labels; no redraw/imputation")
    new_json(CHAPMAN / "split.json", split)

    def counts(ids):
        a = y[[lookup[r] for r in ids]]
        return dict(
            records=len(ids),
            observed=np.isfinite(a).sum(0).tolist(),
            positive=np.nansum(a, axis=0).astype(int).tolist(),
            CD_STTC_joint={
                f"{c}{s}": int(np.all(a == [c, s], axis=1).sum()) for c in (0, 1) for s in (0, 1)
            },
        )

    report = dict(
        pool=counts(pool),
        A=counts(split["A"]),
        B=counts(split["B"]),
        survey_records=len(survey),
        test_records=len(test),
        test_prevalence="NOT_ACCESSED",
        all_draws_union=len(used),
        A_B_overlap=0,
        validation_draw_overlap=0,
        pool_test_overlap=0,
        survey_test_overlap=0,
        known_group_overlap=0,
        split_seed=79101,
        validation_seed=79102,
        test_signals_read=0,
        test_labels_read=0,
        runtime_seconds=time.monotonic() - started,
    )
    new_json(
        CHAPMAN / "MANIFEST.json",
        dict(
            schema="phase6-chapman-adaptation-only-v1",
            files={p.name: sha(p) for p in CHAPMAN.iterdir() if p.is_file()},
            mapping_sha256=MAPPING_HASH,
            assignment_sha256=sha(MEMBERS / "assignment.json"),
            summary=report,
        ),
    )
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    build()
