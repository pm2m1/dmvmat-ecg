"""Aggregate exploratory vector figures; never new attribution computations."""

import shutil
import xml.etree.ElementTree as ET

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import Normalize
from matplotlib.patches import Circle, PathPatch, Polygon
from matplotlib.path import Path

from dmvmat_ecg.phase4.safety import sha

from .inputs import CASES, DOCS, ORIGINAL, RUN
from .lead_math import TERRITORIES


def save(name):
    out = DOCS / "figures" / (name + ".svg")
    plt.savefig(out, bbox_inches="tight", metadata={"Creator": "DMV-MAT ECG research"})
    (RUN / "qa").mkdir(exist_ok=True)
    plt.savefig(RUN / "qa" / (name + ".png"), dpi=130, bbox_inches="tight")
    plt.close()


def heart_maps(summaries):
    groups = ("NORM", "MI", "STTC", "CD", "HYP", "IMI_only", "AMI_ASMI_only")
    fig, axes = plt.subplots(2, 7, figsize=(22, 8.2), layout="constrained")
    maximum = max(float(np.nanmax(s["territories"])) for s in summaries.values())
    norm, cmap = Normalize(0, max(0.01, maximum)), plt.colormaps["YlOrRd"]
    outline = Path(
        [
            (0, -1),
            (-1, 0),
            (-1, 0.8),
            (-0.5, 0.85),
            (-0.2, 0.9),
            (0, 0.7),
            (0, 0.6),
            (0.3, 1),
            (0.9, 1),
            (1, 0.5),
            (1, 0.15),
            (0.5, -0.5),
            (0, -1),
        ],
        [Path.MOVETO] + [Path.CURVE4] * 12,
    )
    regions = (
        ("inferior", [(-1, -1), (1, -1), (1, -0.15), (-1, -0.15)], (0, -0.48), "II, III, aVF"),
        ("high_lateral", [(-1, 0.3), (0, 0.3), (0, 1), (-1, 1)], (-0.48, 0.55), "I, aVL"),
        ("septal", [(-1, -0.15), (0, -0.15), (0, 0.3), (-1, 0.3)], (-0.4, 0.07), "V1, V2"),
        ("anterior", [(0, -0.15), (1, -0.15), (1, 0.3), (0, 0.3)], (0.43, 0.07), "V3, V4"),
        ("low_lateral", [(0, 0.3), (1, 0.3), (1, 1), (0, 1)], (0.48, 0.55), "V5, V6"),
    )
    for row, adjustment in enumerate(("raw", "amplitude_adjusted")):
        for col, group in enumerate(groups):
            ax = axes[row, col]
            s = summaries[group, adjustment]
            ax.add_patch(PathPatch(outline, facecolor="white", edgecolor="black", lw=1.3))
            for name, vertices, position, leads in regions:
                value = s["territories"][list(TERRITORIES).index(name)]
                patch = Polygon(vertices, facecolor=cmap(norm(value)), edgecolor="white", lw=1)
                patch.set_clip_path(outline, ax.transData)
                ax.add_patch(patch)
                text_colour = "white" if norm(value) > 0.67 else "black"
                ax.text(
                    *position,
                    f"{name.replace('_', ' ')}\n{leads}\n{value:.3f}",
                    ha="center",
                    va="center",
                    fontsize=7.5,
                    color=text_colour,
                )
            ax.add_patch(PathPatch(outline, facecolor="none", edgecolor="black", lw=1.2))
            value = s["territories"][5]
            ax.add_patch(Circle((0.73, -0.7), 0.2, facecolor=cmap(norm(value)), edgecolor="black"))
            ax.text(
                0.73,
                -0.7,
                f"aVR\n{value:.3f}",
                ha="center",
                va="center",
                fontsize=7,
                color="white" if norm(value) > 0.67 else "black",
            )
            n = int(np.isfinite(s["patient_values"]).all(-1).sum())
            ax.set(
                title=f"{group.replace('_', ' ')}\nN={n} patients",
                xlim=(-1.1, 1.1),
                ylim=(-1.38, 1.1),
                aspect="equal",
            )
            if not s["faithful"]:
                ax.text(
                    0,
                    -1.18,
                    "not faithful\ndo not interpret",
                    ha="center",
                    va="center",
                    color="darkred",
                    fontsize=8,
                    weight="bold",
                )
            if col == 0:
                ax.text(
                    -0.12,
                    0.5,
                    adjustment.replace("_", " "),
                    rotation=90,
                    transform=ax.transAxes,
                    ha="right",
                    va="center",
                    fontsize=10,
                )
            ax.axis("off")
    fig.colorbar(
        plt.cm.ScalarMappable(norm=norm, cmap=cmap),
        ax=axes,
        orientation="horizontal",
        shrink=0.5,
        label="Mean patient IG territory share (same scale in both rows)",
        fraction=0.04,
    )
    fig.suptitle(
        "Exploratory, specified after Phase 9 results — validation only\n"
        "Lead-territory schematic of IG attribution; not anatomical localisation.\n"
        "Deletion checks rank raw IG; amplitude-adjusted rankings are not separately tested.",
        fontsize=15,
    )
    save("heart_territory_maps")


def beat_figure(beats):
    fig = plt.figure(figsize=(15, 11), layout="constrained")
    grid = fig.add_gridspec(2, 3)
    x = np.arange(-25, 46) * 10
    colours = {"P": "#abd9e9", "QRS": "#fdae61", "ST": "#d9ef8b", "T": "#d0b4df"}
    for panel, result in beats.items():
        sub = grid[panel // 3, panel % 3].subgridspec(2, 1, height_ratios=(1, 1.2))
        ax, maps = fig.add_subplot(sub[0]), fig.add_subplot(sub[1])
        ax.plot(x, result["wave"], color="#153e60", lw=1.6)
        title = f"{result['label']}, lead {result['lead']}"
        if result["label"] == "MI":
            title += "\nCAM: failed sanity — do not interpret"
        ax.set(title=title, ylabel="Median signal (mV)", xlim=(-250, 450))
        maps.plot(x, result["IG"], label="|IG|", color="#d95f02", lw=1.8)
        maps.plot(
            x,
            result["CAM"],
            label="View CAM (failed sanity)" if result["label"] == "MI" else "View CAM",
            color="gray" if result["label"] == "MI" else "#1b9e77",
            ls="--" if result["label"] == "MI" else "-",
        )
        b = result["bounds"]
        for name, left, right in (("P", 0, 1), ("QRS", 2, 3), ("ST", 3, 4), ("T", 4, 5)):
            if np.isfinite(b[[left, right]]).all() and b[left] < b[right]:
                for a in (ax, maps):
                    a.axvspan(b[left], b[right], color=colours[name], alpha=0.18)
                    a.axvline(b[left], color=colours[name], lw=0.7)
                    a.axvline(b[right], color=colours[name], lw=0.7)
                ax.text(
                    (b[left] + b[right]) / 2,
                    0.95,
                    name,
                    transform=ax.get_xaxis_transform(),
                    ha="center",
                    va="top",
                    fontsize=8,
                )
        for a in (ax, maps):
            a.axvline(0, color="black", ls=":", lw=0.8)
            a.set_xlim(-250, 450)
        maps.set(xlabel="Milliseconds relative to R peak", ylabel="Mean attribution mass / sample")
        maps.legend(fontsize=8)
    fig.suptitle(
        "Exploratory, specified after Phase 9 results — PTB-XL fold9 true positives\nPatient-balanced median beats and mean saliency; shaded segments use mean delineation boundaries",
        fontsize=13,
    )
    save("beat_averaged_saliency")


def make_figures(summaries, beats):
    plt.rcParams.update({"font.size": 10, "svg.fonttype": "none"})
    heart_maps(summaries)
    beat_figure(beats)


def copy_cases():
    target = DOCS / "figures/cases"
    target.mkdir(exist_ok=True)
    copied = []
    for name in CASES:
        source = ORIGINAL / "case_figures" / name
        text = " ".join(ET.parse(source).getroot().itertext())
        label = name.split("_")[1]
        if (
            name.removesuffix(".svg") not in text
            or "M5 seed101" not in text
            or "CAM sanity PASS" not in text
        ):
            raise PermissionError("Author-selected case title/model/sanity mismatch")
        if any(x in text for x in ("/Users/", "patient_id", "ecg_id", "ResearchPrivate")):
            raise PermissionError("Case figure contains identifying metadata")
        dest = target / name
        if dest.exists() and sha(dest) != sha(source):
            raise FileExistsError("Different existing case preserved")
        if not dest.exists():
            shutil.copyfile(source, dest)
        if sha(source) != sha(dest):
            raise PermissionError("Case copy changed")
        copied.append(dict(asset=name, label=label, sha256=sha(dest), newly_bound=True))
    (target / "README.md").write_text(
        "# Existing Phase 9 case illustrations\n\n"
        "**Exploratory, specified after Phase 9 results; validation only.**\n\n"
        "Two author-selected open-data fold-9 examples, copied byte-for-byte from the "
        "existing M5 seed101 case figures. Both pass their existing class CAM sanity "
        "gate. View overlays are not per-lead explanations or anatomical localisation. "
        "Opaque case names contain no participant identifiers. These are existing Phase 9 "
        "artwork, not newly calculated Phase 9b attribution maps.\n\n"
        "- [CD](diagnosis_CD_confident_1.svg)\n"
        "- [HYP](diagnosis_HYP_confident_1.svg)\n"
    )
    return copied
