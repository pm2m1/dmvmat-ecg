"""Verify every historical binding, then run its original verifier on its roster.

Later phases and aggregate exports add files to an integrated repository. The
original verifiers require exact development-time inventories. Never regenerate
those manifests: first verify their pinned bytes in the current tree, then run
unchanged verifier code in a temporary copy containing precisely its pinned
public files. This does not authorize any research execution or private access.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify_pinned(root, files):
    for name, expected in files.items():
        p = root / name
        if not p.resolve().is_relative_to(root.resolve()) or p.is_symlink():
            raise PermissionError(f"Unsafe pinned path: {name}")
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != expected:
            raise PermissionError(f"Historical binding changed: {name}")
    return len(files)


def main():
    for phase in (6, 7, 8):
        manifest = Path(f"docs/phase{phase}/PROTOCOL_HASHES.json")
        data = json.loads((ROOT / manifest).read_text())
        if data["part_b_authorized"] is not False:
            raise PermissionError("Historical authorization metadata changed")
        count = verify_pinned(ROOT, data["files"])
        with tempfile.TemporaryDirectory(prefix=f"phase{phase}-public-verification-") as temp:
            snapshot = Path(temp)
            for name in (*data["files"], str(manifest)):
                target = snapshot / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, target)
            module = (
                f"dmvmat_ecg.phase{phase}.hashes" if phase != 6 else "dmvmat_ecg.phase6.amendment"
            )
            env = dict(os.environ, PYTHONPATH=str(snapshot / "src"), PYTHONDONTWRITEBYTECODE="1")
            subprocess.run(
                [sys.executable, "-m", module, "verify"], cwd=snapshot, env=env, check=True
            )
        print(
            f"PHASE{phase}: {count} current-tree pinned hashes unchanged; "
            "original verifier PASS on exact historical public roster",
            flush=True,
        )


if __name__ == "__main__":
    main()
