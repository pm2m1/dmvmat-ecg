"""Read-only Phase 9 receipts and fold-9-only inputs; no test capability."""

import json
import os
import sys
from pathlib import Path

import numpy as np
import torch

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.data import (
    DEPS,
    LABELS,
    ROOT,
    SEEDS,
    SOURCE,
    prepare_checkpoint,
    report_path,
    validation_codes,
)
from dmvmat_ecg.phase9.data import (
    RUN as ORIGINAL,
)
from dmvmat_ecg.preprocessing.signals import normalize, views

RUN = ROOT / "private/phase9b_run"
DOCS = ROOT / "docs/phase9"
CASES = ("diagnosis_CD_confident_1.svg", "diagnosis_HYP_confident_1.svg")


class Scope:
    def __init__(self):
        self.exact = {
            SOURCE / x for x in ("MANIFEST.json", "source_stop_x.npy", "source_stop_records.json")
        }
        self.exact |= {
            ROOT / "private/cache/validation_meta.npz",
            ROOT / "private/cache/standardization.json",
            ROOT / "data/raw/ptbxl_v1_0_3/ptbxl_database.csv",
        }
        self.exact |= {report_path("M5", seed) for seed in SEEDS}
        self.exact |= {ORIGINAL / f"M5_{seed}/COMPLETE.json" for seed in SEEDS}
        self.exact |= {ORIGINAL / "case_figures" / name for name in CASES}
        self.access = set()

    def install(self):
        os.umask(0o077)
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        sys.path.insert(0, str(DEPS))
        sys.addaudithook(self.check)

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Phase9b has no network/test capability")
        if event not in ("open", "os.listdir", "os.scandir") or not args:
            return
        if not isinstance(args[0], (str, bytes, os.PathLike)):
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
        if not writing and (p.is_relative_to(DEPS) or event == "open" and p in self.exact):
            self.access.add(str(p.relative_to(ROOT)))
            return
        raise PermissionError("Phase9b outside read-only fold9/saved-M5 allowlist")


def authenticate(scope):
    """Verify the original recorded hashes before any saved attribution is loaded."""
    bindings, receipts, checkpoints = {}, {}, []
    for seed in SEEDS:
        folder = ORIGINAL / f"M5_{seed}"
        receipt = json.loads((folder / "COMPLETE.json").read_text())
        if receipt["model"] != "M5" or receipt["seed"] != seed or receipt["N"] != 2146:
            raise PermissionError("Saved explanation identity mismatch")
        if not receipt["checkpoint_verified"] or not receipt["model_state_unchanged"]:
            raise PermissionError("Original checkpoint analysis was not authenticated")
        for name, expected in receipt["files"].items():
            if Path(name).name != name or not name.endswith(".npz"):
                raise PermissionError("Invalid recorded artifact name")
            p = folder / name
            scope.exact.add(p)
            if sha(p) != expected:
                raise PermissionError(f"Saved Phase9 hash mismatch: M5/{seed}/{name}")
            bindings[str(p.relative_to(ROOT))] = expected
        bindings[str((folder / "COMPLETE.json").relative_to(ROOT))] = sha(folder / "COMPLETE.json")
        cp, info = prepare_checkpoint(scope, "M5", seed)
        checkpoints.append(dict(seed=seed, checkpoint=str(cp.relative_to(ROOT)), sha256=sha(cp)))
        thresholds = info[("thresholds",)]
        if len(thresholds) != 5:
            raise PermissionError("Missing original fold9 thresholds")
        receipts[seed] = (receipt, thresholds)
    payload = dict(
        exploratory=True,
        recorded_arrays=sum(len(r[0]["files"]) for r in receipts.values()),
        original_files=bindings,
        checkpoints=checkpoints,
        no_test_access=True,
    )
    path = RUN / "INPUT_VERIFICATION.json"
    if path.exists():
        if json.loads(path.read_text()) != payload:
            raise PermissionError("Existing input-verification binding differs; preserved")
    else:
        new_json(path, payload)
    return receipts


class Fold9:
    labels = LABELS

    def __init__(self):
        manifest = json.loads((SOURCE / "MANIFEST.json").read_text())
        for name in ("source_stop_x.npy", "source_stop_records.json"):
            if sha(SOURCE / name) != manifest["files"][name]:
                raise PermissionError("Fold9 signal/order bundle changed")
        records = json.loads((SOURCE / "source_stop_records.json").read_text())
        if set(records["folds"]) != {9} or len(records["ids"]) != 2146:
            raise PermissionError("Only the original fold9 cohort is allowed")
        with np.load(ROOT / "private/cache/validation_meta.npz", allow_pickle=False) as a:
            if not np.all(a["fold"] == 9) or [str(x) for x in a["ecg_id"]] != records["ids"]:
                raise PermissionError("Fold9 label/order guard failed")
            self.y, self.groups = a["y"].copy(), a["patient_id"].copy()
        self.raw = np.load(SOURCE / "source_stop_x.npy", allow_pickle=False)
        if self.raw.shape != (2146, 12, 1000) or self.y.shape != (2146, 5):
            raise PermissionError("Unexpected fold9 dimensions")
        if not np.isfinite(self.raw).all() or not np.isin(self.y, [0, 1]).all():
            raise ValueError("Invalid fold9 signal/labels")
        self.n = len(self.y)
        self.stats = json.loads((ROOT / "private/cache/standardization.json").read_text())
        codes = validation_codes(
            ROOT / "data/raw/ptbxl_v1_0_3/ptbxl_database.csv", set(records["ids"])
        )
        values = [set(codes[r]["codes"]) for r in records["ids"]]
        self.inferior = np.array(["IMI" in c for c in values])
        self.anterior = np.array([bool(c & {"AMI", "ASMI"}) for c in values])

    def convert(self, physical_wave):
        return {
            name: torch.tensor(value)
            for name, value in zip(
                ("wave", "rhythm", "spectrum"),
                views(normalize(physical_wave, self.stats)),
                strict=True,
            )
        }


def saved_batches(seed, receipt):
    names = sorted(name for name in receipt["files"] if name.startswith("batch_"))
    expected = 0
    for name in names:
        begin = int(name.removeprefix("batch_").removesuffix(".npz"))
        if begin != expected:
            raise PermissionError("Saved attribution rows missing/reordered")
        with np.load(ORIGINAL / f"M5_{seed}" / name, allow_pickle=False) as a:
            values = {k: a[k] for k in ("logits", "ig", "cam")}
        n = len(values["logits"])
        if values["ig"].shape != (n, 5, 12, 1000) or values["cam"].shape != (n, 5, 4, 1000):
            raise PermissionError("Unexpected saved attribution dimensions")
        if any(not np.isfinite(v).all() for v in values.values()):
            raise ValueError("Nonfinite saved attribution")
        yield begin, values
        expected += n
    if expected != 2146:
        raise PermissionError("Incomplete original saved attribution roster")
