"""Saved-map summaries and head-matched case/NORM comparisons."""

import json
import warnings

import numpy as np
import torch

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.clinical import SEGMENTS, enrich
from dmvmat_ecg.phase9.data import LABELS, SEEDS
from dmvmat_ecg.phase9.report import threshold_positives
from dmvmat_ecg.phase9.run import atomic_npz
from dmvmat_ecg.phase9b.inputs import saved_batches
from dmvmat_ecg.phase9b.lead_math import complete_windows

from .inputs import OLD, ROOT, RUN

METHODS = ("CAM", "IG", "Gradient", "SmoothGrad")
EXPLORATORY = "exploratory, specified after Phase 9/9b results"


def ig_lead_shares(ig):
    ig = np.asarray(ig, float)
    total = np.abs(ig).sum((-2, -1), keepdims=False)[..., None]
    shape = ig.shape[:-1]
    absolute = np.divide(np.abs(ig).sum(-1), total, out=np.full(shape, np.nan), where=total > 0)
    signed = np.divide(ig.sum(-1), total, out=np.full(shape, np.nan), where=total > 0)
    return absolute, signed


def geometry(data, tp):
    path = RUN / "EXTENDED_BEAT_GEOMETRY.npz"
    if path.exists():
        if sha(path) != json.loads(path.with_suffix(".json").read_text())["sha256"]:
            raise PermissionError("Extended beat geometry changed")
        with np.load(path, allow_pickle=False) as a:
            return {k: a[k] for k in a.files}
    source = ROOT / "private/phase9b_run/BEAT_GEOMETRY.npz"
    with np.load(source, allow_pickle=False) as a:
        g = {k: a[k].copy() for k in a.files}
    import neurokit2 as nk

    if nk.__version__ != "0.2.13":
        raise RuntimeError("Use original NeuroKit2 version")
    selected = tp[:, :, 0].any(0) & (g["status"][1] == "NOT_SELECTED")
    for count, ix in enumerate(np.flatnonzero(selected), 1):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                clean = nk.ecg_clean(data.raw[ix, 6], sampling_rate=100, method="neurokit")
                _, peaks = nk.ecg_peaks(clean, sampling_rate=100, method="neurokit")
                r = np.asarray(peaks["ECG_R_Peaks"], int)
                windows = complete_windows(r)
                centers = windows[:, 25] if len(windows) else np.array([], int)
                if not len(centers) or len(centers) > 100:
                    raise ValueError("No complete beat windows")
                g["peaks"][1, ix, : len(centers)] = centers
                g["waves"][1, ix] = np.median(data.raw[ix, 6][windows], 0)
                _, waves = nk.ecg_delineate(
                    clean, rpeaks=r, sampling_rate=100, method="dwt", show=False, check=True
                )
            for k, name in enumerate(
                (
                    "ECG_P_Onsets",
                    "ECG_P_Offsets",
                    "ECG_R_Onsets",
                    "ECG_R_Offsets",
                    "ECG_T_Onsets",
                    "ECG_T_Offsets",
                )
            ):
                b = np.asarray(waves.get(name, []), float)
                if len(b) == len(r):
                    v = (b - r) * 10
                    v = v[np.isin(r, centers) & np.isfinite(v) & (v >= -250) & (v <= 450)]
                    if len(v):
                        g["bounds"][1, ix, k] = v.mean()
            g["status"][1, ix] = "COMPLETE"
        except (ValueError, IndexError, TypeError, ZeroDivisionError) as exc:
            g["status"][1, ix] = type(exc).__name__
        if count % 250 == 0:
            print("PHASE9C_NORM_V1_DELINEATION", count, flush=True)
    atomic_npz(path, **g)
    new_json(
        path.with_suffix(".json"), dict(sha256=sha(path), additional_records=int(selected.sum()))
    )
    return g


def baseline_and_tp(data, receipts, thresholds):
    scores = []
    for seed in SEEDS:
        chunks = []
        for name in sorted(n for n in receipts[seed]["files"] if n.startswith("batch_")):
            with np.load(OLD / f"M5_{seed}" / name, allow_pickle=False) as a:
                chunks.append(a["logits"])
        scores.append(np.concatenate(chunks))
    logits = np.stack(scores)
    probabilities = torch.sigmoid(torch.from_numpy(logits)).numpy()
    return probabilities, threshold_positives(probabilities, thresholds) & data.y[None].astype(bool)


def summary(seed, receipt, masks, g):
    path = RUN / f"SUMMARY_{seed}.npz"
    if path.exists():
        if sha(path) != json.loads(path.with_suffix(".json").read_text())["sha256"]:
            raise PermissionError("New summary changed")
        with np.load(path, allow_pickle=False) as a:
            return {k: a[k] for k in a.files}
    own = RUN / f"M5_{seed}"
    binding = json.loads((own / "COMPLETE.json").read_text())
    for name, expected in binding["files"].items():
        if sha(own / name) != expected:
            raise PermissionError("New saliency artifact changed")
    with np.load(OLD / "clinical_diagnosis/segments.npz", allow_pickle=False) as a:
        if len(a["masks"]) != 2146:
            raise PermissionError("Original segment order changed")
    parts = {}
    for begin, a in saved_batches(seed, receipt):
        n = len(a["logits"])
        sl = slice(begin, begin + n)
        with np.load(OLD / f"M5_{seed}/batch_{begin:06d}.npz", allow_pickle=False) as old:
            existing = {k: old[k] for k in ("salient", "control", "zero")}
        with np.load(own / f"batch_{begin:06d}.npz", allow_pickle=False) as new:
            grad, smooth, altered = new["gradient"], new["smoothgrad"], new["salient"]
        ig = a["ig"].astype(float)
        total = np.abs(ig).sum((2, 3))
        raw, signed = ig_lead_shares(ig)
        maps = (a["cam"].mean(2), np.abs(a["ig"]).mean(2), grad.mean(2), smooth.mean(2))
        enrichment = np.stack([enrich(m, masks[sl]) for m in maps])
        mass = []
        for signal in (np.maximum(ig, 0).sum(2), np.maximum(-ig, 0).sum(2)):
            numerator = np.einsum("nct,nst->ncs", signal, masks[sl].astype(float))
            mass.append(
                np.divide(
                    numerator,
                    total[:, :, None],
                    out=np.full(numerator.shape, np.nan),
                    where=total[:, :, None] > 0,
                )
            )
        beat = np.full((2, n, 5, 2, 71), np.nan)
        for local in range(n):
            for li, lead, view in ((0, 1, 0), (1, 6, 1)):
                r = g["peaks"][li, begin + local]
                windows = complete_windows(r[r >= 0])
                if not len(windows):
                    continue
                for j in range(5):
                    for mi, values in enumerate(
                        (a["cam"][local, j, view], np.abs(a["ig"][local, j, lead]))
                    ):
                        values = values.astype(float)
                        den = values.sum()
                        if den > 0:
                            beat[mi, local, j, li] = (values[windows] / den).mean(0)
        values = dict(
            logits=a["logits"],
            lead_abs=raw,
            lead_signed=signed,
            enrichment=enrichment,
            signed_mass=np.stack(mass, -1),
            beats=beat,
            salient=np.concatenate((existing["salient"], altered), 0),
            control=existing["control"],
            zero=existing["zero"],
        )
        for k, v in values.items():
            parts.setdefault(k, []).append(v)
    axes = dict(enrichment=1, beats=1, salient=3, control=2)
    combined = {k: np.concatenate(v, axis=axes.get(k, 0)) for k, v in parts.items()}
    atomic_npz(path, **combined)
    new_json(path.with_suffix(".json"), dict(sha256=sha(path)))
    return combined


def groups(data, tp):
    result = {label: (j, tp[:, :, j]) for j, label in enumerate(LABELS)}
    mixed = data.inferior & data.anterior
    result["IMI_only"] = (1, tp[:, :, 1] & (data.inferior & ~mixed)[None])
    result["AMI_ASMI_only"] = (1, tp[:, :, 1] & (data.anterior & ~mixed)[None])
    return result


def masked_observations(bootstrap, values, use):
    expanded = use[(...,) + (None,) * (values.ndim - 2)]
    return bootstrap.observations(np.where(expanded, values, np.nan))


def scalar_result(result, k):
    return {
        name: int(v[k]) if name.startswith("N_") else float(v[k]) if np.isfinite(v[k]) else None
        for name, v in result.items()
    }


def lead_table(data, tp, cache, bootstrap, lead_gates):
    rows = []
    matrices = {}
    for measure in ("lead_abs", "lead_signed"):
        values = np.stack([s[measure] for s in cache])
        matrices[measure] = []
        for group, (j, use) in groups(data, tp).items():
            case = masked_observations(bootstrap, values[:, :, j], use)
            control = masked_observations(bootstrap, values[:, :, j], tp[:, :, 0])
            result = bootstrap.contrast(case, control)
            matrices[measure].append(result["difference"])
            for k, lead in enumerate(
                ("I", "II", "III", "aVR", "aVL", "aVF", "V1", "V2", "V3", "V4", "V5", "V6")
            ):
                rows.append(
                    dict(
                        analysis=EXPLORATORY,
                        kind="lead_share_contrast",
                        method="IG",
                        share=measure,
                        group=group,
                        output_head=LABELS[j],
                        lead=lead,
                        interpretation="descriptive reference"
                        if group == "NORM"
                        else "sanity supported; exploratory"
                        if lead_gates[LABELS[j]]
                        else "not faithful, do not interpret",
                        **scalar_result(result, k),
                    )
                )
    return rows, matrices


def positive_runs(result):
    positive = np.isfinite(result["CI95_low"]) & (result["CI95_low"] > 0)
    indices = np.flatnonzero(positive)
    return np.split(indices, np.flatnonzero(np.diff(indices) > 1) + 1) if len(indices) else []


def method_checks(data, cache, metric_bootstrap, published_gates):
    from dmvmat_ecg.phase9.statistics import ci, mean_interval

    correlations = []
    for seed in SEEDS:
        with np.load(OLD / f"M5_{seed}/sanity.npz", allow_pickle=False) as a:
            old = a["correlations"]
        with np.load(RUN / f"M5_{seed}/sanity.npz", allow_pickle=False) as a:
            new = a["correlations"]
        correlations.append(np.concatenate((old, new), axis=1))
    correlations = np.stack(correlations)
    sample = np.sort(np.random.default_rng(99103).choice(data.n, 64, replace=False))
    rows = []
    gates = {}
    stages = ("head", "fusion_2", "fusion_1", "view_5", "view_4", "view_3", "view_2", "view_1")
    for mi, method in enumerate(METHODS):
        for j, label in enumerate((*LABELS, "macro")):
            for stage, name in enumerate(stages):
                v = correlations[:, stage, mi]
                v = np.nanmean(v, -1) if label == "macro" else v[:, :, j]
                detail = mean_interval(np.abs(v), median=True, groups=data.groups[sample])
                fraction = float(np.isfinite(v).mean())
                rows.append(
                    dict(
                        analysis=EXPLORATORY,
                        kind="parameter_randomisation",
                        method=method,
                        label=label,
                        stage=name,
                        finite_fraction=fraction,
                        **detail,
                    )
                )
            gates[label, method] = (
                fraction >= 0.8 and detail["CI95_high"] is not None and detail["CI95_high"] < 0.9
            )

    def convert(a):
        return torch.sigmoid(torch.from_numpy(np.asarray(a))).numpy()

    baseline = metric_bootstrap.measure(convert(np.stack([s["logits"] for s in cache])))
    zero = metric_bootstrap.measure(convert(np.stack([s["zero"] for s in cache])))
    for ki, k in enumerate((5, 10, 20)):
        for op, operation in enumerate(("deletion", "insertion")):
            control = metric_bootstrap.measure(
                convert(np.stack([s["control"][ki, op] for s in cache]))
            )
            for mi, method in enumerate(METHODS):
                altered = metric_bootstrap.measure(
                    convert(np.stack([s["salient"][mi, ki, op] for s in cache]))
                )
                for label, metric in baseline:
                    key = (label, metric)
                    advantage = (
                        control[key] - altered[key] if op == 0 else altered[key] - control[key]
                    )
                    drop = baseline[key] - altered[key] if op == 0 else altered[key] - zero[key]
                    random_drop = (
                        baseline[key] - control[key] if op == 0 else control[key] - zero[key]
                    )
                    bounds = ci(advantage[1:])
                    rows.append(
                        dict(
                            analysis=EXPLORATORY,
                            kind="faithfulness",
                            method=method,
                            label=label,
                            metric=metric,
                            k_percent=k,
                            operation=operation,
                            advantage_over_random=float(advantage[0]),
                            salient_delta=float(drop[0]),
                            random_delta=float(random_drop[0]),
                            N=data.n,
                            **bounds,
                        )
                    )
                    if k == 20 and metric == "AP":
                        gates[label, method] &= (
                            bounds["CI95_low"] is not None and bounds["CI95_low"] > 0
                        )
    for (label, method), passed in list(gates.items()):
        if method in ("CAM", "IG"):
            passed &= published_gates[label, method]
        gates[label, method] = passed
        rows.append(
            dict(
                analysis=EXPLORATORY,
                kind="method_gate",
                method=method,
                label=label,
                status="PASS" if passed else "FAIL_OR_UNSUPPORTED",
            )
        )
    return rows, gates


def segment_tables(data, tp, cache, bootstrap, gates):
    rows = []
    enrichment = np.stack([s["enrichment"] for s in cache])
    signed = np.stack([s["signed_mass"] for s in cache])
    for j, label in enumerate(LABELS):
        for mi, method in enumerate(METHODS):
            case = masked_observations(bootstrap, enrichment[:, mi, :, j], tp[:, :, j])
            control = masked_observations(bootstrap, enrichment[:, mi, :, j], tp[:, :, 0])
            result = bootstrap.contrast(case, control)
            for k, segment in enumerate(SEGMENTS):
                rows.append(
                    dict(
                        analysis=EXPLORATORY,
                        kind="segment_enrichment_class_minus_NORM",
                        method=method,
                        label=label,
                        output_head=label,
                        segment=segment,
                        method_gate="PASS" if gates[label, method] else "FAIL_OR_UNSUPPORTED",
                        **scalar_result(result, k),
                    )
                )
        for component in ("positive", "negative_absolute", "net"):
            values = (
                signed[:, :, j, :, 0]
                if component == "positive"
                else signed[:, :, j, :, 1]
                if component == "negative_absolute"
                else signed[:, :, j, :, 0] - signed[:, :, j, :, 1]
            )
            case = masked_observations(bootstrap, values, tp[:, :, j])
            control = masked_observations(bootstrap, values, tp[:, :, 0])
            result = bootstrap.contrast(case, control)
            within = bootstrap.contrast(case, np.zeros_like(case))
            for k, segment in enumerate(SEGMENTS):
                rows.append(
                    dict(
                        analysis=EXPLORATORY,
                        kind="signed_IG_segment_mass",
                        method="IG",
                        component=component,
                        label=label,
                        output_head=label,
                        segment=segment,
                        method_gate="PASS" if gates[label, "IG"] else "FAIL_OR_UNSUPPORTED",
                        within_class_CI95_low=float(within["CI95_low"][k]),
                        within_class_CI95_high=float(within["CI95_high"][k]),
                        **scalar_result(result, k),
                    )
                )
    return rows


def beat_table(data, tp, cache, bootstrap, gates, geometry, coverage):
    rows = []
    figures = {}
    values = np.stack([s["beats"] for s in cache])
    for panel in range(6):
        j, li, lead = (panel, 0, "II") if panel < 5 else (3, 1, "V1")
        label = LABELS[j]
        record = next(r for r in coverage if r["label"] == label and r["lead"] == lead)
        boundary = np.array(
            [
                float(record[f"boundary_{key}_ms"])
                if record[f"boundary_{key}_ms"] != "N/A"
                else np.nan
                for key in ("P_on", "P_off", "QRS_on", "QRS_off", "T_on", "T_off")
            ]
        )
        use = tp[:, :, j].any(0) & (geometry["peaks"][li, :, 0] >= 0)
        patient_wave = np.stack(
            [
                np.median(geometry["waves"][li, use & (data.groups == p)], 0)
                if np.any(use & (data.groups == p))
                else np.full(71, np.nan)
                for p in np.unique(data.groups)
            ]
        )
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            wave = np.nanmedian(patient_wave, 0)
        curves = {}
        for mi, method in enumerate(("CAM", "IG")):
            case = masked_observations(bootstrap, values[:, mi, :, j, li], tp[:, :, j])
            control = masked_observations(bootstrap, values[:, mi, :, j, li], tp[:, :, 0])
            result = bootstrap.contrast(case, control)
            curves[method] = result
            for k, ms in enumerate(np.arange(-25, 46) * 10):
                rows.append(
                    dict(
                        analysis=EXPLORATORY,
                        kind="beat_class_minus_NORM",
                        method=method,
                        group=label,
                        output_head=label,
                        lead=lead,
                        attribution_domain=("limb view" if li == 0 else "V1-V3 view")
                        if method == "CAM"
                        else f"input lead {lead}",
                        milliseconds=int(ms),
                        pointwise_positive=bool(result["CI95_low"][k] > 0),
                        in_R_to_QRS_offset=bool(0 <= ms <= boundary[3]),
                        interpretation="PASS"
                        if gates[label, method]
                        else "failed sanity; do not interpret",
                        **scalar_result(result, k),
                    )
                )
            for indices in positive_runs(result):
                rows.append(
                    dict(
                        analysis=EXPLORATORY,
                        kind="positive_pointwise_beat_run",
                        method=method,
                        group=label,
                        output_head=label,
                        lead=lead,
                        start_ms=int((indices[0] - 25) * 10),
                        end_ms=int((indices[-1] - 25) * 10),
                        overlaps_R_to_QRS_offset=bool(
                            np.any((indices >= 25) & ((indices - 25) * 10 <= boundary[3]))
                        ),
                        interpretation="exploratory pointwise only"
                        if gates[label, method]
                        else "failed sanity; do not interpret",
                    )
                )
        figures[panel] = dict(label=label, lead=lead, wave=wave, bounds=boundary, curves=curves)
    return rows, figures
