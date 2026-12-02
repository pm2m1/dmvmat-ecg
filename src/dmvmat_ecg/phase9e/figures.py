"""Render existing time/frequency arrays; no inference or attribution imports."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FOOTER = (
    "Grad-CAM of E2 (passed randomisation). Illustrative; associational, not causal. "
    "The frequency view was the most important for prognosis (Phase 9)."
)
SAMPLE = "Tertiles: death-enriched validation sample (all 1,326 deaths + 4,000 survivors); not clinical risk cut-offs."


def scale_map(values, size):
    values = np.asarray(values, dtype=np.float64)
    if values.shape != (size,) or not np.isfinite(values).all():
        raise ValueError("Unexpected saved CAM dimension/values")
    span = np.ptp(values)
    return np.zeros_like(values) if span == 0 else (values - values.min()) / span


def title(case):
    if case["group"] == "low_risk_survivor":
        group = f"Bottom third (≤ {case['lower_cutoff']:.6f}) — survivor case"
    else:
        group = f"Top third of predicted risk (≥ {case['upper_cutoff']:.6f})"
        group += " — normal ECG" if case["group"] == "high_risk_normal_ECG" else " — death case"
    return (
        f"{group}\npredicted 3-year death risk = {case['risk3']:.4f} | outcome: {case['outcome']}"
    )


def footnotes(case):
    lines = [
        FOOTER,
        f"Observed 3-year mortality in Phase 8 development data: {case['development_rate']:.2f}%; risk ratio vs the low-risk case shown: {case['risk_ratio']:.2f}×",
        "Rate: known 3-year status only; early censoring excluded. Ratio: model predictions, not an observed relative-risk estimate.",
    ]
    if case["group"] == "high_risk_death":
        lines.append(
            "Time-domain Grad-CAM is zero (no positive evidence in the V4–V6 view); kept under the fixed selection rule."
        )
    return lines


def draw(fig, axes, case, frequency=False):
    size = 396 if frequency else 400
    heat = scale_map(case["frequency_cam" if frequency else "time_cam"], size)
    signal = np.asarray(case["spectrum" if frequency else "wave"])
    if signal.shape != (size,) or not np.isfinite(signal).all():
        raise ValueError("Invalid original input curve")
    x = np.arange(5, 401) / 10 if frequency else np.arange(400) / 100
    extent = (0.5, 40) if frequency else (0, 4)
    pad = max(float(np.ptp(signal)) * 0.12, 0.01 if frequency else 0.05)
    lo, hi = float(signal.min()) - pad, float(signal.max()) + pad
    xlabel = "Frequency (Hz)" if frequency else "Time (s)"
    ylabel = "Mean input log-spectrum" if frequency else "Lead V5 (mV)"
    for ax in axes:
        ax.set(xlim=extent, xlabel=xlabel)
    for ax in (axes[0], axes[2]):
        ax.set(ylim=(lo, hi), ylabel=ylabel)
    axes[0].plot(x, signal, color="black", lw=0.8)
    axes[0].grid(alpha=0.18)
    axes[0].set_title("Original spectrum (12-lead mean)" if frequency else "Original ECG (V5)")
    im = axes[1].imshow(
        heat[None],
        extent=(*extent, 0, 1),
        origin="lower",
        aspect="auto",
        cmap="jet",
        vmin=0,
        vmax=1,
        interpolation="nearest",
    )
    axes[1].set(title="Frequency-view Grad-CAM" if frequency else "V4–V6-view Grad-CAM", yticks=[])
    if frequency and not case.get("frequency_randomisation_supported", False):
        axes[1].set_title("Frequency-view Grad-CAM\nIncomplete randomisation support", fontsize=9)
    fig.colorbar(im, ax=axes[1], fraction=0.04, pad=0.025, ticks=[0, 0.5, 1], label="Scaled CAM")
    axes[2].imshow(
        heat[None],
        extent=(*extent, lo, hi),
        origin="lower",
        aspect="auto",
        cmap="jet",
        vmin=0,
        vmax=1,
        interpolation="nearest",
        alpha=0.5,
    )
    axes[2].plot(x, signal, color="black", lw=0.8)
    axes[2].set_title("Overlay")
    if frequency:
        f = case["hr_frequency"]
        if not np.isfinite(f) or not 0.5 <= f <= 40:
            raise ValueError("Saved HR marker outside plotted spectrum; do not replace case")
        for ax in axes:
            ax.axvline(f, color="#444444", ls="--", lw=1, label="HR/60")
        axes[0].legend(loc="upper right", fontsize=8)


def save(fig, folder, stem):
    paths = []
    for suffix in ("svg", "png"):
        p = folder / f"{stem}.{suffix}"
        fig.savefig(
            p,
            dpi=300,
            metadata={"Creator": "DMV-MAT ECG research"}
            if suffix == "svg"
            else {"Software": "DMV-MAT ECG research"},
        )
        paths.append(p)
    plt.close(fig)
    return paths


def render(cases, folder):
    folder.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9,
            "svg.fonttype": "none",
            "svg.hashsalt": "phase9e-prognosis-triptych",
        }
    )
    files = []
    for case in cases:
        fig, axes = plt.subplots(2, 3, figsize=(14.4, 8.6))
        fig.subplots_adjust(left=0.055, right=0.98, top=0.77, bottom=0.23, hspace=0.70, wspace=0.34)
        draw(fig, axes[0], case)
        draw(fig, axes[1], case, frequency=True)
        fig.suptitle(title(case), y=0.98, fontsize=12)
        fig.text(
            0.5,
            0.875,
            "E2 P-patient seed 101 · development validation · fixed first case · V5: first 4 s · spectrum: full 10-s input",
            ha="center",
            fontsize=9,
        )
        fig.text(0.5, 0.84, SAMPLE, ha="center", fontsize=9)
        for i, line in enumerate(footnotes(case)):
            fig.text(0.5, 0.135 - i * 0.032, line, ha="center", fontsize=8)
        files.extend(save(fig, folder, f"prognosis_{case['group']}_1_triptych"))
    fig = plt.figure(figsize=(14.4, 24))
    outer = fig.add_gridspec(3, 1, left=0.055, right=0.98, top=0.88, bottom=0.11, hspace=0.55)
    fig.suptitle(
        "Illustrative prognosis Grad-CAM triptychs — E2 P-patient seed 101", y=0.985, fontsize=14
    )
    fig.text(
        0.5,
        0.955,
        "Development validation only · fixed first cases · V5: first 4 s · frequency: original full 10-s input",
        ha="center",
        fontsize=10,
    )
    fig.text(0.5, 0.933, SAMPLE, ha="center", fontsize=10)
    for i, case in enumerate(cases):
        grid = outer[i].subgridspec(2, 3, hspace=0.70, wspace=0.34)
        axes = np.array([[fig.add_subplot(grid[r, c]) for c in range(3)] for r in range(2)])
        draw(fig, axes[0], case)
        draw(fig, axes[1], case, frequency=True)
        fig.text(0.5, axes[0, 0].get_position().y1 + 0.027, title(case), ha="center", fontsize=11)
        for j, line in enumerate(footnotes(case)):
            fig.text(
                0.5, axes[1, 0].get_position().y0 - 0.025 - j * 0.012, line, ha="center", fontsize=8
            )
    files.extend(save(fig, folder, "prognosis_three_case_triptych"))
    return files
