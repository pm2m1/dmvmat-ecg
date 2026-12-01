"""Committed scoring recovery 1: original contrasts and exports, sealed inputs."""

import csv
import json
import time
from collections import defaultdict
from fractions import Fraction

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase6.metrics import strict
from dmvmat_ecg.phase7.tables import export
from dmvmat_ecg.phase8.bootstrap import WeightedAUC, WeightedC, interval
from dmvmat_ecg.phase8.data import Development
from dmvmat_ecg.phase8.report import BINARY, SURVIVAL, mean_counts
from dmvmat_ecg.phase8.safety import DOCS, dependencies
from dmvmat_ecg.phase8.survival import (
    censor_model,
    horizon_status,
    ipcw_weights,
    structured,
)
from dmvmat_ecg.phase8.train import train_indices

from .recovery_inputs import ORIGINAL_COMMIT
from .safety import RUN as DEV
from .sealed_evaluation import evaluate_sealed

PRIMARY = {
    "P1": ("M4 E2 P-patient", "B0"),
    "P2": ("M4 E1 P-patient", "B0"),
    "P3": ("M4 E2 P-patient", "M4 E2 scratch"),
    "P4": ("M4 E2 P-patient", "flat E2 P-patient"),
}
COUNT_COLUMNS = [
    "scope",
    "model",
    "seed",
    "threshold",
    "TP",
    "TN",
    "FP",
    "FN",
    "N",
    "censored_before_3y",
]
METRIC_COLUMNS = [
    "scope",
    "model",
    "seed",
    "survival_N",
    *SURVIVAL,
    *BINARY,
    "C_CI95",
    "horizon_AUROC3_CI95",
    "time_AUROC3_CI95",
]


def metric_average(items):
    return {k: strict([v["metrics"][k] for v in items]) for k in SURVIVAL} | {
        k: strict([v["metrics"]["counts"][k] for v in items]) for k in BINARY
    }


def bootstrap_primary(event, durations, predictions, train_y, draws=10000, seed=98211):
    """Paired patient bootstrap: identical multiplicities for every arm and seed."""
    n = len(durations)
    known, binary = horizon_status(event, durations)
    cases, controls, ipcw = ipcw_weights(censor_model(train_y), event, durations, 3)
    dynamic = cases | controls
    c = {
        name: [WeightedC(event, durations, v["eta"]) for v in items]
        for name, items in predictions.items()
    }
    a = {
        name: [WeightedAUC(binary, v["risk3"][known]) for v in items]
        for name, items in predictions.items()
    }
    d = {
        name: [WeightedAUC(cases[dynamic], v["eta"][dynamic]) for v in items]
        for name, items in predictions.items()
    }
    values = {name: {"Harrell_C": [], "AUROC_3y": [], "time_AUROC_3y": []} for name in predictions}
    differences = {name: [] for name in PRIMARY}
    unit = np.ones(n)
    for name, functions in c.items():
        expected = np.mean([v["metrics"]["Harrell_C"] for v in predictions[name]])
        if abs(np.mean([f(unit) for f in functions]) - expected) > 1e-12:
            raise ArithmeticError("Weighted concordance disagrees with the frozen reference")
    rng = np.random.default_rng(seed)
    for i in range(draws):
        w = rng.multinomial(n, np.full(n, 1 / n)).astype(float)
        point = {}
        for name in predictions:
            point[name] = float(np.mean([f(w) for f in c[name]]))
            values[name]["Harrell_C"].append(point[name])
            values[name]["AUROC_3y"].append(float(np.mean([f(w[known]) for f in a[name]])))
            values[name]["time_AUROC_3y"].append(
                float(np.mean([f((w * ipcw)[dynamic]) for f in d[name]]))
            )
        for p, (left, right) in PRIMARY.items():
            differences[p].append(point[left] - point[right])
        if (i + 1) % 1000 == 0:
            print("PHASE8_PATIENT_BOOTSTRAP", i + 1, draws, flush=True)
    return {
        name: {k: interval(v) for k, v in metrics.items()} for name, metrics in values.items()
    }, {name: interval(v) for name, v in differences.items()}


def decode_validation_table(name):
    result = []
    with (DOCS / "tables" / name).open() as f:
        for row in csv.DictReader(f):
            row["scope"] = "VALIDATION, not test"
            for k in ("TP", "TN", "FP", "FN"):
                if k in row:
                    row[k] = Fraction(row[k])
            for k in ("N", "censored_before_3y", "survival_N"):
                if k in row:
                    row[k] = int(row[k])
            result.append(row)
    return result


def add_seed_and_mean(name, items, scope, count_rows, metric_rows, ci=None):
    for item in items:
        metrics = item["metrics"]
        # B0's seed aliases are recorded, not treated as independent fits.
        seeds = (101, 202, 303) if name == "B0" else (item["seed"],)
        for seed in seeds:
            count_rows.append(dict(scope=scope, model=name, seed=seed, **metrics["counts"]))
            metric_rows.append(
                dict(
                    scope=scope,
                    model=name,
                    seed=seed,
                    survival_N=len(item["eta"]),
                    **{k: metrics[k] for k in SURVIVAL},
                    **{k: metrics["counts"][k] for k in BINARY},
                )
            )
    mean_count = mean_counts(
        [dict(model=name, seed=v["seed"], **v["metrics"]["counts"]) for v in items]
    )
    count_rows.append(dict(scope=scope, **mean_count))
    row = dict(
        scope=scope,
        model=name,
        seed="mean over seeds" if len(items) > 1 else "deterministic",
        survival_N=len(items[0]["eta"]),
        **metric_average(items),
    )
    if ci:
        row.update(
            C_CI95=ci["Harrell_C"]["CI95"],
            horizon_AUROC3_CI95=ci["AUROC_3y"]["CI95"],
            time_AUROC3_CI95=ci["time_AUROC_3y"]["CI95"],
        )
    metric_rows.append(row)
    return row


def km_figure(event, durations, predictions):
    dependencies()
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from sksurv.nonparametric import kaplan_meier_estimator

    cuts = json.loads((DEV / "VALIDATION_RISK_TERTILES.json").read_text())
    figure, axes = plt.subplots(2, 3, figsize=(13, 8), constrained_layout=True)
    for ax, (name, items) in zip(axes.flat, predictions.items(), strict=False):
        risk = np.mean([v["risk3"] for v in items], axis=0)
        strata = np.searchsorted(cuts[name], risk, side="right")
        for k, color in enumerate(("#27618d", "#bd7b10", "#aa3030")):
            use = strata == k
            if use.any():
                t, s = kaplan_meier_estimator(event[use], durations[use])
                ax.step(
                    np.r_[0, t],
                    np.r_[1, s],
                    where="post",
                    color=color,
                    label=f"Tertile {k + 1} (n={int(use.sum())})",
                )
        ax.set(title=name, xlabel="Follow-up (years)", ylabel="KM survival", ylim=(0, 1))
        ax.legend(fontsize=7)
    for ax in list(axes.flat)[len(predictions) :]:
        ax.set_visible(False)
    figure.suptitle("Mortality TEST: frozen validation risk-tertile cutpoints; descriptive")
    destination = DOCS / "figures/test_risk_tertiles.svg"
    if destination.exists():
        raise FileExistsError("Never overwrite test figure")
    figure.savefig(destination)
    plt.close(figure)


def run(validated, cohort, development, recovery, protocol_commit, manifest_hash, replay):
    """Only the driver may call this after whole-roster probability validation."""
    global DEV
    DEV = development
    selected, exclusions = cohort["rows"], cohort["exclusions"]
    signal_rows = validated.signal_rows
    manifest = validated.manifest
    if not selected:
        raise ValueError("Empty fixed mortality cohort")
    lookup = {r["exam_id"]: i for i, r in enumerate(signal_rows)}
    ix = np.array([lookup[r["exam_id"]] for r in selected], int)
    event = np.array([r["event"] for r in selected], bool)
    durations = np.array([r["time"] for r in selected], float)
    if len({r["patient_id"] for r in selected}) != len(selected):
        raise PermissionError("Patient not unique after first-exam selection")
    data = Development()
    benchmark = json.loads((DEV / "COMPUTE_BENCHMARK.json").read_text())
    training = train_indices(data, benchmark)
    train_y = structured(data.event[training], data.time[training])
    predicted = defaultdict(list)
    for entry in manifest["entries"]:
        name = entry["model"]
        seed = entry["seed"]
        all_eta, all_risk3 = validated.vectors[(name, seed)]
        eta, risk3 = all_eta[ix], all_risk3[ix]
        use = np.ones(len(ix), bool)
        if name == "external_age_gap":
            use = np.array([r["age_gap"] is not None for r in selected])
        if not np.isfinite(eta[use]).all() or not np.isfinite(risk3[use]).all():
            raise ArithmeticError("Nonfinite prediction in fixed scored cohort")
        base = validated.baselines[(name, seed)]
        metrics, _ = evaluate_sealed(
            train_y,
            event[use],
            durations[use],
            eta[use],
            base,
            data.horizons,
            entry["threshold"],
            risk3[use],
        )
        predicted[name].append(
            dict(
                seed=seed,
                eta=eta[use],
                risk3=risk3[use],
                metrics=metrics,
                threshold=entry["threshold"],
                base=base,
                use=use,
            )
        )
    primary_names = {name for arms in PRIMARY.values() for name in arms}
    if not primary_names <= predicted.keys() or any(
        not v["use"].all() for name in primary_names for v in predicted[name]
    ):
        raise PermissionError("Primary arms do not share the exact cohort")
    bootstrap_models = {
        name: items for name, items in predicted.items() if all(v["use"].all() for v in items)
    }
    intervals, contrasts = bootstrap_primary(event, durations, bootstrap_models, train_y)
    new_json(
        recovery / "PRIMARY_BOOTSTRAP.json",
        dict(marginal=intervals, contrasts=contrasts, draws=10000, seed=98211),
    )
    count_rows, metric_rows = [], []
    mean_rows = []
    for name, items in predicted.items():
        mean_rows.append(
            add_seed_and_mean(name, items, "TEST", count_rows, metric_rows, intervals.get(name))
        )
    subgroup_count, subgroup_metric = [], []
    subgroup_N = {}
    for flag, label in ((1, "normal"), (0, "abnormal"), (None, "unknown")):
        which = np.array([r["normal"] == flag for r in selected])
        subgroup_N[label] = int(which.sum())
        if not which.any():
            continue
        for name, items in predicted.items():
            subitems = []
            for item in items:
                local = which[item["use"]]
                if not local.any():
                    continue
                subevent = event[item["use"]][local]
                subtime = durations[item["use"]][local]
                metrics, _ = evaluate_sealed(
                    train_y,
                    subevent,
                    subtime,
                    item["eta"][local],
                    item["base"],
                    data.horizons,
                    item["threshold"],
                    item["risk3"][local],
                )
                subitems.append(
                    dict(
                        seed=item["seed"],
                        eta=item["eta"][local],
                        risk3=item["risk3"][local],
                        metrics=metrics,
                    )
                )
            if subitems:
                add_seed_and_mean(name, subitems, "TEST " + label, subgroup_count, subgroup_metric)
    contrast_rows = []
    for p, (left, right) in PRIMARY.items():
        point = (
            metric_average(predicted[left])["Harrell_C"]
            - metric_average(predicted[right])["Harrell_C"]
        )
        ci = contrasts[p]
        verdict = (
            "UNRESOLVED: insufficient valid replicates"
            if ci["CI9875"] is None
            else "SUCCESS: adjusted lower bound > 0"
            if ci["CI9875"][0] > 0
            else "NOT ESTABLISHED: adjusted interval does not establish a positive effect"
        )
        contrast_rows.append(
            dict(
                contrast=p,
                left=left,
                right=right,
                difference=point,
                CI95=ci["CI95"],
                CI9875=ci["CI9875"],
                valid=ci["valid"],
                verdict=verdict,
            )
        )
    text = "# Phase 8 — scoring recovery 1 (disclosed)\n\n"
    text += f"Recovery amendment commit: `{protocol_commit}`. Original protocol commit: `{ORIGINAL_COMMIT}`. Prediction manifest SHA-256: `{manifest_hash}`.\n\n"
    text += "CODE patients were previously scored for CD in Phase7. Mortality was first decoded after the original prediction seal in the failed scoring attempt. "
    text += "The pretrained encoder had unlabelled development-validation ECG exposure; test patients were excluded from SSL. "
    text += "Three downstream seeds do not estimate independent SSL-seed variability. No tuning or changed thresholds after outcomes.\n\n"
    text += f"Fixed first-exam mortality cohort: **N={len(selected)}**, observed deaths={int(event.sum())}. "
    text += (
        "Exclusions: "
        + json.dumps(exclusions)
        + ". No later exam substituted for an excluded first exam.\n\n"
    )
    text += "N in count tables is the known3year-status denominator; survival_N includes eligible censored patients. "
    text += "Fractional cells are means over fits, not one confusion matrix. Undefined denominators are N/A. "
    text += "B0 seed aliases identify one deterministic fit. Age gap is descriptive: externally trained; may overlap these patients.\n\n"
    text += "## RESULTS 1 — TEST\n\n"
    text += (
        export(
            DOCS,
            "final_table1_test_counts",
            count_rows,
            COUNT_COLUMNS,
            "TEST: 3-year mortality counts per model/seed and seed means.",
        )
        + "\n\n"
    )
    text += (
        export(
            DOCS,
            "final_table2_test_metrics",
            metric_rows,
            METRIC_COLUMNS,
            "TEST: all metrics and descriptive95% patient-bootstrap intervals.",
        )
        + "\n\n"
    )
    text += "## RESULTS 2 — validation and test ablation, explicitly separated\n\n"
    valcounts = decode_validation_table("table3_validation_ablation_counts.csv")
    valmetrics = decode_validation_table("table4_validation_ablation_metrics.csv")
    text += (
        export(
            DOCS,
            "final_table3_ablation_counts",
            valcounts + count_rows,
            COUNT_COLUMNS,
            "Validation versus TEST ablation counts; unrostered conditions have no test evaluation.",
        )
        + "\n\n"
    )
    text += (
        export(
            DOCS,
            "final_table4_ablation_metrics",
            valmetrics + metric_rows,
            METRIC_COLUMNS,
            "Validation versus TEST: age+sex, ECG, covariates, pretraining and architecture.",
        )
        + "\n\n"
    )
    text += "## RESULTS 3 — descriptive TEST normal_ecg subgroups\n\n"
    text += (
        "Subgroup patient counts: "
        + json.dumps(subgroup_N)
        + ". normal_ecg never entered a model. Whole-validation thresholds retained.\n\n"
    )
    text += (
        export(
            DOCS,
            "final_table5_subgroup_counts",
            subgroup_count,
            COUNT_COLUMNS,
            "Descriptive TEST subgroup counts.",
        )
        + "\n\n"
    )
    text += (
        export(
            DOCS,
            "final_table6_subgroup_metrics",
            subgroup_metric,
            METRIC_COLUMNS,
            "Descriptive TEST subgroup metrics.",
        )
        + "\n\n"
    )
    text += "## Four registered primary contrasts\n\n"
    text += (
        export(
            DOCS,
            "final_primary_contrasts",
            contrast_rows,
            list(contrast_rows[0]),
            "Mean seed-wise Harrell C differences;10000 paired patient replicates,seed98211,95% and98.75% intervals.",
        )
        + "\n\n"
    )
    text += "Confirmatory success requires the98.75% lower bound>0. Pointwise95% support alone is insufficient. "
    text += "Patient resamples are shared across arms and seed references; no invalid replicates are redrawn.\n\n"
    text += "## Frozen-risk Kaplan–Meier curves\n\n"
    text += "![TEST KM curves](figures/test_risk_tertiles.svg)\n\n"
    text += "Validation risk-tertile cutpoints are unchanged; grouping uses descriptive mean-seed3year risk. "
    text += "IPCW dynamic AUC differs from ordinary known-status3year AUC/AP; training-only censoring estimates and tau5years retained.\n\n"
    text += f"Replay authentication: {replay['neural_matches']}/12 neural,2/2 deterministic Cox. "
    text += (
        "The original failed attempt decoded outcomes and computed one model's metrics in memory, "
        "but no metric values were exported; the author reports that no results were viewed. "
        "This is scoring recovery 1 (disclosed), using the unchanged cached cohort and sealed predictions. "
        "No raw mortality CSV re-decoding, model fitting, inference, threshold selection, or replay was performed in this recovery. "
        "Earlier bitwise replay evidence was reverified.\n"
    )
    km_figure(
        event,
        durations,
        {name: items for name, items in predicted.items() if all(v["use"].all() for v in items)},
    )
    with (DOCS / "FINAL_RESULTS_TABLES.md").open("x") as f:
        f.write(text)
    new_json(
        recovery / "SCORING_COMPLETE.json",
        dict(
            commit=protocol_commit,
            label="scoring recovery 1 (disclosed)",
            manifest_sha256=manifest_hash,
            cohort_N=len(selected),
            deaths=int(event.sum()),
            exclusions=exclusions,
            primary=contrast_rows,
            report_sha256=sha(DOCS / "FINAL_RESULTS_TABLES.md"),
            completed_unix=time.time(),
            one_shot=True,
        ),
    )
    print("PHASE8_SCORING_RECOVERY_1_COMPLETE", flush=True)
    for row in contrast_rows:
        print(
            row["contrast"],
            row["verdict"],
            "difference",
            row["difference"],
            "CI9875",
            row["CI9875"],
            flush=True,
        )
