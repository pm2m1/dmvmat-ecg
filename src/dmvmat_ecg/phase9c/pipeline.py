"""Detached validation-only Phase9c operation; no training/test entry point."""

import concurrent.futures
import os
import subprocess
import sys

from .inputs import ROOT, Scope, master_authentication


def main():
    scope = Scope()
    scope.install()
    entries = master_authentication(scope)
    print(
        "PHASE9C_INPUTS_VERIFIED",
        sum(r["recorded_arrays"] for r in entries),
        "arrays; 6 checkpoints",
        flush=True,
    )

    def worker(seed):
        env = dict(os.environ, OMP_NUM_THREADS="4", PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg")
        subprocess.run(
            [sys.executable, "-u", "-m", "dmvmat_ecg.phase9c.run", "--seed", str(seed)],
            cwd=ROOT,
            env=env,
            check=True,
        )

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(worker, seed) for seed in (101, 202, 303)]
        for future in concurrent.futures.as_completed(futures):
            future.result()
    subprocess.run([sys.executable, "-u", "-m", "dmvmat_ecg.phase9c.report"], cwd=ROOT, check=True)
    subprocess.run([sys.executable, "-u", "-m", "dmvmat_ecg.phase9c.finish"], cwd=ROOT, check=True)
    print("PHASE9C_COMPLETE_AUTHOR_COMMIT_REQUIRED", flush=True)


if __name__ == "__main__":
    main()
