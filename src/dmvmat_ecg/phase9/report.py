"""Aggregate validation XAI reporting; never a test or fitting entry point."""

import copy
import csv
import json
from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch

from dmvmat_ecg.phase4.safety import new_json, project_json, sha

from .attribution import VIEWS, cam, randomize, reset_groups
from .clinical import MEASURES, SEGMENTS, enrich
from .data import (
    DOCS,
    RUN,
    SEEDS,
    Diagnosis,
    Prognosis,
    Scope,
    load_model,
    records,
    report_path,
    seal,
)
from .run import atomic_npz
from .statistics import MetricBootstrap, ci, correlation, mean_interval, partial_spearman

FIGURES = DOCS / "figures"


def summary(kind, seed):
    folder = RUN / f"{kind}_{seed}"
    receipt = json.loads((folder / "COMPLETE.json").read_text())
    for name, h in receipt["files"].items():
        if sha(folder / name) != h:
            raise PermissionError("Explanation artifact changed")
    path = folder / "SUMMARY.npz"
    if not path.exists():
        values = {}
        for p in sorted(folder.glob("batch_*.npz")):
            with np.load(p, allow_pickle=False) as a:
                part = {
                    k: a[k]
                    for k in (
                        "logits",
                        "gradact",
                        "ablation",
                        "salient",
                        "control",
                        "zero",
                        "ig_delta",
                        "output_difference",
                        "frequency",
                    )
                }
                part["CAM"] = a["cam"].mean(2)
                part["IG"] = np.abs(a["ig"]).mean(2)
                if kind in ("E1", "E2"):
                    part["permutation"] = a["permutation"]
                for k, v in part.items():
                    values.setdefault(k, []).append(v)
        axes = dict(ablation=1, salient=3, control=2, permutation=1)
        combined = {k: np.concatenate(v, axis=axes.get(k, 0)) for k, v in values.items()}
        combined["agreement"] = correlation(combined["CAM"], combined["IG"])
        atomic_npz(path, **combined)
    with np.load(path, allow_pickle=False) as a:
        return {k: a[k] for k in a.files}


def scores(kind, array):
    return torch.sigmoid(torch.from_numpy(array)).numpy() if kind in ("M4", "M5") else array


def named(rows, **identity):
    return [dict(identity, **r) for r in rows]


def interval_fields(result, prefix=""):
    return {prefix + k: v for k, v in result.items()}


def export(name, rows):
    columns = list(dict.fromkeys(k for r in rows for k in r))
    if not rows:
        raise ValueError("Missing result table, not an invented placeholder")
    for d in ("tables", "tables_latex"):
        (DOCS / d).mkdir(exist_ok=True)

    def text(x):
        if x is None or isinstance(x, (float, np.floating)) and not np.isfinite(x):
            return "N/A"
        if isinstance(x, (bool, np.bool_)):
            return "True" if x else "False"
        if isinstance(x, (float, np.floating)):
            return f"{x:.10g}"
        return str(x)

    rendered = [{k: text(r.get(k)) for k in columns} for r in rows]
    with (DOCS / f"tables/{name}.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rendered)

    def escape(s):
        return "".join(
            {"_": r"\_", "%": r"\%", "&": r"\&", "#": r"\#", "$": r"\$"}.get(c, c) for c in s
        )

    latex = [
        "% Aggregate validation-only results; booktabs and longtable required.",
        r"\begin{longtable}{" + "l" * len(columns) + "}",
        r"\toprule",
        " & ".join(map(escape, columns)) + r" \\",
        r"\midrule",
        r"\endhead",
    ]
    latex += [" & ".join(escape(r[k]) for k in columns) + r" \\" for r in rendered]
    latex += [r"\bottomrule", r"\end{longtable}"]
    (DOCS / f"tables_latex/{name}.tex").write_text("\n".join(latex) + "\n")
    markdown = ["| " + " | ".join(columns) + " |", "|" + "|".join("---" for _ in columns) + "|"]
    markdown += ["| " + " | ".join(r[k] for k in columns) + " |" for r in rendered]
    return "\n".join(markdown)


def frequency_sanity(scope, kind, data, summaries):
    all_correlations = []
    sample = np.sort(np.random.default_rng(99103).choice(data.n, 64, replace=False))
    for seed, original in zip(SEEDS, summaries, strict=True):
        path = RUN / f"{kind}_{seed}/frequency_sanity.npz"
        if path.exists():
            with np.load(path, allow_pickle=False) as a:
                all_correlations.append(a["correlations"])
            continue
        model, _ = load_model(scope, kind, seed)
        randomized = copy.deepcopy(model)
        stages = []
        for i, (_, group) in enumerate(reset_groups(randomized)):
            randomize(group, 99102 + i)
            maps = []
            for start in range(0, len(sample), 16):
                ix = sample[start : start + 16]
                maps.append(cam(randomized, data.batch(ix))["frequency"])
            maps = np.concatenate(maps)
            stages.append(correlation(original["frequency"][sample], maps))
        values = np.stack(stages)
        atomic_npz(path, correlations=values)
        all_correlations.append(values)
    a = np.stack(all_correlations)
    rows = []
    for j, label in enumerate((*data.labels, "macro") if kind in ("M4", "M5") else data.labels):
        for i, stage in enumerate(
            ("head", "fusion_2", "fusion_1", "view_5", "view_4", "view_3", "view_2", "view_1")
        ):
            v = np.abs(a[:, i])
            if label == "macro":
                count = np.isfinite(v).sum(-1)
                v = np.divide(
                    np.nansum(v, -1), count, out=np.full(count.shape, np.nan), where=count > 0
                )
            else:
                v = v[..., j]
            detail = mean_interval(v, median=True, groups=data.groups[sample])
            rows.append(
                dict(
                    model=kind,
                    label=label,
                    method="CAM_frequency",
                    check="parameter_randomisation",
                    stage=stage,
                    finite_fraction=float(np.isfinite(v).mean()),
                    **detail,
                )
            )
    return rows


def collect_sanity(kind, data, summaries):
    rows, gates = [], {}
    random = []
    for seed in SEEDS:
        with np.load(RUN / f"{kind}_{seed}/sanity.npz", allow_pickle=False) as a:
            random.append(a["correlations"])  # [stage, method, records, class]
    random = np.stack(random)
    for label_index, label in enumerate(
        (*data.labels, "macro") if kind in ("M4", "M5") else data.labels
    ):
        for mi, method in enumerate(("CAM", "IG")):
            last = None
            for stage, stage_name in enumerate(
                ("head", "fusion_2", "fusion_1", "view_5", "view_4", "view_3", "view_2", "view_1")
            ):
                a = random[:, stage, mi]
                if label == "macro":
                    n = np.isfinite(a).sum(-1)
                    a = np.divide(np.nansum(a, -1), n, out=np.full(n.shape, np.nan), where=n > 0)
                else:
                    a = a[..., label_index]
                sample = np.sort(np.random.default_rng(99103).choice(data.n, 64, replace=False))
                r = mean_interval(np.abs(a), median=True, groups=data.groups[sample])
                r["finite_fraction"] = float(np.isfinite(a).mean())
                rows.append(
                    dict(
                        model=kind,
                        label=label,
                        method=method,
                        check="parameter_randomisation",
                        stage=stage_name,
                        **r,
                    )
                )
                last = r
            gates[label, method] = (
                last["finite_fraction"] >= 0.8
                and last["CI95_high"] is not None
                and last["CI95_high"] < 0.9
            )
    for j, label in enumerate((*data.labels, "macro") if kind in ("M4", "M5") else data.labels):
        a = np.stack([s["agreement"] for s in summaries])
        if label == "macro":
            a = np.nanmean(a, -1)
        else:
            a = a[:, :, j]
        detail = mean_interval(a, groups=data.groups)
        finite = a[np.isfinite(a)]
        detail.update(
            record_seed_finite=int(np.isfinite(a).sum()),
            median_record_seed=float(np.median(finite)) if len(finite) else None,
            Q25_record_seed=float(np.quantile(finite, 0.25)) if len(finite) else None,
            Q75_record_seed=float(np.quantile(finite, 0.75)) if len(finite) else None,
        )
        rows.append(dict(model=kind, label=label, method="CAM_vs_IG", check="agreement", **detail))
        errors = np.stack([s["ig_delta"] for s in summaries])
        diff = np.stack([s["output_difference"] for s in summaries])
        if label != "macro":
            errors, diff = errors[:, :, j], diff[:, :, j]
        relative = np.divide(
            np.abs(errors), np.abs(diff), out=np.full(diff.shape, np.nan), where=np.abs(diff) > 1e-8
        )
        rows.append(
            dict(
                model=kind,
                label=label,
                method="IG",
                check="completeness",
                mean_absolute_error=float(np.abs(errors).mean()),
                max_absolute_error=float(np.abs(errors).max()),
                median_relative_error=float(np.nanmedian(relative)),
                relative_defined=int(np.isfinite(relative).sum()),
            )
        )
    return rows, gates


def faithfulness(kind, data, summaries, bootstrap, gates):
    rows = []
    baseline = scores(kind, np.stack([s["logits"] for s in summaries]))
    zero = scores(kind, np.stack([s["zero"] for s in summaries]))
    for mi, method in enumerate(("CAM", "IG")):
        for ki, k in enumerate((5, 10, 20)):
            for oi, operation in enumerate(("deletion", "insertion")):
                salient = scores(kind, np.stack([s["salient"][mi, ki, oi] for s in summaries]))
                random = scores(kind, np.stack([s["control"][ki, oi] for s in summaries]))
                advantage = (
                    bootstrap.difference(random, salient)
                    if oi == 0
                    else (bootstrap.difference(salient, random))
                )
                sal_delta = (
                    bootstrap.difference(baseline, salient)
                    if oi == 0
                    else (bootstrap.difference(salient, zero))
                )
                random_delta = (
                    bootstrap.difference(baseline, random)
                    if oi == 0
                    else (bootstrap.difference(random, zero))
                )
                for a, b, c in zip(advantage, sal_delta, random_delta, strict=True):
                    rows.append(
                        dict(
                            model=kind,
                            label=a["label"],
                            method=method,
                            check="faithfulness",
                            operation=operation,
                            k_percent=k,
                            metric=a["metric"],
                            advantage_over_random=a["difference"],
                            salient_delta=b["difference"],
                            random_delta=c["difference"],
                            CI95_low=a["CI95_low"],
                            CI95_high=a["CI95_high"],
                            finite_bootstrap=a["finite_bootstrap"],
                            N=a["N"],
                        )
                    )
                    gate_metric = "AP" if kind in ("M4", "M5") else "Harrell_C"
                    if k == 20 and a["metric"] == gate_metric:
                        key = (a["label"], method)
                        gates[key] &= a["CI95_low"] is not None and a["CI95_low"] > 0
    for (label, method), passed in gates.items():
        rows.append(
            dict(
                model=kind,
                label=label,
                method=method,
                check="overall_sanity_gate",
                status="PASS" if passed else "FAIL_OR_UNSUPPORTED",
            )
        )
    return rows


def importance(kind, data, summaries, bootstrap, use=None, subgroup="all"):
    rows = []
    prediction = scores(kind, np.stack([s["logits"] for s in summaries]))
    gradact = np.stack([s["gradact"] for s in summaries])
    mask = np.ones(data.n, bool) if use is None else use
    for v, view in enumerate(VIEWS):
        change = scores(kind, np.stack([s["ablation"][v] for s in summaries]))
        for r in bootstrap.difference(prediction, change):
            a = (
                gradact[:, :, :, v].mean(-1)
                if r["label"] == "macro"
                else (gradact[:, :, data.labels.index(r["label"]), v])
            )
            detail = mean_interval(a[:, mask], groups=data.groups[mask])
            rows.append(
                dict(
                    model=kind,
                    subgroup=subgroup,
                    analysis="view_ablation",
                    view=view,
                    **r,
                    **interval_fields(detail, "gradient_activation_"),
                )
            )
    if kind in ("E1", "E2"):
        for j, name in enumerate(("age", "sex")):
            changed = np.stack([s["permutation"][j] for s in summaries])
            rows += named(
                bootstrap.difference(prediction, changed),
                model=kind,
                subgroup=subgroup,
                analysis="covariate_permutation",
                view=name,
            )
    return rows


def threshold_positives(probabilities, thresholds):
    """Match frozen measure(): one Python-float threshold per float32 score column.

    A float64 threshold matrix would change NumPy's scalar-promotion behaviour
    at exactly representable probability boundaries. Do not broadcast/promote it.
    """
    return np.stack(
        [
            np.column_stack([p[:, j] >= float(t) for j, t in enumerate(th)])
            for p, th in zip(probabilities, thresholds, strict=True)
        ]
    )


def diagnostic_alignment(kind, data, summaries, masks, gates):
    rows, territories = [], []
    thresholds = []
    for seed in SEEDS:
        r = project_json(report_path(kind, seed), [("thresholds",)])
        thresholds.append(r[("thresholds",)])
    p = scores(kind, np.stack([s["logits"] for s in summaries]))
    tp = threshold_positives(p, thresholds) & data.y[None].astype(bool)
    expected = dict(STTC=("ST+T",), CD=("QRS",), MI=("QRS", "ST"), HYP=("QRS",))
    for method in ("CAM", "IG"):
        enriched = np.stack([enrich(s[method], masks) for s in summaries])
        for j, label in enumerate(data.labels):
            section = []
            for k, segment in enumerate(SEGMENTS):
                v = enriched[:, :, j, k].copy()
                v[~tp[:, :, j]] = np.nan
                r = mean_interval(v, groups=data.groups)
                section.append(
                    dict(
                        model=kind,
                        method=method,
                        label=label,
                        segment=segment,
                        expectation=segment in expected.get(label, ()),
                        true_positive_seed_cells=int(tp[:, :, j].sum()),
                        **r,
                    )
                )
            desired = [r for r in section if r["expectation"]]
            passed = gates[label, method]
            supported = bool(desired) and all(
                r["CI95_low"] is not None and r["CI95_low"] > 1 for r in desired
            )
            status = (
                "NOT_PRE_SPECIFIED"
                if not desired
                else "BLOCKED_SANITY_CHECK"
                if not passed
                else "SUPPORTED"
                if supported
                else "NOT_SUPPORTED"
            )
            for r in section:
                r.update(
                    sanity="PASS" if passed else "FAIL_OR_UNSUPPORTED", expectation_status=status
                )
            rows += section
    j = data.labels.index("MI")
    codes = [set(data.codes[r]["codes"]) for r in data.val_records["ids"]]
    inferior = np.array(["IMI" in c for c in codes])
    anterior = np.array([bool(c & {"AMI", "ASMI"}) for c in codes])
    mixed = inferior & anterior
    for territory, membership, sign in (
        ("inferior_IMI", inferior & ~mixed, 1),
        ("anterior_AMI_ASMI", anterior & ~mixed, -1),
    ):
        ga = np.stack([s["gradact"][:, j] for s in summaries])
        drops = p[:, :, j, None] - np.stack(
            [scores(kind, s["ablation"])[:, :, j].T for s in summaries]
        )
        for name, importance_values in (
            ("embedding_gradient_activation", ga),
            ("embedding_ablation_probability_drop", drops),
        ):
            diff = sign * (importance_values[:, :, 0] - importance_values[:, :, 1:3].mean(-1))
            diff[~(tp[:, :, j] & membership[None])] = np.nan
            r = mean_interval(diff, groups=data.groups)
            territories.append(
                dict(
                    model=kind,
                    territory=territory,
                    method=name,
                    excluded_mixed_territory=int(mixed.sum()),
                    code_eligible_records=int(membership.sum()),
                    **r,
                    status=(
                        "SUPPORTED"
                        if r["CI95_low"] is not None and r["CI95_low"] > 0
                        else "NOT_SUPPORTED"
                    )
                    if "ablation" in name
                    else "DESCRIPTIVE_METHOD_SPECIFIC_SANITY_NOT_ESTABLISHED",
                )
            )
    return rows, territories


def prognosis_details(kind, data, summaries, masks, gates):
    rows, associations = [], []
    risk = np.stack([s["logits"][:, 0] for s in summaries])
    ga = np.stack([s["gradact"][:, 0] for s in summaries])
    for name, use in (("all", np.ones(data.n, bool)), ("normal_ECG", data.normal)):
        for risk_name in ("high", "low"):
            selects = []
            for values in risk:
                q = np.quantile(values[use], [1 / 3, 2 / 3])
                selects.append(
                    use & ((values >= q[1]) if risk_name == "high" else (values <= q[0]))
                )
            selects = np.stack(selects)
            for v, view in enumerate(VIEWS):
                vals = ga[:, :, v].copy()
                vals[~selects] = np.nan
                rows.append(
                    dict(
                        model=kind,
                        subgroup=name,
                        risk_group=risk_name,
                        analysis="risk_stratum_view_gradient_activation",
                        view=view,
                        **mean_interval(vals, groups=data.groups),
                    )
                )
            for method in ("CAM", "IG"):
                enriched = np.stack([enrich(s[method], masks)[:, 0] for s in summaries])
                for k, segment in enumerate(SEGMENTS):
                    vals = enriched[:, :, k].copy()
                    vals[~selects] = np.nan
                    rows.append(
                        dict(
                            model=kind,
                            subgroup=name,
                            risk_group=risk_name,
                            analysis="risk_stratum_segment_enrichment",
                            method=method,
                            view=segment,
                            sanity="PASS" if gates["risk", method] else "INTERPRETATION_BLOCKED",
                            **mean_interval(vals, groups=data.groups),
                        )
                    )
    return rows, associations


def association_rows(kind, data, summaries, measures):
    rows = []
    age = np.array([r["age"] for r in data.rows])
    sex = np.array([r["sex"] for r in data.rows])
    for name, use in (("all", np.ones(data.n, bool)), ("normal_ECG", data.normal)):
        for k, measure in enumerate(MEASURES):
            details = []
            for seed, s in zip(SEEDS, summaries, strict=True):
                r = partial_spearman(
                    measures[use, k], s["logits"][use, 0], age[use], sex[use], return_bootstrap=True
                )
                details.append(r)
                rows.append(
                    dict(
                        model=kind,
                        seed=seed,
                        subgroup=name,
                        ECG_measure=measure,
                        **{a: b for a, b in r.items() if a != "_bootstrap"},
                    )
                )
            supported = all("_bootstrap" in r for r in details)
            boot = (
                np.mean([r["_bootstrap"] for r in details], 0)
                if supported
                else np.full(1000, np.nan)
            )
            rows.append(
                dict(
                    model=kind,
                    seed="mean over seeds",
                    subgroup=name,
                    ECG_measure=measure,
                    value=float(np.mean([r["value"] for r in details])) if supported else None,
                    N=details[0]["N"],
                    **ci(boot),
                )
            )
    return rows


def save_figure(name):
    plt.savefig(
        FIGURES / (name + ".svg"), bbox_inches="tight", metadata={"Creator": "DMV-MAT ECG research"}
    )
    qa = RUN / "qa"
    qa.mkdir(exist_ok=True)
    plt.savefig(qa / (name + ".png"), dpi=140, bbox_inches="tight")
    plt.close()


def aggregate_figures(tables, cache):
    FIGURES.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 10, "svg.fonttype": "none"})
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 7.6), layout="constrained")
    for ax, kind in zip(axes, ("M5", "M4"), strict=True):
        matrix = np.array(
            [
                [
                    next(
                        r["difference"]
                        for r in tables["T1_view_importance"]
                        if r["model"] == kind
                        and r["label"] == label
                        and r["view"] == view
                        and r["metric"] == "AP"
                    )
                    for view in VIEWS
                ]
                for label in (*Diagnosis.labels, "macro")
            ]
        )
        image = ax.imshow(
            matrix, cmap="RdBu_r", vmin=-np.abs(matrix).max(), vmax=np.abs(matrix).max()
        )
        ax.set(
            xticks=range(5),
            xticklabels=VIEWS,
            yticks=range(6),
            yticklabels=(*Diagnosis.labels, "macro"),
            title=f"{kind}: AP loss after view replacement",
        )
        ax.tick_params(axis="x", rotation=25)
        fig.colorbar(image, ax=ax, label="Baseline − ablated AP")
    save_figure("diagnosis_view_importance")
    fig, axes = plt.subplots(2, 2, figsize=(7.8, 8), layout="constrained")
    for i, kind in enumerate(("M5", "M4")):
        for j, method in enumerate(("CAM", "IG")):
            ax = axes[i, j]
            for label in ("MI", "STTC", "CD", "HYP"):
                selected = [
                    r
                    for r in tables["T2_segment_enrichment"]
                    if r["model"] == kind
                    and r["method"] == method
                    and r["label"] == label
                    and r["segment"] != "ST+T"
                ]
                x = np.arange(4) + 0.18 * (("MI", "STTC", "CD", "HYP").index(label) - 1.5)
                vals = np.array([np.nan if r["value"] is None else r["value"] for r in selected])
                lower = np.array(
                    [np.nan if r["CI95_low"] is None else r["CI95_low"] for r in selected]
                )
                upper = np.array(
                    [np.nan if r["CI95_high"] is None else r["CI95_high"] for r in selected]
                )
                bars = ax.bar(
                    x,
                    vals,
                    width=0.17,
                    label=label,
                    yerr=np.maximum(0, np.stack((vals - lower, upper - vals))),
                    capsize=2,
                )
                if any(r["sanity"] != "PASS" for r in selected):
                    for bar in bars:
                        bar.set_hatch("//")
                        bar.set_alpha(0.4)
            if not any(
                r["value"] is not None
                for r in tables["T2_segment_enrichment"]
                if r["model"] == kind and r["method"] == method and r["label"] != "NORM"
            ):
                ax.text(
                    0.5,
                    0.5,
                    "N/A: no defined positive attribution mass",
                    ha="center",
                    va="center",
                    transform=ax.transAxes,
                    wrap=True,
                )
            ax.axhline(1, color="black", ls="--", lw=0.8)
            ax.set(
                xticks=range(4),
                xticklabels=SEGMENTS[:4],
                ylabel="Raw enrichment",
                title=f"{kind} {method}; class-specific sanity flags in T2",
            )
            # Keep the legend above the observed bars and their intervals.
            low, high = ax.get_ylim()
            ax.set_ylim(low, max(1.0, high) * 1.25)
            ax.legend(ncol=2, loc="upper center")
    save_figure("diagnosis_segment_enrichment")
    fig, axes = plt.subplots(2, 2, figsize=(7.8, 8), layout="constrained")
    for ax, kind in zip(axes.flat, ("M5", "M4", "E2", "E1"), strict=True):
        for method in ("CAM", "IG"):
            label = "macro" if kind in ("M5", "M4") else "risk"
            selected = [
                r
                for r in tables["T4_sanity_and_faithfulness"]
                if r["model"] == kind
                and r.get("check") == "parameter_randomisation"
                and r["method"] == method
                and r["label"] == label
            ]
            ax.plot(range(8), [r["value"] for r in selected], marker="o", label=method)
        ax.axhline(0.9, color="black", ls="--", lw=0.8)
        ax.set(
            xticks=range(8),
            xticklabels=["head", "F2", "F1", "V5", "V4", "V3", "V2", "V1"],
            ylim=(-0.02, 1.02),
            title=kind,
            ylabel="Median absolute rank correlation",
        )
        ax.legend()
    save_figure("sanity_randomisation")
    fig, axes = plt.subplots(4, 2, figsize=(7.8, 11), layout="constrained")
    for col, kind in enumerate(("M5", "M4", "E2", "E1")):
        for row, operation in enumerate(("deletion", "insertion")):
            ax = axes[col, row]
            for method in ("CAM", "IG"):
                selected = [
                    r
                    for r in tables["T4_sanity_and_faithfulness"]
                    if r["model"] == kind
                    and r.get("check") == "faithfulness"
                    and r["method"] == method
                    and r["operation"] == operation
                    and r["label"] == ("macro" if kind in ("M5", "M4") else "risk")
                    and r["metric"] == ("AP" if kind in ("M5", "M4") else "Harrell_C")
                ]
                values = np.array([r["advantage_over_random"] for r in selected], dtype=float)
                bounds = np.array([[r["CI95_low"], r["CI95_high"]] for r in selected], dtype=float)
                ax.errorbar(
                    [5, 10, 20],
                    values,
                    yerr=np.maximum(0, np.stack((values - bounds[:, 0], bounds[:, 1] - values))),
                    fmt="o-",
                    capsize=2,
                    label=method,
                )
            ax.axhline(0, color="black", ls="--", lw=0.8)
            ax.set(
                title=f"{kind} {operation}",
                xlabel="Time segments (%)",
                ylabel=("Macro AP" if kind in ("M5", "M4") else "Harrell C")
                + " advantage over random",
                xticks=[5, 10, 20],
            )
            ax.legend()
    save_figure("faithfulness")
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 7.6), layout="constrained")
    for ax, subgroup in zip(axes, ("all", "normal_ECG"), strict=True):
        for risk in ("high", "low"):
            selected = [
                r
                for r in tables["T5_prognosis_importance"]
                if r["model"] == "E2"
                and r["analysis"] == "risk_stratum_view_gradient_activation"
                and r["subgroup"] == subgroup
                and r["risk_group"] == risk
            ]
            ax.plot(range(5), [r["value"] for r in selected], "o-", label=risk)
        ax.set(
            xticks=range(5),
            xticklabels=VIEWS,
            title=f"E2: {subgroup}",
            ylabel="Mean |gradient × embedding|",
        )
        ax.tick_params(axis="x", rotation=25)
        ax.legend()
    save_figure("prognosis_view_importance")
    fig, axes = plt.subplots(2, 2, figsize=(7.8, 8), layout="constrained")
    for i, subgroup in enumerate(("all", "normal_ECG")):
        for j, method in enumerate(("CAM", "IG")):
            ax = axes[i, j]
            for offset, risk in ((-0.18, "low"), (0.18, "high")):
                selected = [
                    r
                    for r in tables["T5_prognosis_importance"]
                    if r["model"] == "E2"
                    and r["analysis"] == "risk_stratum_segment_enrichment"
                    and r["subgroup"] == subgroup
                    and r["risk_group"] == risk
                    and r["method"] == method
                ]
                vals = np.array([np.nan if r["value"] is None else r["value"] for r in selected])
                lower = np.array(
                    [np.nan if r["CI95_low"] is None else r["CI95_low"] for r in selected]
                )
                upper = np.array(
                    [np.nan if r["CI95_high"] is None else r["CI95_high"] for r in selected]
                )
                bars = ax.bar(
                    np.arange(5) + offset,
                    vals,
                    width=0.34,
                    label=risk,
                    yerr=np.maximum(0, np.stack((vals - lower, upper - vals))),
                    capsize=2,
                )
                if any(r["sanity"] != "PASS" for r in selected):
                    for bar in bars:
                        bar.set_hatch("//")
                        bar.set_alpha(0.4)
            ax.axhline(1, color="black", ls="--", lw=0.8)
            ax.set(
                xticks=range(5),
                xticklabels=SEGMENTS,
                ylabel="Raw enrichment",
                title=f"E2 {method}: {subgroup}\nHatching = sanity blocked",
            )
            ax.legend()
    save_figure("prognosis_segment_enrichment")
    fig, ax = plt.subplots(figsize=(7.8, 5), layout="constrained")
    for i, (kind, group) in enumerate(
        (("E2", "all"), ("E2", "normal_ECG"), ("E1", "all"), ("E1", "normal_ECG"))
    ):
        selected = [
            r
            for r in tables["T6_prognosis_associations"]
            if r["model"] == kind and r["subgroup"] == group and r["seed"] == "mean over seeds"
        ]
        values = np.array([r["value"] for r in selected], dtype=float)
        bounds = np.array([[r["CI95_low"], r["CI95_high"]] for r in selected], dtype=float)
        ax.errorbar(
            np.arange(4) + 0.08 * (i - 1.5),
            values,
            yerr=np.maximum(0, np.stack((values - bounds[:, 0], bounds[:, 1] - values))),
            fmt="o",
            capsize=2,
            label=f"{kind} {group}",
        )
    ax.axhline(0, color="black", ls="--", lw=0.8)
    ax.set(
        xticks=range(4),
        xticklabels=("Heart rate (bpm)", "QRS (ms)", "QTc Bazett (ms)", "PR (ms)"),
        ylabel="Partial Spearman (age/sex adjusted)",
        title="Validation associations; not causal",
    )
    ax.legend()
    save_figure("prognosis_associations")
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 7.6), layout="constrained")
    freq = np.mean([s["frequency"].mean(0) for s in cache["M5"]], axis=0)
    for j, label in enumerate(Diagnosis.labels):
        total = freq[j].sum()
        axes[0].plot(np.linspace(0.5, 40, 396), freq[j] / total if total else freq[j], label=label)
    axes[0].set(
        xlabel="Frequency (Hz)",
        ylabel="Normalized mean positive CAM mass",
        title="M5 frequency view: aggregate raw CAM",
    )
    axes[0].legend()
    for kind in ("M5", "M4"):
        selected = [
            r
            for r in tables["T4_sanity_and_faithfulness"]
            if r["model"] == kind and r.get("check") == "agreement" and r["label"] != "macro"
        ]
        axes[1].plot(range(5), [r["value"] for r in selected], "o-", label=kind)
    axes[1].set(
        xticks=range(5),
        xticklabels=Diagnosis.labels,
        ylabel="Mean per-record Spearman",
        title="Time CAM vs input IG agreement",
    )
    axes[1].legend()
    save_figure("frequency_and_agreement")


def case_figures(diagnosis, prognosis, cache, gates):
    folder = RUN / "case_figures"
    folder.mkdir(exist_ok=True)
    inventory = []
    rng = np.random.default_rng(99103)

    def draw(data, summary, index, target, name, kind):
        # This output is private by design: individual ECG traces are not staged.
        begin = index // 16 * 16
        with np.load(RUN / f"{kind}_101/batch_{begin:06d}.npz", allow_pickle=False) as a:
            cam = a["cam"][index - begin, target]
            ga = a["gradact"][index - begin, target]
        fig = plt.figure(figsize=(13, 10), layout="constrained")
        grid = fig.add_gridspec(5, 3)
        for lead in range(12):
            ax = fig.add_subplot(grid[lead // 3, lead % 3])
            x = data.raw[index, lead]
            v = 0 if lead < 6 else 1 if lead < 9 else 2
            ax.imshow(
                cam[v][None],
                extent=(0, 10, float(x.min()), float(x.max())),
                aspect="auto",
                origin="lower",
                cmap="Reds",
                vmin=0,
                vmax=max(float(cam[:3].max()), np.finfo(np.float32).tiny),
                alpha=0.45,
            )
            ax.plot(np.arange(1000) / 100, x, color="#16324f", lw=0.65)
            ax.set(
                title=("I", "II", "III", "aVR", "aVL", "aVF", "V1", "V2", "V3", "V4", "V5", "V6")[
                    lead
                ],
                xlabel="Seconds",
                ylabel="mV",
            )
        ax = fig.add_subplot(grid[4, :])
        ax.bar(VIEWS, ga)
        ax.set(ylabel="Mean |gradient × embedding|")
        target_name = data.labels[target]
        status = (
            "PASS" if gates[kind][target_name, "CAM"] else "FAIL/UNSUPPORTED: do not interpret map"
        )
        fig.suptitle(
            f"{name}; {kind} seed101; CAM sanity {status}\n"
            "Overlay belongs to the lead-group view; temporal/frequency are not per-lead maps"
        )
        path = folder / (name + ".svg")
        fig.savefig(path, bbox_inches="tight", metadata={"Creator": "DMV-MAT ECG research"})
        plt.close(fig)
        inventory.append(
            dict(
                asset=name + ".svg",
                model=kind,
                seed=101,
                selection="fixed rule seed99103",
                location="gitignored local case figures",
                sanity=status,
            )
        )

    probabilities = scores("M5", cache["M5"][0]["logits"])
    thresholds = project_json(report_path("M5", 101), [("thresholds",)])[("thresholds",)]
    for j, label in enumerate(diagnosis.labels):
        tp = np.flatnonzero((diagnosis.y[:, j] == 1) & (probabilities[:, j] >= thresholds[j]))
        top = tp[np.argsort(-probabilities[tp, j], kind="stable")[:3]]
        remaining = np.setdiff1d(tp, top)
        random = rng.choice(remaining, min(3, len(remaining)), replace=False)
        for group, selected in (("confident", top), ("random", random)):
            for position, index in enumerate(selected, 1):
                draw(
                    diagnosis,
                    cache["M5"][0],
                    int(index),
                    j,
                    f"diagnosis_{label}_{group}_{position}",
                    "M5",
                )
    risk = cache["E2"][0]["logits"][:, 0]
    low, high = np.quantile(risk, [1 / 3, 2 / 3])
    categories = {
        "high_risk_death": (risk >= high) & prognosis.event,
        "low_risk_survivor": (risk <= low) & ~prognosis.event,
        "high_risk_normal_ECG": (risk >= high) & prognosis.normal,
    }
    for group, mask in categories.items():
        available = np.flatnonzero(mask)
        chosen = rng.choice(available, min(3, len(available)), replace=False)
        for position, index in enumerate(chosen, 1):
            draw(prognosis, cache["E2"][0], int(index), 0, f"prognosis_{group}_{position}", "E2")
    # Public inventory has opaque asset names, not record numbers or identifiers.
    return inventory


def main():
    scope = Scope()
    scope.install()
    seal(scope)
    torch.set_num_threads(4)
    for kind, seed in records():
        if not (RUN / f"{kind}_{seed}/COMPLETE.json").exists():
            raise RuntimeError("Incomplete explanation roster; no fabricated final report")
    data_d, data_p = Diagnosis(), Prognosis()
    for task, expected_n in (("diagnosis", data_d.n), ("prognosis", data_p.n)):
        folder = RUN / f"clinical_{task}"
        receipt = json.loads((folder / "COMPLETE.json").read_text())
        if receipt["N"] != expected_n or sha(folder / "segments.npz") != receipt["file_sha256"]:
            raise PermissionError("Delineation output/order binding changed")
    with np.load(RUN / "clinical_diagnosis/segments.npz", allow_pickle=False) as a:
        dmasks = a["masks"]
        dstatus = Counter(a["status"].tolist())
    with np.load(RUN / "clinical_prognosis/segments.npz", allow_pickle=False) as a:
        pmasks, measures = a["masks"], a["measures"]
        pstatus = Counter(a["status"].tolist())
    tables = {
        key: []
        for key in (
            "T1_view_importance",
            "T2_segment_enrichment",
            "T3_MI_territory",
            "T4_sanity_and_faithfulness",
            "T5_prognosis_importance",
            "T6_prognosis_associations",
        )
    }
    cache, all_gates = {}, {}
    for kind in ("M5", "M4", "E2", "E1"):
        data = data_d if kind in ("M5", "M4") else data_p
        cache[kind] = [summary(kind, seed) for seed in SEEDS]
        bootstrap = MetricBootstrap(data)
        rows, gates = collect_sanity(kind, data, cache[kind])
        tables["T4_sanity_and_faithfulness"] += rows
        tables["T4_sanity_and_faithfulness"] += frequency_sanity(scope, kind, data, cache[kind])
        tables["T4_sanity_and_faithfulness"] += faithfulness(
            kind, data, cache[kind], bootstrap, gates
        )
        all_gates[kind] = gates
        if kind in ("M5", "M4"):
            tables["T1_view_importance"] += importance(kind, data, cache[kind], bootstrap)
            alignment, territory = diagnostic_alignment(kind, data, cache[kind], dmasks, gates)
            tables["T2_segment_enrichment"] += alignment
            tables["T3_MI_territory"] += territory
        else:
            tables["T5_prognosis_importance"] += importance(kind, data, cache[kind], bootstrap)
            tables["T5_prognosis_importance"] += importance(
                kind,
                data,
                cache[kind],
                MetricBootstrap(data, data.normal),
                use=data.normal,
                subgroup="normal_ECG",
            )
            rows, _ = prognosis_details(kind, data, cache[kind], pmasks, gates)
            tables["T5_prognosis_importance"] += rows
            tables["T6_prognosis_associations"] += association_rows(
                kind, data, cache[kind], measures
            )
        print("XAI_AGGREGATES_COMPLETE", kind, flush=True)
    aggregate_figures(tables, cache)
    cases = case_figures(data_d, data_p, cache, all_gates)
    titles = {
        "T1_view_importance": "T1 — diagnosis view importance",
        "T2_segment_enrichment": "T2 — diagnosis segment enrichment and fixed expectations",
        "T3_MI_territory": "T3 — MI lead-territory comparisons",
        "T4_sanity_and_faithfulness": "T4 — all sanity checks, agreement and faithfulness",
        "T5_prognosis_importance": "T5 — prognosis view, segment and covariate importance",
        "T6_prognosis_associations": "T6 — age/sex-adjusted ECG associations",
    }
    doc = [
        "# Phase 9 — explainable ECG models (validation only)",
        "",
        "**No training, fine-tuning, locked-test access or test scoring.** All twelve source "
        "checkpoint hashes were verified against their existing fit receipts before loading. "
        "Original parameters and BatchNorm states were checked unchanged after each model analysis.",
        "",
        "[Fixed analysis plan](XAI_ANALYSIS_PLAN.md). M5/E2 are primary; M4/E1 are secondary. "
        "Every model uses seeds101/202/303. Source training ECGs were used only for fixed "
        "replacement embedding means; training outcomes were not decoded.",
        "",
        f"Diagnosis: fold9 N={data_d.n}, patients={len(np.unique(data_d.groups))}. "
        f"Prognosis sampling: {json.dumps(data_p.sampling, sort_keys=True)}. "
        "The mortality sample is case-enriched; its C-index is not the population validation C-index. "
        "All observed validation deaths are included, irrespective of event horizon.",
        "",
        f"Lead-II delineation: diagnosis {dict(dstatus)}; prognosis {dict(pstatus)}. "
        "Missing/reversed boundaries and constant attribution maps are excluded from their "
        "respective denominators, never filled with artificial waves or zero correlations.",
        "",
        "## Methods and interpretation",
        "",
        "Grad-CAM targets the final convolution / residual MS-block and the existing output "
        "logit or Cox log-risk. Frequency CAM is kept separate from time attribution. "
        "Its own parameter-randomisation correlations are reported; time deletion/insertion "
        "does not validate a frequency map. Raw frequency maps are not physiological evidence. "
        "IG differentiates all ECG-derived views at 50 fixed nodes from normalized zero. "
        "Tables report per-record agreement and completeness error. Ablation replaces a "
        "view embedding with its original-training mean, never a validation-derived mean. "
        "Age/sex permutations use one fixed shuffle; the intervals condition on that shuffle.",
        "",
        "CIs use1,000 paired patient-group replicates, seed99102, conditional on three existing "
        "models. Mean metrics are means of per-seed metrics, not probability ensembles. "
        "Segment summaries average available seed-specific values within a patient first. "
        "Physiological interpretation is blocked when randomisation or faithfulness fails. "
        "All raw/null/negative results are retained. Support flags are exploratory, pointwise "
        "and do not establish clinical or causal validation.",
        "",
    ]
    coverage = []
    for task, masks in (("diagnosis", dmasks), ("prognosis", pmasks)):
        for j, segment in enumerate(SEGMENTS):
            fractions = masks[:, j].mean(-1)
            coverage.append(
                dict(
                    task=task,
                    segment=segment,
                    records=len(masks),
                    positive_duration_records=int((fractions > 0).sum()),
                    mean_time_share=float(fractions.mean()),
                    median_time_share=float(np.median(fractions)),
                )
            )
    doc += ["## Delineation coverage", "", export("DELINEATION_COVERAGE", coverage), ""]
    execution = []
    for kind, seed in records():
        r = json.loads((RUN / f"{kind}_{seed}/COMPLETE.json").read_text())
        epoch = project_json(report_path(kind, seed), [("selected_epoch",)]).get(
            ("selected_epoch",)
        )
        execution.append(
            dict(
                model=kind,
                seed=seed,
                records=r.get("N"),
                training_mean_records=r.get("training_mean_N"),
                selected_original_epoch=epoch,
                seconds=r.get("seconds"),
                checkpoint_hash_verified=r.get("checkpoint_verified"),
                model_state_unchanged=r.get("model_state_unchanged"),
            )
        )
    doc += [
        "## Checkpoint verification and execution",
        "",
        export("EXECUTION_SUMMARY", execution),
        "",
    ]
    for name, rows in tables.items():
        doc += ["## " + titles[name], "", export(name, rows), ""]
    doc += ["## Figure inventory", "", "Public aggregate assets:", ""]
    for p in sorted(FIGURES.glob("*.svg")):
        doc += [f"- [{p.name}](figures/{p.name})"]
    doc += [
        "",
        f"Local-only case figures: **{len(cases)}**. They are not in this public directory.",
        "",
        export("LOCAL_CASE_FIGURE_INDEX", cases),
        "",
        "Individual waveform examples and per-record maps are in the gitignored Phase9 "
        "case-figure directory. Opaque names replace identifiers. The fixed rule uses seed101 "
        "for examples, with seed99103 random sampling; seed101 is not selected by explanation quality.",
        "",
        "## Limitations and failures",
        "",
        "Saliency is not causal; methods can disagree or fail sanity checks. Replacing "
        "embeddings or deleting ECG segments creates out-of-distribution inputs. "
        "The frequency view cannot be localised to beats. Time CAM has native feature strides "
        "of80ms (M4) and40ms (M5); interpolation to1000 samples does not restore temporal resolution. "
        "QRS overlap does not prove Q-wave "
        "recognition. NeuroKit boundaries and intervals at100Hz over10s are noisy; "
        "coverage is a selection condition, especially for abnormal rhythms. "
        "CODE diagnostic annotations are automatic; mortality is all-cause, not cardiovascular-specific. "
        "normal_ecg is a publisher label, not an independent normality assessment. "
        "This is validation reuse, not external confirmation, and the mortality sample deliberately "
        "over-represents deaths. Earlier SSL included some unlabelled development-validation ECGs. "
        "Source/seed uncertainty is conditional and SSL seed variance is unestimated. "
        "True-positive enrichment describes detected annotation-positive cases, not every affected ECG. "
        "Positive CAM omits protective evidence, whereas absolute IG includes both signs.",
        "",
        "The initial delineation subprocess could not import NeuroKit because the new private "
        "dependency directory was missing read-only directory-scan permission. The guard was "
        "corrected only for that dependency directory; clinical access remained an exact "
        "allowlist. Original logs/failure receipts were preserved. No model was trained or "
        "changed, and no test payload was opened during this recovery. Initial M5 processes "
        "loaded the earlier import/metadata guard; later processes use its narrower projection "
        "and fit-identity checks. Attribution and perturbation numerical routines were unchanged. "
        "The per-job public_binding hashes were measured at completion, not an immutable "
        "as-run executable seal. This validation study does not claim committed preregistration.",
        "",
        "Sources: [Grad-CAM](https://arxiv.org/abs/1610.02391), "
        "[Integrated Gradients](https://arxiv.org/abs/1703.01365), "
        "[Adebayo et al.](https://proceedings.neurips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html), "
        "[NeuroKit2](https://doi.org/10.3758/s13428-020-01516-y).",
        "",
    ]
    (DOCS / "XAI_RESULTS.md").write_text("\n".join(doc))
    if not (RUN / "REPORT_COMPLETE.json").exists():
        new_json(
            RUN / "REPORT_COMPLETE.json",
            dict(
                checkpoints=12,
                diagnosis_N=data_d.n,
                prognosis_sampling=data_p.sampling,
                public_tables={k: len(v) for k, v in tables.items()},
                local_cases=len(cases),
                public_figures=len(list(FIGURES.glob("*.svg"))),
                no_test_access=True,
                no_training=True,
                no_commits=True,
            ),
        )
    print("PHASE9_REPORT_COMPLETE", DOCS / "XAI_RESULTS.md", flush=True)


if __name__ == "__main__":
    main()
    from .finish import finish

    finish()
