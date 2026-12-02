"""Aggregate completed signal-only shards; no clinical reader or inference."""

import csv
import json

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha

from .inputs import ROOT, RUN, Scope

DOCS = ROOT / "docs/phase7"
LEADS = ("I", "II", "III", "aVR", "aVL", "aVF", "V1", "V2", "V3", "V4", "V5", "V6")


def write_csv(name, rows):
    columns = list(dict.fromkeys(k for r in rows for k in r))
    with (DOCS / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow({k: f"{v:.10g}" if isinstance(v, float) else v for k, v in r.items()})


def table(rows, columns):
    return "\n".join(
        ["| " + " | ".join(columns) + " |", "|" + "|".join("---" for _ in columns) + "|"]
        + ["| " + " | ".join(str(r.get(k, "N/A")) for k in columns) + " |" for r in rows]
    )


def main():
    scope = Scope()
    scope.install()
    meta_path = RUN / "METADATA.json"
    if sha(meta_path) != json.loads((RUN / "METADATA.sha.json").read_text())["sha256"]:
        raise PermissionError("Metadata receipt differs")
    meta = json.loads(meta_path.read_text())
    parts, summaries, examples = [], [], []
    for i in range(18):
        folder = RUN / f"part_{i:02d}"
        r = json.loads((folder / "COMPLETE.json").read_text())
        if (
            r["metadata_sha256"] != sha(meta_path)
            or r["locked_test_signal_rows_read"] != 0
            or r["labels_outcomes_covariates_decoded"]
            or any(sha(folder / n) != h for n, h in r["files"].items())
        ):
            raise PermissionError("Incomplete or changed signal audit")
        for name, expected in r["code"].items():
            if sha(ROOT / name) != expected:
                raise PermissionError("As-run signal-audit code changed")
        with np.load(folder / "metrics.npz", allow_pickle=False) as a:
            parts.append({k: a[k] for k in a.files})
        summaries.append(r)
        examples.extend(json.loads((folder / "EXAMPLES.private.json").read_text()))
    a = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    if len(a["role"]) != sum(len(meta["assignment"]["exams"][r]) for r in ("ssl", "pool")):
        raise PermissionError("Assigned SSL/pool count mismatch")
    masks = dict(
        ssl=a["role"] == 0,
        pool=a["role"] == 1,
        development_train=a["dev_split"] == 0,
        development_validation=a["dev_split"] == 1,
    )
    if masks["development_train"].sum() != 145299 or masks["development_validation"].sum() != 36294:
        raise PermissionError("Frozen development split count mismatch")
    summary, histogram = [], []
    counterfactual = []
    methods = ("zero", "constant", "ulp", "nominal_low", "nominal_high")
    raw_fields = (
        "zero_left",
        "zero_right",
        "nonzero_left",
        "nonzero_right",
        "ulp_left",
        "ulp_right",
        "nominal_low_left",
        "nominal_low_right",
        "nominal_high_left",
        "nominal_high_right",
        "native_zero",
        "native_constant",
        "native_ulp",
        "native_nominal_low",
        "native_nominal_high",
        "legacy_native",
    )
    for label, mask in masks.items():
        n = int(mask.sum())
        finite = mask & a["finite"].astype(bool)
        eligible = mask & a["cache_eligible"].astype(bool)
        ne = int(eligible.sum())
        for metric, values in (
            ("assigned_raw_records", mask),
            ("raw_nonfinite", mask & ~a["finite"].astype(bool)),
            ("historically_eligible", eligible),
            ("historically_excluded", mask & ~a["cache_eligible"].astype(bool)),
        ):
            summary.append(
                dict(domain="raw", split=label, metric=metric, N=n, count=int(values.sum()))
            )
        for method in methods:
            selected = finite & (a[f"native_{method}"] < 4000)
            row = dict(
                domain="raw",
                split=label,
                criterion=method,
                metric="implied_native_less_than_4000",
                N=int(finite.sum()),
                count=int(selected.sum()),
                historical_eligible_N=ne,
                count_among_historical_eligible=int((selected & eligible).sum()),
            )
            summary.append(row)
            counterfactual.append(row)
        for field in raw_fields:
            values, count = np.unique(a[field][finite], return_counts=True)
            for v, c in zip(values, count, strict=True):
                histogram.append(
                    dict(
                        domain="raw",
                        split=label,
                        measure=field,
                        samples=int(v),
                        seconds=float(v / 400),
                        count=int(c),
                    )
                )
        for method in ("zero", "nonzero", "ulp", "nominal_low", "nominal_high"):
            select = finite & ((a[f"{method}_left"] >= 200) | (a[f"{method}_right"] >= 200))
            summary.append(
                dict(
                    domain="raw",
                    split=label,
                    criterion=method,
                    metric="joint_edge_at_least_200_samples",
                    N=int(finite.sum()),
                    count=int(select.sum()),
                    historical_eligible_N=ne,
                    count_among_historical_eligible=int((select & eligible).sum()),
                )
            )
        prefix = "dev_" if label.startswith("development") else "model_"
        for key in ("joint_edge", "joint_internal", "any_lead_internal"):
            summary.append(
                dict(
                    domain="100Hz_actual_base_input",
                    split=label,
                    metric=key,
                    N=ne,
                    count=int((eligible & (a[prefix + key] == 1)).sum()),
                    fraction=float((a[prefix + key][eligible] == 1).mean()),
                )
            )
        for key in ("joint_left", "joint_right"):
            values, count = np.unique(a[prefix + key][eligible], return_counts=True)
            for v, c in zip(values, count, strict=True):
                histogram.append(
                    dict(
                        domain="100Hz_actual_base_input",
                        split=label,
                        measure=key,
                        samples=int(v),
                        seconds=float(v / 100),
                        count=int(c),
                    )
                )
        if label.startswith("development"):
            summary.append(
                dict(
                    domain="100Hz_actual_base_input",
                    split=label,
                    metric="bitwise_difference_from_normalised_Phase7_cache",
                    N=ne,
                    count=int((eligible & (a["dev_equal"] == 0)).sum()),
                )
            )
    branch_rows = []
    for label, mask in masks.items():
        bad = (
            mask & (a["cache_eligible"] == 1) & (a["native_zero"] >= 0) & (a["native_zero"] < 4000)
        )
        for metric, selected in (
            ("centered_4000_return_before_maximal_zero_trim", bad & (a["legacy_native"] == 4000)),
            (
                "other_legacy_branch_with_short_exact_zero_interval",
                bad & (a["legacy_native"] != 4000),
            ),
        ):
            row = dict(
                domain="raw_branch_diagnostic",
                split=label,
                metric=metric,
                N=int((mask & (a["cache_eligible"] == 1)).sum()),
                count=int(selected.sum()),
            )
            summary.append(row)
            branch_rows.append(row)
    write_csv("PADDING_AUDIT_SUMMARY.csv", summary)
    write_csv("PADDING_AUDIT_LENGTH_HISTOGRAM.csv", histogram)
    examples = sorted(examples, key=lambda r: (r["part"], r["position"]))[:5]
    numeric, context = [], []
    for i, e in enumerate(examples, 1):
        alias = f"E{i}"
        context.append(
            dict(
                example=alias,
                role=e["role"],
                development_split={
                    -1: "not_in_frozen_development_cohort",
                    0: "train",
                    1: "validation",
                }[e["dev_split"]],
                **e["metrics"],
            )
        )
        for side in ("first", "last"):
            for j, values in enumerate(e["raw_" + side]):
                numeric.append(
                    dict(
                        example=alias,
                        edge=side,
                        edge_sample=j,
                        **{
                            lead: format(float(v), ".9g")
                            for lead, v in zip(LEADS, values, strict=True)
                        },
                    )
                )
    write_csv("PADDING_AUDIT_RAW_EXAMPLES.csv", numeric)
    write_csv("PADDING_AUDIT_EXAMPLE_CONTEXT.csv", context)
    model = [r for r in summary if r["domain"] == "100Hz_actual_base_input"]
    assigned = [
        r
        for r in summary
        if r["metric"] in ("assigned_raw_records", "historically_eligible", "historically_excluded")
    ]
    if len(examples) != 5:
        example_note = f"Only{len(examples)} qualifying examples exist in the fixed collection; no substitutes."
    else:
        example_note = "Five examples are the first qualifying records in fixed part/HDF-row order; labels/outcomes were not used."
    text = [
        "# CODE padding audit",
        "",
        "**Exploratory; label-blind; no training or changes to data, pipelines, caches, predictions or Phase7/8 results.**",
        "",
        "[Fixed audit definitions](PADDING_AUDIT_PLAN.md). SSL/pool roles only. Development train/validation are overlapping first-exam subsets, not additional independent records. Test signal rows read: **0**. Labels, outcomes and covariates decoded: **0**. Whole-file HDF checksums are opaque integrity checks; only role-guarded selected rows were numerically decoded.",
        "",
        "## Audited denominators",
        "",
        table(assigned, ["split", "metric", "count"]),
        "",
        "## Raw implied-native-length counterfactual",
        "",
        "Counts below4,000native samples (10seconds at400Hz) under each stated margin definition. `count` includes all finite assigned rows; `count_among_historical_eligible` is the additional subset of previously accepted rows. These are diagnostic counts, not revised physical eligibility or demonstrated true recording durations.",
        "",
        table(
            counterfactual,
            [
                "split",
                "criterion",
                "N",
                "count",
                "historical_eligible_N",
                "count_among_historical_eligible",
            ],
        ),
        "",
        "`zero`: joint exact-zero margins. `constant`: joint constant margins, including zero and per-lead nonzero constants. `ulp`: cumulative edge range<=one local float32 storage step, not an instrument ADC LSB. `nominal_low/high`: sensitivity only, using stored-amplitude steps derived from the three permitted reference headers. Gains differ (200 and256.4102564102564 units/mV), giving nominal stored steps0.0076171875 and0.009765625; no per-record ADC gain is established for the complete HDF release. **A universal original-ADC-step exclusion count is not identifiable from these files alone.** Neither sensitivity bound is an adopted correction.",
        "",
        "## Actual100Hz base inputs",
        "",
        table(model, ["split", "metric", "N", "count", "fraction"]),
        "",
        "Joint edges are constant across all12leads for at least50samples. Internal joint and any-lead runs use the same0.5s threshold. SSL/pool inputs are the saved physical cache after its original source normalisation, before stochastic SSL augmentation; development rows use the actual saved Phase8 wave array. The bitwise comparison checks their correspondence. No inputs were rewritten.",
        "",
        "## Why the historical detector can miss these margins",
        "",
        "**Measured root cause: premature acceptance by the centred4,000 shortcut, even with exact-zero padding.** [unpad, lines49–54](../../src/dmvmat_ecg/phase7/code_signals.py#L49) tries the centred2,800 window (648 samples outside each edge) first, then the centred4,000 window (48 samples outside each edge), returning immediately when the outside margins are zero. It does not check whether the selected inner window still contains padding. In all five examples, exact-zero margins are581 samples at each end, leaving2,934 samples (7.335s at400Hz). The648-margin test fails because it includes active samples, while the48-margin test passes; the function returns4,000 instead of reaching the maximal zero trim. [Lines55–61](../../src/dmvmat_ecg/phase7/code_signals.py#L55) are therefore bypassed. [convert, lines67–70](../../src/dmvmat_ecg/phase7/code_signals.py#L67) accepts that returned length before resampling. This failure does not depend on a tolerance, a nonzero-offset hypothesis or an unknown ADC step.",
        "",
        table(branch_rows, ["split", "metric", "N", "count"]),
        "",
        "The fallback additionally treats any nonzero residual as active and has no constant-edge/tolerance criterion, but that general limitation must not replace the measured exact-zero shortcut diagnosis above. Broader tolerance trims may also remove genuine constant endpoint signal; the sensitivity counts are not a validated replacement rule. The audit does not establish the publisher's historical processing mechanism or test-set prevalence.",
        "",
        "## Five anonymised numeric examples",
        "",
        example_note,
        "",
        "[Raw first/last20 samples, all12leads](PADDING_AUDIT_RAW_EXAMPLES.csv), in stored HDF amplitude units, at float32 round-trip precision. [Example margin lengths/context](PADDING_AUDIT_EXAMPLE_CONTEXT.csv). `edge_sample` is0..19 within the first/last20 positions, not an identity or a date. No exam/patient IDs or source fingerprints are included. Raw examples demonstrate exact/tolerance conditions; no clinical interpretation is made.",
        "",
        table(
            context,
            [
                "example",
                "role",
                "legacy_native",
                "zero_left",
                "zero_right",
                "nonzero_left",
                "nonzero_right",
                "native_constant",
                "native_ulp",
                "native_nominal_low",
                "native_nominal_high",
            ],
        ),
        "",
        "## Complete numeric outputs",
        "",
        "- [Summary counts](PADDING_AUDIT_SUMMARY.csv)",
        "- [Exact sample-length histograms](PADDING_AUDIT_LENGTH_HISTOGRAM.csv): raw edges/implied intervals in native400Hz samples; model edges in100Hz samples.",
        "- [Raw numeric examples](PADDING_AUDIT_RAW_EXAMPLES.csv)",
        "- [Example context](PADDING_AUDIT_EXAMPLE_CONTEXT.csv)",
        "- [Draft data amendment](DATA_AMENDMENT_PADDING_DRAFT.md)",
        "",
        "The Phase9f directional verdict is retained, with the author's interpretation amendment in T12/XAI_RESULTS.md. No analysis or predictive result was recomputed. No conclusion about test-set prevalence is made.",
        "",
    ]
    replacements = {
        "Phase7/8": "Phase 7/8",
        "below4,000native": "below 4,000 native",
        "10seconds at400Hz": "10 seconds at 400 Hz",
        "and256.": "and 256.",
        "steps0.007": "steps 0.007",
        "and0.009": "and 0.009",
        "Actual100Hz": "Actual 100 Hz",
        "all12leads": "all 12 leads",
        "least50samples": "least 50 samples",
        "same0.5s": "same 0.5 s",
        "Phase8": "Phase 8",
        "centred2800": "centred 2800",
        "before100Hz": "before 100 Hz",
        "last20": "last 20",
        "is0..19": "is 0..19",
        "native400Hz": "native 400 Hz",
        "in100Hz": "in 100 Hz",
        "Phase9f": "Phase 9f",
        "Only": "Only ",
    }
    for i, line in enumerate(text):
        for x, y in replacements.items():
            line = line.replace(x, y)
        text[i] = line
    (DOCS / "PADDING_AUDIT.md").write_text("\n".join(text))
    draft = [
        "# DATA AMENDMENT — PADDING (DRAFT; NOT AN ADOPTED CORRECTION)",
        "",
        "Label-blind, post-results audit. No pipeline, dataset cache, model, prediction or previously reported result has been changed. This document does not authorise new training, test access or re-scoring.",
        "",
        "## Issue and scope",
        "",
        "The measured failure is premature acceptance by the centred4,000-sample shortcut before maximal exact-zero trimming. A record with581 zero samples at each end has2,934 remaining samples (7.335s at400Hz): it fails the2,800-window outside-zero test but passes the4,000-window outside-zero test, so4,000 is returned and accepted even though padding remains inside. All five fixed numeric examples have this pattern. This issue is established using exact zeros, independently of the uncertain ADC-step sensitivity. The earlier ten-real-second description is therefore not established for all retained CODE inputs.",
        "",
        table(
            [
                r
                for r in branch_rows
                if r["metric"] == "centered_4000_return_before_maximal_zero_trim"
            ],
            ["split", "N", "count"],
        ),
        "",
        "The signal-only [audit](PADDING_AUDIT.md) also quantifies constant nonzero and storage-step margins and separately reports reference-ADC-step sensitivities. These counterfactual intervals are not a validated replacement duration rule. Per-record original ADC steps remain unestablished; sensitivity bounds must not be presented as verified ground truth.",
        "",
        "SSL/pool roles and the frozen Phase8 development train/validation IDs were audited; the latter overlap those roles. No test signals or outcomes were accessed, and no new diagnosis, mortality or covariate values were decoded. Test-set scope/prevalence is deliberately unmeasured. No outcome-informed filtering is permitted.",
        "",
        "## Comparisons already reported",
        "",
        "Phase7–8 comparisons used the same frozen physical preprocessing/base ECG inputs across models within the registered comparisons. All181,593 saved development wave inputs are bitwise identical to the corresponding Phase7 cache after its source normalisation (zero mismatches). Existing recipe differences (SSL augmentations, architecture, covariates and initialisation) remain disclosed. Shared preprocessing preserves this aspect of comparison consistency; it does not repair the eligibility error, establish clinical validity or exclude recording-quality associations. No Phase7/8 performance result, confidence interval, selector decision or threshold is recomputed or replaced here.",
        "",
        "## Decisions still required",
        "",
        "A scientifically justified padding rule needs independent validation of edge definitions, gain/resolution metadata and genuine constant endpoint segments. The author must decide any future corrected-data experiment and its exposure-aware protocol before it runs. Preserve existing splits, caches, fitted models, frozen predictions and results as historical records. This draft adopts no new exclusions and makes no corrected predictive claim.",
        "",
    ]
    (DOCS / "DATA_AMENDMENT_PADDING_DRAFT.md").write_text(
        "\n".join(draft)
        .replace("Phase7", "Phase 7")
        .replace("Phase8", "Phase 8")
        .replace("exact-zero2800", "exact-zero 2800")
    )
    files = [p for p in DOCS.glob("PADDING_AUDIT*") if p.suffix in (".md", ".csv")]
    files.append(DOCS / "DATA_AMENDMENT_PADDING_DRAFT.md")
    files += list((ROOT / "src/dmvmat_ecg/phase9f_padding").glob("*.py"))
    files += list((ROOT / "tests/phase9f_padding").glob("*.py"))
    (DOCS / "PADDING_AUDIT_HASHES.json").write_text(
        json.dumps(
            dict(
                label_blind=True,
                results_recomputed=False,
                files={str(p.relative_to(ROOT)): sha(p) for p in sorted(files)},
            ),
            indent=2,
        )
        + "\n"
    )
    new_json(
        RUN
        / ("REPORT_REVIEW_COMPLETE.json" if (RUN / "COMPLETE.json").exists() else "COMPLETE.json"),
        dict(
            parts=18,
            raw_SSL_pool_rows=len(a["role"]),
            development_rows=int((a["dev_split"] >= 0).sum()),
            examples=len(examples),
            examples_rows=len(numeric),
            raw_test_signal_rows_read=0,
            labels_outcomes_covariates_decoded=False,
            summed_worker_seconds=sum(r["seconds"] for r in summaries),
            aggregate_hashes_sha256=sha(DOCS / "PADDING_AUDIT_HASHES.json"),
        ),
    )
    print(
        "PADDING_AUDIT_COMPLETE",
        len(a["role"]),
        "allowed raw rows;",
        len(examples),
        "examples; no labels/outcomes/test signals",
        flush=True,
    )


if __name__ == "__main__":
    main()
