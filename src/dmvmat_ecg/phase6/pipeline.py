"""Resumable finite non-test stages. There is intentionally no test subcommand."""

import argparse
import concurrent.futures
import json
import multiprocessing

from .safety import RUN
from .train import source_job
from .transfer import target_job


def source_jobs(stage):
    if stage == "classification":
        reuse = [
            (v, 5, s, "classification", None) for v in ("flat", "xresnet", "M4") for s in (101, 202)
        ]
        # Prioritize the predeclared M5 architecture decision; no performance ordering.
        new = [("M4", 5, 303, "classification", None)]
        new += [
            (v, 5, s, "classification", None)
            for v in ("M5", "M1", "M2", "M3")
            for s in (101, 202, 303)
        ]
        return reuse + new
    if stage == "transfer-sources":
        jobs = [
            ("M4", 2, s, mode, domain)
            for mode, domain in (
                ("original", None),
                ("placebo", None),
                ("plain", None),
                ("aligned", "CPSC"),
                ("aligned", "Georgia"),
                ("aligned", "Chapman-Ningbo"),
            )
            for s in (15101, 15102, 15103)
        ]
        jobs += [
            (v, 2, s, mode, domain)
            for v, mode, domain in (
                ("M5", "aligned", "CPSC"),
                ("M5", "placebo", None),
                ("flat", "original", None),
            )
            for s in (15101, 15102, 15103)
        ]
        decision = RUN / "M5_DECISION.json"
        if not decision.exists() or json.loads(decision.read_text())["status"] == "UNRESOLVED":
            raise PermissionError("Complete three-seed architecture evidence before transfer grid")
        if json.loads(decision.read_text())["included"]:
            jobs += [
                ("M5", 2, s, "aligned", d)
                for d in ("Georgia", "Chapman-Ningbo")
                for s in (15101, 15102, 15103)
            ]
        return jobs
    raise ValueError("Unknown source stage")


def run_sources(stage):
    jobs = source_jobs(stage)
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=3, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        futures = {pool.submit(source_job, *job): job for job in jobs}
        for i, f in enumerate(concurrent.futures.as_completed(futures), 1):
            try:
                print("PHASE6_SOURCE_GRID", i, len(jobs), f.result(), flush=True)
            except BaseException:
                for future in futures:
                    future.cancel()
                raise


def run_targets():
    decision = json.loads((RUN / "M5_DECISION.json").read_text())
    if decision["status"] == "UNRESOLVED":
        raise PermissionError("Architecture decision incomplete")
    jobs = []
    for p in sorted((RUN / "sources").glob("*.json")):
        if p.name.endswith(".started.json"):
            continue
        r = json.loads(p.read_text())
        q = r["recipe"]
        if q["outputs"] != 2:
            continue
        domains = [q["domain"]] if q["mode"] == "aligned" else ["CPSC", "Georgia", "Chapman-Ningbo"]
        if q["mode"] == "plain":
            continue
        if q["variant"] == "M5" and not decision["included"]:
            domains = ["CPSC"]
        for domain in domains:
            for budget in (64, 128, 256):
                # The nonselected M5 architecture remains a 128-label CPSC ablation only.
                if q["variant"] == "M5" and not decision["included"] and budget != 128:
                    continue
                for d in (16101, 16102, 16103):
                    jobs.append((p.stem, domain, q["seed"], d, budget, "full"))
                    if (
                        q["variant"] == "M4"
                        and q["mode"] == "aligned"
                        and domain == "CPSC"
                        and budget == 128
                    ):
                        jobs.append((p.stem, domain, q["seed"], d, budget, "mat"))
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=3, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        futures = {pool.submit(target_job, *j): j for j in jobs}
        for i, f in enumerate(concurrent.futures.as_completed(futures), 1):
            print("PHASE6_TARGET_GRID", i, len(jobs), f.result(), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("classification", "transfer-sources", "targets", "report"))
    args = p.parse_args()
    if args.stage in ("transfer-sources", "targets"):
        raise PermissionError(
            "Superseded provisional entry point: use phase6.paper_pipeline for paper-based transfer"
        )
    if args.stage in ("classification", "transfer-sources"):
        run_sources(args.stage)
    elif args.stage == "targets":
        run_targets()
    from .report import write

    write()


if __name__ == "__main__":
    main()
