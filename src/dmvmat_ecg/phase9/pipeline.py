"""Detached validation-only XAI operation; no training/test entry points."""

import argparse
import concurrent.futures
import datetime
import os
import subprocess
import sys
import time

from .data import RUN, records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--after-inflight-m5",
        action="store_true",
        help="Wait for original three M5 jobs; never duplicate active work",
    )
    args = parser.parse_args()
    if args.after_inflight_m5:
        deadline = time.monotonic() + 6 * 3600
        while not all((RUN / f"M5_{s}/COMPLETE.json").exists() for s in (101, 202, 303)):
            if time.monotonic() > deadline:
                raise RuntimeError("Existing M5 jobs incomplete; original evidence preserved")
            print(
                "WAITING_FOR_INFLIGHT_M5",
                sum((RUN / f"M5_{s}/COMPLETE.json").exists() for s in (101, 202, 303)),
                "/3",
                flush=True,
            )
            time.sleep(30)
    RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
    tasks = [["clinical", "--task", t] for t in ("diagnosis", "prognosis")]
    tasks += [["job", "--kind", k, "--seed", str(s)] for k, s in records()]

    def execute(args):
        print("XAI_TASK_START", " ".join(args), datetime.datetime.now().isoformat(), flush=True)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg", OMP_NUM_THREADS="4")
        result = subprocess.run(
            [sys.executable, "-u", "-m", "dmvmat_ecg.phase9.run", *args], env=env
        )
        if result.returncode:
            raise RuntimeError(f"XAI task failed: {args}; failure evidence preserved")
        print("XAI_TASK_COMPLETE", " ".join(args), flush=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(execute, a) for a in tasks]
        for f in concurrent.futures.as_completed(futures):
            try:
                f.result()
            except Exception:
                for queued in futures:
                    queued.cancel()
                raise
    subprocess.run([sys.executable, "-u", "-m", "dmvmat_ecg.phase9.report"], check=True)
    print("PHASE9_COMPLETE_AUTHOR_COMMIT_REQUIRED", flush=True)


if __name__ == "__main__":
    main()
