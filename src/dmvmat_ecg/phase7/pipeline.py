"""Finish the finite Part A roster after acquisition; never run or authorize Part B."""

import argparse
import json
import os
import subprocess
import sys
import time

from dmvmat_ecg.phase4.safety import new_json, sha

from .contract import CODE, ROOT, RUN
from .jobs import code_binding
from .run import prepare_available
from .units_reuse import register


def call(module, *arguments):
    subprocess.run([sys.executable, "-u", "-m", module, *arguments], check=True, cwd=ROOT)


def update_data_evidence():
    summary = json.loads((CODE / "ADAPTATION_AND_SSL_READY.json").read_text())["summary"]
    p = ROOT / "docs/phase7/DATA_CODE15.md"
    text = p.read_text()
    for role, title in (("ssl", "SSL"), ("pool", "Target pool")):
        r = summary["partitions"][role]
        old = f"| {title} |{r['assigned_patients']}|{r['assigned_exams']}|Pending permitted-signal audit|"
        new = f"| {title} |{r['assigned_patients']}|{r['assigned_exams']}|{r['eligible_exams']}|"
        if old not in text:
            raise PermissionError("Public evidence template changed; no blind replacement")
        text = text.replace(old, new)
    text = text.replace(
        "Calibration is pending the matching Part0\nHDF archive. No real SSL job starts without a persisted successful scale gate.",
        "All three predeclared allowed-role publisher references passed the paired\nscale check before SSL; the private calibration evidence is hash-bound. No\nlocked reference signal or diagnosis field was read.",
    )
    text += "\n## Complete allowed-role physical audit\n\n"
    text += "All18 archives passed publisher MD5 and extracted-member CRC/SHA checks.\n"
    for role in ("ssl", "pool"):
        r = summary["partitions"][role]
        text += (
            f"{role}: {r['eligible_exams']} eligible exams / {r['eligible_patients']} patients; "
            f"{r['short_excluded']} short and {r['physically_invalid']} physically invalid exclusions; "
            f"{r['flat_retained']} flat-lead records retained.\n\n"
        )
    text += "The locked partition remains an assignment count only; no test eligibility or prevalence was read.\n"
    p.write_text(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resume-units", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    RUN.mkdir(mode=0o700, parents=True, exist_ok=True)
    prefix = "PART_A_UNITS_OPERATION" if args.resume_units else "PART_A_OPERATION"
    started = RUN / (prefix + "_STARTED.json")
    if started.exists():
        raise FileExistsError(
            "Operation already started; inspect its receipt rather than duplicate it"
        )
    initial = code_binding()
    for name in ("pipeline.py", "run.py"):
        initial[f"src/dmvmat_ecg/phase7/{name}"] = sha(ROOT / "src/dmvmat_ecg/phase7" / name)
    new_json(
        started,
        dict(
            started=time.time(),
            compute=initial,
            test_capability=False,
            author_commit_required=True,
            units_amendment_resume=args.resume_units,
            prior_failure_sha256=sha(RUN / "PART_A_OPERATION_FAILED.json")
            if args.resume_units
            else None,
            prior_log_sha256=sha(RUN / "PART_A_PIPELINE_20261129.log")
            if args.resume_units
            else None,
        ),
    )
    stage = "prepare verified allowed-role shards"
    try:
        if args.resume_units:
            registered = register(code_binding())
            print(
                "UNITS_AMENDMENT_UNAFFECTED_ARTIFACTS_REUSED", len(registered["files"]), flush=True
            )
        prepare_available(wait=True)
        stages = [
            ("finalize calibrated data", "dmvmat_ecg.phase7.run", ("finalize-data",)),
            ("four SSL fits", "dmvmat_ecg.phase7.run", ("ssl",)),
            ("24 supervised source fits", "dmvmat_ecg.phase7.run", ("sources",)),
            ("1944 regular validation jobs", "dmvmat_ecg.phase7.run", ("targets",)),
            ("1536 oracle jobs including24 aliases", "dmvmat_ecg.phase7.run", ("oracle",)),
        ]
        for stage, module, stage_args in stages:
            current = code_binding()
            for name in ("pipeline.py", "run.py"):
                current[f"src/dmvmat_ecg/phase7/{name}"] = sha(
                    ROOT / "src/dmvmat_ecg/phase7" / name
                )
            if current != initial:
                raise PermissionError(
                    "Numerical code changed during Part A; preserve completed fits"
                )
            print("PHASE7_PART_A_STAGE", stage, flush=True)
            call(module, *stage_args)
        stage = "validation variant gate"
        from .validation_report import target_rows, variant_decision

        _, reports = target_rows()
        decision = variant_decision(reports)
        if decision["status"] != "COMPLETE":
            raise PermissionError("Incomplete or unsupported fixed SSL-variant decision")
        selected = decision["selected"]
        new_json(RUN / "SSL_VARIANT_DECISION.json", decision)
        stage = "label-signal descriptive validation"
        for family in ("scratch", selected):
            if args.resume_units and family == "scratch":
                call("dmvmat_ecg.phase7.label_signal", "--family", family, "--domains", "CODE-15%")
            else:
                call("dmvmat_ecg.phase7.label_signal", "--family", family)
        stage = "final validation tables and protocol, not test results"
        call("dmvmat_ecg.phase7.validation_report", "--destination", "docs/phase7")
        call(
            "dmvmat_ecg.phase7.decomposition_report",
            "--destination",
            "docs/phase7",
            "--selected",
            selected,
            "--require-complete",
        )
        update_data_evidence()
        call("dmvmat_ecg.phase7.protocol")
        stage = "public-only checks"
        subprocess.run([sys.executable, "-m", "pytest", "-q"], check=True, cwd=ROOT)
        subprocess.run(
            [str(ROOT / ".venv/bin/ruff"), "check", "src", "tests"], check=True, cwd=ROOT
        )
        subprocess.run(
            [str(ROOT / ".venv/bin/ruff"), "format", "--check", "src", "tests"],
            check=True,
            cwd=ROOT,
        )
        call("dmvmat_ecg.phase7.hashes", "write")
        new_json(
            RUN / (prefix + "_COMPLETE.json"),
            dict(
                completed=time.time(),
                selected=selected,
                test_access=False,
                committed=False,
                status="STOP_AWAIT_AUTHOR_COMMIT_AND_EXACT_CONTINUATION",
            ),
        )
        print("PHASE7_PART_A_COMPLETE_STOP_FOR_AUTHOR_COMMIT; NO TEST ACCESS", flush=True)
        print(
            "\nAuthor commands (printed only, not executed):\n"
            "cd ~/Desktop/dmvmat-ecg\n"
            "git status\n"
            "git add docs/phase7 src tests .gitignore\n"
            "git diff --cached --stat\n"
            'git commit -m "Phase 7: CODE-15% pretraining, patient-linked and label-vs-signal analyses, protocol"\n'
            "git log -1 --format=%H\n",
            flush=True,
        )
    except BaseException as error:
        failure = RUN / (prefix + "_FAILED.json")
        if not failure.exists():
            new_json(
                failure,
                dict(
                    stage=stage,
                    error_type=type(error).__name__,
                    failed=time.time(),
                    test_access=False,
                    preserved=True,
                ),
            )
        raise


if __name__ == "__main__":
    main()
