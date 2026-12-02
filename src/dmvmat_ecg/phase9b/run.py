"""Exploratory, specified after Phase 9 results; validation only."""

import json
import time
import traceback
import warnings

import numpy as np
import torch

from dmvmat_ecg.evaluation.bootstrap import weighted_ranking
from dmvmat_ecg.phase2.adaptation import state_hash
from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.data import LABELS, SEEDS, load_model
from dmvmat_ecg.phase9.report import export, threshold_positives
from dmvmat_ecg.phase9.run import atomic_npz

from .inputs import DOCS, ROOT, RUN, Fold9, Scope, authenticate, saved_batches
from .lead_math import (
    LEADS,
    TERRITORIES,
    complete_windows,
    delete_leads,
    directional_interval,
    expectation_vectors,
    finite_mean,
    interval,
    lead_shares,
    patient_values,
    territory_shares,
)

EXPLORATORY = "exploratory, specified after Phase 9 results"


def inputs(data, receipts):
    masses, logits = [], []
    for seed in SEEDS:
        parts, scores = [], []
        for _, a in saved_batches(seed, receipts[seed][0]):
            parts.append(np.abs(a["ig"]).astype(float).sum(-1))
            scores.append(a["logits"])
        masses.append(np.concatenate(parts))
        logits.append(np.concatenate(scores))
    mass, logits = np.stack(masses), np.stack(logits)
    probability = torch.sigmoid(torch.from_numpy(logits)).numpy()
    thresholds = [receipts[seed][1] for seed in SEEDS]
    tp = threshold_positives(probability, thresholds) & data.y[None].astype(bool)
    raw, adjusted = lead_shares(mass, np.abs(data.raw).sum(-1)[None, :, None])
    print("PHASE9B_SAVED_INPUTS_VERIFIED", len(SEEDS), "seeds", data.n, "records", flush=True)
    return mass, probability, tp, raw, adjusted


def deletion(scope, data, mass):
    path = RUN / "LEAD_DELETION.npz"
    receipt = path.with_suffix(".json")
    if path.exists():
        r = json.loads(receipt.read_text())
        if sha(path) != r["sha256"]:
            raise PermissionError("Completed deletion predictions changed")
        with np.load(path, allow_pickle=False) as a:
            return a["top"], a["random"]
    rng = np.random.default_rng(99104)
    pairs = np.stack([rng.choice(12, 2, replace=False) for _ in range(data.n)])
    top, random = [], []
    states = []
    start = time.monotonic()
    for si, seed in enumerate(SEEDS):
        model, _ = load_model(scope, "M5", seed)
        original = state_hash(model)
        ptop, prandom = np.zeros((data.n, 5), np.float32), np.zeros((data.n, 5), np.float32)
        ranked = np.argsort(-mass[si], axis=-1, kind="stable")[..., :2]
        with torch.inference_mode():
            for begin in range(0, data.n, 32):
                end = min(begin + 32, data.n)
                wave = data.raw[begin:end]
                prandom[begin:end] = torch.sigmoid(
                    model(**data.convert(delete_leads(wave, pairs[begin:end])))
                ).numpy()
                for j in range(5):
                    ptop[begin:end, j] = torch.sigmoid(
                        model(**data.convert(delete_leads(wave, ranked[begin:end, j])))
                    )[:, j].numpy()
        if state_hash(model) != original:
            raise PermissionError("Deletion forward pass changed original model state")
        top.append(ptop)
        random.append(prandom)
        states.append(dict(seed=seed, model_state_unchanged=True))
        print("LEAD_DELETION_COMPLETE", seed, round(time.monotonic() - start, 1), flush=True)
    top, random = np.stack(top), np.stack(random)
    atomic_npz(path, top=top, random=random, random_pairs=pairs)
    new_json(
        receipt,
        dict(sha256=sha(path), states=states, seconds=time.monotonic() - start, no_training=True),
    )
    return top, random


def probability_row(data, baseline, top, random, tp, j, name):
    masked = []
    for a in (baseline[:, :, j], top[:, :, j], random[:, :, j]):
        masked.append(patient_values(np.where(tp, a, np.nan), data.groups))
    b, t, r = masked
    advantage = interval(r - t)
    top_drop, random_drop = interval(b - t), interval(b - r)
    return dict(
        analysis=EXPLORATORY,
        group=name,
        metric="true_positive_probability_drop",
        N_records=int(tp.any(0).sum()),
        N_seed_cells=int(tp.sum()),
        baseline=interval(b)["value"],
        top_deleted=interval(t)["value"],
        random_deleted=interval(r)["value"],
        top_drop=top_drop["value"],
        top_drop_CI95_low=top_drop["CI95_low"],
        top_drop_CI95_high=top_drop["CI95_high"],
        random_drop=random_drop["value"],
        random_drop_CI95_low=random_drop["CI95_low"],
        random_drop_CI95_high=random_drop["CI95_high"],
        advantage_over_random=advantage.pop("value"),
        **advantage,
    )


def faithfulness(data, baseline, top, random, tp):
    unique, inverse = np.unique(data.groups, return_inverse=True)
    counts = np.random.default_rng(99102).multinomial(
        len(unique), np.full(len(unique), 1 / len(unique)), size=1000
    )[:, inverse]
    weights = np.vstack((np.ones(data.n), counts))
    rows, gates = [], {}
    for j, label in enumerate(LABELS):
        prob = probability_row(data, baseline, top, random, tp[:, :, j], j, label)
        auc = []
        for a in (baseline, top, random):
            per_seed = []
            for scores in a:
                result = []
                for begin in range(0, len(weights), 100):
                    result.extend(
                        weighted_ranking(data.y[:, j], scores[:, j], weights[begin : begin + 100])[
                            0
                        ]
                    )
                per_seed.append(result)
            auc.append(np.mean(per_seed, 0))
        b, t, r = auc
        if not all(np.isfinite(a).all() for a in auc):
            raise ValueError("Undefined AUROC bootstrap; no silent resampling")

        def ci(a):
            return np.quantile(a[1:], [0.025, 0.975]).tolist()

        top_ci, random_ci, advantage_ci = ci(b - t), ci(b - r), ci(r - t)
        aucrow = dict(
            analysis=EXPLORATORY,
            group=label,
            metric="full_fold9_AUROC_drop",
            N_records=data.n,
            N_patients=len(unique),
            N_seed_cells=data.n * 3,
            baseline=float(b[0]),
            top_deleted=float(t[0]),
            random_deleted=float(r[0]),
            top_drop=float((b - t)[0]),
            top_drop_CI95_low=top_ci[0],
            top_drop_CI95_high=top_ci[1],
            random_drop=float((b - r)[0]),
            random_drop_CI95_low=random_ci[0],
            random_drop_CI95_high=random_ci[1],
            advantage_over_random=float((r - t)[0]),
            CI95_low=advantage_ci[0],
            CI95_high=advantage_ci[1],
        )
        passed = prob["CI95_low"] is not None and prob["CI95_low"] > 0 and advantage_ci[0] > 0
        gates[label] = passed
        for row in (prob, aucrow):
            row["heart_map_status"] = "PASS" if passed else "not faithful, do not interpret"
        rows += [prob, aucrow]
    return rows, gates


def table7(data, tp, shares, gates):
    rows, groups = [], {}
    for j, label in enumerate(LABELS):
        groups[label] = (j, tp[:, :, j])
    mixed = data.inferior & data.anterior
    groups["IMI_only"] = (1, tp[:, :, 1] & (data.inferior & ~mixed)[None])
    groups["AMI_ASMI_only"] = (1, tp[:, :, 1] & (data.anterior & ~mixed)[None])
    summaries = {}
    for group, (j, use) in groups.items():
        for adjustment, all_shares in shares.items():
            val = all_shares[:, :, j].copy()
            val[~use] = np.nan
            patients = patient_values(val, data.groups)
            expectations = {
                name: directional_interval(v)
                for name, v in expectation_vectors(patients, group).items()
            }
            directional = any(
                r["CI95_low"] is not None and r["CI95_low"] > 0 for r in expectations.values()
            )
            faithful = gates[LABELS[j]]
            status = (
                "NOT_PRE_SPECIFIED"
                if not expectations
                else "NOT_FAITHFUL_DO_NOT_INTERPRET"
                if not faithful
                else "SUPPORTED"
                if directional
                else "NOT_SUPPORTED"
            )
            common = dict(
                analysis=EXPLORATORY,
                group=group,
                adjustment=adjustment,
                N_TP_records=int(use.any(0).sum()),
                N_TP_seed_cells=int(use.sum()),
                N_defined_records=int((np.isfinite(val).all(-1) & use).any(0).sum()),
                N_undefined_seed_cells=int((use & ~np.isfinite(val).all(-1)).sum()),
                excluded_mixed_territory_records=int(mixed.sum()) if group.endswith("only") else 0,
                heart_map_status="PASS" if faithful else "not faithful, do not interpret",
                expectation_status=status,
                directional_evidence="SUPPORTED"
                if directional
                else "NOT_SUPPORTED"
                if expectations
                else "NOT_PRE_SPECIFIED",
            )
            territory = territory_shares(patients)
            values = [("lead", name, patients[:, k], 1 / 12) for k, name in enumerate(LEADS)]
            values += [
                ("territory", name, territory[:, k], len(ix) / 12)
                for k, (name, ix) in enumerate(TERRITORIES.items())
            ]
            values += [
                ("combined_territory", "septal+anterior", territory[:, 2] + territory[:, 3], 4 / 12)
            ]
            for kind, name, v, uniform in values:
                result = interval(v)
                rows.append(
                    dict(
                        **common,
                        kind=kind,
                        feature=name,
                        uniform_share=uniform,
                        **result,
                        difference_from_uniform=None
                        if result["value"] is None
                        else result["value"] - uniform,
                    )
                )
            for name, result in expectations.items():
                rows.append(
                    dict(
                        **common,
                        kind="expectation_contrast",
                        feature=name,
                        uniform_share=0,
                        **result,
                    )
                )
            summaries[group, adjustment] = dict(
                patient_values=patients,
                status=status,
                faithful=faithful,
                territories=finite_mean(territory, 0),
                expectations=expectations,
            )
    return rows, groups, summaries


def beat_geometry(data, groups):
    """Only signal processing on fold9; no model calls or new attribution."""
    path = RUN / "BEAT_GEOMETRY.npz"
    if path.exists():
        if sha(path) != json.loads(path.with_suffix(".json").read_text())["sha256"]:
            raise PermissionError("Beat geometry changed")
        with np.load(path, allow_pickle=False) as a:
            return {k: a[k] for k in a.files}
    import neurokit2 as nk

    if nk.__version__ != "0.2.13":
        raise RuntimeError("Use the same NeuroKit2 version as Phase9")
    peaks = np.full((2, data.n, 100), -1, np.int32)
    waves = np.full((2, data.n, 71), np.nan)
    bounds = np.full((2, data.n, 6), np.nan)
    status = np.full((2, data.n), "NOT_SELECTED", dtype="U64")
    total = 0
    union = np.stack([v[1] for v in groups.values()]).any((0, 1))
    for li, lead in enumerate((1, 6)):
        selected = union if li == 0 else groups["CD"][1].any(0)
        for ix in np.flatnonzero(selected):
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    clean = nk.ecg_clean(data.raw[ix, lead], sampling_rate=100, method="neurokit")
                    _, result = nk.ecg_peaks(clean, sampling_rate=100, method="neurokit")
                    r = np.asarray(result["ECG_R_Peaks"], int)
                    windows = complete_windows(r)
                    centers = windows[:, 25] if len(windows) else np.array([], int)
                    if not len(centers) or len(centers) > 100:
                        raise ValueError("No complete beat windows or excessive peaks")
                    peaks[li, ix, : len(centers)] = centers
                    waves[li, ix] = np.median(data.raw[ix, lead][windows], 0)
                    _, delineation = nk.ecg_delineate(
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
                    b = np.asarray(delineation.get(name, []), float)
                    if len(b) == len(r):
                        offsets = (b - r) * 10
                        offsets = offsets[
                            np.isin(r, centers)
                            & np.isfinite(offsets)
                            & (offsets >= -250)
                            & (offsets <= 450)
                        ]
                        if len(offsets):
                            bounds[li, ix, k] = offsets.mean()
                status[li, ix] = "COMPLETE"
            except (ValueError, IndexError, TypeError, ZeroDivisionError) as exc:
                status[li, ix] = type(exc).__name__
            total += 1
            if total % 250 == 0:
                print("PHASE9B_BEAT_GEOMETRY", total, flush=True)
    values = dict(peaks=peaks, waves=waves, bounds=bounds, status=status)
    atomic_npz(path, **values)
    new_json(path.with_suffix(".json"), dict(sha256=sha(path)))
    return values


def beat_summaries(data, receipts, tp, geometry):
    # Six panels: lead II for five classes, plus V1 for CD.
    ig = np.full((3, data.n, 6, 71), np.nan)
    cam = np.full_like(ig, np.nan)
    for si, seed in enumerate(SEEDS):
        for begin, a in saved_batches(seed, receipts[seed][0]):
            for local in range(len(a["logits"])):
                ix = begin + local
                for panel in range(6):
                    j, li, lead, view = (panel, 0, 1, 0) if panel < 5 else (3, 1, 6, 1)
                    if not tp[si, ix, j]:
                        continue
                    r = geometry["peaks"][li, ix]
                    windows = complete_windows(r[r >= 0])
                    if not len(windows):
                        continue
                    for destination, values in (
                        (ig, np.abs(a["ig"][local, j, lead]).astype(float)),
                        (cam, a["cam"][local, j, view].astype(float)),
                    ):
                        total = values.sum()
                        if total > 0:
                            destination[si, ix, panel] = (values[windows] / total).mean(0)
    results, coverage = {}, []
    for panel in range(6):
        j, li, lead = (panel, 0, 1) if panel < 5 else (3, 1, 6)
        use = tp[:, :, j].any(0) & (geometry["peaks"][li, :, 0] >= 0)
        # Equal records within patient, and equal patients in the final median.
        patient_wave = np.stack(
            [
                np.median(geometry["waves"][li, use & (data.groups == p)], 0)
                if np.any(use & (data.groups == p))
                else np.full(71, np.nan)
                for p in np.unique(data.groups)
            ]
        )
        patient_bounds = patient_values(
            np.where(use[None, :, None], geometry["bounds"][li][None], np.nan), data.groups
        )
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            median = np.nanmedian(patient_wave, 0)
        results[panel] = dict(
            wave=median,
            IG=finite_mean(patient_values(ig[:, :, panel], data.groups), 0),
            CAM=finite_mean(patient_values(cam[:, :, panel], data.groups), 0),
            bounds=finite_mean(patient_bounds, 0),
            label=LABELS[j],
            lead=LEADS[lead],
        )
        coverage.append(
            dict(
                analysis=EXPLORATORY,
                label=LABELS[j],
                lead=LEADS[lead],
                N_TP_records=int(tp[:, :, j].any(0).sum()),
                N_complete_records=int(use.sum()),
                N_complete_patients=int(np.isfinite(patient_wave).any(-1).sum()),
                N_beats=int((geometry["peaks"][li, use] >= 0).sum()),
                N_delineation_success=int((use & (geometry["status"][li] == "COMPLETE")).sum()),
                N_no_complete_window=int((tp[:, :, j].any(0) & ~use).sum()),
                N_IG_patients=int(
                    np.isfinite(patient_values(ig[:, :, panel], data.groups)).any(-1).sum()
                ),
                N_CAM_patients=int(
                    np.isfinite(patient_values(cam[:, :, panel], data.groups)).any(-1).sum()
                ),
                **{
                    f"boundary_{k}_ms": float(v) if np.isfinite(v) else None
                    for k, v in zip(
                        ("P_on", "P_off", "QRS_on", "QRS_off", "T_on", "T_off"),
                        results[panel]["bounds"],
                        strict=True,
                    )
                },
            )
        )
    return results, coverage


def main():
    if (RUN / "COMPLETE.json").exists():
        raise FileExistsError("Phase9b already complete; do not overwrite")
    scope = Scope()
    scope.install()
    torch.set_num_threads(4)
    torch.use_deterministic_algorithms(True)
    receipts = authenticate(scope)
    data = Fold9()
    mass, baseline, tp, raw, adjusted = inputs(data, receipts)
    top, random = deletion(scope, data, mass)
    t8, gates = faithfulness(data, baseline, top, random, tp)
    t7, groups, summaries = table7(data, tp, dict(raw=raw, amplitude_adjusted=adjusted), gates)
    print("PHASE9B_LEAD_TABLES_COMPLETE", flush=True)
    geometry = beat_geometry(data, groups)
    beats, coverage = beat_summaries(data, receipts, tp, geometry)
    from .figures import copy_cases, make_figures

    make_figures(summaries, beats)
    copied = copy_cases()
    section = [
        "## Phase 9b (exploratory)",
        "",
        f"**{EXPLORATORY}; validation only.**",
        "",
        "[Analysis plan](PHASE9B_ANALYSIS_PLAN.md). Only saved, hash-verified M5 attribution arrays were used. "
        "No attribution was rerun. New model forward passes were limited to physical lead deletion on fold9; "
        "the three original model states were checked unchanged. No training or locked-test access.",
        "",
        "Lead shares average available true-positive seeds per record, then records per patient, then patients equally. "
        "Amplitude adjustment uses absolute physical mV signal mass and is a descriptive rescaling, not a new attribution method. "
        "AUROC uses all fold9 records, not a true-positive-only sample. Probability-drop summaries use seed-specific true positives. "
        "CIs are 1,000 patient-group replicates, seed99102, conditional on three models and one random-lead draw (seed99104). "
        "Heart-map interpretation requires both deletion-advantage lower CIs above zero. No hypothesis is confirmatory.",
        "",
        "### T7 — lead and territory shares",
        "",
        export("T7_lead_territory_shares", t7),
        "",
        "### T8 — lead-deletion faithfulness",
        "",
        export("T8_lead_deletion_faithfulness", t8),
        "",
        "### Beat coverage and mean boundary locations",
        "",
        export("PHASE9B_BEAT_COVERAGE", coverage),
        "",
        "Median beats are patient-balanced; maps are averaged over complete beats, available TP seeds and patients. "
        "Each 10s lead/view attribution is normalised to unit mass before cutting -250/+450ms windows. "
        "Missing boundaries remain absent. MI Grad-CAM is failed sanity—do not interpret. View CAM is not lead-localised. "
        "Saliency is not causal; lead territories overlap physiological projections, not anatomical tissue. "
        "Raw and amplitude-adjusted scores can disagree. Differing lead counts bias raw territory shares, so uniform references are reported. "
        "Lead deletion is out of distribution, and a passing check does not prove localisation or clinical validity.",
        "",
        "- [Lead-territory schematic](figures/heart_territory_maps.svg): Lead-territory schematic of IG attribution; not anatomical localisation.",
        "- [Beat-averaged saliency](figures/beat_averaged_saliency.svg).",
        "- [Two author-selected existing case figures](figures/cases/README.md). These were copied unchanged and newly hash-bound; no earlier case-file hash existed.",
        "",
    ]
    target = DOCS / "XAI_RESULTS.md"
    original = target.read_text()
    if "## Phase 9b (exploratory)" in original:
        raise FileExistsError("Existing Phase9b report section preserved")
    target.write_text(original.rstrip() + "\n\n" + "\n".join(section))
    # Verify immutable Phase9 artifacts again after all analysis and copying.
    verified = json.loads((RUN / "INPUT_VERIFICATION.json").read_text())
    for name, expected in verified["original_files"].items():
        if sha(ROOT / name) != expected:
            raise PermissionError("An original Phase9 artifact changed")
    new_json(
        RUN / "COMPLETE.json",
        dict(
            saved_array_hashes_verified=verified["recorded_arrays"],
            checkpoints=3,
            N_fold9=data.n,
            N_patients=len(np.unique(data.groups)),
            table7_rows=len(t7),
            table8_rows=len(t8),
            gates=gates,
            copied_cases=copied,
            no_training=True,
            no_test_access=True,
            protected_input_opens=sorted(scope.access),
        ),
    )
    print("PHASE9B_COMPLETE_AUTHOR_COMMIT_REQUIRED", json.dumps(gates), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        RUN.mkdir(parents=True, exist_ok=True)
        path = RUN / f"FAILURE_{time.time_ns()}.txt"
        path.write_text(traceback.format_exc())
        raise
