"""Exploratory Phase9c aggregate reporting; no test or training entry point."""

import csv
import json
import shutil
import time
import traceback
import xml.etree.ElementTree as ET

import numpy as np
import torch

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.data import SEEDS, prepare_checkpoint
from dmvmat_ecg.phase9.report import export
from dmvmat_ecg.phase9.statistics import MetricBootstrap
from dmvmat_ecg.phase9b.inputs import Fold9

from . import diagnosis, figures, prognosis
from .inputs import DOCS, OLD, RUN, Scope, master_authentication
from .statistics import SharedPatients


def corrected_earlier_report(text):
    """Preserve prior numbers; disclose the two interpretation/navigation edits."""
    text = text.replace(
        "[Lead-territory schematic](figures/heart_territory_maps.svg)",
        "Lead-territory schematic (withdrawn in Phase 9c; [replacement lead contrasts](figures/lead_importance_heatmap.svg))",
    )
    title, rest = text.split("\n", 1)
    note = (
        "> **Phase 9c interpretation correction — exploratory, specified after Phase 9/9b results:** "
        "raw QRS enrichment and earlier overlap-support flags do not establish class-specific clinical reasoning. "
        "Only sanity-supported, head-matched class-versus-NORM differences are considered for interpretation. "
        "See the [correction plan](PHASE9C_ANALYSIS_PLAN.md) and [four-method comparison](tables/T10_method_comparison_and_signed_IG.csv)."
    )
    return title + "\n\n" + note + "\n" + rest


def historical_gates():
    rows = list(csv.DictReader((DOCS / "tables/T4_sanity_and_faithfulness.csv").open()))
    old = {
        (r["label"], r["method"]): r["status"] == "PASS"
        for r in rows
        if r["model"] == "M5" and r["check"] == "overall_sanity_gate"
    }
    rows = list(csv.DictReader((DOCS / "tables/T8_lead_deletion_faithfulness.csv").open()))
    lead = {r["group"]: r["heart_map_status"] == "PASS" for r in rows}
    return old, lead


def archive_earlier_figures():
    out = RUN / "withdrawn_or_replaced"
    out.mkdir(exist_ok=True)
    receipt = []
    for name in ("heart_territory_maps.svg", "beat_averaged_saliency.svg"):
        source = DOCS / "figures" / name
        if not source.exists():
            raise FileNotFoundError("Earlier figure missing before disclosed correction")
        dest = out / name
        if dest.exists() and sha(dest) != sha(source):
            raise PermissionError("Existing figure archive preserved")
        if not dest.exists():
            shutil.copyfile(source, dest)
        receipt.append(dict(asset=name, sha256=sha(source), archive_sha256=sha(dest)))
    path = out / "ARCHIVE_RECEIPT.json"
    if not path.exists():
        new_json(path, dict(figures=receipt))
    report = DOCS / "XAI_RESULTS.md"
    archived_report = out / "XAI_RESULTS_BEFORE_PHASE9C.md"
    if not archived_report.exists():
        shutil.copyfile(report, archived_report)
    elif sha(report) != sha(archived_report):
        raise PermissionError("Earlier report archive preserved")


def main():
    if (RUN / "REPORT_COMPLETE.json").exists():
        raise FileExistsError("Completed report preserved; do not overwrite")
    scope = Scope()
    scope.install()
    torch.set_num_threads(4)
    entries = master_authentication(scope)
    for seed in SEEDS:
        if not (RUN / f"M5_{seed}/COMPLETE.json").exists():
            raise RuntimeError("Incomplete method-control roster")
    data = Fold9()
    receipts = {seed: json.loads((OLD / f"M5_{seed}/COMPLETE.json").read_text()) for seed in SEEDS}
    thresholds = [prepare_checkpoint(scope, "M5", seed)[1][("thresholds",)] for seed in SEEDS]
    baseline, tp = diagnosis.baseline_and_tp(data, receipts, thresholds)
    geometry = diagnosis.geometry(data, tp)
    with np.load(OLD / "clinical_diagnosis/segments.npz", allow_pickle=False) as a:
        masks = a["masks"]
    cache = [diagnosis.summary(seed, receipts[seed], masks, geometry) for seed in SEEDS]
    print("PHASE9C_SAVED_MAP_SUMMARIES_COMPLETE", flush=True)
    old_gates, lead_gates = historical_gates()
    t10, gates = diagnosis.method_checks(data, cache, MetricBootstrap(data), old_gates)
    bootstrap = SharedPatients(data.groups)
    t9, matrices = diagnosis.lead_table(data, tp, cache, bootstrap, lead_gates)
    coverage = list(csv.DictReader((DOCS / "tables/PHASE9B_BEAT_COVERAGE.csv").open()))
    beats, panels = diagnosis.beat_table(data, tp, cache, bootstrap, gates, geometry, coverage)
    t9 += beats
    t10 += diagnosis.segment_tables(data, tp, cache, bootstrap, gates)
    print("PHASE9C_DIAGNOSIS_AGGREGATES_COMPLETE", len(t9), len(t10), flush=True)
    t11 = prognosis.run(scope)
    prognosis_counts = json.loads((RUN / "PROGNOSIS_DESCRIPTIVE_FITS.json").read_text())
    print("PHASE9C_PROGNOSIS_DESCRIPTIONS_COMPLETE", len(t11), flush=True)
    # Preserve old artwork before replacing/removing it, after successful calculations.
    archive_earlier_figures()
    figures.lead_heatmap(matrices, lead_gates)
    figures.beats(panels, gates)
    figures.method_comparison(t10)
    for name in (
        "lead_importance_heatmap.svg",
        "beat_averaged_saliency.svg",
        "method_bias_comparison.svg",
    ):
        ET.parse(DOCS / "figures" / name)
    target = DOCS / "XAI_RESULTS.md"
    text = target.read_text()
    if "## Phase 9c" in text:
        raise FileExistsError("Existing Phase9c section preserved")
    if text.count("(figures/heart_territory_maps.svg)") != 1:
        raise ValueError("Unexpected historical heart-map references")
    text = corrected_earlier_report(text)
    section = [
        "## Phase 9c — explanation corrections",
        "",
        "**Exploratory, specified after Phase 9/9b results; validation only.**",
        "",
        "[Analysis plan](PHASE9C_ANALYSIS_PLAN.md). No neural training, fine-tuning, locked-test access or new prognosis inference. "
        "Existing M5/E2 arrays and all six checkpoint hashes were verified before use. New M5 gradients, SmoothGrad and perturbations use fold9 only.",
        "",
        "### Correction to earlier overlap interpretations",
        "",
        "QRS enrichment from IG/Grad-CAM is partly expected from known method bias and high-amplitude morphology. "
        "Earlier enrichment/support flags are overlap statistics and must not be treated as evidence of class-specific clinical reasoning. "
        "[Wagner et al.(2024)](https://arxiv.org/html/2305.17043v2) demonstrated limited temporal specificity and QRS preference "
        "for several methods in their experiments. This motivates controls; it does not quantify how much bias exists in our models. "
        "Only **same-output-head class-versus-NORM differences**, with relevant sanity support, are considered for interpretation. "
        "Differences remain associative and can reflect age, morphology, label or selection differences between cohorts.",
        "",
        "The heart schematic was withdrawn; T7 remains unchanged. Its exact SVG and the earlier beat figure are archived locally, gitignored. "
        "The replacement heatmap is not anatomical localisation. Lead II also feeds the temporal view; input IG propagates through all derived views. "
        "Signed share uses total absolute IG as denominator, never a cancelling signed sum.",
        "",
        "### T9 — lead and beat contrasts",
        "",
        export("T9_lead_and_beat_contrasts", t9),
        "",
        "Class and NORM controls use the **same output head**. NORM-minus-NORM is identically zero. "
        "The lead heatmap retains the Phase 9b lead-deletion warnings. T10 time-segment checks "
        "are different interventions and do not rescue failed lead-wise interpretation. "
        "CIs resample the shared patient universe, preserving overlap between cohorts and all seed pairings. "
        "Beat bands are pointwise95% intervals, not simultaneous bands. Positive-run rows list every contiguous "
        "10ms run with lower bound above zero, including failed-method warnings; these are not multiplicity-adjusted discoveries. "
        "Terminal-QRS tags use R=0 through the original mean QRS offset. Means inherit delineation uncertainty and native CAM resolution.",
        "",
        "### T10 — method-bias controls and signed IG",
        "",
        export("T10_method_comparison_and_signed_IG", t10),
        "",
        "Vanilla saliency is absolute input gradient; SmoothGrad is the absolute mean of25 signed gradients, "
        "sigma0.1 times within-record/lead signal SD, deterministic per-record seed99105. "
        "Parameter-randomisation and5/10/20% deletion/insertion checks match Phase9. Original failed methods are not rescued. "
        "Both perturbation directions are reported for comparability. All segment enrichments are compared to head-matched NORM controls. "
        "Signed IG rows separate positive and absolute negative mass and report net mass with baseline-relative and class-minus-NORM intervals. "
        "Negative IG is relative to the zero baseline; it is not proof of a causal protective feature. "
        "The sanity checks assess absolute map patterns, not independent sign fidelity.",
        "",
        "### T11 — prognosis labels and heart-rate-adjusted descriptions",
        "",
        export("T11_prognosis_labels_and_HR_adjustment", t11),
        "",
        f"The classical Cox comparisons share {prognosis_counts['complete_case_N']} validation patients; "
        f"{prognosis_counts['missing_HR']} sampled patients have unavailable heart rate and are excluded from all Cox arms.",
        "",
        "The cohort is the unchanged case-enriched5,326-patient Phase9 validation sample. ST means **sinus tachycardia**, not ST/T abnormality. "
        "Only the six requested diagnosis cells were decoded after validation ID/patient and SSL/pool role authentication. "
        "Raw death/timey and all unselected/test diagnoses were skipped. Labels are publisher annotations, not adjudications. "
        "Associations are partial Spearman, adjusted for age and sex. Classical unpenalised Cox coefficients were refitted on the common "
        "validation complete cases: age+sex; +HR; +existing E2 log-risk. These C-indices are **apparent validation-refit descriptions**, "
        "not independently evaluated performance. Bootstrap intervals condition on fitted coefficients and do not correct fitting optimism. "
        "The neural encoders and E2 scores were unchanged. E2 already includes age and sex; "
        "the apparent increment cannot be uniquely assigned to ECG morphology or interpreted causally.",
        "",
        "### Corrected figures",
        "",
        "- [Signed and absolute IG lead contrasts](figures/lead_importance_heatmap.svg).",
        "- [Beat averages with class-minus-NORM bands](figures/beat_averaged_saliency.svg).",
        "- [Four-method segment contrasts](figures/method_bias_comparison.svg).",
        "",
        "All results, including null, negative, undefined and failed-sanity outcomes, are retained. "
        "Multiple labels share patients; repeated seeds are not independent cohorts. No anatomical or causal claim, test confirmation, "
        "or clinical deployment claim follows from these exploratory explanations.",
        "",
    ]
    target.write_text(text.rstrip() + "\n\n" + "\n".join(section))
    (DOCS / "figures/heart_territory_maps.svg").unlink()
    # Recheck original private artifacts; never edit their receipts.
    for entry in entries:
        for name, expected in entry["files"].items():
            if sha(OLD / f"{entry['model']}_{entry['seed']}" / name) != expected:
                raise PermissionError("Original artifact changed")
    new_json(
        RUN / "REPORT_COMPLETE.json",
        dict(
            recorded_array_hashes=sum(e["recorded_arrays"] for e in entries),
            checkpoints=6,
            fold9_N=data.n,
            fold9_patients=len(np.unique(data.groups)),
            T9_rows=len(t9),
            T10_rows=len(t10),
            T11_rows=len(t11),
            no_test_access=True,
            neural_training=False,
            protected_input_opens=sorted(scope.access),
        ),
    )
    print("PHASE9C_REPORT_COMPLETE", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        RUN.mkdir(exist_ok=True, parents=True)
        (RUN / f"FAILURE_{time.time_ns()}.txt").write_text(traceback.format_exc())
        raise
