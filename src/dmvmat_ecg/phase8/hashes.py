"""Phase8 public-only development hashes; no private artifact fingerprints."""

import argparse
import json

from dmvmat_ecg.phase4.safety import sha

from .safety import DOCS, ROOT, previous_hashes

MANIFEST = DOCS / "PROTOCOL_HASHES.json"


def roster():
    paths = set()
    for folder in ("src", "tests", "docs/phase8", "configs"):
        for p in (ROOT / folder).rglob("*"):
            if p.is_file() and p.suffix in {
                ".py",
                ".cpp",
                ".txt",
                ".md",
                ".json",
                ".csv",
                ".tex",
                ".svg",
                ".patch",
            }:
                if "__pycache__" not in p.parts and p != MANIFEST:
                    paths.add(p)
    paths.update(ROOT / p for p in (".gitignore", "pyproject.toml", "uv.lock"))
    if any(p.resolve() != p for p in paths):
        raise PermissionError("Symlinked public hash input")
    return {str(p.relative_to(ROOT)): sha(p) for p in sorted(paths)}


def write():
    previous_hashes()
    recovery = (DOCS / "SCORING_RECOVERY_AMENDMENT.md").exists()
    data = dict(
        schema="phase8-public-hashes-v2-recovery" if recovery else "phase8-public-hashes-v1",
        files=roster(),
        self_hash_excluded=True,
        test_outcomes_accessed=recovery,
        scoring_recovery_authorized=False,
        part_b_authorized=False,
        author_commit_required=True,
        continuation="CONTINUE <40-character hash>",
    )
    MANIFEST.write_text(json.dumps(data, indent=2) + "\n")
    verify()


def verify():
    data = json.loads(MANIFEST.read_text())
    if data["files"] != roster() or data["part_b_authorized"] is not False:
        raise PermissionError("Phase8 public protocol/code changed")
    print("PHASE8_PUBLIC_HASHES_MATCH", len(data["files"]), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("write", "verify"))
    {"write": write, "verify": verify}[p.parse_args().stage]()
