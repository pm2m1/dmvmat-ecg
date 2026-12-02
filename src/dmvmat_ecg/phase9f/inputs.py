"""Strict read-only validation allowlist, recorded hashes, no test capability."""

import json
import os
import re
import sys
from pathlib import Path

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.data import PROG, ROOT, SEEDS, prepare_checkpoint, report_path
from dmvmat_ecg.phase9.data import RUN as OLD
from dmvmat_ecg.phase9c.selection import sampled_development_rows

RUN = ROOT / "private/phase9f_run"
DOCS = ROOT / "docs/phase9"


class Scope:
    def __init__(self):
        self.exact = {
            OLD / "SAMPLING.json",
            PROG / "FEATURES_READY.json",
            PROG / "DEVELOPMENT_COHORT.json",
            PROG / "features/wave.npy",
            ROOT / "private/phase9e_run/INPUT_VERIFICATION.json",
            ROOT / "private/phase9e_run/LABEL_FIX_INPUTS.json",
        }
        self.exact |= {report_path("E2", seed) for seed in SEEDS}
        self.exact |= {OLD / f"E2_{seed}/COMPLETE.json" for seed in SEEDS}
        self.access = set()

    def install(self):
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        sys.addaudithook(self.check)

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Phase9f is offline and validation only")
        if (
            event not in ("open", "os.listdir", "os.scandir")
            or not args
            or not isinstance(args[0], (str, bytes, os.PathLike))
        ):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not any(p.is_relative_to(ROOT / name) for name in ("private", "data", "results")):
            return
        if p.resolve() != p:
            raise PermissionError("Symlinked clinical input")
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
        raise PermissionError("Outside Phase9f read-only selected-validation allowlist")


def authenticate(scope):
    if not (DOCS / "PHASE9F_ANALYSIS_PLAN.md").exists():
        raise RuntimeError("Plan required before inspecting flat-run evidence")
    ready = json.loads((PROG / "FEATURES_READY.json").read_text())
    selection_path = OLD / "SAMPLING.json"
    case_path = ROOT / "private/phase9e_run/INPUT_VERIFICATION.json"
    case_binding = json.loads(case_path.read_text())
    label_binding = json.loads((ROOT / "private/phase9e_run/LABEL_FIX_INPUTS.json").read_text())
    if (
        sha(case_path) != label_binding["original_input_receipt_sha256"]
        or sha(selection_path) != case_binding["selection_sha256"]
    ):
        raise PermissionError("Existing illustrative case/sample binding changed")
    selection = json.loads(selection_path.read_text())
    if (
        selection["cohort_sha256"] != ready["cohort_sha256"]
        or sha(PROG / "DEVELOPMENT_COHORT.json") != ready["cohort_sha256"]
    ):
        raise PermissionError("Original development-validation cohort changed")
    wave_path = PROG / "features/wave.npy"
    if (
        sha(wave_path) != ready["files"]["wave.npy"]
        or ready["files"]["wave.npy"] != case_binding["feature_hashes"]["wave.npy"]
    ):
        raise PermissionError("Original exact model input changed")
    receipts, checkpoints = {}, []
    # Authenticate every recorded file before decoding any saved prediction array.
    for seed in SEEDS:
        folder = OLD / f"E2_{seed}"
        r = json.loads((folder / "COMPLETE.json").read_text())
        if (
            (r["model"], r["seed"], r["N"]) != ("E2", seed, 5326)
            or not r["checkpoint_verified"]
            or not r["model_state_unchanged"]
            or not r["no_test_access"]
        ):
            raise PermissionError("Saved validation prediction identity mismatch")
        for name, expected in r["files"].items():
            if not re.fullmatch(r"batch_\d{6}\.npz|training_means\.npz|sanity\.npz", name):
                raise PermissionError("Unexpected saved validation artifact descriptor")
            p = folder / name
            scope.exact.add(p)
            if sha(p) != expected:
                raise PermissionError("Original E2 recorded array changed")
        cp, _ = prepare_checkpoint(scope, "E2", seed)
        checkpoints.append(dict(seed=seed, sha256=sha(cp)))
        receipts[seed] = r
    payload = dict(
        plan_sha256=sha(DOCS / "PHASE9F_ANALYSIS_PLAN.md"),
        saved_E2_array_hashes=sum(len(r["files"]) for r in receipts.values()),
        checkpoints=checkpoints,
        wave_sha256=ready["files"]["wave.npy"],
        cohort_sha256=ready["cohort_sha256"],
        selection_sha256=sha(selection_path),
        case_binding_sha256=sha(case_path),
        kernel_sha256=sha(ROOT / "src/dmvmat_ecg/phase8/concordance.cpp"),
        no_test_access=True,
        no_model_forward=True,
    )
    new_json(RUN / "INPUT_VERIFICATION.json", payload)
    print(
        "PHASE9F_INPUTS_VERIFIED",
        payload["saved_E2_array_hashes"],
        "arrays; 3 checkpoints; original wave/cohort/order hashes",
        flush=True,
    )
    rows = sampled_development_rows(PROG / "DEVELOPMENT_COHORT.json", selection["selected"])
    if len(rows) != 5326 or sum(r["event"] for r in rows) != 1326:
        raise PermissionError("Original selected prognosis sample differs")
    risk = []
    for seed in SEEDS:
        parts, expected_begin = [], 0
        for name in sorted(n for n in receipts[seed]["files"] if n.startswith("batch_")):
            begin = int(name.removeprefix("batch_").removesuffix(".npz"))
            if begin != expected_begin:
                raise PermissionError("Original E2 prediction rows missing/reordered")
            with np.load(OLD / f"E2_{seed}" / name, allow_pickle=False) as a:
                part = a["logits"]
            parts.append(part[:, 0])
            expected_begin += len(part)
        if expected_begin != 5326:
            raise PermissionError("Incomplete saved validation predictions")
        risk.append(np.concatenate(parts))
    risk = np.asarray(risk, dtype=float)
    if risk.shape != (3, 5326) or not np.isfinite(risk).all():
        raise ValueError("Invalid existing E2 scores")
    wave = np.load(wave_path, mmap_mode="r", allow_pickle=False)
    if wave.shape[1:] != (12, 1000) or wave.dtype != np.float32:
        raise ValueError("Exact original float32 wave input required")
    case = next(r for r in case_binding["selections"] if r["group"] == "high_risk_normal_ECG")
    if (
        rows[case["selected_row"]]["index"] != case["global_index"]
        or rows[case["selected_row"]]["normal"] != 1
    ):
        raise PermissionError("Fixed normal-ECG case identity changed")
    return rows, risk, wave, case["selected_row"]
