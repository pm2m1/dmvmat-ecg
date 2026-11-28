"""Finish the finite validation roster; there is deliberately no test stage.

Waits for the already-running classification grids, then runs the paper-based
source/target stages once. Partial jobs stop rather than being reset or retried.
"""

import json
import subprocess
import sys
import time

from dmvmat_ecg.phase4.safety import new_json, sha

from .paper_pipeline import jobs
from .paper_training import source_name
from .pipeline import source_jobs
from .safety import ROOT, RUN


def initial_roster():
    names = {
        f"{v}_{n}_{s}_{mode}" + ("_domain_" + domain if domain else "")
        for v, n, s, mode, domain in source_jobs("classification")
    }
    names |= {source_name(*args) for _, args in jobs("classification")}
    if len(names) != 22:
        raise PermissionError("Unexpected classification roster")
    return names


def completed_initial():
    completed = []
    for name in sorted(initial_roster()):
        p = RUN / "sources" / (name + ".json")
        if not p.exists():
            continue
        r = json.loads(p.read_text())
        if (
            r["status"] != "COMPLETE"
            or sha(p.with_name(name + "_fold9.npz")) != r["predictions_sha256"]
        ):
            raise PermissionError("Classification completion integrity differs")
        completed.append(name)
    return completed


def main():
    RUN.mkdir(mode=0o700, exist_ok=True)
    start = RUN / "VALIDATION_ORCHESTRATION_STARTED.json"
    log_path = RUN / "validation_progress.log"
    if any(p.exists() for p in (start, log_path, RUN / "VALIDATION_ORCHESTRATION_COMPLETE.json")):
        raise FileExistsError("Existing orchestration preserved; no implicit retry")
    started = time.monotonic()
    new_json(start, dict(started_unix=time.time(), classification_jobs=22, test_capability=False))
    try:
        with log_path.open("x") as log:
            previous = None
            while True:
                done = completed_initial()
                if len(done) != previous:
                    print("CLASSIFICATION_COMPLETED", len(done), "/22", file=log, flush=True)
                    previous = len(done)
                if len(done) == 22:
                    break
                if time.monotonic() - started > 48 * 3600:
                    raise TimeoutError(
                        "Classification still incomplete; all partial fits preserved"
                    )
                time.sleep(30)
            for stage in ("report", "transfer-sources", "report", "targets", "report"):
                print("VALIDATION_STAGE", stage, file=log, flush=True)
                subprocess.run(
                    [
                        sys.executable,
                        "-u",
                        "-m",
                        "dmvmat_ecg.phase6.paper_pipeline",
                        stage,
                        "--workers",
                        "3",
                    ],
                    cwd=ROOT,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    check=True,
                )
            from .report import write

            if not write():
                raise PermissionError("Validation evidence remains unresolved; test access blocked")
            paths = [
                ROOT / "docs/phase6" / n
                for n in ("PHASE6_PROTOCOL.md", "PHASE6_VALIDATION_RESULTS.md")
            ]
            new_json(
                RUN / "VALIDATION_ORCHESTRATION_COMPLETE.json",
                dict(
                    status="VALIDATION_COMPLETE_STOP_FOR_AUTHOR",
                    runtime_seconds=time.monotonic() - started,
                    public_reports={p.name: sha(p) for p in paths},
                    test_accesses=0,
                ),
            )
            print("VALIDATION_COMPLETE_STOP_FOR_AUTHOR", file=log, flush=True)
    except BaseException as error:
        path = RUN / "VALIDATION_ORCHESTRATION_FAILED.json"
        if not path.exists():
            new_json(
                path,
                dict(
                    status="STOPPED_NO_RETRY",
                    error_type=type(error).__name__,
                    runtime_seconds=time.monotonic() - started,
                    test_accesses=0,
                ),
            )
        raise


if __name__ == "__main__":
    main()
