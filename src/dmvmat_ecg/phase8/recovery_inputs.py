"""Outcome-free frozen prediction validation for disclosed scoring recovery 1."""

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch

from dmvmat_ecg.phase4.safety import digest, sha

from .sealed_evaluation import validate_generating_probabilities

ORIGINAL_COMMIT = "99af645b8719c25c199451585c6ea8ab5bca573f"
MANIFEST_SHA256 = "7aaf1af07cd5640ea4a76ed44d78591fcb5d2f4fde73b9e63f266ac353ab7af3"


@dataclass(frozen=True)
class ValidatedPredictions:
    manifest: dict
    signal_rows: list
    vectors: dict
    baselines: dict
    checks: tuple


def confined(path, root):
    path, root = Path(path).absolute(), Path(root).resolve()
    if not path.is_relative_to(root) or path.resolve() != path:
        raise PermissionError("Prediction/checkpoint outside frozen root or symlinked")
    return path


def validate_predictions(operation, development, *, expected_manifest=MANIFEST_SHA256):
    """Never open MORTALITY_COHORT.json, raw CSV, outcome arrays, or signals."""
    op, dev = Path(operation), Path(development)
    manifest_path = confined(op / "PREDICTION_MANIFEST.json", op)
    if sha(manifest_path) != expected_manifest:
        raise PermissionError("Original sealed manifest changed")
    manifest = json.loads(manifest_path.read_text())
    if (
        manifest["commit"] != ORIGINAL_COMMIT
        or manifest["unique_prediction_arrays"] != 14
        or len(manifest["entries"]) != 14
    ):
        raise PermissionError("Original prediction roster incomplete")
    expected = {
        (r["model"], r["seed"])
        for r in json.loads((dev / "TEST_ROSTER.json").read_text())["roster"]
        if r["model"] != "B0"
    } | {("B0", "deterministic"), ("external_age_gap", "deterministic")}
    actual = {(r["model"], r["seed"]) for r in manifest["entries"]}
    if actual != expected or len(actual) != 14:
        raise PermissionError("Duplicate or unexpected model/seed entry")
    if manifest["aliases"] != {f"B0_{s}": "B0" for s in (101, 202, 303)}:
        raise PermissionError("B0 aliases changed")
    index_path = confined(op / "TEST_SIGNAL_INDEX.json", op)
    if sha(index_path) != manifest["signal_index_sha256"]:
        raise PermissionError("Signal identity index changed")
    rows = json.loads(index_path.read_text())["rows"]
    if (
        digest([r["exam_id"] for r in rows]) != manifest["row_order_sha256"]
        or digest([r["patient_id"] for r in rows]) != manifest["patient_order_sha256"]
    ):
        raise PermissionError("Frozen row/group order changed")
    reference = json.loads((dev / "BASELINES.json").read_text())
    vectors, baselines, checks = {}, {}, []
    for entry in manifest["entries"]:
        key = (entry["model"], entry["seed"])
        path = confined(op / entry["file"], op)
        if sha(path) != entry["sha256"]:
            raise PermissionError("Frozen prediction bytes changed")
        with np.load(path, allow_pickle=False) as values:
            if set(values.files) != {"eta", "risk3"}:
                raise PermissionError("Unexpected prediction fields")
            eta, p = values["eta"].copy(), values["risk3"].copy()
        if len(eta) != len(rows) or entry["N"] != len(rows):
            raise PermissionError("Prediction row count differs")
        if entry["model"] in reference:
            source = reference[entry["model"]]
            base = source["baseline"]
            if source["metrics"]["threshold"] != entry["threshold"]:
                raise PermissionError("Frozen Cox threshold changed")
        else:
            arch, mode, init = entry["model"].split()
            cp = confined(dev / "fits" / f"{arch}_{mode}_{init}_{entry['seed']}.pt", dev)
            if sha(cp) != entry["source_checkpoint_sha256"]:
                raise PermissionError("Authenticated best-epoch checkpoint changed")
            saved = torch.load(cp, map_location="cpu", weights_only=True)
            base = saved["baseline"]
            if saved["threshold"] != entry["threshold"]:
                raise PermissionError("Frozen validation threshold changed")
        check = validate_generating_probabilities(
            eta, p, base, allow_missing=entry["model"] == "external_age_gap"
        )
        eta.setflags(write=False)
        p.setflags(write=False)
        vectors[key], baselines[key] = (eta, p), base
        checks.append(dict(model=entry["model"], seed=entry["seed"], **check))
    return ValidatedPredictions(manifest, rows, vectors, baselines, tuple(checks))


def load_existing_cohort(path, expected_hash, validated):
    """First permitted outcome-cache open, after every probability check passed."""
    if not isinstance(validated, ValidatedPredictions) or len(validated.checks) != 14:
        raise PermissionError("Complete pre-outcome probability validation required")
    if not all(r["bitwise"] for r in validated.checks):
        raise PermissionError("Probability preflight failed")
    path = Path(path)
    if sha(path) != expected_hash:
        raise PermissionError("Existing cohort bytes changed; never reselect or decode CSV")
    cohort = json.loads(path.read_text())
    rows = cohort["rows"]
    if len({r["patient_id"] for r in rows}) != len(rows):
        raise PermissionError("Cached cohort is not one exam per patient")
    known = {r["exam_id"]: r["patient_id"] for r in validated.signal_rows}
    if any(known.get(r["exam_id"]) != r["patient_id"] for r in rows):
        raise PermissionError("Cached cohort does not match sealed exam/group order")
    return cohort
