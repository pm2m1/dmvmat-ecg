"""Paper additions /complete transfer roster; validation-only commands."""

import argparse
import concurrent.futures
import json
import multiprocessing

from .paper_training import source_job as paper_source
from .paper_training import target_job
from .safety import RUN
from .train import source_job as existing_source


def jobs(stage):
    seeds = (15101, 15102, 15103)
    if stage == "classification":
        return [("paper", ("base", 5, s, None)) for s in (101, 202, 303)]
    if stage == "transfer-sources":
        decision = json.loads((RUN / "M5_DECISION.json").read_text())
        if decision["status"] == "UNRESOLVED":
            raise PermissionError("M5 architecture gate incomplete")
        result = []
        for s in seeds:
            result.extend(
                [
                    ("existing", ("M4", 2, s, "original", None)),
                    ("existing", ("flat", 2, s, "original", None)),
                ]
            )
            for domain in ("CPSC", "Georgia", "Chapman-Ningbo"):
                result.extend([("paper", ("base", 2, s, domain)), ("paper", ("M4", 2, s, domain))])
                if domain == "CPSC" or decision["included"]:
                    result.append(("paper", ("M5", 2, s, domain)))
            for variant in ("M4", "M5"):
                result.append(("paper", (variant, 2, s, None, "placebo")))
        return result
    raise ValueError("Unknown source stage")


def sources(stage, workers):
    spec = jobs(stage)
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        futures = {
            pool.submit(paper_source if kind == "paper" else existing_source, *args): (kind, args)
            for kind, args in spec
        }
        for i, f in enumerate(concurrent.futures.as_completed(futures), 1):
            try:
                print("PHASE6_PAPER_GRID", i, len(spec), f.result(), flush=True)
            except BaseException:
                for other in futures:
                    other.cancel()
                raise


def target_specs(records, decision):
    if decision["status"] == "UNRESOLVED":
        raise PermissionError("M5 gate incomplete")
    spec = []
    for name, r in sorted(records.items()):
        q = r["recipe"]
        if q["outputs"] != 2:
            continue
        if q["variant"] == "base":
            domains = [q["domain"]]
            policies = ["mat"]
        elif q["mode"] == "aligned":
            domains = [q["domain"]]
            policies = ["full"]
        else:
            domains = ["CPSC", "Georgia", "Chapman-Ningbo"]
            policies = ["full"]
        if q["variant"] == "M5" and not decision["included"]:
            domains = ["CPSC"]
        for domain in domains:
            for budget in (64, 128, 256):
                if q["variant"] == "M5" and not decision["included"] and budget != 128:
                    continue
                for draw in (16101, 16102, 16103):
                    for policy in policies:
                        spec.append((name, domain, q["seed"], draw, budget, policy))
                    if (
                        q["variant"] == "M4"
                        and q["mode"] == "aligned"
                        and domain == "CPSC"
                        and budget == 128
                    ):
                        spec.append((name, domain, q["seed"], draw, budget, "mat"))
    if len(spec) != len(set(spec)):
        raise PermissionError("Duplicate validation fit roster")
    return spec


def targets(workers):
    decision = json.loads((RUN / "M5_DECISION.json").read_text())
    records = {
        p.stem: json.loads(p.read_text())
        for p in sorted((RUN / "sources").glob("*.json"))
        if not p.name.endswith(".started.json")
    }
    spec = target_specs(records, decision)
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=1
    ) as pool:
        futures = {pool.submit(target_job, *args): args for args in spec}
        for i, f in enumerate(concurrent.futures.as_completed(futures), 1):
            print("PHASE6_PAPER_TARGET_GRID", i, len(spec), f.result(), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("classification", "transfer-sources", "targets", "report"))
    p.add_argument("--workers", type=int, choices=(1, 2, 3), default=1)
    a = p.parse_args()
    if a.stage in ("classification", "transfer-sources"):
        sources(a.stage, a.workers)
    elif a.stage == "targets":
        targets(a.workers)
    from .report import write

    write()


if __name__ == "__main__":
    main()
