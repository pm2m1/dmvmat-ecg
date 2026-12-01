"""Generate development-only aggregate tables, KM curves, and the fixed gate."""

import json
from collections import defaultdict
from fractions import Fraction

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase7.tables import export

from .bootstrap import WeightedAUC, interval, patient_intervals
from .data import Development
from .models import CONDITIONS
from .safety import CODE, DOCS, RUN, SEEDS, dependencies
from .survival import censor_model, evaluate, ipcw_weights, structured
from .train import train_indices

SURVIVAL = ("Harrell_C", "Uno_C", "time_AUROC_1y", "time_AUROC_3y", "IBS", "calibration_slope_3y")
BINARY = (
    "accuracy",
    "precision",
    "sensitivity",
    "specificity",
    "F1",
    "balanced_accuracy",
    "NPV",
    "AUROC",
    "AP",
)
COUNT_COLS = [
    "model",
    "seed",
    "subgroup",
    "threshold",
    "TP",
    "TN",
    "FP",
    "FN",
    "N",
    "censored_before_3y",
]
METRIC_COLS = ["model", "seed", "subgroup", "survival_N", *SURVIVAL, *BINARY]


def read_fits():
    out = {}
    for arch, mode, init in CONDITIONS:
        for seed in SEEDS:
            name = f"{arch}_{mode}_{init}_{seed}"
            receipt = RUN / "fits" / f"{name}.json"
            r = json.loads(receipt.read_text())
            cp, pred = receipt.with_suffix(".pt"), receipt.with_suffix(".npz")
            if (
                r["status"] != "COMPLETE"
                or sha(cp) != r["checkpoint_sha256"]
                or sha(pred) != r["predictions_sha256"]
            ):
                raise PermissionError("Incomplete or changed prognosis fit")
            with np.load(pred, allow_pickle=False) as a:
                p = {k: a[k].copy() for k in a.files}
            out[name] = (r, p)
    return out


def mean(values):
    return float(np.mean(values)) if all(x is not None and np.isfinite(x) for x in values) else None


def model_name(arch, mode, init):
    return f"{arch} {mode} {init}"


def mean_counts(rows):
    """Fractional cell means are descriptive means, never a pooled matrix."""
    ns = {r["N"] for r in rows}
    if len(ns) != 1:
        raise ValueError("Cannot average different cohort denominators")
    result = dict(rows[0])
    result["seed"] = "mean over seeds" if len(rows) > 1 else "deterministic"
    result["threshold"] = "per-fit validation thresholds"
    for k in ("TP", "TN", "FP", "FN"):
        result[k] = sum(Fraction(r[k]) for r in rows) / len(rows)
    if sum(result[k] for k in ("TP", "TN", "FP", "FN")) != result["N"]:
        raise AssertionError("Fractional mean counts must sum to N")
    return result


def dynamic_auc_interval(train, event, time, etas, draws=10000, seed=98211):
    """Patient bootstrap of IPCW dynamic3year AUC; censor model fixed on training."""
    cases, controls, ipcw = ipcw_weights(censor_model(train), event, time, 3)
    use = cases | controls
    functions = [WeightedAUC(cases[use], eta[use]) for eta in etas]
    rng = np.random.default_rng(seed)
    values = []
    n = len(time)
    for _ in range(draws):
        w = rng.multinomial(n, np.full(n, 1 / n)).astype(float)
        values.append(np.mean([f((w * ipcw)[use]) for f in functions]))
    return interval(values)


def data_report(cohort, bench, horizons):
    rows = []
    assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
    for role in ("ssl", "pool"):
        s = cohort["partition_summary"][role]
        rows.append(
            dict(
                partition=role,
                assigned_patients=len(assignment["patients"][role]),
                eligible_first_exams=s["N"],
                excluded=len(assignment["patients"][role]) - s["N"],
                deaths=s["events"],
            )
        )
    rows.append(
        dict(
            partition="locked test",
            assigned_patients=len(assignment["patients"]["test"]),
            eligible_first_exams="NOT_ACCESSED",
            excluded="NOT_ACCESSED",
            deaths="NOT_ACCESSED",
        )
    )
    md = export(
        DOCS,
        "cohort_partitions",
        rows,
        list(rows[0]),
        "First-exam development cohort; test outcomes unread.",
    )
    text = "# Phase 8 — CODE-15% mortality cohort\n\n"
    text += "The [publisher](https://zenodo.org/records/4916206) supplies mortality follow-up "
    text += "on each patient's first exam. CODE-15% is distributed under CC BY 4.0. "
    text += (
        "The [published study table](https://www.nature.com/articles/s41467-021-25351-7/tables/1) "
    )
    text += "identifies follow-up units as years.\n\n" + md + "\n\n"
    text += "Patient allocation seed97101 is unchanged. Development allocation seed98101 is "
    text += "label-blind, 80/20 before exclusions. There is exactly one eligible first exam per "
    text += "included patient; missing first-exam mortality or a physically ineligible first "
    text += (
        "exam is never replaced with a later exam. No minimum exam-ID chronology assumption.\n\n"
    )
    text += "Combined development exclusions: " + json.dumps(cohort["exclusions"]) + ".\n\n"
    follow = []
    for role in ("train", "validation"):
        s = cohort["summary"][role]
        follow.append(
            dict(
                split=role,
                allocated=cohort["allocated"][role],
                N=s["N"],
                events=s["events"],
                zero_followup=s["zero_followup"],
                followup_Q25=s["followup_years_quantiles"]["0.25"],
                followup_median=s["followup_years_quantiles"]["0.5"],
                followup_Q75=s["followup_years_quantiles"]["0.75"],
                followup_max=s["followup_years_quantiles"]["1"],
                known_3y=s["known_3y"],
                events_by_3y=s["events_by_3y"],
                censored_before_3y=s["censored_before_3y"],
            )
        )
    text += (
        export(
            DOCS, "development_followup", follow, list(follow[0]), "Development follow-up in years."
        )
        + "\n\n"
    )
    text += f"Fixed Uno horizon: {horizons['tau']} years; supported censoring endpoint "
    text += (
        f"(exclusive): {horizons['censor_support_exclusive']} years. IBS uses 101 fixed points.\n\n"
    )
    text += f"TRAIN resource cap: {bench['training_cap']} / {bench['ntrain_available']}; validation unchanged.\n\n"
    text += "Signals reuse the unchanged Phase7 physical rules and .512 mV conversion. "
    text += "No raw waveform rebuilding or test cache read occurs. Frozen source normalization; "
    text += "age standardization uses training patients only. Diagnoses are not primary inputs. "
    text += "normal_ecg defines descriptive subgroups only; the external predicted-age gap "
    text += "is used only by the separately labelled comparator.\n\n"
    text += "The pretrained encoder saw some development-validation ECGs in the earlier "
    text += "unlabelled SSL allocation. Their mortality labels were unseen. Test patients "
    text += "were outside SSL, but previously scored for CD in Phase7. Their death/timey "
    text += "remain unread in PartA.\n"
    (DOCS / "DATA_AND_COHORT.md").write_text(text)


def km_plot(data, groups):
    dependencies()
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from sksurv.nonparametric import kaplan_meier_estimator

    folder = DOCS / "figures"
    folder.mkdir(exist_ok=True)
    columns = 3
    fig, axes = plt.subplots(3, columns, figsize=(13, 10), constrained_layout=True)
    frozen = {}
    for ax, (name, items) in zip(axes.flat, groups.items(), strict=False):
        ix = items[0]["indices"]
        if any(not np.array_equal(ix, v["indices"]) for v in items):
            raise PermissionError("Seed-wise validation order differs")
        risk = np.mean([v["risk3"] for v in items], axis=0)
        cuts = np.quantile(risk, [1 / 3, 2 / 3])
        strata = np.searchsorted(cuts, risk, side="right")
        frozen[name] = cuts.tolist()
        for k, color in enumerate(("#27618d", "#bd7b10", "#aa3030")):
            use = ix[strata == k]
            if len(use):
                t, s = kaplan_meier_estimator(data.event[use], data.time[use])
                ax.step(
                    np.r_[0, t],
                    np.r_[1, s],
                    where="post",
                    color=color,
                    label=f"Tertile {k + 1} (n={len(use)})",
                )
        ax.set(title=name, xlabel="Follow-up (years)", ylabel="KM survival", ylim=(0, 1))
        ax.legend(fontsize=7)
    for ax in list(axes.flat)[len(groups) :]:
        ax.set_visible(False)
    fig.suptitle("Development validation only: mean-seed predicted 3-year risk tertiles")
    fig.savefig(folder / "validation_risk_tertiles.svg")
    plt.close(fig)
    new_json(RUN / "VALIDATION_RISK_TERTILES.json", frozen)


def generate():
    if (RUN / "PART_A_REPORT_COMPLETE.json").exists():
        return json.loads((RUN / "PART_A_REPORT_COMPLETE.json").read_text())
    if (RUN / "PART_A_REPORT_STARTED.json").exists():
        raise FileExistsError("Partial aggregate report preserved; no blind overwrite")
    fits = read_fits()
    baselines = json.loads((RUN / "BASELINES.json").read_text())
    data = Development()
    cohort = json.loads((RUN / "DEVELOPMENT_COHORT.json").read_text())
    bench = json.loads((RUN / "COMPUTE_BENCHMARK.json").read_text())
    train = train_indices(data, bench)
    train_y = structured(data.event[train], data.time[train])
    groups = defaultdict(list)
    import torch

    for name, (r, p) in fits.items():
        recipe = r["recipe"]
        cp = torch.load(RUN / "fits" / f"{name}.pt", map_location="cpu", weights_only=True)
        groups[model_name(recipe["architecture"], recipe["mode"], recipe["initialization"])].append(
            dict(
                seed=recipe["seed"],
                indices=p["validation_indices"],
                eta=p["eta"],
                risk3=p["risk3"],
                base=cp["baseline"],
                threshold=r["metrics"]["threshold"],
                metrics=r["metrics"],
                runtime=r["runtime_seconds"],
                selected_epoch=r["selected_epoch"],
            )
        )
    for name, r in baselines.items():
        with np.load(RUN / f"{name}_validation.npz", allow_pickle=False) as a:
            p = {k: a[k].copy() for k in a.files}
        groups[name].append(
            dict(
                seed="deterministic",
                indices=p["validation_indices"],
                eta=p["eta"],
                risk3=p["risk3"],
                base=r["baseline"],
                threshold=r["metrics"]["threshold"],
                metrics=r["metrics"],
                runtime=0,
                selected_epoch="N/A",
            )
        )
    # Require all conditions before creating any public result file.
    if len(fits) != 18 or len(groups) != 8:
        raise PermissionError("Incomplete fixed development roster")
    new_json(RUN / "PART_A_REPORT_STARTED.json", dict(fits=18, groups=8))
    data_report(cohort, bench, data.horizons)
    count_rows, metric_rows, summary_rows, subcount, submetric = [], [], [], [], []
    runtime = []
    for name, items in groups.items():
        for item in items:
            count_rows.append(
                dict(model=name, seed=item["seed"], subgroup="all", **item["metrics"]["counts"])
            )
            metric_rows.append(
                dict(
                    model=name,
                    seed=item["seed"],
                    subgroup="all",
                    survival_N=len(item["indices"]),
                    **{k: item["metrics"][k] for k in SURVIVAL},
                    **{k: item["metrics"]["counts"][k] for k in BINARY},
                )
            )
            runtime.append(
                dict(
                    model=name,
                    seed=item["seed"],
                    selected_epoch=item["selected_epoch"],
                    runtime_seconds=item["runtime"],
                )
            )
        ix = items[0]["indices"]
        if any(not np.array_equal(ix, v["indices"]) for v in items):
            raise PermissionError("Cannot average different validation cohorts")
        print("PHASE8_VALIDATION_INTERVALS", name, flush=True)
        intervals = patient_intervals(
            data.event[ix], data.time[ix], [v["eta"] for v in items], [v["risk3"] for v in items]
        )
        intervals["time_AUROC_3y"] = dynamic_auc_interval(
            train_y, data.event[ix], data.time[ix], [v["eta"] for v in items]
        )
        new_json(RUN / "intervals" / f"{name}.json", intervals)
        row = dict(
            model=name,
            seed="mean over seeds" if len(items) > 1 else "deterministic",
            subgroup="all",
            survival_N=len(ix),
            **{k: mean([v["metrics"][k] for v in items]) for k in SURVIVAL},
            **{k: mean([v["metrics"]["counts"][k] for v in items]) for k in BINARY},
            C_CI95=intervals["Harrell_C"]["CI95"],
            horizon_AUROC3_CI95=intervals["AUROC_3y"]["CI95"],
            time_AUROC3_CI95=intervals["time_AUROC_3y"]["CI95"],
        )
        summary_rows.append(row)
        count_rows.append(mean_counts([r for r in count_rows if r["model"] == name]))
        for subgroup, flag in (("normal", 1), ("abnormal", 0)):
            use = np.array([data.rows[i]["normal"] == flag for i in ix])
            for item in items:
                metrics, _ = evaluate(
                    train_y,
                    data.event[ix][use],
                    data.time[ix][use],
                    item["eta"][use],
                    item["base"],
                    data.horizons,
                    item["threshold"],
                )
                subcount.append(
                    dict(model=name, seed=item["seed"], subgroup=subgroup, **metrics["counts"])
                )
                submetric.append(
                    dict(
                        model=name,
                        seed=item["seed"],
                        subgroup=subgroup,
                        survival_N=int(use.sum()),
                        **{k: metrics[k] for k in SURVIVAL},
                        **{k: metrics["counts"][k] for k in BINARY},
                    )
                )
    subgroup_summaries = []
    for name in groups:
        for subgroup in ("normal", "abnormal"):
            values = [r for r in submetric if r["model"] == name and r["subgroup"] == subgroup]
            counts = [r for r in subcount if r["model"] == name and r["subgroup"] == subgroup]
            subcount.append(mean_counts(counts))
            subgroup_summaries.append(
                dict(
                    model=name,
                    seed="mean over seeds" if len(values) > 1 else "deterministic",
                    subgroup=subgroup,
                    survival_N=values[0]["survival_N"],
                    **{k: mean([v[k] for v in values]) for k in (*SURVIVAL, *BINARY)},
                )
            )
    export(
        DOCS,
        "table6_validation_subgroup_means",
        subgroup_summaries,
        METRIC_COLS,
        "Descriptive validation subgroup seed means, not independent cohorts.",
    )
    text = "# Phase 8 — development validation results (not test)\n\n"
    text += "All 18 fixed neural fits completed; no mortality test evaluation. "
    text += "Three-year classification excludes censoring before3years. N is the known-status "
    text += "classification denominator; survival_N includes eligible censored patients. "
    text += "Metrics are per fit or means over seeds, never pooled independent cohorts. Time_AUROC3_CI95 is censoring-aware dynamic AUC; horizon_AUROC3_CI95 is ordinary known-status AUC. "
    text += "B0 is deterministic; its three roster aliases are not independent estimates.\n\n"
    text += (
        export(
            DOCS,
            "table1_validation_counts",
            count_rows,
            COUNT_COLS,
            "Validation, not test: per-fit 3-year mortality counts.",
        )
        + "\n\n"
    )
    text += (
        export(
            DOCS,
            "table2_validation_metrics",
            summary_rows,
            [*METRIC_COLS, "C_CI95", "horizon_AUROC3_CI95", "time_AUROC3_CI95"],
            "Validation, not test: mean metrics; 10000 patient-bootstrap descriptive 95% intervals.",
        )
        + "\n\n"
    )
    export(
        DOCS,
        "table2_validation_per_seed",
        metric_rows,
        METRIC_COLS,
        "Validation, not test: all per-seed metrics.",
    )
    text += "## Ablation ladder (validation, not test)\n\n"
    text += (
        export(
            DOCS,
            "table3_validation_ablation_counts",
            count_rows,
            COUNT_COLS,
            "Validation-only ablation: age+sex, ECG, ECG+age+sex, initialization and architecture.",
        )
        + "\n\n"
    )
    text += (
        export(
            DOCS,
            "table4_validation_ablation_metrics",
            summary_rows,
            [*METRIC_COLS, "C_CI95", "horizon_AUROC3_CI95", "time_AUROC3_CI95"],
            "Validation-only ablation metrics; test rows await a separate committed protocol.",
        )
        + "\n\n"
    )
    text += "## Descriptive normal/abnormal subgroups\n\n"
    text += "normal_ecg is not a model input. Same fitted models and whole-validation thresholds. "
    text += "Subgroup estimates are descriptive; normal/abnormal labels are not adjudicated ECG interpretations.\n\n"
    text += (
        export(
            DOCS,
            "table5_validation_subgroup_counts",
            subcount,
            COUNT_COLS,
            "Validation-only subgroup counts.",
        )
        + "\n\n"
    )
    text += (
        export(
            DOCS,
            "table6_validation_subgroup_metrics",
            submetric,
            METRIC_COLS,
            "Validation-only subgroup metrics.",
        )
        + "\n\n"
    )
    decision_values = {
        init: mean([v["metrics"]["Harrell_C"] for v in groups[f"M4 E2 {init}"]])
        for init in ("scratch", "P-patient")
    }
    selected = (
        "P-patient" if decision_values["P-patient"] > decision_values["scratch"] else "scratch"
    )
    decision = dict(
        status="COMPLETE",
        selected=selected,
        criterion="mean validation Harrell C over 3 seeds",
        values=decision_values,
        ties="scratch",
    )
    new_json(RUN / "ENCODER_DECISION.json", decision)
    text += "## Fixed encoder gate\n\n" + json.dumps(decision, indent=2) + "\n\n"
    text += (
        "## Runtime\n\n"
        + export(
            DOCS,
            "runtime",
            runtime,
            list(runtime[0]),
            "Actual development fit runtimes and selected epochs.",
        )
        + "\n\n"
    )
    text += (
        "The external age-gap comparator is **externally trained; may overlap these patients**. "
    )
    text += "It is neither a primary input nor a primary contrast. Primary inputs never include "
    text += "diagnoses, normal_ecg or predicted age.\n\n"
    text += "![Validation KM tertiles](figures/validation_risk_tertiles.svg)\n\n"
    text += "All uncertainty here is descriptive validation uncertainty; validation informed the "
    text += "frozen initialization choice. No clinical-use or independent-confirmation claim. "
    text += "See the development plan for unsupervised validation-patient exposure.\n"
    km_plot(data, groups)
    (DOCS / "PHASE8_VALIDATION_RESULTS.md").write_text(text)
    new_json(
        RUN / "PART_A_REPORT_COMPLETE.json",
        dict(fits=18, decision=decision, report_sha256=sha(DOCS / "PHASE8_VALIDATION_RESULTS.md")),
    )
    return decision
