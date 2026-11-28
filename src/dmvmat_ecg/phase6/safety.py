"""No test capability exists in Phase 6 development."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "private/phase6_validation_run_v2"
CHAPMAN = ROOT / "private/phase6_chapman_bundle"
MEMBERS = ROOT / "private/phase6_chapman_membership"
SOURCE = ROOT / "private/phase4b_source_bundle"
CPSC = ROOT / "private/phase4_oracle_bundle"
GEORGIA = ROOT / "private/phase5_georgia_bundle"
RAW = ROOT / "data/raw/cinc2021_v1_0_3"


class Scope:
    def __init__(self, builder=False):
        self.builder = builder
        self.pool_paths = set()
        self.extra_files = set()
        self.exact = {
            ROOT / "private/cache/train_meta.npz",
            ROOT / "private/cache/validation_meta.npz",
            ROOT / "private/cache/standardization.json",
            ROOT / "private/phase4_oracle_run/split.json",
            ROOT / "private/phase4c_placebo_run/SOURCE_INPUTS.json",
        }
        self.inputs = (SOURCE, CPSC, GEORGIA, ROOT / "private/phase4c_placebo_run/source_inputs")
        if builder:
            self.exact |= {
                ROOT / "data/manifests/phase3a_v1/Chapman-Ningbo_split.json",
                ROOT / "results/phase3a/SPLIT_SUMMARY.json",
                ROOT / "results/phase3a/DATASET_AUDIT.json",
                ROOT / "results/phase3a/LABEL_MAPPING.json",
                RAW / "SHA256SUMS.txt",
            }

    def check(self, event, args):
        if event.startswith("socket.connect"):
            raise PermissionError("No network in validation/data processing")
        if event not in {"open", "os.listdir", "os.scandir"} or not args:
            return
        if not isinstance(args[0], (str, bytes, os.PathLike)):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not p.is_relative_to(ROOT):
            return
        if not any(p.is_relative_to(ROOT / n) for n in ("private", "data", "results")):
            return
        if (
            ".." in p.parts
            or p.resolve() != p
            or any("sealed" in part.lower() or "reserved" in part.lower() for part in p.parts)
        ):
            raise PermissionError("Unsafe or sealed/reserved path")
        flags = args[2] if event == "open" and len(args) > 2 and isinstance(args[2], int) else 0
        writable = (RUN, CHAPMAN, MEMBERS) if self.builder else (RUN,)
        if any(p.is_relative_to(r) for r in writable):
            return
        if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
            raise PermissionError("Historical files are read-only")
        if p in self.exact or p in self.extra_files or p in self.pool_paths:
            return
        if event in {"os.listdir", "os.scandir"} and p in (
            ROOT / "results/baseline",
            ROOT / "results/multiview",
        ):
            return
        if any(p.is_relative_to(r) for r in (*self.inputs, CHAPMAN)):
            return
        if p.is_relative_to(ROOT / "results") and not any(
            word in str(p).lower() for word in ("locked", "eval", "metrics", "summary", "seal")
        ):
            # Individual source-training reports only; no empirical test results.
            if p.parent in (ROOT / "results/baseline", ROOT / "results/multiview"):
                return
        raise PermissionError("PHASE6_OUTSIDE_ADAPTATION_OR_FOLDS1TO9")

    def install(self):
        os.umask(0o077)
        RUN.mkdir(mode=0o700, exist_ok=True)
        sys.addaudithook(self.check)


def require_source_folds(rows, role):
    allowed = range(1, 9) if role == "source_train" else (9,) if role == "source_stop" else ()
    if not rows or any(f not in allowed for f in rows):
        raise PermissionError("PTB fold10/out-of-scope role forbidden")
