"""Two ordered operations: seal signal-only flags, then score frozen predictions once."""

import argparse
import json
import time
import traceback

import h5py
import numpy as np

from dmvmat_ecg.phase4.safety import digest, new_json, sha
from dmvmat_ecg.phase7.code_signals import GuardedHDF, index_exam_ids
from dmvmat_ecg.phase9c.selection import sampled_development_rows

from .inputs import (
    AUDIT,
    COMMIT,
    DEV,
    DOCS,
    OLD,
    PREDICTION_SHA,
    RAW,
    ROOT,
    RUN,
    SEEDS,
    XAI,
    Scope,
    code_hashes,
    preflight,
    verify_public,
)
from .metrics import bootstrap, native_length


def log(message):
    print(message, flush=True)
    with (RUN / "OPERATION.log").open("a") as f:
        f.write(f"{time.time():.6f} {message}\n")
        f.flush()


def save_array(path, **values):
    with path.open("xb") as f:
        np.savez_compressed(f, **values)


def freeze_flags(scope, inputs, frozen_code):
    rows, meta, selected = inputs["rows"], inputs["meta"], inputs["selected"]
    test_native = np.full(len(rows), -1, np.int16)
    validation_native = np.full(len(selected), -1, np.int16)
    validation_ix = {r["exam_id"]: i for i, r in enumerate(selected)}
    assigned = meta["assignment"]["rows"]
    owner = {rid: role for role in ("ssl", "pool") for rid in meta["assignment"]["exams"][role]}
    raw_receipts, audit_receipts = {}, {}
    for part in range(18):
        path = RAW / f"exams_part{part}.hdf5"
        folder = AUDIT / f"part_{part:02d}"
        receipt = json.loads((folder / "COMPLETE.json").read_text())
        if (
            receipt["metadata_sha256"] != sha(AUDIT / "METADATA.json")
            or receipt["labels_outcomes_covariates_decoded"]
            or receipt["locked_test_signal_rows_read"] != 0
            or receipt["input_HDF_sha256"] != inputs["sources"][path.name]
            or any(sha(ROOT / p) != h for p, h in receipt["code"].items())
        ):
            raise PermissionError("Historical raw-signal audit binding differs")
        if sha(folder / "metrics.npz") != receipt["files"]["metrics.npz"]:
            raise PermissionError("Historical raw-padding metrics changed")
        if sha(path) != inputs["sources"][path.name]:
            raise PermissionError("Raw HDF bytes differ from original prediction inputs")
        log(f"RAW_HASH_VERIFIED part={part}")
        expected = {r["exam_id"] for r in assigned if r["trace_file"] == path.name}
        reader = GuardedHDF(path, None, {})
        positions = [i for i, r in enumerate(rows) if r["part"] == part]
        with h5py.File(path, "r") as f:
            data = f[reader.wave_key]
            if data.dtype != np.float32 or (data.chunks is not None and data.chunks[0] != 1):
                raise PermissionError("Unexpected raw dtype or multi-record decoding chunk")
            index, unassigned = index_exam_ids(f[reader.id_key][:], expected)
            wanted = {rows[i]["exam_id"] for i in positions}
            if not wanted <= set(meta["assignment"]["exams"]["test"]):
                raise PermissionError("Unexpected test signal request")
            for i in sorted(positions, key=lambda i: index[rows[i]["exam_id"]]):
                rid = rows[i]["exam_id"]
                if rid not in wanted or str(int(f[reader.id_key][index[rid]])) != rid:
                    raise PermissionError("Identity mismatch before raw signal access")
                # This is the only signal-payload read. No other rows/partitions are decoded.
                test_native[i] = native_length(data[index[rid]])
            audit_order = sorted((position, rid) for rid, position in index.items() if rid in owner)
            with np.load(folder / "metrics.npz", allow_pickle=False) as a:
                if len(a["native_zero"]) != len(audit_order) or len(audit_order) != receipt["rows"]:
                    raise PermissionError("Audit record order/count cannot be reconstructed")
                for j, (_, rid) in enumerate(audit_order):
                    if rid not in validation_ix:
                        continue
                    if not a["cache_eligible"][j] or not a["finite"][j]:
                        raise PermissionError(
                            "Selected validation record was not physically eligible"
                        )
                    if a["role"][j] != (0 if owner[rid] == "ssl" else 1):
                        raise PermissionError("Audit identity-role reconstruction differs")
                    validation_native[validation_ix[rid]] = a["native_zero"][j]
        raw_receipts[path.name] = dict(
            sha256=inputs["sources"][path.name],
            decoded_sealed_exam_rows=len(positions),
            unassigned_ID0_not_decoded=unassigned,
        )
        audit_receipts[str(part)] = dict(
            receipt_sha256=sha(folder / "COMPLETE.json"),
            metrics_sha256=receipt["files"]["metrics.npz"],
        )
        log(f"RAW_FLAG_PART_COMPLETE part={part} sealed_exam_rows={len(positions)}")
    if np.any(test_native < 0) or np.any(validation_native < 0) or scope.outcome_opens:
        raise PermissionError("Incomplete flags or outcome access before seal")
    if code_hashes() != frozen_code:
        raise PermissionError("As-run code changed during flag construction")
    save_array(
        RUN / "TEST_PADDING_FLAGS.npz", native_samples=test_native, padded=test_native < 4000
    )
    save_array(
        RUN / "VALIDATION_PADDING_FLAGS.npz",
        native_samples=validation_native,
        padded=validation_native < 4000,
    )
    payload = dict(
        schema="phase8s-signal-only-exact-zero-flags-v1",
        protocol_commit=COMMIT,
        protocol_sha256=sha(DOCS / "PADDING_SENSITIVITY_PROTOCOL.md"),
        original_prediction_manifest_sha256=PREDICTION_SHA,
        signal_index_sha256=inputs["manifest"]["signal_index_sha256"],
        row_order_sha256=inputs["manifest"]["row_order_sha256"],
        patient_order_sha256=inputs["manifest"]["patient_order_sha256"],
        validation_exam_order_sha256=digest([r["exam_id"] for r in selected]),
        validation_patient_order_sha256=digest([r["patient_id"] for r in selected]),
        N_sealed_exams=len(rows),
        N_validation=len(selected),
        flag_rule="maximal_joint_all12_exact_zero_trim_native_samples_lt_4000",
        raw_sources=raw_receipts,
        saved_validation_signal_audit=audit_receipts,
        files={
            name: sha(RUN / name)
            for name in ("TEST_PADDING_FLAGS.npz", "VALIDATION_PADDING_FLAGS.npz")
        },
        outcome_file_opens_before_seal=scope.outcome_opens,
        protected_input_opens_before_seal=sorted(scope.opens),
        as_run_code_sha256=frozen_code,
        sealed_unix=time.time(),
        no_new_predictions=True,
        no_training=True,
    )
    new_json(RUN / "FLAG_MANIFEST.json", payload)
    log("FLAG_MANIFEST_SHA256 " + sha(RUN / "FLAG_MANIFEST.json"))
    log("FLAGS_SEALED_BEFORE_OUTCOME_ACCESS; score requires a separate invocation")


def open_flags(scope, inputs):
    if (RUN / "FAILED_NO_RETRY.json").exists() or (RUN / "SCORING_STARTED.json").exists():
        raise RuntimeError("Prior failure/scoring attempt preserved; no automatic retry")
    path = RUN / "FLAG_MANIFEST.json"
    flag_sha = sha(path)
    manifest = json.loads(path.read_text())
    if (
        manifest["protocol_commit"] != COMMIT
        or manifest["as_run_code_sha256"] != code_hashes()
        or manifest["original_prediction_manifest_sha256"] != PREDICTION_SHA
        or manifest["outcome_file_opens_before_seal"] != 0
        or manifest["row_order_sha256"] != inputs["manifest"]["row_order_sha256"]
        or manifest["patient_order_sha256"] != inputs["manifest"]["patient_order_sha256"]
        or manifest["validation_exam_order_sha256"]
        != digest([r["exam_id"] for r in inputs["selected"]])
        or manifest["validation_patient_order_sha256"]
        != digest([r["patient_id"] for r in inputs["selected"]])
    ):
        raise PermissionError("Flag seal/code/order binding differs")
    flags = []
    for name, n in (
        ("TEST_PADDING_FLAGS.npz", len(inputs["rows"])),
        ("VALIDATION_PADDING_FLAGS.npz", 5326),
    ):
        if sha(RUN / name) != manifest["files"][name]:
            raise PermissionError("Sealed flag array changed")
        with np.load(RUN / name, allow_pickle=False) as a:
            v = a["padded"].copy()
            if (
                v.dtype != bool
                or v.shape != (n,)
                or not np.array_equal(v, a["native_samples"] < 4000)
            ):
                raise PermissionError("Malformed sealed flag vector")
            flags.append(v)
    log("REVERIFIED_FLAG_MANIFEST_SHA256 " + flag_sha)
    # Only this transition permits hashing or opening an outcome-bearing file.
    scope.sealed = True
    return manifest, flag_sha, flags


def load_predictions(inputs, rows):
    lookup = {r["exam_id"]: (i, r["patient_id"]) for i, r in enumerate(inputs["rows"])}
    if (
        len(rows) != 45342
        or len({r["patient_id"] for r in rows}) != len(rows)
        or any(lookup[r["exam_id"]][1] != r["patient_id"] for r in rows)
    ):
        raise PermissionError("Original first-exam mortality cohort differs")
    ix = np.array([lookup[r["exam_id"]][0] for r in rows], int)
    predicted = {}
    for e in inputs["manifest"]["entries"]:
        path = OLD / e["file"]
        if sha(path) != e["sha256"]:
            raise PermissionError("Frozen prediction changed after flag seal")
        with np.load(path, allow_pickle=False) as a:
            if set(a.files) != {"eta", "risk3"}:
                raise PermissionError("Unexpected frozen prediction schema")
            eta, risk = a["eta"][ix].copy(), a["risk3"][ix].copy()
        valid = np.isfinite(eta) & np.isfinite(risk)
        if (e["model"] != "external_age_gap" and not valid.all()) or np.any(
            (risk[valid] < 0) | (risk[valid] > 1)
        ):
            raise PermissionError("Invalid sealed scores on the fixed mortality cohort")
        if e["model"] == "external_age_gap" and not np.array_equal(
            valid, np.array([r["age_gap"] is not None for r in rows])
        ):
            raise PermissionError("External age-gap eligibility differs")
        predicted.setdefault(e["model"], []).append(dict(seed=e["seed"], eta=eta, risk3=risk))
    return predicted, ix


def load_validation(inputs):
    if sha(DEV / "DEVELOPMENT_COHORT.json") != inputs["development_hash"]:
        raise PermissionError("Original development cohort changed")
    rows = sampled_development_rows(DEV / "DEVELOPMENT_COHORT.json", inputs["selected"])
    if len(rows) != 5326 or sum(r["event"] for r in rows) != 1326:
        raise PermissionError("Original fixed validation sample differs")
    predicted = {}
    for seed in SEEDS:
        base, ablated, count = [], [], 0
        receipt = inputs["receipts"][seed]
        for name in sorted(n for n in receipt["files"] if n.startswith("batch_")):
            if int(name.removeprefix("batch_").removesuffix(".npz")) != count:
                raise PermissionError("Missing/reordered saved validation ablation rows")
            path = XAI / f"E2_{seed}" / name
            if sha(path) != receipt["files"][name]:
                raise PermissionError("Saved ablation array changed")
            with np.load(path, allow_pickle=False) as a:
                b, v = a["logits"], a["ablation"]
                if b.ndim != 2 or b.shape[1] != 1 or v.shape != (5, len(b), 1):
                    raise PermissionError("Saved frequency-ablation schema differs")
                base.append(b[:, 0].copy())
                ablated.append(v[4, :, 0].copy())
                count += len(b)
        if count != 5326:
            raise PermissionError("Incomplete stored frequency-ablation predictions")
        for name, vectors in (("baseline", base), ("frequency_ablated", ablated)):
            eta = np.concatenate(vectors).astype(float)
            if not np.isfinite(eta).all():
                raise PermissionError("Nonfinite saved validation scores")
            # Horizon fields are placeholders only; validation analysis uses C alone.
            predicted.setdefault(name, []).append(dict(seed=seed, eta=eta))
    return rows, predicted


def score(scope, inputs):
    from .report import report

    manifest, flag_sha, (exam_flags, validation_flags) = open_flags(scope, inputs)
    new_json(
        RUN / "SCORING_STARTED.json",
        dict(
            flag_manifest_sha256=flag_sha,
            protocol_commit=COMMIT,
            started_unix=time.time(),
            single_operation=True,
        ),
    )
    path = OLD / "MORTALITY_COHORT.json"
    if sha(path) != inputs["cohort_hash"]:
        raise PermissionError("Original scored mortality cohort bytes changed")
    cohort = json.loads(path.read_text())
    rows = cohort["rows"]
    predictions, ix = load_predictions(inputs, rows)
    padded = exam_flags[ix]
    event = np.array([r["event"] for r in rows], bool)
    durations = np.array([r["time"] for r in rows], float)
    if not np.isfinite(durations).all() or np.any(durations < 0):
        raise ValueError("Malformed original follow-up")
    stats, point, samples, contrasts = bootstrap(
        event,
        durations,
        predictions,
        padded,
        progress=lambda n: log(f"TEST_PATIENT_BOOTSTRAP {n}/10000"),
    )
    save_array(
        RUN / "TEST_BOOTSTRAP_AGGREGATES.npz",
        **{
            f"{g}__{i}": values
            for g, models in samples.items()
            for i, values in enumerate(models.values())
        },
    )
    val_rows, validation = load_validation(inputs)
    from .validation import frequency_bootstrap

    val_results = frequency_bootstrap(
        val_rows,
        validation,
        validation_flags,
        progress=lambda n: log(f"VALIDATION_PATIENT_BOOTSTRAP {n}/10000"),
    )
    report(
        inputs,
        manifest,
        flag_sha,
        event,
        durations,
        predictions,
        padded,
        stats,
        point,
        samples,
        contrasts,
        val_results,
    )
    if code_hashes() != manifest["as_run_code_sha256"]:
        raise PermissionError("As-run code changed during scoring")
    new_json(
        RUN / "COMPLETE.json",
        dict(
            protocol_commit=COMMIT,
            original_prediction_manifest_sha256=PREDICTION_SHA,
            flag_manifest_sha256=flag_sha,
            report_sha256=sha(DOCS / "PADDING_SENSITIVITY_RESULTS.md"),
            completed_unix=time.time(),
            no_training=True,
            no_new_predictions=True,
            protected_input_opens=sorted(scope.opens),
            outcome_file_opens=scope.outcome_opens,
        ),
    )
    log("PADDING_SENSITIVITY_COMPLETE; no automatic commit/push")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("flags", "score"))
    args = parser.parse_args(argv)
    verify_public()
    if args.stage == "flags":
        RUN.mkdir(mode=0o700)  # Exclusive operation; never reuse/erase an earlier attempt.
    elif not RUN.is_dir():
        raise RuntimeError("Signal-only flag seal must already exist")
    scope = Scope()
    scope.install()
    try:
        if args.stage == "score":
            if (RUN / "FAILED_NO_RETRY.json").exists() or (RUN / "SCORING_STARTED.json").exists():
                raise RuntimeError("Prior failure/scoring attempt; stop, no retry")
        inputs = preflight(scope)
        frozen_code = code_hashes()
        if args.stage == "flags":
            new_json(
                RUN / "STARTED.json",
                dict(
                    protocol_commit=COMMIT, started_unix=time.time(), as_run_code_sha256=frozen_code
                ),
            )
            freeze_flags(scope, inputs, frozen_code)
        else:
            score(scope, inputs)
    except Exception:
        failure = RUN / "FAILED_NO_RETRY.json"
        if not failure.exists():
            new_json(
                failure,
                dict(
                    stage=args.stage,
                    traceback=traceback.format_exc(),
                    failed_unix=time.time(),
                    outcomes_opened=scope.outcome_opens,
                ),
            )
        raise


if __name__ == "__main__":
    main()
