"""Public-only verification after Phase 9b; no clinical computation."""

import hashlib
import json
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from .inputs import DOCS, ROOT, RUN

BASE = "11a1e8e33383c139c66df839d07665c95a5c9909"


def main():
    from .summary import main as summarise

    summarise()
    complete = json.loads((RUN / "COMPLETE.json").read_text())
    if complete["saved_array_hashes_verified"] != 411 or not complete["no_test_access"]:
        raise PermissionError("Missing completed and authenticated analysis")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if head != BASE:
        raise PermissionError("Unexpected base commit; no commit performed")
    logdir = RUN / f"verification_{time.time_ns()}"
    logdir.mkdir()
    checks = []
    for i, cmd in enumerate(
        (
            [sys.executable, "-m", "pytest", "-q"],
            [str(ROOT / ".venv/bin/ruff"), "check", "src", "scripts", "tests"],
            [str(ROOT / ".venv/bin/ruff"), "format", "--check", "src", "scripts", "tests"],
            [sys.executable, "scripts/verify_frozen_protocols.py"],
        )
    ):
        with (logdir / f"check_{i}.log").open("x") as f:
            result = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT)
        checks.append(
            dict(
                command=" ".join(Path(v).name if v.startswith(str(ROOT)) else v for v in cmd),
                exit_code=result.returncode,
            )
        )
        print("PHASE9B_FINAL_CHECK", checks[-1], flush=True)
        if result.returncode:
            raise RuntimeError("Verification failed; original results/logs preserved")
    tests = re.search(r"(\d+) passed", (logdir / "check_0.log").read_text()).group(1)
    original_bytes = subprocess.check_output(
        ["git", "show", f"{BASE}:docs/phase9/SOURCE_AND_AGGREGATE_HASHES.json"], cwd=ROOT
    )
    original = json.loads(original_bytes)
    for p, expected in original["files"].items():
        if p == "docs/phase9/XAI_RESULTS.md":
            old_report = subprocess.check_output(["git", "show", f"{BASE}:{p}"], cwd=ROOT).decode()
            now = (ROOT / p).read_text()
            if not now.startswith(old_report.rstrip() + "\n\n## Phase 9b (exploratory)"):
                raise PermissionError("Original Phase9 report changed beyond the appended section")
        elif hashlib.sha256((ROOT / p).read_bytes()).hexdigest() != expected:
            raise PermissionError(f"Original Phase9 public file changed: {p}")
    tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    untracked = subprocess.check_output(
        ["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, text=True
    ).splitlines()
    staged = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True
    ).splitlines()
    prohibited = {
        ".npy",
        ".npz",
        ".pt",
        ".pth",
        ".pkl",
        ".h5",
        ".hdf5",
        ".parquet",
        ".pdf",
        ".mat",
        ".dat",
        ".hea",
    }
    bad = [
        p
        for p in tracked + untracked + staged
        if p.startswith("private/")
        or p.startswith("data/")
        and p != "data/README.md"
        or Path(p).suffix.lower() in prohibited
    ]
    if bad or staged:
        raise PermissionError("Protected files exposed or unexpected staged changes; no commit")
    for p in (RUN / "LEAD_DELETION.npz", RUN / "INPUT_VERIFICATION.json"):
        if subprocess.run(["git", "check-ignore", "-q", str(p)], cwd=ROOT).returncode:
            raise PermissionError("New private outputs are not ignored")
    broken = []
    for p in DOCS.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", p.read_text()):
            if (
                not link.startswith(("https:", "http:", "#"))
                and not (p.parent / link.split("#")[0]).exists()
            ):
                broken.append((p.name, link))
    if broken:
        raise ValueError(f"Broken public local links: {broken}")
    svg = list((DOCS / "figures").rglob("*.svg"))
    for p in svg:
        ET.parse(p)
    (DOCS / "PHASE9B_VALIDATION_REPORT.md").write_text(
        "# Phase 9b engineering verification\n\n"
        "**Exploratory, specified after Phase 9 results; validation only.**\n\n"
        f"Pytest: **{tests} passed**, no failures. Ruff lint/format and historical "
        "Phase 6/7/8 hash verifiers passed. "
        f"All {len(svg)} public SVGs parse; local Markdown links resolve.\n\n"
        "All 411 recorded M5 array hashes were checked before analysis and again "
        "afterward; three original checkpoints were hash-verified. Source model states "
        "were unchanged. Only deletion forward passes were performed. Original Phase 9 "
        "public files remain byte-identical except the requested appended results section "
        "and refreshed public manifest. No original private output was modified.\n\n"
        "New arrays and receipts are gitignored; no protected files are tracked, staged "
        "or unignored. Two author-selected, identifier-free existing case figures are "
        "copied byte-for-byte; their hashes are newly recorded, not retroactively "
        "claimed as previously authenticated. No commit, push or merge.\n"
        "\nThe deletion gate ranks raw IG leads. Amplitude-adjusted maps are a "
        "descriptive rescaling; their changed rankings have no independent deletion test.\n"
    )
    manifest = DOCS / "SOURCE_AND_AGGREGATE_HASHES.json"
    paths = [
        p
        for folder in (
            DOCS,
            ROOT / "src/dmvmat_ecg/phase9",
            ROOT / "src/dmvmat_ecg/phase9b",
            ROOT / "tests/phase9",
            ROOT / "tests/phase9b",
        )
        for p in folder.rglob("*")
        if p.is_file()
        and p != manifest
        and "__pycache__" not in p.parts
        and p.suffix in {".py", ".md", ".txt", ".svg", ".json", ".csv", ".tex"}
    ]
    payload = dict(
        schema="phase9-and-9b-public-only-v2",
        author_commit_required=True,
        publication_approval_claimed=False,
        phase9_original_commit=BASE,
        phase9_original_public_manifest_sha256=hashlib.sha256(original_bytes).hexdigest(),
        phase9b="exploratory, specified after Phase 9 results",
        files={
            str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths)
        },
    )
    manifest.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        "PHASE9B_VERIFICATION_COMPLETE",
        tests,
        "passed",
        len(paths),
        "public hash bindings",
        flush=True,
    )


if __name__ == "__main__":
    main()
