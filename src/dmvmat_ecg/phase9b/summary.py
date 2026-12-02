"""Readable findings from the exported aggregate tables, without clinical reads."""

import csv

from .inputs import DOCS


def main():
    t7 = list(csv.DictReader((DOCS / "tables/T7_lead_territory_shares.csv").open()))
    t8 = list(csv.DictReader((DOCS / "tables/T8_lead_deletion_faithfulness.csv").open()))
    marker = "### Phase 9b findings at a glance"
    target = DOCS / "XAI_RESULTS.md"
    text = target.read_text()
    if marker in text:
        return
    if "## Phase 9b (exploratory)" not in text:
        raise ValueError("No completed Phase9b section")

    def formatted(row, value="advantage_over_random"):
        return f"{float(row[value]):+.4f} [{float(row['CI95_low']):+.4f}, {float(row['CI95_high']):+.4f}]"

    lines = [
        marker,
        "",
        "**Exploratory, specified after Phase 9 results; validation only.**",
        "",
        "Each sample below is the union of seed-specific true positives. Patients can "
        "appear in multiple diagnostic classes. Shares give equal weight to patients; "
        "AUROC still uses all 2,146 ECGs from 1,917 patients.",
        "",
        "| Group | TP ECGs | TP patients |",
        "|---|---:|---:|",
    ]
    lines += [
        f"| {r['group']} | {r['N_TP_records']} | {r['N_patients']} |"
        for r in t7
        if r["kind"] == "lead" and r["feature"] == "I" and r["adjustment"] == "raw"
    ]
    lines += [
        "",
        "Positive deletion advantages mean that deleting the top IG leads changes "
        "the corresponding metric more than deleting random leads. The gate requires "
        "both lower confidence bounds above zero.",
        "",
        "| Class | TP probability-drop advantage [95% CI] | Full-fold AUROC-drop advantage [95% CI] | Lead faithfulness |",
        "|---|---|---|---|",
    ]
    failures = []
    for label in ("NORM", "MI", "STTC", "CD", "HYP"):
        probability = next(
            r for r in t8 if r["group"] == label and r["metric"] == "true_positive_probability_drop"
        )
        auc = next(r for r in t8 if r["group"] == label and r["metric"] == "full_fold9_AUROC_drop")
        lines.append(
            f"| {label} | {formatted(probability)} | {formatted(auc)} | {auc['heart_map_status']} |"
        )
        if probability["heart_map_status"] != "PASS":
            failures.append(
                f"For {label}, the mean probability drop after top-lead deletion was "
                f"{float(probability['top_drop']):+.4f}, versus {float(probability['random_drop']):+.4f} "
                "after random deletion. A negative drop means probability increased. "
                "The positive AUROC-drop advantage does not override the failed "
                "probability criterion; corresponding heart maps must not be interpreted."
            )
    for failure in failures:
        lines += ["", failure, ""]
    lines += [
        "| Expectation group | Raw directional evidence | Adjusted directional evidence | Interpretation status (raw / adjusted) |",
        "|---|---|---|---|",
    ]
    for group in ("IMI_only", "AMI_ASMI_only", "CD", "HYP"):
        raw = next(
            r
            for r in t7
            if r["group"] == group
            and r["adjustment"] == "raw"
            and r["kind"] == "expectation_contrast"
        )
        adj = next(
            r
            for r in t7
            if r["group"] == group
            and r["adjustment"] == "amplitude_adjusted"
            and r["kind"] == "expectation_contrast"
        )
        lines.append(
            f"| {group} | {raw['directional_evidence']} | {adj['directional_evidence']} | {raw['expectation_status']} / {adj['expectation_status']} |"
        )
    lines += [
        "",
        "The deletion check ranks raw IG. Amplitude-adjusted shares are descriptive "
        "rescalings and their rankings were not separately deletion-tested. Support is "
        "pointwise exploratory evidence, not anatomical or causal validation. "
        "All ten expectation-contrast rows, including both HYP components, remain in T7.",
        "",
        "Beat plots include every complete window under the fixed rule. Pooled "
        "NeuroKit mean boundaries can overlap, and are not clinically adjudicated. "
        "No boundary was moved to improve visual alignment. MI view-CAM remains "
        "labelled failed sanity, independently of the new lead-IG faithfulness result.",
        "",
    ]
    target.write_text(text.rstrip() + "\n\n" + "\n".join(lines))
    print("PHASE9B_AGGREGATE_TEXT_SUMMARY_COMPLETE", flush=True)


if __name__ == "__main__":
    main()
