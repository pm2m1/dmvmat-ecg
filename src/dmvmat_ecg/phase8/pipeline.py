"""Finite detached PartA controller; structurally incapable of opening a test set."""

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

from dmvmat_ecg.phase4.safety import new_json, sha

from .safety import DOCS, ROOT, RUN, SEEDS, install_scope, previous_hashes


def call_job(condition, seed):
    arguments = [
        sys.executable,
        "-u",
        "-m",
        "dmvmat_ecg.phase8.pipeline",
        "--job",
        *condition,
        str(seed),
    ]
    subprocess.run(arguments, check=True, cwd=ROOT)


def audit_git():
    tracked = subprocess.check_output(
        ["git", "diff", "--name-only", "HEAD"], cwd=ROOT, text=True
    ).splitlines()
    staged = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True
    ).splitlines()
    untracked = subprocess.check_output(
        ["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, text=True
    ).splitlines()
    paths = set(tracked + staged + untracked)
    forbidden = {".npy", ".npz", ".pt", ".pth", ".h5", ".hdf5", ".pdf", ".dylib"}
    if staged or any(
        p.startswith(("private/", "data/")) or __import__("pathlib").Path(p).suffix in forbidden
        for p in paths
    ):
        raise PermissionError("Staged content or unignored protected format detected")
    if any(
        not p.startswith(("docs/phase8/", "src/dmvmat_ecg/phase8/", "tests/test_phase8"))
        for p in paths
    ):
        raise PermissionError("Earlier project file changed")
    return dict(
        staged=staged,
        protected_unignored=0,
        changed_files=len(paths),
        previous_frozen_hashes_match=previous_hashes(),
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--job", nargs=4, metavar=("ARCH", "MODE", "INIT", "SEED"))
    p.add_argument("--resume-baseline-numerics", action="store_true")
    args = p.parse_args()
    os.umask(0o077)
    if args.job:
        install_scope()
        from .train import job

        job(*args.job[:3], int(args.job[3]))
        return
    previous_hashes()
    RUN.mkdir(mode=0o700, parents=True, exist_ok=True)
    prefix = "PART_A_RECOVERY_1" if args.resume_baseline_numerics else "PART_A_OPERATION"
    previous = None
    if args.resume_baseline_numerics:
        failure = RUN / "PART_A_OPERATION_FAILED.json"
        prior = json.loads(failure.read_text())
        if (
            prior["stage"] != "B0 and separate external-age-gap development Cox fits"
            or "Cox optimization failed" not in prior["message"]
            or any((RUN / "fits").glob("*.STARTED.json"))
            or (RUN / "BASELINES.json").exists()
        ):
            raise PermissionError(
                "Recovery is limited to the diagnosed pre-neural numerical failure"
            )
        previous = dict(
            failure_sha256=sha(failure),
            prior_start_sha256=sha(RUN / "PART_A_OPERATION_STARTED.json"),
            prior_freeze_sha256=sha(RUN / "FITTING_CODE_FREEZE.json"),
            preserved_B0_sha256=sha(RUN / "B0_validation.npz"),
        )
    start = RUN / (prefix + "_STARTED.json")
    if start.exists():
        raise FileExistsError(
            "PartA operation already started; preserve evidence, no automatic retry"
        )
    new_json(
        start,
        dict(
            started_unix=time.time(),
            base_commit="6a52b32caba8ffd6c665e3e03ba4df4479c5c5de",
            test_outcome_capability=False,
            linked_previous_operation=previous,
        ),
    )
    install_scope()
    stage = "development feature and cohort integrity"
    try:
        from .data import Development, prepare_features
        from .models import CONDITIONS
        from .train import baseline_jobs, benchmark, binding

        prepare_features()
        data = Development()
        stage = "fixed runtime decision before any fitting"
        benchmark(len(data.parts["train"]), len(data.parts["validation"]))
        numerical = binding()
        new_json(
            RUN
            / (
                "FITTING_CODE_FREEZE_RECOVERY_1.json"
                if args.resume_baseline_numerics
                else "FITTING_CODE_FREEZE.json"
            ),
            dict(files=numerical, recorded_unix=time.time()),
        )
        stage = "B0 and separate external-age-gap development Cox fits"
        baseline_jobs()
        stage = "18 neural development fits"
        tasks = iter((condition, seed) for condition in CONDITIONS for seed in SEEDS)
        with ThreadPoolExecutor(max_workers=2) as workers:
            pending = {workers.submit(call_job, *next(tasks)) for _ in range(2)}
            while pending:
                done, pending = wait(pending, return_when=FIRST_COMPLETED)
                for future in done:
                    future.result()
                    if binding() != numerical:
                        raise PermissionError("Numerical code changed during development fitting")
                for _ in done:
                    task = next(tasks, None)
                    if task is not None:
                        pending.add(workers.submit(call_job, *task))
        stage = "validation tables, KM curves and fixed encoder gate"
        from .report import generate

        generate()
        stage = "committed-path protocol generator"
        from .protocol import generate as protocol

        protocol()
        (DOCS / "PART_A_STATUS.md").write_text(
            "# Phase8 PartA complete: author commit required\n\n"
            "All18 neural development fits, baseline fits, aggregate reports, encoder gate "
            "and protocol are complete. See PHASE8_VALIDATION_RESULTS.md and PHASE8_PROTOCOL.md. "
            "No test mortality read. No commits/pushes/merges.\n"
        )
        stage = "public-only verification"
        checks = {}
        for name, command in (
            ("pytest", [sys.executable, "-m", "pytest", "-q"]),
            ("ruff", [str(ROOT / ".venv/bin/ruff"), "check", "src", "tests"]),
            (
                "ruff_format",
                [
                    str(ROOT / ".venv/bin/ruff"),
                    "format",
                    "--check",
                    "src/dmvmat_ecg/phase8",
                    "tests/test_phase8_survival.py",
                    "tests/test_phase8_models.py",
                ],
            ),
        ):
            completed = subprocess.run(command, cwd=ROOT, check=False)
            checks[name] = completed.returncode
            if completed.returncode:
                raise RuntimeError(f"Public check failed: {name}")
        checks["git"] = audit_git()
        (DOCS / "TEST_REPORT.md").write_text(
            "# Phase8 verification\n\n" + json.dumps(checks, indent=2) + "\n\n"
            "No test-outcome access, commits, pushes or merges. All prior public hashes unchanged.\n"
        )
        from .hashes import write

        write()
        new_json(
            RUN / "PART_A_COMPLETE_AUTHOR_COMMIT_REQUIRED.json",
            dict(
                checks=checks,
                protocol_sha256=sha(DOCS / "PHASE8_PROTOCOL.md"),
                test_outcomes_read=False,
                continuation="CONTINUE <40-character hash>",
            ),
        )
        print("PHASE8_PART_A_COMPLETE_AUTHOR_COMMIT_REQUIRED", flush=True)
    except BaseException as error:
        new_json(
            RUN / (prefix + "_FAILED.json"),
            dict(
                stage=stage,
                error_type=type(error).__name__,
                message=str(error),
                failed_unix=time.time(),
                no_automatic_retry=True,
            ),
        )
        raise


if __name__ == "__main__":
    main()
