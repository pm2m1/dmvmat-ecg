"""Hash-authenticated saved arrays only; no model or locked-test capability."""

import json
import os
import sys
from pathlib import Path

import numpy as np
import torch

from dmvmat_ecg.phase4.safety import new_json, project_json, sha
from dmvmat_ecg.phase9.data import PROG, ROOT, SOURCE, prepare_checkpoint, report_path
from dmvmat_ecg.phase9.data import RUN as OLD
from dmvmat_ecg.phase9c.selection import sampled_development_rows

RUN = ROOT / "private/phase9e_run"
DOCS = ROOT / "docs/phase9"
GROUPS = ("high_risk_death", "low_risk_survivor", "high_risk_normal_ECG")


class Scope:
    def __init__(self):
        self.exact = {
            OLD / "SAMPLING.json",
            OLD / "clinical_prognosis/COMPLETE.json",
            OLD / "clinical_prognosis/segments.npz",
            ROOT / "private/cache/validation_meta.npz",
        }
        self.exact |= {report_path(k, 101) for k in ("M5", "E2")}
        self.exact |= {OLD / f"{k}_101/COMPLETE.json" for k in ("M5", "E2")}
        self.exact |= {OLD / f"case_figures/prognosis_{k}_1.svg" for k in GROUPS}
        self.exact |= {SOURCE / x for x in ("MANIFEST.json", "source_stop_records.json")}
        self.exact |= {PROG / x for x in ("FEATURES_READY.json", "DEVELOPMENT_COHORT.json")}
        self.exact |= {PROG / f"features/{x}.npy" for x in ("wave", "spectrum")}
        self.exact.add(PROG / "fits/M4_E2_P-patient_101.npz")
        self.access = set()

    def install(self):
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        sys.addaudithook(self.check)

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Phase9e is offline, validation only")
        if (
            event not in ("open", "os.listdir", "os.scandir")
            or not args
            or not isinstance(args[0], (str, bytes, os.PathLike))
        ):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not any(p.is_relative_to(ROOT / x) for x in ("private", "data", "results")):
            return
        if p.resolve() != p:
            raise PermissionError("Symlinked clinical path")
        if p.is_relative_to(RUN):
            return
        writing = (
            event == "open"
            and isinstance(args[2], int)
            and bool(args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        )
        if not writing and event == "open" and p in self.exact:
            self.access.add(str(p.relative_to(ROOT)))
            return
        raise PermissionError("Outside Phase9e read-only saved-validation allowlist")


def saved_logits(kind, scope):
    folder = OLD / f"{kind}_101"
    receipt = json.loads((folder / "COMPLETE.json").read_text())
    n = 2146 if kind == "M5" else 5326
    if (
        (receipt["model"], receipt["seed"], receipt["N"]) != (kind, 101, n)
        or not receipt["checkpoint_verified"]
        or not receipt["model_state_unchanged"]
    ):
        raise PermissionError("Original attribution identity not authenticated")
    for name, expected in receipt["files"].items():
        if Path(name).name != name or not name.endswith(".npz"):
            raise PermissionError("Invalid recorded array descriptor")
        p = folder / name
        scope.exact.add(p)
        if sha(p) != expected:
            raise PermissionError("Original explanation array hash mismatch")
    cp, info = prepare_checkpoint(scope, kind, 101)
    values, expected_begin = [], 0
    for name in sorted(k for k in receipt["files"] if k.startswith("batch_")):
        begin = int(name.removeprefix("batch_").removesuffix(".npz"))
        if begin != expected_begin:
            raise PermissionError("Original explanation rows missing/reordered")
        with np.load(folder / name, allow_pickle=False) as a:
            value = a["logits"].copy()
        values.append(value)
        expected_begin += len(value)
    if expected_begin != n:
        raise PermissionError("Incomplete original attribution roster")
    values = np.concatenate(values)
    if not np.isfinite(values).all() or values.shape != (n, 5 if kind == "M5" else 1):
        raise ValueError("Unexpected saved output shape/values")
    return values, receipt, cp, info


def fixed_cases(diagnosis_y, probabilities, thresholds, risk, event, normal):
    """Replay the original single RNG stream, including preceding diagnosis draws."""
    if diagnosis_y.shape != probabilities.shape or diagnosis_y.shape != (2146, 5):
        raise ValueError("Original fold9 shape required")
    if risk.shape != event.shape or risk.shape != normal.shape or risk.shape != (5326,):
        raise ValueError("Original fixed prognosis sample required")
    rng = np.random.default_rng(99103)
    for j in range(5):
        tp = np.flatnonzero((diagnosis_y[:, j] == 1) & (probabilities[:, j] >= thresholds[j]))
        top = tp[np.argsort(-probabilities[tp, j], kind="stable")[:3]]
        remaining = np.setdiff1d(tp, top)
        rng.choice(remaining, min(3, len(remaining)), replace=False)
    low, high = np.quantile(risk, [1 / 3, 2 / 3])
    categories = ((risk >= high) & event, (risk <= low) & ~event, (risk >= high) & normal)
    result = {}
    for group, mask in zip(GROUPS, categories, strict=True):
        available = np.flatnonzero(mask)
        if not len(available):
            raise ValueError("Original case group empty")
        chosen = rng.choice(available, min(3, len(available)), replace=False)
        result[group] = int(chosen[0])
    return result


def outcome_label(event, time):
    if not np.isfinite(time) or time < 0:
        raise ValueError("Invalid selected follow-up")
    if event and time <= 3:
        return "died within 3 y"
    if time >= 3:
        return "alive at 3 y"
    return "censored before 3 y; 3-y status unknown"


def load_cases(scope):
    diagnosis, dr, dcp, dinfo = saved_logits("M5", scope)
    risk, er, ecp, _ = saved_logits("E2", scope)
    manifest = json.loads((SOURCE / "MANIFEST.json").read_text())
    records_path = SOURCE / "source_stop_records.json"
    if sha(records_path) != manifest["files"][records_path.name]:
        raise PermissionError("Fold9 order hash differs")
    records = json.loads(records_path.read_text())
    if set(records["folds"]) != {9} or len(records["ids"]) != 2146:
        raise PermissionError("Only fold9 may advance the fixed selection RNG")
    with np.load(ROOT / "private/cache/validation_meta.npz", allow_pickle=False) as a:
        if not np.all(a["fold"] == 9) or list(a["ecg_id"].astype(str)) != records["ids"]:
            raise PermissionError("Fold9 label/order guard failed")
        diagnosis_y = a["y"].copy()
    selection = json.loads((OLD / "SAMPLING.json").read_text())
    ready = json.loads((PROG / "FEATURES_READY.json").read_text())
    if (
        sha(PROG / "DEVELOPMENT_COHORT.json") != ready["cohort_sha256"]
        or selection["cohort_sha256"] != ready["cohort_sha256"]
    ):
        raise PermissionError("Original development cohort binding changed")
    rows = sampled_development_rows(PROG / "DEVELOPMENT_COHORT.json", selection["selected"])
    if len(rows) != 5326 or sum(r["event"] for r in rows) != 1326:
        raise PermissionError("Fixed Phase9 validation sample differs")
    chosen = fixed_cases(
        diagnosis_y,
        torch.sigmoid(torch.from_numpy(diagnosis)).numpy(),
        dinfo[("thresholds",)],
        risk[:, 0],
        np.array([r["event"] for r in rows], bool),
        np.array([r["normal"] == 1 for r in rows]),
    )
    # Saved Phase8 probabilities, never sigmoid(log-risk) or fresh inference.
    pred = PROG / "fits/M4_E2_P-patient_101.npz"
    expected = project_json(report_path("E2", 101), [("predictions_sha256",)])[
        ("predictions_sha256",)
    ]
    if sha(pred) != expected:
        raise PermissionError("Original development validation prediction hash differs")
    with np.load(pred, allow_pickle=False) as a:
        validation_indices, risk3, eta = a["validation_indices"], a["risk3"], a["eta"]
    if (
        validation_indices.shape != (36294,)
        or risk3.shape != (36294,)
        or eta.shape != risk3.shape
        or len(set(validation_indices.tolist())) != len(validation_indices)
    ):
        raise PermissionError("Unexpected saved development validation ordering")
    lookup = {int(value): i for i, value in enumerate(validation_indices)}
    if not all(r["index"] in lookup for r in rows):
        raise PermissionError("Selected case outside saved validation predictions")
    clinical = json.loads((OLD / "clinical_prognosis/COMPLETE.json").read_text())
    if (
        clinical["N"] != 5326
        or clinical["test_access"]
        or sha(OLD / "clinical_prognosis/segments.npz") != clinical["file_sha256"]
    ):
        raise PermissionError("Original validation heart-rate cache differs")
    with np.load(OLD / "clinical_prognosis/segments.npz", allow_pickle=False) as a:
        hr = a["measures"][:, 0]
    if hr.shape != (5326,):
        raise PermissionError("Heart-rate cache ordering differs")
    features = {}
    for name in ("wave", "spectrum"):
        p = PROG / f"features/{name}.npy"
        if sha(p) != ready["files"][name + ".npy"]:
            raise PermissionError("Original development input hash differs")
        features[name] = np.load(p, mmap_mode="r", allow_pickle=False)
    if (
        features["wave"].shape[1:] != (12, 1000)
        or features["spectrum"].shape[1:] != (12, 396)
        or len(features["wave"]) != len(features["spectrum"])
    ):
        raise ValueError("Unexpected original model input dimensions")
    cases, bindings = [], []
    for group, i in chosen.items():
        row = rows[i]
        j = lookup[row["index"]]
        p = float(risk3[j])
        if not np.isfinite(p) or not 0 <= p <= 1 or not np.isfinite(hr[i]) or hr[i] <= 0:
            raise ValueError("Selected case missing valid risk or saved heart rate; do not replace")
        original = OLD / f"case_figures/prognosis_{group}_1.svg"
        begin = i // 16 * 16
        with np.load(OLD / f"E2_101/batch_{begin:06d}.npz", allow_pickle=False) as a:
            time_cam = a["cam"][i - begin, 0, 2, :400].copy()
            frequency_cam = a["frequency"][i - begin, 0].copy()
        wave = np.array(features["wave"][row["index"]], copy=True)
        physical = wave * ready["normalization"]["std"] + ready["normalization"]["mean"]
        spectrum = np.array(features["spectrum"][row["index"]], copy=True).mean(0)
        cases.append(
            dict(
                group=group,
                risk3=p,
                outcome=outcome_label(row["event"], row["time"]),
                wave=physical[10, :400],
                time_cam=time_cam,
                spectrum=spectrum,
                frequency_cam=frequency_cam,
                hr_frequency=float(hr[i]) / 60,
            )
        )
        bindings.append(
            dict(
                group=group,
                selected_row=i,
                global_index=row["index"],
                original_case_sha256=sha(original),
                saved_Phase8_logrisk=float(eta[j]),
                saved_Phase9_logrisk=float(risk[i, 0]),
            )
        )
    verification = dict(
        saved_array_hashes=len(dr["files"]) + len(er["files"]),
        M5_checkpoint_sha256=sha(dcp),
        E2_checkpoint_sha256=sha(ecp),
        validation_predictions_sha256=expected,
        selection_sha256=sha(OLD / "SAMPLING.json"),
        cohort_sha256=ready["cohort_sha256"],
        feature_hashes={k + ".npy": ready["files"][k + ".npy"] for k in features},
        clinical_sha256=clinical["file_sha256"],
        selections=bindings,
        no_test_access=True,
        no_model_forward=True,
    )
    path = RUN / "INPUT_VERIFICATION.json"
    if path.exists():
        if json.loads(path.read_text()) != verification:
            raise PermissionError("Prior verification receipt differs; preserved")
    else:
        new_json(path, verification)
    print(
        "PHASE9E_INPUTS_VERIFIED",
        verification["saved_array_hashes"],
        "array hashes; 2 checkpoints; existing validation probabilities; 3 fixed cases",
        flush=True,
    )
    return cases
