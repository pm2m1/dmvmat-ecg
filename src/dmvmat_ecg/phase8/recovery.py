"""One disclosed scoring recovery, locked until a new author-committed CONTINUE.

No training, replay, inference, raw-CSV decoding, or prediction rewriting. The
original failed attempt and every original artifact remain read-only.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

from dmvmat_ecg.phase4.safety import new_json, sha

from . import recovery_inputs
from .safety import DOCS, ROOT, RUN

PREPARATION = ROOT / "private/phase8_scoring_recovery_1_preparation"
ORIGINAL_OPERATION = RUN / "confirm_99af645"
RECOVERY_OUTPUT = RUN / "scoring_recovery_1"
LABEL = "scoring recovery 1 (disclosed)"


def command(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def require_author_commit(commit):
    if not re.fullmatch("[0-9a-f]{40}", commit) or commit == recovery_inputs.ORIGINAL_COMMIT:
        raise PermissionError("A NEW author-committed 40-character hash is required")
    if command("rev-parse", "HEAD") != commit or command("status", "--porcelain"):
        raise PermissionError("HEAD must match the new author commit with a clean tree")
    path = "docs/phase8/SCORING_RECOVERY_AMENDMENT.md"
    if command("show", f"{commit}:{path}") != (ROOT / path).read_text().strip():
        raise PermissionError("Recovery amendment is not the committed version")
    from .hashes import verify

    verify()
    manifest = json.loads((DOCS / "PROTOCOL_HASHES.json").read_text())
    if manifest.get("test_outcomes_accessed") is not True:
        raise PermissionError("Recovery must disclose prior outcome access")


class RecoveryScope:
    def __init__(self):
        self.test_outcomes_allowed = False
        cohort = ORIGINAL_OPERATION / "MORTALITY_COHORT.json"
        dependencies = ROOT / "private/phase8_survival_dependencies"

        def audit(event, args):
            if event == "socket.connect":
                raise PermissionError("No network during scoring recovery")
            if event not in {"open", "os.listdir", "os.scandir"} or not args:
                return
            if not isinstance(args[0], (str, bytes, os.PathLike)):
                return
            p = Path(os.fsdecode(args[0])).absolute()
            if p == cohort and not self.test_outcomes_allowed:
                raise PermissionError("Test outcome-cache access before probability validation")
            if p.is_relative_to(ROOT / "data"):
                raise PermissionError("Recovery cannot read raw signals or raw outcome CSV")
            if not p.is_relative_to(ROOT / "private"):
                return
            if p.resolve() != p:
                raise PermissionError("Symlinked private input")
            if not (p.is_relative_to(RUN) or p.is_relative_to(dependencies)):
                raise PermissionError("Outside existing Phase8 artifacts")
            if event == "open" and args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
                if not p.is_relative_to(RECOVERY_OUTPUT):
                    raise PermissionError("All original private artifacts are read-only")
                if p.suffix in {".npy", ".npz", ".pt", ".pth"}:
                    raise PermissionError("No new/replaced arrays or checkpoints")

        sys.addaudithook(audit)


def verify_original_evidence(binding):
    replay = json.loads((ORIGINAL_OPERATION / "REPLAY_COMPLETE.json").read_text())
    if (
        replay["commit"] != recovery_inputs.ORIGINAL_COMMIT
        or replay["neural_matches"] != 12
        or not all(replay["baselines"].values())
        or len(replay["matches"]) != 12
    ):
        raise PermissionError("Original bitwise replay evidence incomplete")
    for match in replay["matches"]:
        if not all(
            match[k]
            for k in (
                "validation_eta_bitwise",
                "validation_risk3_bitwise",
                "train_eta_bitwise",
                "history_bitwise",
            )
        ):
            raise PermissionError("Original replay mismatch")
    # Closed fitting roster: recovery modules are new and do not change old fits.
    frozen = json.loads((RUN / "FITTING_CODE_FREEZE_RECOVERY_1.json").read_text())["files"]
    if any(sha(ROOT / name) != expected for name, expected in frozen.items()):
        raise PermissionError("Original numerical fitting code changed")
    for name, expected in binding["files"].items():
        p = ROOT / name
        if p == ORIGINAL_OPERATION / "MORTALITY_COHORT.json":
            continue  # Do not even open/hash the test outcome cache before preflight.
        if sha(p) != expected:
            raise PermissionError("Original failed-operation evidence changed")
    return replay


def execute(commit):
    require_author_commit(commit)
    binding = json.loads((PREPARATION / "INPUT_BINDING.json").read_text())
    if binding["original_manifest_sha256"] != recovery_inputs.MANIFEST_SHA256:
        raise PermissionError("Wrong preserved prediction seal")
    if not binding["transient_test_metrics_not_persisted"]:
        raise PermissionError("Metric non-persistence audit did not pass")
    if (DOCS / "FINAL_RESULTS_TABLES.md").exists():
        raise FileExistsError("Test result report already exists")
    # Exclusive directory consumes this one recovery operation; no automatic retry.
    RECOVERY_OUTPUT.mkdir(mode=0o700)
    new_json(
        RECOVERY_OUTPUT / "STARTED.json",
        dict(
            label=LABEL,
            commit=commit,
            continuation="CONTINUE " + commit,
            started_unix=time.time(),
            original_manifest_sha256=recovery_inputs.MANIFEST_SHA256,
        ),
    )
    scope = RecoveryScope()
    stage = "verify preserved evidence"
    try:
        replay = verify_original_evidence(binding)
        stage = "whole-roster outcome-free probability validation"
        validated = recovery_inputs.validate_predictions(ORIGINAL_OPERATION, RUN)
        new_json(
            RECOVERY_OUTPUT / "PRE_OUTCOME_VALIDATION_COMPLETE.json",
            dict(
                checks=validated.checks,
                manifest_sha256=recovery_inputs.MANIFEST_SHA256,
                test_outcome_cache_opened=False,
                completed_unix=time.time(),
            ),
        )
        print(
            "SCORING_RECOVERY_1_ORIGINAL_MANIFEST_SHA256",
            recovery_inputs.MANIFEST_SHA256,
            flush=True,
        )
        stage = "read unchanged existing cohort cache"
        scope.test_outcomes_allowed = True
        cohort_path = ORIGINAL_OPERATION / "MORTALITY_COHORT.json"
        cohort = recovery_inputs.load_existing_cohort(
            cohort_path, binding["files"][str(cohort_path.relative_to(ROOT))], validated
        )
        stage = "one disclosed scoring recovery and exports"
        from .recovery_scoring import run

        run(
            validated, cohort, RUN, RECOVERY_OUTPUT, commit, recovery_inputs.MANIFEST_SHA256, replay
        )
    except BaseException as error:
        new_json(
            RECOVERY_OUTPUT / "FAILED_NO_RETRY.json",
            dict(
                label=LABEL,
                stage=stage,
                error_type=type(error).__name__,
                error=str(error),
                failed_unix=time.time(),
                no_retry=True,
            ),
        )
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--execute-scoring-recovery-1", action="store_true", required=True)
    args = parser.parse_args()
    execute(args.commit)


if __name__ == "__main__":
    main()
