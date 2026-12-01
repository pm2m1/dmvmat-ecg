"""Bind public Phase7 source/tests/docs only; never fingerprint protected data."""

import argparse
import json

from dmvmat_ecg.phase4.safety import sha

from .contract import ROOT

MANIFEST = ROOT / "docs/phase7/PROTOCOL_HASHES.json"


def roster():
    paths = set()
    for folder, suffixes in (
        ("docs/phase7", {".md", ".json", ".csv", ".tex"}),
        ("src", {".py", ".txt"}),
        ("tests", {".py"}),
        ("configs", {".json", ".toml", ".yaml", ".yml"}),
    ):
        for p in (ROOT / folder).rglob("*"):
            if (
                p.is_file()
                and p.suffix in suffixes
                and "__pycache__" not in p.parts
                and p != MANIFEST
            ):
                paths.add(p)
    paths.update(ROOT / p for p in (".gitignore", "pyproject.toml", "uv.lock"))
    if any(p.resolve() != p or not p.is_relative_to(ROOT) for p in paths):
        raise PermissionError("Unsafe public hash roster")
    return {str(p.relative_to(ROOT)): sha(p) for p in sorted(paths)}


def write():
    data = dict(
        schema="phase7-public-hashes-v1",
        files=roster(),
        self_hash_excluded=True,
        part_b_authorized=False,
        author_commit_required=True,
        continuation="CONTINUE <40-character hash>",
        test_access_performed=False,
    )
    # This is an explicitly regenerable public development manifest. It is not
    # a private receipt, an author signature or evidence of a completed study.
    MANIFEST.write_text(json.dumps(data, indent=2) + "\n")
    verify()


def verify():
    data = json.loads(MANIFEST.read_text())
    if data["files"] != roster() or data["part_b_authorized"] is not False:
        raise PermissionError("Public protocol/code hashes changed or gate falsely adopted")
    print("PHASE7_PUBLIC_HASHES_MATCH", len(data["files"]), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("write", "verify"))
    {"write": write, "verify": verify}[p.parse_args().stage]()
