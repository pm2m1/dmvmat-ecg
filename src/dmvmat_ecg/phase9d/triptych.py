"""No model construction, forward passes or attribution: saved-map artwork only."""

import csv
import json
import os
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.data import LABELS, ROOT, SOURCE, prepare_checkpoint, report_path
from dmvmat_ecg.phase9.data import RUN as OLD

RUN = ROOT / "private/phase9d_run"
DOCS = ROOT / "docs/phase9"
FIGURES = DOCS / "figures/triptych"
BASE = "089cfbe02f9e4e6f0e862fe15db0adf312705f2d"
CASES = {
    "NORM": (1, 0, "II", "limb"),
    "STTC": (10, 2, "V5", "V4–V6"),
    "CD": (6, 1, "V1", "V1–V3"),
    "HYP": (10, 2, "V5", "V4–V6"),
}


class Scope:
    """Only saved M5/101 arrays and the fold-9 bundle; no test capability."""

    def __init__(self):
        self.exact = {
            report_path("M5", 101),
            OLD / "M5_101/COMPLETE.json",
            ROOT / "private/cache/validation_meta.npz",
        }
        self.exact |= {
            SOURCE / p for p in ("MANIFEST.json", "source_stop_x.npy", "source_stop_records.json")
        }
        self.exact |= {OLD / f"case_figures/diagnosis_{c}_confident_1.svg" for c in CASES}
        self.access = set()

    def install(self):
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        sys.addaudithook(self.check)

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Phase9d is offline and validation-only")
        if (
            event not in ("open", "os.listdir", "os.scandir")
            or not args
            or not isinstance(args[0], (str, bytes, os.PathLike))
        ):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not any(p.is_relative_to(ROOT / x) for x in ("private", "data", "results")):
            return
        if p.resolve() != p:
            raise PermissionError("Symlinked clinical path")
        if p.is_relative_to(RUN):
            return
        writing = (
            event == "open"
            and isinstance(args[2], int)
            and bool(args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        )
        if not writing and event == "open" and p in self.exact:
            self.access.add(str(p.relative_to(ROOT)))
            return
        raise PermissionError("Outside Phase9d read-only validation allowlist")


def scale_map(values):
    """Min-max the displayed four-second map, never the waveform."""
    values = np.asarray(values, dtype=np.float64)
    if values.shape != (400,) or not np.isfinite(values).all():
        raise ValueError("Expected a finite four-second CAM")
    span = float(np.ptp(values))
    return np.zeros_like(values) if span == 0 else (values - values.min()) / span


def confident_first(y, probabilities, thresholds):
    """Identical stable top-TP rule to Phase9 case_figures; no reselection."""
    if y.shape != probabilities.shape or y.shape != (2146, 5) or len(thresholds) != 5:
        raise ValueError("Original fold9 shapes required")
    selected = {}
    for label in CASES:
        j = LABELS.index(label)
        tp = np.flatnonzero((y[:, j] == 1) & (probabilities[:, j] >= thresholds[j]))
        if not len(tp):
            raise ValueError("No true positive for fixed case")
        selected[label] = int(tp[np.argsort(-probabilities[tp, j], kind="stable")[0]])
    return selected


def footer(view):
    return (
        f"Grad-CAM of the {view} view (shared by its leads). "
        "Illustrative: within-beat timing was method-dependent (Phase 9c); "
        "lead/view importance is the validated finding."
    )


def draw_row(fig, axes, case):
    wave, heat = case["wave"], scale_map(case["cam"])
    if wave.shape != (400,) or not np.isfinite(wave).all():
        raise ValueError("Expected finite physical mV trace")
    pad = max(float(np.ptp(wave)) * 0.12, 0.05)
    lo, hi = float(wave.min()) - pad, float(wave.max()) + pad
    time = np.arange(400) / 100
    for ax in axes:
        ax.set(xlim=(0, 4), xlabel="Time (s)")
    for ax in (axes[0], axes[2]):
        ax.set(ylim=(lo, hi), ylabel=f"Lead {case['lead']} (mV)")
    axes[0].plot(time, wave, color="black", lw=0.8)
    axes[0].set_title("Original ECG")
    axes[0].grid(alpha=0.18)
    im = axes[1].imshow(
        heat[None, :],
        aspect="auto",
        extent=(0, 4, 0, 1),
        origin="lower",
        cmap="jet",
        vmin=0,
        vmax=1,
        interpolation="nearest",
    )
    axes[1].set(title="Grad-CAM heatmap", yticks=[])
    fig.colorbar(im, ax=axes[1], fraction=0.04, pad=0.025, ticks=[0, 0.5, 1], label="Scaled CAM")
    axes[2].imshow(
        heat[None, :],
        aspect="auto",
        extent=(0, 4, lo, hi),
        origin="lower",
        cmap="jet",
        vmin=0,
        vmax=1,
        alpha=0.5,
        interpolation="nearest",
    )
    axes[2].plot(time, wave, color="black", lw=0.8)
    axes[2].set_title("Overlay")


def title(case):
    return f"True: {case['label']} | Predicted: {case['label']} (p = {case['probability']:.4f})"


def render(cases, folder):
    folder.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9,
            "svg.fonttype": "none",
            "svg.hashsalt": "phase9d-triptych",
        }
    )
    files = []
    for case in cases:
        fig, axes = plt.subplots(1, 3, figsize=(13.8, 3.7))
        fig.subplots_adjust(left=0.055, right=0.98, bottom=0.24, top=0.78, wspace=0.32)
        draw_row(fig, axes, case)
        fig.suptitle(title(case), y=0.96, fontsize=13)
        fig.text(
            0.5,
            0.865,
            "M5 seed 101 · PTB-XL fold 9 · fixed confident_1 case · first 4 s",
            ha="center",
            fontsize=9,
        )
        fig.text(0.5, 0.04, footer(case["view"]), ha="center", fontsize=7.4)
        stem = "diagnosis_" + case["label"] + "_confident_1_triptych"
        for suffix in ("svg", "png"):
            p = folder / f"{stem}.{suffix}"
            fig.savefig(
                p,
                dpi=300,
                metadata={"Creator": "DMV-MAT ECG research"}
                if suffix == "svg"
                else {"Software": "DMV-MAT ECG research"},
            )
            files.append(p)
        plt.close(fig)
    fig, axes = plt.subplots(len(cases), 3, figsize=(13.8, 13.6), squeeze=False)
    fig.subplots_adjust(left=0.055, right=0.98, bottom=0.06, top=0.90, hspace=0.92, wspace=0.32)
    fig.suptitle(
        "Illustrative Grad-CAM triptychs — M5 seed 101, PTB-XL fold 9", y=0.985, fontsize=14
    )
    for i, case in enumerate(cases):
        draw_row(fig, axes[i], case)
        pos = axes[i, 0].get_position()
        fig.text(0.5, pos.y1 + 0.035, title(case), ha="center", fontsize=12)
        fig.text(0.5, pos.y0 - 0.048, footer(case["view"]), ha="center", fontsize=7.4)
    for suffix in ("svg", "png"):
        p = folder / f"diagnosis_four_class_triptych.{suffix}"
        fig.savefig(
            p,
            dpi=300,
            metadata={"Creator": "DMV-MAT ECG research"}
            if suffix == "svg"
            else {"Software": "DMV-MAT ECG research"},
        )
        files.append(p)
    plt.close(fig)
    return files


def main():
    scope = Scope()
    scope.install()
    prior = json.loads((DOCS / "SOURCE_AND_AGGREGATE_HASHES.json").read_text())
    for name, expected in prior["files"].items():
        if sha(ROOT / name) != expected:
            if name != "docs/phase9/XAI_RESULTS.md":
                raise PermissionError("Public provenance hash changed")
            old = subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)
            import hashlib

            if hashlib.sha256(old).hexdigest() != expected or not (
                ROOT / name
            ).read_text().startswith(
                old.decode().rstrip() + "\n\n## Phase 9d (illustrative figures)"
            ):
                raise PermissionError("Earlier report changed beyond appended Phase9d note")
    receipt = json.loads((OLD / "M5_101/COMPLETE.json").read_text())
    if (
        (receipt["model"], receipt["seed"], receipt["N"]) != ("M5", 101, 2146)
        or not receipt["checkpoint_verified"]
        or not receipt["model_state_unchanged"]
    ):
        raise PermissionError("Original attribution identity not authenticated")
    for name, expected in receipt["files"].items():
        if Path(name).name != name or not name.endswith(".npz"):
            raise PermissionError("Invalid attribution descriptor")
        p = OLD / "M5_101" / name
        scope.exact.add(p)
        if sha(p) != expected:
            raise PermissionError("Saved Phase9 attribution hash differs")
    cp, info = prepare_checkpoint(scope, "M5", 101)
    manifest = json.loads((SOURCE / "MANIFEST.json").read_text())
    for name in ("source_stop_x.npy", "source_stop_records.json"):
        if sha(SOURCE / name) != manifest["files"][name]:
            raise PermissionError("Fold9 signal/order hash differs")
    records = json.loads((SOURCE / "source_stop_records.json").read_text())
    if set(records["folds"]) != {9} or len(records["ids"]) != 2146:
        raise PermissionError("Not the fold9 validation cohort")
    with np.load(ROOT / "private/cache/validation_meta.npz", allow_pickle=False) as a:
        if not np.all(a["fold"] == 9) or list(a["ecg_id"].astype(str)) != records["ids"]:
            raise PermissionError("Validation labels/order differ")
        y = a["y"].copy()
    logits = []
    expected_begin = 0
    for name in sorted(n for n in receipt["files"] if n.startswith("batch_")):
        begin = int(name.removeprefix("batch_").removesuffix(".npz"))
        if begin != expected_begin:
            raise PermissionError("Saved rows missing/reordered")
        with np.load(OLD / "M5_101" / name, allow_pickle=False) as a:
            value = a["logits"]
        logits.append(value)
        expected_begin += len(value)
    probabilities = torch.sigmoid(torch.from_numpy(np.concatenate(logits))).numpy()
    selected = confident_first(y, probabilities, info[("thresholds",)])
    gates = list(csv.DictReader((DOCS / "tables/T10_method_comparison_and_signed_IG.csv").open()))
    raw = np.load(SOURCE / "source_stop_x.npy", mmap_mode="r", allow_pickle=False)
    if raw.shape != (2146, 12, 1000):
        raise ValueError("Unexpected fold9 physical signal dimensions")
    cases, private_selection = [], []
    for label, (lead, view, lead_name, view_name) in CASES.items():
        if not any(
            r["kind"] == "method_gate"
            and r["method"] == "CAM"
            and r["label"] == label
            and r["status"] == "PASS"
            for r in gates
        ):
            raise PermissionError("Class CAM gate failed")
        original = OLD / f"case_figures/diagnosis_{label}_confident_1.svg"
        original_hash = sha(original)
        index, target = selected[label], LABELS.index(label)
        begin = index // 16 * 16
        with np.load(OLD / f"M5_101/batch_{begin:06d}.npz", allow_pickle=False) as a:
            cam = a["cam"][index - begin, target, view, :400].copy()
        cases.append(
            dict(
                label=label,
                lead=lead_name,
                view=view_name,
                probability=float(probabilities[index, target]),
                wave=raw[index, lead, :400].copy(),
                cam=cam,
            )
        )
        private_selection.append(dict(label=label, row=index, original_case_sha256=original_hash))
    # This receipt is private: selected rows and original case bindings never enter the figure metadata.
    verification = dict(
        recorded_array_hashes=len(receipt["files"]),
        checkpoint_sha256=sha(cp),
        selections=private_selection,
        no_test_access=True,
        no_model_forward=True,
    )
    path = RUN / "INPUT_VERIFICATION.json"
    if path.exists():
        if json.loads(path.read_text()) != verification:
            raise PermissionError("Original input binding differs; preserved")
    else:
        new_json(path, verification)
    files = render(cases, FIGURES)
    note = [
        "## Phase 9d (illustrative figures)",
        "",
        "**Illustrative, validation only; specified after Phase 9/9b/9c results.**",
        "",
        "These triptychs reuse the original Phase 9 M5 seed101 Grad-CAM arrays and the exact fixed `confident_1` selection (stable highest-probability true positive; original case-selection seed99103). No model forward pass, attribution, training or test access was performed. All recorded seed101 array hashes, the source checkpoint and the fold9 signal/order hashes were verified before rendering. MI is omitted because its CAM sanity check failed.",
        "",
        "Each image shows the first four seconds of physical-mV ECG, its lead-group view CAM and a 50%-opacity overlay. The displayed four-second CAM is min-max scaled independently per case to 0–1; colours are not comparable attribution magnitudes between cases. Constant maps display zero. ECG diagnosis is multilabel: the title identifies the illustrated true/predicted output, not necessarily the only positive class. Probabilities are the original saved sigmoid scores, not new inference.",
        "",
        "The maps belong to limb (II), V1–V3 (V1) or V4–V6 (V5) views, not independently localised lead explanations. The footer's validated finding refers to the previously tested lead/view importance at its stated scope; it does not validate anatomical localisation, individual-case timing or causal mechanisms. Phase 9c's method-dependent timing and class-vs-NORM controls remain applicable.",
        "",
    ]
    for case in cases:
        stem = f"diagnosis_{case['label']}_confident_1_triptych"
        note.append(
            f"- {case['label']}, lead {case['lead']}: [SVG](figures/triptych/{stem}.svg) · [300-dpi PNG](figures/triptych/{stem}.png)."
        )
    note += [
        "- Four-row report figure: [SVG](figures/triptych/diagnosis_four_class_triptych.svg) · [300-dpi PNG](figures/triptych/diagnosis_four_class_triptych.png).",
        "",
    ]
    report = DOCS / "XAI_RESULTS.md"
    if "## Phase 9d (illustrative figures)" not in report.read_text():
        report.write_text(report.read_text().rstrip() + "\n\n" + "\n".join(note))
    completion = dict(
        figures={str(p.relative_to(ROOT)): sha(p) for p in files},
        saved_arrays_verified=len(receipt["files"]),
        checkpoint_verified=True,
        no_test_access=True,
        no_model_forward=True,
        protected_input_opens=sorted(scope.access),
    )
    path = RUN / "COMPLETE.json"
    if path.exists():
        archive = RUN / f"RENDER_RECEIPT_{sha(path)}.json"
        if not archive.exists():
            new_json(archive, json.loads(path.read_text()))
        path.write_text(json.dumps(completion, indent=2) + "\n")
    else:
        new_json(path, completion)
    print(
        "PHASE9D_RENDER_COMPLETE",
        len(files),
        "files;",
        len(receipt["files"]),
        "array hashes; one checkpoint; no forward passes",
        flush=True,
    )


if __name__ == "__main__":
    main()
