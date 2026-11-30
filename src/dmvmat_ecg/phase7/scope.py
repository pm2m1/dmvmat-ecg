"""Read-only historical inputs and adaptation/folds1–9 capabilities for Part A."""

import os
import sys
from pathlib import Path

from .contract import CODE, RAW, ROOT, RUN


class Scope:
    def __init__(self, *, acquisition=False):
        if acquisition:
            raise PermissionError("Opaque acquisition runs separately, never in training scope")
        self.extra_files = set()
        self.source_roots = (
            ROOT / "private/phase4b_source_bundle",
            ROOT / "private/phase4c_placebo_run/source_inputs",
        )
        self.pool_roots = tuple(
            ROOT / n
            for n in (
                "private/phase4_oracle_bundle",
                "private/phase5_georgia_bundle",
                "private/phase6_chapman_bundle",
            )
        )
        self.exact = {
            ROOT / "private/cache" / n
            for n in ("train_meta.npz", "validation_meta.npz", "standardization.json")
        }
        self.exact.add(ROOT / "private/phase4_oracle_run/split.json")
        self.exact.add(ROOT / "private/phase4c_placebo_run/SOURCE_INPUTS.json")
        self.dev = ROOT / "private/phase6_validation_run_v2"

    def check(self, event, args):
        if event.startswith("socket.connect"):
            raise PermissionError("No network in Phase7 clinical processing")
        if (
            event not in ("open", "os.listdir", "os.scandir")
            or not args
            or not isinstance(args[0], (str, bytes, os.PathLike))
        ):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not p.is_relative_to(ROOT):
            return
        if p.resolve() != p or ".." in p.parts:
            raise PermissionError("Unsafe research path")
        if not any(p.is_relative_to(ROOT / n) for n in ("private", "data", "results")):
            return
        if any("sealed" in s.lower() or "reserved" in s.lower() for s in p.parts):
            raise PermissionError("Sealed/reserved material forbidden")
        if p.name in ("test_x.npy", "test_meta.npz") or any(
            s.startswith(
                (
                    "phase6_confirm",
                    "phase6_amendment2_continuation",
                    "phase5_confirm",
                    "phase4c_confirm_run",
                )
            )
            for s in p.parts
        ):
            raise PermissionError("Locked test artifacts forbidden in Part A")
        flags = args[2] if event == "open" and len(args) > 2 and isinstance(args[2], int) else 0
        writing = bool(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        if p.is_relative_to(RUN) or p.is_relative_to(CODE):
            return
        if writing:
            raise PermissionError("Historical inputs and raw release are read-only")
        if p in self.exact or p in self.extra_files:
            return
        if any(p.is_relative_to(d) for d in (*self.source_roots, *self.pool_roots)):
            return
        if p.is_relative_to(self.dev / "sources") and p.suffix in (".json", ".pt", ".npz"):
            return
        if event in ("os.listdir", "os.scandir") and p == self.dev / "sources":
            return
        if p.is_relative_to(self.dev / "targets") and p.suffix in (".json", ".npz"):
            return
        if event in ("os.listdir", "os.scandir") and p == self.dev / "targets":
            return
        if p.parent == RAW and p.suffix == ".hdf5":
            return  # Payload access additionally requires GuardedHDF row-role checks.
        raise PermissionError("PHASE7_OUTSIDE_FOLDS1TO9_OR_ADAPTATION_SCOPE")

    def install(self):
        os.umask(0o077)
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        sys.addaudithook(self.check)
