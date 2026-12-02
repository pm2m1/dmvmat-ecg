"""Aggregate-only secondary tables; preserve all historical results."""

import math

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase7.tables import export
from dmvmat_ecg.phase8.bootstrap import interval

from .inputs import COMMIT, DOCS, PREDICTION_SHA, ROOT, RUN
from .metrics import PRIMARY, verdict


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    if isinstance(value, (float, np.floating)):
        return float(value) if math.isfinite(value) else None
    if isinstance(value, np.integer):
        return int(value)
    return value


def report(
    inputs,
    manifest,
    flag_sha,
    event,
    durations,
    predictions,
    padded,
    stats,
    point,
    samples,
    contrasts,
    validation,
):
    groups = {"padded": padded, "unpadded": ~padded}
    subgroup_rows, metric_rows, contrast_rows = [], [], []
    unit = np.ones(len(event))
    for group, use in groups.items():
        known = use & (event | (durations >= 3))
        positives = known & event & (durations <= 3)
        subgroup_rows.append(
            dict(
                group=group,
                survival_N=int(use.sum()),
                observed_deaths=int(event[use].sum()),
                known_3y_N=int(known.sum()),
                deaths_by_3y=int(positives.sum()),
                negative_3y=int(known.sum() - positives.sum()),
                censored_before_3y=int((use & ~known).sum()),
            )
        )
        seed_metrics = stats[group].by_seed(unit)
        for model, values in seed_metrics.items():
            for j, item in enumerate(predictions[model]):
                ix, hi, _, _ = stats[group].functions[model][j]
                # Explicit B0 aliases refer to one fit; no seed variance is claimed.
                aliases = (101, 202, 303) if model == "B0" else (item["seed"],)
                for seed in aliases:
                    metric_rows.append(
                        dict(
                            group=group,
                            model=model,
                            seed=seed,
                            survival_N=len(ix),
                            known_3y_N=len(hi),
                            Harrell_C=values[j, 0],
                            AUROC_3y=values[j, 1],
                            AP_3y=values[j, 2],
                        )
                    )
            ix, hi, _, _ = stats[group].functions[model][0]
            row = dict(
                group=group,
                model=model,
                seed="mean over seeds" if len(values) > 1 else "deterministic summary",
                survival_N=len(ix),
                known_3y_N=len(hi),
                Harrell_C=point[group][model][0],
                AUROC_3y=point[group][model][1],
                AP_3y=point[group][model][2],
            )
            for j, name in enumerate(("C", "AUROC3", "AP3")):
                ci = interval(samples[group][model][:, j])
                row[f"{name}_valid"] = ci["valid"]
                row[f"{name}_lower95"] = None if ci["CI95"] is None else ci["CI95"][0]
                row[f"{name}_upper95"] = None if ci["CI95"] is None else ci["CI95"][1]
            metric_rows.append(row)
    if sum(row["survival_N"] for row in subgroup_rows) != len(event):
        raise ArithmeticError("Padding subgroups do not partition the original cohort")
    for group, results in contrasts.items():
        for name, ci in results.items():
            left, right = PRIMARY[name]
            interpretation = (
                "descriptive interaction"
                if group == "padded_minus_unpadded"
                else "post-hoc secondary; no new confirmatory claim"
            )
            if group == "unpadded" and name == "P1":
                interpretation = verdict(contrasts)
            contrast_rows.append(
                dict(
                    group=group,
                    contrast=name,
                    left=left,
                    right=right,
                    difference=ci["point"],
                    lower95=None if ci["CI95"] is None else ci["CI95"][0],
                    upper95=None if ci["CI95"] is None else ci["CI95"][1],
                    lower9875=None if ci["CI9875"] is None else ci["CI9875"][0],
                    upper9875=None if ci["CI9875"] is None else ci["CI9875"][1],
                    valid=ci["valid"],
                    requested=ci["requested"],
                    interpretation=interpretation,
                )
            )
    columns = [
        "group",
        "model",
        "seed",
        "survival_N",
        "known_3y_N",
        "Harrell_C",
        "AUROC_3y",
        "AP_3y",
    ]
    columns += [
        f"{metric}_{suffix}"
        for metric in ("C", "AUROC3", "AP3")
        for suffix in ("lower95", "upper95", "valid")
    ]
    tables = [
        (
            "padding_sensitivity_subgroups",
            subgroup_rows,
            list(subgroup_rows[0]),
            "Fixed Phase 8 first-exam cohort partition and 3-year censoring denominators.",
        ),
        (
            "padding_sensitivity_arm_metrics",
            metric_rows,
            columns,
            "Sealed-score subgroup metrics per seed and seed means; descriptive 95% patient-bootstrap intervals.",
        ),
        (
            "padding_sensitivity_contrasts",
            contrast_rows,
            list(contrast_rows[0]),
            "Original P1-P4 within subgroups and padded-minus-unpadded interactions; 95% and 98.75% intervals.",
        ),
        (
            "padding_sensitivity_validation_frequency",
            validation,
            [
                "group",
                "seed",
                "N",
                "deaths",
                "baseline_C",
                "frequency_ablated_C",
                "delta_C",
                "lower95",
                "upper95",
                "valid",
            ],
            "VALIDATION ONLY: original death-enriched sample, saved E2 frequency-embedding ablation; 95% paired intervals.",
        ),
    ]
    text = "# Phase 8-S — padding sensitivity results\n\n"
    text += (
        "**Post-hoc secondary analysis, specified after the padding audit and after the Phase 8 primary results were known.** "
        "The CODE cohort is previously exposed for diagnosis and mortality. This is one new secondary scoring operation, not a pristine confirmatory evaluation.\n\n"
    )
    text += (
        f"Protocol commit: `{COMMIT}`. Original prediction-manifest SHA-256: `{PREDICTION_SHA}`. "
    )
    text += f"Signal-only flag-manifest SHA-256: `{flag_sha}`. The manifest was printed before any outcome-bearing file was opened or hashed. "
    text += (
        "All 14 frozen prediction hashes, original exam/patient order, 18 raw-HDF input hashes and the padding-audit bindings were verified. "
        "No training, forward pass, new prediction, changed threshold, recalibration, cohort replacement or input correction.\n\n"
    )
    text += "## Fixed decision\n\n"
    text += f"**{verdict(contrasts)}**: this uses P1's unpadded **98.75% adjusted** lower bound, fixed before subgroup computation. "
    ci = contrasts["unpadded"]["P1"]
    text += f"P1 difference = {ci['point']:.9f}; 95% CI {ci['CI95']}; 98.75% CI {ci['CI9875']}. "
    text += "This decision does not establish a causal role for padding or global multiplicity control over all subgroup rows.\n\n"
    text += "## Methods and integrity\n\n"
    text += (
        "Padded means maximal joint all-12-lead exact-zero raw edge trimming leaves fewer than 4,000 samples at 400 Hz; unpadded otherwise. "
        "Flags were generated for every original sealed exam before opening the unchanged first-exam cohort. "
        "Raw signals were used only for flags; no diagnosis or outcome informed grouping. "
        "Saved audit metrics supplied identically defined validation flags. One exam per patient, original exclusions retained.\n\n"
        "10,000 full-cohort paired patient-bootstrap replicates, seed 98211; identical patient multiplicities across arms, seeds, both subgroups and interactions. "
        "Means are seed-wise metrics, not metrics of averaged risks; no seed resampling. Fewer than 9,500 valid replicates means unresolved, with no redrawing. "
        "B0's three seed references alias one deterministic fit. The external age-gap model is descriptive, externally trained and may overlap patients; its original availability mask is retained.\n\n"
        "Three-year AUROC/AP use sealed probabilities and ordinary known status: event by 3 years positive, event after 3 years or censoring at/after 3 years negative; earlier censoring excluded and counted. "
        "They are not IPCW dynamic AUROC. Undefined metrics and interval cells are N/A. Per-seed interval cells are N/A because the registered intervals target seed means.\n\n"
    )
    for name, rows, cols, caption in tables:
        text += "## " + caption + "\n\n"
        text += export(DOCS, name, clean(rows), cols, caption) + "\n\n"
    text += (
        "## Validation XAI interpretation\n\n"
        "The 5,326-patient sample comprises all 1,326 validation deaths plus 4,000 survivors; it is not representative of mortality prevalence. "
        "Frequency ablation replaces the 64-dimensional encoder embedding with its original training mean. Positive delta_C means the saved ablation reduced C. "
        "Only existing authenticated baseline and ablation log-risk arrays were read; no new ablation or attribution runs. "
        "These are apparent validation associations, conditional on the existing fits and enriched sample.\n\n"
        "## Limitations\n\n"
        "Groups can differ in case mix, follow-up, censoring and recording conditions. The interaction is descriptive and a null interval does not prove equivalence. "
        "The 98.75% interval level retains the original four-contrast adjustment within each displayed family, without claiming simultaneous control across all groups, interactions or prior analyses. "
        "All original models used identical original inputs; this analysis does not estimate corrected-input or retrained performance. "
        "A robust ECG-versus-covariates contrast does not by itself rule out recording-quality associations. Original Phase 8 primary results remain unchanged.\n"
    )
    with (DOCS / "PADDING_SENSITIVITY_RESULTS.md").open("x") as f:
        f.write(text)
    amendment = ROOT / "docs/phase7/DATA_AMENDMENT_PADDING.md"
    with amendment.open("x") as f:
        f.write(
            "# CODE padding data amendment — disclosed, no historical recomputation\n\n"
            "The [label-blind audit](PADDING_AUDIT.md) found that the centred-length shortcut could retain raw joint-zero margins inside a nominal 4,000-sample window. "
            "The maximal joint exact-zero rule can therefore identify original model inputs with less than ten seconds of observed native signal. "
            "The original [draft](DATA_AMENDMENT_PADDING_DRAFT.md), audit, preprocessing, caches, models and Phase 7-8 primary results are preserved unchanged. "
            "No corrected signals, models or predictions are substituted.\n\n"
            "Phase 7-8 comparisons used identical original inputs across the compared models. "
            "The scope includes the audited SSL/pool/development data and the now-authorized Phase 8 test signal flags; no other locked test signals were opened for this sensitivity.\n\n"
            f"The author committed the post-hoc secondary protocol at `{COMMIT}` after the padding audit and known mortality results. "
            f"The sealed flag-manifest hash is `{flag_sha}`; the original prediction-manifest hash is `{PREDICTION_SHA}`.\n\n"
            f"Fixed secondary verdict: **{verdict(contrasts)}**. Unpadded P1 difference {ci['point']:.9f}, "
            f"95% CI {ci['CI95']}, adjusted 98.75% CI {ci['CI9875']}. "
            "All P1-P4 subgroup estimates, descriptive interactions and saved validation frequency-ablation results, including null findings, are in "
            "[PADDING_SENSITIVITY_RESULTS.md](../phase8/PADDING_SENSITIVITY_RESULTS.md). "
            "This is subgroup scoring of unchanged sealed predictions, not a rerun or revision of the historical primary evaluation. "
            "It does not identify a causal padding effect or establish how retraining on corrected data would perform.\n"
        )
    public = {
        str(p.relative_to(ROOT)): sha(p)
        for p in (DOCS / "PADDING_SENSITIVITY_RESULTS.md", amendment)
    }
    for name, *_ in tables:
        for folder, ext in (("tables", "csv"), ("tables_latex", "tex")):
            p = DOCS / folder / f"{name}.{ext}"
            public[str(p.relative_to(ROOT))] = sha(p)
    public.update(manifest["as_run_code_sha256"])
    new_json(
        DOCS / "PADDING_SENSITIVITY_HASHES.json",
        dict(
            schema="phase8s-public-code-and-aggregate-hashes-v1",
            protocol_commit=COMMIT,
            flag_manifest_sha256=flag_sha,
            original_prediction_manifest_sha256=PREDICTION_SHA,
            files=public,
        ),
    )
    new_json(
        RUN / "AGGREGATE_RESULTS.json",
        clean(
            dict(
                subgroup=subgroup_rows,
                metric=metric_rows,
                contrasts=contrast_rows,
                validation=validation,
                verdict=verdict(contrasts),
            )
        ),
    )
