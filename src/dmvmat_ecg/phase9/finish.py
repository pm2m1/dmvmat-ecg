"""Final public-only checks after the complete validation explanation report."""

import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

from .data import DOCS, ROOT, RUN


def finish():
    if not (RUN / "REPORT_COMPLETE.json").exists():
        raise RuntimeError("Analysis incomplete; author-commit gate cannot be printed")
    logs = RUN / f"verification_{time.time_ns()}"
    logs.mkdir(mode=0o700)
    commands = [
        [sys.executable, "-m", "pytest", "-q"],
        [str(ROOT / ".venv/bin/ruff"), "check", "src", "scripts", "tests"],
        [str(ROOT / ".venv/bin/ruff"), "format", "--check", "src", "scripts", "tests"],
        [sys.executable, "scripts/verify_frozen_protocols.py"],
    ]
    results = []
    for i, cmd in enumerate(commands):
        with (logs / f"check_{i}.log").open("x") as f:
            r = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT)
        text = (logs / f"check_{i}.log").read_text()
        results.append(
            dict(
                command=" ".join(
                    "python"
                    if v == sys.executable
                    else "ruff"
                    if v == str(ROOT / ".venv/bin/ruff")
                    else v
                    for v in cmd
                ),
                exit_code=r.returncode,
            )
        )
        print("FINAL_CHECK", results[-1], flush=True)
        if r.returncode:
            (logs / "FAILED.json").write_text(json.dumps(results, indent=2))
            raise RuntimeError("Final check failed; outputs/logs preserved; no commit")
        if i == 0:
            match = re.search(r"(\d+) passed", text)
            if not match:
                raise RuntimeError("Missing pytest summary")
            tests = int(match.group(1))
    tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    prohibited = {
        ".npy",
        ".npz",
        ".pt",
        ".pth",
        ".ckpt",
        ".pdf",
        ".h5",
        ".hdf5",
        ".mat",
        ".hea",
        ".dat",
    }
    bad = [
        p
        for p in tracked
        if p.startswith("private/")
        or p.startswith("data/")
        and p != "data/README.md"
        or Path(p).suffix.lower() in prohibited
    ]
    staged = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True
    ).splitlines()
    if bad or any(
        p.startswith(("private/", "data/")) or Path(p).suffix in prohibited for p in staged
    ):
        raise PermissionError("Protected publication boundary failed")
    for p in [RUN / "CHECKPOINT_VERIFICATION.json", RUN / "M5_101/batch_000000.npz"]:
        if subprocess.run(["git", "check-ignore", "-q", str(p)], cwd=ROOT).returncode:
            raise PermissionError("Private explanation outputs are not ignored")
    doc = [
        "# Phase 9 — final engineering verification",
        "",
        f"Pytest: **{tests} passed**, zero failures. No research fitting or test scoring.",
        "",
        "| Check | Exit status |",
        "|---|---:|",
    ]
    doc += [f"| `{r['command']}` | {r['exit_code']} |" for r in results]
    doc += [
        "",
        "No protected files are tracked/staged. New private arrays, case figures, "
        "dependency files and receipts remain ignored. Original public bindings are unchanged. "
        "No commit, push or merge was performed. Individual case traces are excluded from "
        "the public docs tree. Source checkpoints were read-only and hash-verified.",
        "",
        "The first final verification attempt stopped during pytest collection because "
        "the new reporting test shared a module basename with a Phase 5 test. Renaming "
        "only the new test resolved collection; the failed log is preserved. No model "
        "explanations were rerun for this correction. Visual QA subsequently moved an "
        "overlapping legend and displayed the existing confidence intervals; numerical "
        "CSV hashes were checked unchanged during that plotting-only refresh.",
        "",
    ]
    (DOCS / "VALIDATION_REPORT.md").write_text("\n".join(doc))
    manifest = DOCS / "SOURCE_AND_AGGREGATE_HASHES.json"
    paths = []
    for folder in (DOCS, ROOT / "src/dmvmat_ecg/phase9", ROOT / "tests/phase9"):
        paths += [
            p
            for p in folder.rglob("*")
            if p.is_file()
            and p != manifest
            and "__pycache__" not in p.parts
            and p.suffix in {".py", ".md", ".txt", ".json", ".csv", ".tex", ".svg"}
        ]
    manifest.write_text(
        json.dumps(
            dict(
                schema="phase9-public-only-v1",
                author_commit_required=True,
                publication_approval_claimed=False,
                files={
                    str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(paths)
                },
            ),
            indent=2,
        )
        + "\n"
    )
    print(
        "PHASE9_CHECKS_COMPLETE",
        tests,
        "passed; source/public aggregate hashes recorded",
        flush=True,
    )
    print(
        "AUTHOR_COMMANDS_NOT_EXECUTED:\ncd ~/Desktop/dmvmat-ecg\ngit status\n"
        "git add docs/phase9 src tests .gitignore\ngit diff --cached --stat\n"
        'git commit -m "Phase 9: explainable AI for diagnosis and prognosis models (validation only)"\n'
        "git log -1 --format=%H",
        flush=True,
    )


if __name__ == "__main__":
    finish()
