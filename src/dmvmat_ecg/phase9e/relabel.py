"""Label-only artwork refresh: no new outcomes, selection, inference or attribution."""

import csv
import json
import re
import subprocess
import xml.etree.ElementTree as ET

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.data import prepare_checkpoint

from .figures import render
from .inputs import DOCS, GROUPS, OLD, PROG, ROOT, RUN, Scope, saved_logits


def observed_rate(rows):
    """Crude known-status proportion, not a Kaplan–Meier estimate."""
    if {r["split"] for r in rows} != {"train", "validation"} or len(rows) != 2:
        raise ValueError("Published development train/validation rows required")
    deaths = sum(int(r["events_by_3y"]) for r in rows)
    known = sum(int(r["known_3y"]) for r in rows)
    censored = sum(int(r["censored_before_3y"]) for r in rows)
    if not 0 <= deaths <= known or known == 0 or known + censored != sum(int(r["N"]) for r in rows):
        raise ValueError("Published development counts do not reconcile")
    return dict(deaths=deaths, known=known, censored=censored, percent=100 * deaths / known)


def tertile_context(logrisk, probabilities):
    """Show saved probability quantiles only if original rank membership is identical."""
    logrisk, probabilities = np.asarray(logrisk), np.asarray(probabilities)
    if (
        logrisk.shape != probabilities.shape
        or not np.isfinite(logrisk).all()
        or not np.isfinite(probabilities).all()
        or np.any((probabilities < 0) | (probabilities > 1))
    ):
        raise ValueError("Aligned finite saved predictions required")
    low_eta, high_eta = np.quantile(logrisk, [1 / 3, 2 / 3])
    low, high = np.quantile(probabilities, [1 / 3, 2 / 3])
    if not np.array_equal(logrisk <= low_eta, probabilities <= low) or not np.array_equal(
        logrisk >= high_eta, probabilities >= high
    ):
        raise PermissionError(
            "Probability cutoffs change original tertile membership; do not relabel"
        )
    return dict(
        lower_cutoff=float(low),
        upper_cutoff=float(high),
        original_lower_logrisk=float(low_eta),
        original_upper_logrisk=float(high_eta),
        membership_unchanged=True,
    )


def load_saved_illustrations(scope):
    """Reuse existing case bindings and title outcomes; never reopen an outcome file."""
    prior = json.loads((RUN / "INPUT_VERIFICATION.json").read_text())
    cp, _ = prepare_checkpoint(scope, "M5", 101)
    if sha(cp) != prior["M5_checkpoint_sha256"]:
        raise PermissionError("Original selection checkpoint differs")
    risk, receipt, cp, _ = saved_logits("E2", scope)
    if sha(cp) != prior["E2_checkpoint_sha256"]:
        raise PermissionError("Original E2 checkpoint differs")
    selection_path = OLD / "SAMPLING.json"
    if sha(selection_path) != prior["selection_sha256"]:
        raise PermissionError("Original sample binding differs")
    selection = json.loads(selection_path.read_text())["selected"]
    if len(selection) != 5326:
        raise PermissionError("Original selected validation sample differs")
    pred = PROG / "fits/M4_E2_P-patient_101.npz"
    if sha(pred) != prior["validation_predictions_sha256"]:
        raise PermissionError("Saved validation probabilities changed")
    with np.load(pred, allow_pickle=False) as a:
        indices, risk3 = a["validation_indices"], a["risk3"]
    if (
        indices.shape != (36294,)
        or risk3.shape != indices.shape
        or len(set(indices.tolist())) != 36294
    ):
        raise PermissionError("Original validation prediction shape/order differs")
    lookup = {int(value): i for i, value in enumerate(indices)}
    if not all(r["index"] in lookup for r in selection):
        raise PermissionError("Original selected row outside saved validation")
    selected_probabilities = risk3[[lookup[r["index"]] for r in selection]]
    cutoffs = tertile_context(risk[:, 0], selected_probabilities)
    path = ROOT / "docs/phase8/tables/development_followup.csv"
    committed = subprocess.check_output(
        ["git", "show", "HEAD:docs/phase8/tables/development_followup.csv"], cwd=ROOT
    )
    if path.read_bytes() != committed:
        raise PermissionError("Published development summary changed")
    rate = observed_rate(list(csv.DictReader(path.open())))
    ready = json.loads((PROG / "FEATURES_READY.json").read_text())
    arrays = {}
    for name in ("wave", "spectrum"):
        p = PROG / f"features/{name}.npy"
        if (
            ready["files"][name + ".npy"] != prior["feature_hashes"][name + ".npy"]
            or sha(p) != prior["feature_hashes"][name + ".npy"]
        ):
            raise PermissionError("Original display input changed")
        arrays[name] = np.load(p, mmap_mode="r", allow_pickle=False)
    clinical = OLD / "clinical_prognosis/segments.npz"
    if sha(clinical) != prior["clinical_sha256"]:
        raise PermissionError("Original HR cache changed")
    with np.load(clinical, allow_pickle=False) as a:
        hr = a["measures"][:, 0]
    cases = []
    archived = json.loads((RUN / "before_label_fix/ARCHIVE_HASHES.json").read_text())
    for binding in prior["selections"]:
        group, i, index = binding["group"], binding["selected_row"], binding["global_index"]
        if group not in GROUPS or selection[i]["index"] != index:
            raise PermissionError("Fixed case identity changed")
        old_case = OLD / f"case_figures/prognosis_{group}_1.svg"
        if sha(old_case) != binding["original_case_sha256"]:
            raise PermissionError("Original case artwork binding differs")
        old_title = RUN / f"before_label_fix/prognosis_{group}_1_triptych.svg"
        if (
            sha(old_title)
            != archived[f"docs/phase9/figures/triptych/prognosis_{group}_1_triptych.svg"]
        ):
            raise PermissionError("Archived case title hash changed")
        text = " ".join(ET.parse(old_title).getroot().itertext())
        outcome = re.findall(
            r"outcome: (died within 3 y|alive at 3 y|censored before 3 y; 3-y status unknown)", text
        )
        if len(outcome) != 1:
            raise PermissionError(
                "Prior case outcome title missing/ambiguous; do not read outcomes"
            )
        begin = i // 16 * 16
        with np.load(OLD / f"E2_101/batch_{begin:06d}.npz", allow_pickle=False) as a:
            time_cam = a["cam"][i - begin, 0, 2, :400].copy()
            frequency_cam = a["frequency"][i - begin, 0].copy()
        if group == "high_risk_death" and np.any(time_cam != 0):
            raise PermissionError("Original null time map changed")
        wave = np.array(arrays["wave"][index], copy=True)
        physical = wave * ready["normalization"]["std"] + ready["normalization"]["mean"]
        p = float(risk3[lookup[index]])
        if (
            group == "low_risk_survivor"
            and p > cutoffs["lower_cutoff"]
            or group != "low_risk_survivor"
            and p < cutoffs["upper_cutoff"]
        ):
            raise PermissionError("Fixed illustrated case outside its original tertile")
        cases.append(
            dict(
                group=group,
                risk3=p,
                outcome=outcome[0],
                wave=physical[10, :400],
                time_cam=time_cam,
                spectrum=np.array(arrays["spectrum"][index], copy=True).mean(0),
                frequency_cam=frequency_cam,
                hr_frequency=float(hr[i]) / 60,
                frequency_randomisation_supported=False,
                development_rate=rate["percent"],
                **cutoffs,
            )
        )
    reference = next(c["risk3"] for c in cases if c["group"] == "low_risk_survivor")
    if reference <= 0:
        raise ValueError("Zero reference probability; cannot print finite predicted-risk ratio")
    for case in cases:
        case["risk_ratio"] = case["risk3"] / reference
    new_json(
        RUN / "LABEL_FIX_INPUTS.json",
        dict(
            cutoffs=cutoffs,
            observed_development=rate,
            reference_prediction=reference,
            original_input_receipt_sha256=sha(RUN / "INPUT_VERIFICATION.json"),
            verified_E2_arrays=len(receipt["files"]),
            no_new_outcome_access=True,
            no_model_forward=True,
        ),
    )
    return cases, cutoffs, rate


def main():
    scope = Scope()
    scope.install()
    cases, cutoffs, rate = load_saved_illustrations(scope)
    files = render(cases, DOCS / "figures/triptych")
    report = DOCS / "XAI_RESULTS.md"
    prefix, text = report.read_text().split("## Phase 9e (illustrative prognosis figures)", 1)
    upper = f"Top third of predicted risk (≥ {cutoffs['upper_cutoff']:.6f})"
    lower = f"Bottom third (≤ {cutoffs['lower_cutoff']:.6f})"
    text = text.replace(
        "high-risk death, low-risk survivor and high-risk normal ECG",
        f"{upper} death case, {lower} survivor case and {upper} normal-ECG case",
    )
    text = text.replace(
        "High/low groups refer to original log-risk tertiles, not a newly chosen mortality-probability cutoff.",
        "The tertiles come from the death-enriched validation sample: all 1,326 validation deaths plus 4,000 sampled survivors. The displayed cut-offs are saved 3-year probability quantiles; their memberships were checked to be identical to the original saved log-risk tertiles. These relative ranks are not clinical risk categories.",
    )
    text = text.replace(
        "The fixed high-risk-death case has an identically zero V4–V6-view CAM over the displayed first four seconds. Its blue time strip is retained as a null map, not treated as missing output and not replaced with a more visually striking case.",
        "Time-domain Grad-CAM is zero (no positive evidence in the V4–V6 view); kept under the fixed selection rule. This describes the displayed first four seconds of the fixed death case.",
    )
    for old, new in (
        ("- high risk death:", f"- {upper}, death case:"),
        ("- low risk survivor:", f"- {lower}, survivor case:"),
        ("- high risk normal ECG:", f"- {upper}, normal ECG:"),
    ):
        text = text.replace(old, new)
    context = [
        "### Phase 9e label correction",
        "",
        f"Observed 3-year mortality in Phase 8 development data is **{rate['percent']:.2f}%**: {rate['deaths']:,}/{rate['known']:,} participants with known 3-year status across the published development train and validation cohorts. The {rate['censored']:,} participants censored before 3 years are excluded from this descriptive denominator. This is a crude known-status proportion, not a censoring-adjusted Kaplan–Meier estimate or a population baseline. Source: [published development follow-up counts](../phase8/tables/development_followup.csv).",
        "",
        "Each footer's risk ratio is the illustrated case's saved predicted 3-year risk divided by the bottom-third case's saved predicted risk; it is not an observed cohort relative risk. Cut-offs and displayed probabilities are rounded. Historical filenames retain the original group names to preserve links; no cases, signals, maps or predictions were changed.",
        "",
        "| Fixed case | Predicted risk ratio vs bottom-third case shown |",
        "|---|---:|",
    ]
    for case in cases:
        label = (
            lower + ", survivor"
            if case["group"] == "low_risk_survivor"
            else upper + (", normal ECG" if case["group"] == "high_risk_normal_ECG" else ", death")
        )
        context.append(f"| {label} | {case['risk_ratio']:.2f}× |")
    report.write_text(
        prefix
        + "## Phase 9e (illustrative prognosis figures)"
        + text.rstrip()
        + "\n\n"
        + "\n".join(context)
        + "\n"
    )
    new_json(
        RUN / "LABEL_FIX_COMPLETE.json",
        dict(
            figures={str(p.relative_to(ROOT)): sha(p) for p in files},
            no_new_outcome_access=True,
            no_model_forward=True,
            protected_input_opens=sorted(scope.access),
        ),
    )
    print("LABEL_FIX_COMPLETE", cutoffs, rate, flush=True)
    for case in cases:
        print(case["group"], "predicted-risk ratio", f"{case['risk_ratio']:.6f}", flush=True)


if __name__ == "__main__":
    main()
