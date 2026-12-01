"""Evidence-derived Part A tables. Never create or read a test results report."""

import argparse
import itertools
import json
from collections import defaultdict

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase6.metrics import METRICS

from .contract import (
    CLASSIFICATION_SEEDS,
    DOMAINS,
    DRAWS,
    ROOT,
    RUN,
    SOURCE_SEEDS,
    VARIANTS,
    choose_ssl,
)
from .jobs import DEV, code_binding, runtime_scope
from .output_contract import COUNTS, verify_aggregate_rows
from .tables import export, mean_rows, value
from .units_reuse import allowed


def report_rows(metrics, base):
    rows = [dict(base, **r) for r in metrics["per_label"]]
    rows.append(dict(base, label="macro", **metrics["macro"]))
    verify_aggregate_rows(rows)
    return rows


def aggregate(rows, fields):
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row.get(k) for k in fields)].append(row)
    means = []
    for key, records in groups.items():
        result = dict(
            zip(fields, key, strict=True),
            **mean_rows(records),
            aggregation="mean",
            fits=len(records),
        )
        verify_aggregate_rows([result])
        means.append(result)
    return means


def source_rows():
    rows = []
    for family, architecture, s in itertools.product(
        ("scratch", *VARIANTS), ("M4", "flat"), CLASSIFICATION_SEEDS
    ):
        name = f"{architecture}_5_{s}_" + ("classification" if family == "scratch" else family)
        folder = DEV if family == "scratch" else RUN
        p = folder / "sources" / (name + ".json")
        if not p.exists():
            continue
        r = json.loads(p.read_text())
        prediction = p.with_name(p.stem + "_fold9.npz")
        if r["status"] != "COMPLETE" or sha(prediction) != r["predictions_sha256"]:
            raise PermissionError("Source validation artifact changed")
        rows += report_rows(
            r["metrics"],
            dict(
                family=family,
                architecture=architecture,
                source_seed=s,
                role="fold9 validation, not test",
                aggregation="per seed",
                fits=1,
            ),
        )
    return rows


def target_rows():
    rows, reports = [], {}
    for p in sorted((RUN / "targets").glob("*.json")):
        if p.name.endswith(".started.json"):
            continue
        r = json.loads(p.read_text())
        if r["status"] != "COMPLETE" or sha(p.with_suffix(".npz")) != r["predictions_sha256"]:
            raise PermissionError("Target validation artifact changed")
        if r["recipe"]["code"] != code_binding() and not allowed(p, r, code_binding()):
            raise PermissionError("Validation compute code changed")
        c = r["recipe"]
        key = tuple(
            c[k]
            for k in (
                "family",
                "architecture",
                "domain",
                "source_seed",
                "draw_seed",
                "budget",
                "method",
            )
        )
        if c["method"] == "oracle":
            key += (c["mask_index"],)
        if key in reports:
            raise ValueError("Duplicate validation fit")
        reports[key] = r
        if c["method"] == "oracle":
            continue
        for role, metrics in r["metrics"].items():
            rows += report_rows(
                metrics,
                dict(
                    family=c["family"],
                    architecture=c["architecture"],
                    domain=c["domain"],
                    source_seed=c["source_seed"],
                    draw_seed=c["draw_seed"],
                    budget=c["budget"],
                    method=c["method"],
                    role=role,
                    aggregation="per episode",
                    fits=1,
                ),
            )
    return rows, reports


def variant_decision(reports):
    evidence = {family: {domain: [] for domain in DOMAINS} for family in VARIANTS}
    for family, domain in itertools.product(VARIANTS, DOMAINS):
        for s, d in itertools.product(SOURCE_SEEDS, DRAWS):
            r = reports.get((family, "M4", domain, s, d, 128, "full"))
            if r is None:
                return dict(
                    status="UNRESOLVED", selected=None, reason="Required fixed gate fits incomplete"
                )
            evidence[family][domain].append(
                [r["metrics"][role]["macro"]["AP"] for role in ("A", "B")]
            )
    try:
        decision = choose_ssl(evidence)
    except ValueError:
        return dict(status="UNRESOLVED", selected=None, reason="Unsupported fixed gate evidence")
    return dict(status="COMPLETE", **decision)


def oracle_analysis(reports):
    summaries, chosen_rows = [], []
    for family, domain in itertools.product(VARIANTS, ("CODE-15%", "Chapman-Ningbo")):
        masks = []
        fits = {}
        for mask, s in itertools.product(range(128), SOURCE_SEEDS):
            method = "head" if mask == 0 else "full" if mask == 127 else "oracle"
            key = (family, "M4", domain, s, DRAWS[0], 128, method) + (
                (mask,) if method == "oracle" else ()
            )
            r = reports.get(key)
            if r is None:
                break
            fits[mask, s] = r
        if len(fits) != 384:
            summaries.append(
                dict(
                    family=family,
                    domain=domain,
                    status="INCOMPLETE",
                    complete_mask_fits=len(fits),
                    required=384,
                )
            )
            continue
        for mask in range(128):
            ap = {
                role: np.mean([fits[mask, s]["metrics"][role]["macro"]["AP"] for s in SOURCE_SEEDS])
                for role in ("A", "B")
            }
            if not np.isfinite(list(ap.values())).all():
                raise ValueError("Unsupported oracle ranking; never replace undefined AP")
            masks.append(ap)
        a, b = [np.array([m[role] for m in masks]) for role in ("A", "B")]
        order_a, order_b = [np.lexsort((np.arange(128), -v)) for v in (a, b)]
        winner = int(order_a[0])
        summary = dict(
            family=family,
            domain=domain,
            status="COMPLETE",
            fits=384,
            episodes=3,
            chosen_mask=winner,
            chosen_bits=f"{winner:07b}",
            full_rank_A=int(np.where(order_a == 127)[0][0] + 1),
            full_rank_B=int(np.where(order_b == 127)[0][0] + 1),
            full_tied_rank_A=int(1 + (a > a[127]).sum()),
            full_tied_rank_B=int(1 + (b > b[127]).sum()),
            mask_means=[dict(mask=m, A_AP=float(a[m]), B_AP=float(b[m])) for m in range(128)],
        )
        summaries.append(summary)
        for s, role in itertools.product(SOURCE_SEEDS, ("A", "B")):
            chosen_rows += report_rows(
                fits[winner, s]["metrics"][role],
                dict(
                    family=family,
                    architecture="M4",
                    domain=domain,
                    source_seed=s,
                    draw_seed=DRAWS[0],
                    budget=128,
                    method="oracle-best-A",
                    role=role,
                    aggregation="per episode",
                    fits=1,
                ),
            )
    return summaries, chosen_rows


def write(destination):
    runtime_scope()
    destination.mkdir(parents=True, exist_ok=True)
    if (destination / "PHASE7_VALIDATION_RESULTS.md").exists():
        raise FileExistsError(
            "Refuse replacing a completed or partial report; choose a fresh destination"
        )
    sources = source_rows()
    targets, reports = target_rows()
    decision = variant_decision(reports)
    oracle, oracle_rows = oracle_analysis(reports)
    source_means = aggregate(sources, ("family", "architecture", "role", "label"))
    target_means = aggregate(
        targets, ("family", "architecture", "domain", "budget", "method", "role", "label")
    )
    s_columns = ["family", "architecture", "source_seed", "role", "aggregation", "fits", "label"]
    t_columns = [
        "family",
        "architecture",
        "domain",
        "budget",
        "method",
        "source_seed",
        "draw_seed",
        "role",
        "aggregation",
        "fits",
        "label",
    ]
    lines = [
        "# Phase 7 — validation results (not test)",
        "",
        "This file describes only completed, hash-verified validation fits. Missing fits are not inferred.",
        "Fractional confusion counts are exact means over fits, not one pooled confusion matrix.",
        "Undefined denominators are N/A. Each per-label count row sums exactly to N; macro rows have metrics only.",
        "",
        f"SSL-variant decision: **{decision['status']}**; selected: **{decision['selected'] or 'not established'}**.",
        f"Completed target jobs: **{len(reports)}**. Regular rows have nine episodes when complete; oracle rows have three.",
        "",
        "## Fold9 five-class ablation: Tables 3a/4a",
        "",
        "Thresholds were F1-selected on fold9, so its binary metrics describe that selection sample.",
        "Historical Flat seed303 is absent; its scratch mean uses two existing seeds, explicitly counted.",
    ]
    if sources:
        rows = sources + source_means
        lines.append(
            export(
                destination,
                "table_3a_validation_counts",
                [r for r in rows if r["label"] != "macro"],
                s_columns + list(COUNTS),
                "PTB-XL fold9 validation, not test; exact per-seed counts and means",
            )
        )
        lines.append(
            export(
                destination,
                "table_4a_validation_metrics",
                rows,
                s_columns + list(METRICS),
                "PTB-XL fold9 validation; per-class and macro metrics",
            )
        )
    lines += ["", "## All regular target validation fits", ""]
    if targets:
        lines.append(
            export(
                destination,
                "all_target_validation_metrics",
                targets + target_means,
                t_columns + list(METRICS),
                "Validation only; A/B roles remain distinct",
            )
        )
    selected = decision["selected"]
    ablation = [
        r
        for r in targets
        if r["domain"] in ("CODE-15%", "Chapman-Ningbo")
        and r["budget"] == 128
        and (
            (r["family"] == "scratch" and r["architecture"] == "M4" and r["method"] == "full")
            or (r["family"] == selected and r["architecture"] == "M4")
        )
    ]
    ablation += [r for r in oracle_rows if r["family"] == selected]
    if ablation:
        means = aggregate(
            ablation, ("family", "architecture", "domain", "budget", "method", "role", "label")
        )
        all_rows = ablation + means
        lines += ["", "## CODE/Chapman 128-label ablation: Tables 3b/4b", ""]
        lines.append(
            export(
                destination,
                "table_3b_validation_counts",
                [r for r in all_rows if r["label"] != "macro"],
                t_columns + list(COUNTS),
                "Validation, not test; oracle means over three episodes, other complete means over nine",
            )
        )
        lines.append(
            export(
                destination,
                "table_4b_validation_metrics",
                all_rows,
                t_columns + list(METRICS),
                "Validation, not test; per-label/macro and per-episode/mean metrics",
            )
        )
    lines += [
        "",
        "## Oracle completeness and full-FT ranks",
        "",
        "| Family | Domain | Status | Episodes | Full A rank | Full B rank | A-selected mask |",
        "|---|---|---|---:|---:|---:|---|",
    ]
    for r in oracle:
        lines.append(
            "| "
            + " | ".join(
                value(r.get(k))
                for k in (
                    "family",
                    "domain",
                    "status",
                    "episodes",
                    "full_rank_A",
                    "full_rank_B",
                    "chosen_bits",
                )
            )
            + " |"
        )
    lines += [
        "",
        "A selects masks; B rankings are descriptive. SSL-variant selection uses A and B, so B is not an untouched sample for that later comparison.",
        "No locked signals, labels or predictions are opened by this writer. No Phase7 test result is claimed.",
    ]
    (destination / "PHASE7_VALIDATION_RESULTS.md").write_text("\n\n".join(lines) + "\n")
    new_json(
        destination / "VALIDATION_COMPLETENESS.json",
        dict(
            decision=decision,
            oracle=oracle,
            target_jobs=len(reports),
            source_rows=len(sources),
            test_data_accessed=False,
        ),
    )
    print(
        "PHASE7_VALIDATION_REPORT_CREATED",
        "target jobs",
        len(reports),
        "gate",
        decision["status"],
        flush=True,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--destination", type=lambda v: ROOT / v, required=True)
    write(p.parse_args().destination)
