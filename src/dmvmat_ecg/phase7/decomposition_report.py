"""Table7 aggregate exports, explicitly descriptive and validation only."""

import argparse
import json

import numpy as np

from dmvmat_ecg.phase4.safety import sha

from .contract import DOMAINS, ROOT, RUN, SOURCE_SEEDS, VARIANTS
from .jobs import runtime_scope
from .tables import export


def row(r, metric):
    h, c, s = r["label_harmonisation"], r["case_mix"], r["signal"]
    demo = r.get("case_mix_demographic")
    return dict(
        family=r["recipe"]["family"],
        domain=r["recipe"]["domain"],
        source_seed=r["recipe"]["seed"],
        metric=metric,
        role="validation, descriptive; not test",
        fits=1,
        aggregation="per source",
        gap=r["gap"][metric],
        strict_CD_gap=h["strict_gap"][metric],
        broad_CD_gap_same_subset=h["broad_CD_gap_same_subset"][metric],
        strict_CD_share=h["share"][metric],
        strict_source_observed=h["source_observed"],
        strict_target_observed=h["target_observed"],
        label_case_mix_gap=c["gap"][metric],
        label_case_mix_share=c["share"][metric],
        case_mix_ESS=c["diagnostics"]["effective_sample_size"],
        unsupported_target_share=c["diagnostics"]["target_unsupported_share"],
        demographic_gap=demo["gap"][metric] if demo else None,
        demographic_share=demo["share"][metric] if demo else None,
        source_matched_metric=s["source_after_matching"][metric],
        target_matched_metric=s["target_after_matching"][metric],
        source_drop_share=s["source_drop_share"][metric],
        target_recovery_share=s["target_recovery_share"][metric],
    )


def write(destination, selected=None, *, require_complete=False):
    runtime_scope()
    if selected is not None and selected not in VARIANTS:
        raise ValueError("Only the fixed SSL choices")
    families = ("scratch", selected) if selected else ("scratch",)
    records = []
    missing = []
    for family in families:
        for domain in DOMAINS:
            for seed in SOURCE_SEEDS:
                p = RUN / "decomposition" / f"{family}_s{seed}_{domain}.json"
                if not p.exists():
                    missing.append((family, domain, seed))
                    continue
                r = json.loads(p.read_text())
                if sha(p.with_suffix(".npz")) != r["predictions_sha256"]:
                    raise PermissionError("Descriptive validation arrays changed")
                records += [row(r, k) for k in ("AP", "AUROC")]
    if require_complete and (missing or selected is None):
        raise PermissionError("Full decomposition evidence not established")
    if not records:
        raise FileNotFoundError("No completed descriptive analysis")
    identifiers = ("family", "domain", "source_seed", "metric", "role", "fits", "aggregation")
    numerical = [k for k in records[0] if k not in identifiers]
    means = []
    for family in families:
        for domain in DOMAINS:
            for metric in ("AP", "AUROC"):
                group = [
                    r
                    for r in records
                    if (r["family"], r["domain"], r["metric"]) == (family, domain, metric)
                ]
                if not group:
                    continue
                mean = dict(
                    family=family,
                    domain=domain,
                    metric=metric,
                    role="validation, descriptive; not test",
                    fits=len(group),
                    aggregation="mean over fixed source fits",
                )
                for key in numerical:
                    vals = [r[key] for r in group]
                    mean[key] = float(np.mean(vals)) if all(v is not None for v in vals) else None
                means.append(mean)
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / "LABEL_SIGNAL_DECOMPOSITION.md"
    if path.exists():
        raise FileExistsError("Use a fresh report destination; preserve previous snapshots")
    export(
        destination,
        "table_7_decomposition_per_source",
        records,
        [*identifiers, *numerical],
        "Validation and descriptive: per-source non-additive associations",
    )
    table = export(
        destination,
        "table_7_decomposition",
        means,
        [k for k in identifiers if k != "source_seed"] + numerical,
        "Validation and descriptive: mean over fixed source fits, not causal attribution",
    )
    text = [
        "# Experiment4b — label-versus-signal associations",
        "",
        "**Validation, descriptive; not test.** No test signal, annotation, prediction or metric is used.",
        f"Completed source/target analyses: {len(records) // 2}; missing required analyses: {len(missing)}.",
        "The initial gap is source fold9 AP/AUROC minus target-pool AP/AUROC, averaged over fitted sources. CODE uses CD alone; the other pools use CD/STTC macro metrics. This difference is not a causal decomposition.",
        "Strict harmonization compares CD only, with exact recorded1AVB/completeRBBB/completeLBBB codes and the same observed annotation subset in its broad-CD comparator. Generic AVB/RBBB or ambiguous LBBB does not become a complete subtype or a confirmed negative. CODE RBBB/LBBB columns define its operational endpoint but do not by themselves establish exact complete-subtype equivalence. This share uses the CD-only same-subset denominator, not a two-label macro gap.",
        "Case-mix matches annotation strata and, where supported, fixed age/sex strata using pseudocount0.5 and weight cap20. ESS and unsupported target-stratum share are reported; missing demographics remain an explicit unknown stratum. Weights do not create missing outcome labels.",
        "Signal transforms use only physical-mV per-lead moments and Welch PSD, fixed frequency-gain clipping0.1–10 and no outcome-dependent transform selection. Source-drop and target-recovery shares are both shown. Recordings/models remain unchanged; transformed predictions are separate validation outputs.",
        "Shares are mean per-source ratios, not the ratio of means. They can be negative or exceed one, are neither additive nor causal, and are N/A for undefined/near-zero denominators. A row with fewer than three fits is incomplete. Pretraining seed variance is not estimated.",
        "",
        table,
        "",
        "Per-source CSV and LaTeX appendices are in tables/ and tables_latex/. No per-record arrays are exported.",
    ]
    with path.open("x") as f:
        f.write("\n\n".join(text) + "\n")
    print(
        "PHASE7_DECOMPOSITION_REPORT_CREATED",
        "source/target analyses",
        len(records) // 2,
        flush=True,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--destination", required=True, type=lambda v: ROOT / v)
    p.add_argument("--selected", choices=VARIANTS)
    p.add_argument("--require-complete", action="store_true")
    a = p.parse_args()
    write(a.destination, a.selected, require_complete=a.require_complete)
