"""Finite Part A orchestration only. This module has no locked-test operation."""

import argparse
import concurrent.futures
import itertools
import json
import subprocess
import sys
import time
import zipfile

from .contract import (
    BUDGETS,
    CLASSIFICATION_SEEDS,
    CODE,
    DOMAINS,
    DRAWS,
    RAW,
    ROOT,
    RUN,
    SOURCE_SEEDS,
    VARIANTS,
)
from .units import CACHE_NAME, COMPARISON_NAME


def target_roster(families, domains):
    if not set(families) <= {"scratch", *VARIANTS} or not set(domains) <= set(DOMAINS):
        raise PermissionError("Only the fixed validation families and adaptation pools")
    return list(
        itertools.product(
            families,
            ("M4", "flat"),
            domains,
            SOURCE_SEEDS,
            DRAWS,
            BUDGETS,
            ("full", "head", "random"),
        )
    )


def oracle_roster():
    return [
        (family, "M4", domain, s, DRAWS[0], 128, "oracle", m)
        for family, domain, s, m in itertools.product(
            VARIANTS, ("CODE-15%", "Chapman-Ningbo"), SOURCE_SEEDS, range(128)
        )
    ]


def call_target(args):
    from .jobs import target_job

    return target_job(*args)


def call_source(args):
    from .jobs import source_job

    return source_job(*args)


def execute_jobs(jobs, function, workers, stage):
    """Two deterministic CPU processes; a failed/partial job is never redrawn."""
    if workers not in (1, 2):
        raise ValueError("At most two four-thread workers")
    RUN.mkdir(mode=0o700, parents=True, exist_ok=True)
    log = RUN / "PROGRESS.jsonl"
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(function, j): j for j in jobs}
        for i, future in enumerate(concurrent.futures.as_completed(futures), 1):
            job = futures[future]
            try:
                result = future.result()
            except BaseException as error:
                with log.open("a") as f:
                    f.write(
                        json.dumps(
                            dict(
                                stage=stage,
                                job=job,
                                status="FAILED_STOP",
                                error_type=type(error).__name__,
                                timestamp=time.time(),
                            )
                        )
                        + "\n"
                    )
                for other in futures:
                    other.cancel()
                raise
            with log.open("a") as f:
                f.write(
                    json.dumps(
                        dict(
                            stage=stage,
                            job=job,
                            status="COMPLETE",
                            result=result,
                            timestamp=time.time(),
                        )
                    )
                    + "\n"
                )
            print("PHASE7_FINITE_JOB", stage, i, "/", len(jobs), result, flush=True)


def extraction_ready(part, raw=RAW):
    """A verified ZIP can precede its extraction; never consume a partial HDF."""
    stem = f"exams_part{part}"
    archive, hdf = raw / (stem + ".zip"), raw / (stem + ".hdf5")
    if not (raw / (stem + ".zip.verified.json")).exists() or not hdf.exists():
        return False
    with zipfile.ZipFile(archive) as z:
        entries = [r for r in z.infolist() if not r.is_dir()]
        if len(entries) != 1 or entries[0].filename != hdf.name:
            raise PermissionError("Unexpected verified archive contents")
        expected = entries[0].file_size
    if hdf.stat().st_size > expected:
        raise PermissionError("Extracted file is larger than its verified member")
    return hdf.stat().st_size == expected


def prepare_available(*, wait):
    """Prepare verified shards as transfers finish, never read a partial archive."""
    from .prepare_shards import prepare

    while True:
        done = 0
        for part in range(18):
            if (CODE / CACHE_NAME / str(part) / "COMPLETE.json").exists():
                done += 1
                continue
            if extraction_ready(part):
                prepare(part)
                done += 1
        if done == 18 or not wait:
            print("PHASE7_ALLOWED_SHARDS", done, "/18", flush=True)
            return done
        time.sleep(20)


def calibrate_and_finalize():
    from .prepare_shards import finalize
    from .reference_units import REFERENCE_IDS, compare, seal_calibration

    # Refuse an incomplete source or failed calibration, do not select references.
    if not (CODE / "PHYSICAL_SCALE_CONFIRMED.json").exists():
        for rid in REFERENCE_IDS:
            dest = CODE / "publisher_references" / rid / COMPARISON_NAME
            if not dest.exists():
                compare(rid)
        seal_calibration()
    if not (CODE / "ADAPTATION_AND_SSL_READY.json").exists():
        finalize()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "stage",
        choices=(
            "prepare-available",
            "prepare-wait",
            "finalize-data",
            "ssl",
            "sources",
            "targets",
            "oracle",
        ),
    )
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--families", nargs="+", default=["scratch", *VARIANTS])
    p.add_argument("--domains", nargs="+", default=list(DOMAINS))
    a = p.parse_args()
    if a.stage.startswith("prepare-"):
        prepare_available(wait=a.stage == "prepare-wait")
    elif a.stage == "finalize-data":
        calibrate_and_finalize()
    elif a.stage == "ssl":
        # Each run gets an independent process, with fixed model/dropout RNG.
        for arch, variant in itertools.product(("M4", "flat"), VARIANTS):
            subprocess.run(
                [sys.executable, "-m", "dmvmat_ecg.phase7.run", "ssl-one", arch, variant],
                check=True,
                cwd=ROOT,
            )
    elif a.stage == "sources":
        jobs = [
            (v, arch, outputs, seed)
            for v, arch in itertools.product(VARIANTS, ("M4", "flat"))
            for outputs, seeds in ((2, SOURCE_SEEDS), (5, CLASSIFICATION_SEEDS))
            for seed in seeds
        ]
        execute_jobs(jobs, call_source, a.workers, a.stage)
    elif a.stage == "targets":
        execute_jobs(target_roster(a.families, a.domains), call_target, a.workers, a.stage)
    elif a.stage == "oracle":
        execute_jobs(oracle_roster(), call_target, a.workers, a.stage)
    else:
        raise RuntimeError("No test capability")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "ssl-one":
        from .jobs import ssl_job

        ssl_job(sys.argv[2], sys.argv[3])
    else:
        main()
