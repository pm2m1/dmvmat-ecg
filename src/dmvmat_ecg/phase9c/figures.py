"""Class-vs-NORM aggregate figures; no clinical reads or model calls."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from dmvmat_ecg.phase9.data import LABELS
from dmvmat_ecg.phase9b.lead_math import LEADS

from .inputs import DOCS, RUN


def save(name):
    plt.savefig(
        DOCS / "figures" / f"{name}.svg",
        bbox_inches="tight",
        metadata={"Creator": "DMV-MAT ECG research"},
    )
    (RUN / "qa").mkdir(exist_ok=True)
    plt.savefig(RUN / "qa" / f"{name}.png", dpi=130, bbox_inches="tight")
    plt.close()


def lead_heatmap(matrices, lead_gates):
    fig, axes = plt.subplots(1, 2, figsize=(18, 6.5), layout="constrained")
    groups = (*LABELS, "IMI_only", "AMI_ASMI_only")
    bound = max(float(np.nanmax(np.abs(v))) for v in matrices.values())
    bound = max(bound, 0.001)
    labels = [
        g.replace("_", " ")
        + (" [not faithful]" if not lead_gates["MI" if g.endswith("only") else g] else "")
        for g in groups
    ]
    for ax, key, title in zip(
        axes,
        ("lead_signed", "lead_abs"),
        ("Signed IG share − NORM share", "Absolute IG share − NORM share"),
        strict=True,
    ):
        a = np.array(matrices[key])
        im = ax.imshow(
            a,
            cmap=plt.colormaps["RdBu_r"].with_extremes(bad="#dddddd"),
            vmin=-bound,
            vmax=bound,
            aspect="auto",
        )
        for i in range(7):
            for j in range(12):
                if np.isfinite(a[i, j]):
                    ax.text(
                        j,
                        i,
                        f"{a[i, j]:+.3f}",
                        ha="center",
                        va="center",
                        fontsize=7,
                        color="white" if abs(a[i, j]) > 0.65 * bound else "black",
                    )
                else:
                    ax.text(j, i, "N/A", ha="center", va="center", fontsize=7)
        ax.set(
            xticks=range(12), xticklabels=LEADS, yticks=range(7), yticklabels=labels, title=title
        )
    fig.colorbar(im, ax=axes, shrink=0.65, label="Class minus head-matched NORM lead share")
    fig.suptitle(
        "Exploratory, specified after Phase 9/9b results — PTB-XL fold9 only\nLead II also feeds the temporal view; IG includes derived temporal/frequency paths.\nPointwise patient-bootstrap CIs in T9; no anatomical localisation.",
        fontsize=13,
    )
    save("lead_importance_heatmap")


def beats(panels, gates):
    fig = plt.figure(figsize=(16, 16), layout="constrained")
    grid = fig.add_gridspec(2, 3)
    x = np.arange(-25, 46) * 10
    colours = {"IG": "#d95f02", "CAM": "#1b9e77"}
    for panel, p in panels.items():
        sub = grid[panel // 3, panel % 3].subgridspec(3, 1, height_ratios=(1, 1, 1.3))
        signal, mean, contrast = [fig.add_subplot(sub[i]) for i in range(3)]
        signal.plot(x, p["wave"], color="#153e60", lw=1.5)
        title = f"{p['label']}, lead {p['lead']}"
        if p["label"] == "MI":
            title += "\nCAM failed sanity — do not interpret"
        signal.set(title=title, ylabel="Median beat (mV)")
        b = p["bounds"]
        for segment, left, right, colour in (
            ("P", 0, 1, "#abd9e9"),
            ("QRS", 2, 3, "#fdae61"),
            ("ST", 3, 4, "#d9ef8b"),
            ("T", 4, 5, "#d0b4df"),
        ):
            if np.isfinite(b[[left, right]]).all() and b[left] < b[right]:
                for ax in (signal, mean, contrast):
                    ax.axvspan(b[left], b[right], color=colour, alpha=0.15)
                signal.text(
                    (b[left] + b[right]) / 2,
                    0.94,
                    segment,
                    transform=signal.get_xaxis_transform(),
                    ha="center",
                    va="top",
                    fontsize=8,
                )
        for method, result in p["curves"].items():
            label = (
                "|IG|"
                if method == "IG"
                else "limb-view CAM"
                if p["lead"] == "II"
                else "V1-V3-view CAM"
            )
            passed = gates[p["label"], method]
            if not passed:
                label += " [sanity failed]"
            colour = colours[method] if passed else "gray"
            line = "-" if passed else "--"
            mean.plot(x, result["case"], color=colour, ls=line, label=f"class {label}")
            mean.plot(x, result["control"], color=colour, ls=":", alpha=0.75, label=f"NORM {label}")
            contrast.plot(x, result["difference"], color=colour, ls=line, label=label)
            contrast.fill_between(
                x, result["CI95_low"], result["CI95_high"], color=colour, alpha=0.18
            )
            if not np.isfinite(result["difference"]).any():
                contrast.text(
                    0.02,
                    0.95 - (0.12 if method == "IG" else 0),
                    f"{label}: contrast N/A",
                    transform=contrast.transAxes,
                    va="top",
                    fontsize=8,
                )
        contrast.axhline(0, color="black", lw=0.8)
        contrast.set(xlabel="Milliseconds relative to R", ylabel="Class − NORM attribution mass")
        mean.set(ylabel="Mean attribution mass / sample")
        mean.legend(fontsize=7)
        contrast.legend(fontsize=8)
        for ax in (signal, mean, contrast):
            ax.set_xlim(-250, 450)
            ax.axvline(0, color="black", ls=":", lw=0.6)
    fig.suptitle(
        "Exploratory, specified after Phase 9/9b results — head-matched class versus NORM\nPatient-balanced beats and saliency; pointwise 95% patient-bootstrap bands, not simultaneous bands\nOnly supported class-vs-NORM differences are considered; saliency is not causal.",
        fontsize=13,
    )
    save("beat_averaged_saliency")


def method_comparison(rows):
    methods = ("CAM", "IG", "Gradient", "SmoothGrad")
    segments = ("P", "QRS", "ST", "T", "ST+T")
    matrices = []
    for method in methods:
        matrices.append(
            np.array(
                [
                    [
                        next(
                            r["difference"]
                            for r in rows
                            if r.get("kind") == "segment_enrichment_class_minus_NORM"
                            and r["method"] == method
                            and r["label"] == label
                            and r["segment"] == segment
                        )
                        for segment in segments
                    ]
                    for label in LABELS
                ],
                dtype=float,
            )
        )
    bound = max(max(float(np.nanmax(np.abs(a))), 0.001) for a in matrices)
    fig, axes = plt.subplots(1, 4, figsize=(17, 5.3), layout="constrained")
    for ax, method, a in zip(axes, methods, matrices, strict=True):
        im = ax.imshow(
            a,
            cmap=plt.colormaps["RdBu_r"].with_extremes(bad="#dddddd"),
            vmin=-bound,
            vmax=bound,
            aspect="auto",
        )
        for i, label in enumerate(LABELS):
            for j, segment in enumerate(segments):
                row = next(
                    r
                    for r in rows
                    if r.get("kind") == "segment_enrichment_class_minus_NORM"
                    and r["method"] == method
                    and r["label"] == label
                    and r["segment"] == segment
                )
                failed = row["method_gate"] != "PASS"
                supported = row["CI95_low"] is not None and (
                    row["CI95_low"] > 0 or row["CI95_high"] < 0
                )
                suffix = " ×" if failed else " *" if supported else ""
                ax.text(
                    j,
                    i,
                    f"{a[i, j]:+.2f}{suffix}" if np.isfinite(a[i, j]) else "N/A",
                    ha="center",
                    va="center",
                    fontsize=8,
                    color="white" if abs(a[i, j]) > 0.65 * bound else "black",
                )
        ax.set(
            title=method, xticks=range(5), xticklabels=segments, yticks=range(5), yticklabels=LABELS
        )
    fig.colorbar(im, ax=axes, shrink=0.7, label="Enrichment: class minus head-matched NORM")
    fig.suptitle(
        "Exploratory, specified after Phase 9/9b results — validation only\n× sanity failed: do not interpret; * pointwise CI excludes zero (unadjusted)\nRaw QRS overlap is not evidence for disease-specific model behaviour.",
        fontsize=12,
    )
    save("method_bias_comparison")
