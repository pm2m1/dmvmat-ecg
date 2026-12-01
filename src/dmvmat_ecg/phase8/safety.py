"""Part A path and semantic guards, with an explicit development-only allowlist."""

import json
import os
import sys
from pathlib import Path

from dmvmat_ecg.phase4.safety import sha

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "private/phase8_run"
CODE = ROOT / "private/phase7_code15"
CSV = ROOT / "data/raw/code15_4916206/exams.csv"
DOCS = ROOT / "docs/phase8"
SEEDS = (101, 202, 303)


def install_scope():
    """Deny all old clinical directories except exact allowed development inputs.

    CSV access is separately field-projected after an exam/patient role check.
    Old ready receipts may be opaque-hashed; diagnostic columns are not decoded.
    """
    exact = {CSV, CODE / "ADAPTATION_AND_SSL_READY.json", CODE / "ASSIGNMENT.json"}
    ready = json.loads((CODE / "ADAPTATION_AND_SSL_READY.json").read_text())
    exact.update(CODE / name for name in ready["files"])
    for role in ("ssl", "pool"):
        exact.add(CODE / f"{role}_ELIGIBLE_INDEX.json")
    for part in range(18):
        folder = CODE / "shards_v3_units" / f"exams_part{part}"
        # Existing cache names are numeric part indices, resolved below as well.
        for folder in (folder, CODE / "shards_v3_units" / str(part)):
            exact.update(folder / name for name in ("COMPLETE.json", "ssl_x.npy", "pool_x.npy"))
    for arch in ("M4", "flat"):
        folder = ROOT / "private/phase7_run/ssl"
        exact.update(folder / (f"{arch}_P-patient" + ext) for ext in (".json", ".pt"))
    dependencies = ROOT / "private/phase8_survival_dependencies"

    def audit(event, args):
        if event == "socket.connect":
            raise PermissionError("No network during local mortality processing")
        if event not in {"open", "os.listdir", "os.scandir"} or not args:
            return
        if not isinstance(args[0], (str, bytes, os.PathLike)):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not (p.is_relative_to(ROOT / "private") or p.is_relative_to(ROOT / "data")):
            return
        if p.resolve() != p:
            raise PermissionError("No symlinked clinical input")
        if p.is_relative_to(RUN) or p.is_relative_to(dependencies):
            return
        if p in exact and event == "open":
            mode, flags = args[1:3]
            if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
                raise PermissionError("Historical input is read-only")
            return
        raise PermissionError("Phase8 Part A: outside development-only input allowlist")

    sys.addaudithook(audit)


def previous_hashes():
    """Verify the closed historical manifest, without rewriting its roster."""
    old = json.loads((ROOT / "docs/phase7/PROTOCOL_HASHES.json").read_text())
    if any(sha(ROOT / p) != h for p, h in old["files"].items()):
        raise PermissionError("A frozen Phase7 file changed")
    return len(old["files"])


def dependencies():
    target = ROOT / "private/phase8_survival_dependencies"
    if str(target) not in sys.path:
        sys.path.insert(0, str(target))
    import sksurv

    if sksurv.__version__ != "0.28.0":
        raise RuntimeError("Pinned survival metric version required")
