"""A4 validation-only label/case-mix/signal associations; no test capability."""

import argparse
import json
import time

import numpy as np
import torch
from scipy.signal import welch

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase6.data import Source
from dmvmat_ecg.phase6.train import array, infer

from .annotations import demographic_key, pool_annotations, source_fold9
from .contract import DOMAINS, ROOT, RUN, SOURCE_SEEDS, VARIANTS
from .datasets import target
from .decomposition import case_mix_weights, gap_share, match_signals, ranking
from .jobs import code_binding, read_source, runtime_scope
from .ssl import features


def streaming_statistics(x, count, chunk=128):
    """Exact sample moments and per-exam Welch mean without a whole-pool copy."""
    sums = np.zeros(12, np.float64)
    squares = sums.copy()
    psd = np.zeros((12, 129), np.float64)
    seen = 0
    for start in range(0, count, chunk):
        batch = np.asarray(x[np.arange(start, min(start + chunk, count))], dtype=np.float64)
        if batch.shape[1:] != (12, 1000) or not np.isfinite(batch).all():
            raise ValueError("Only finite allowed physical-mV signals")
        sums += batch.sum(axis=(0, 2))
        squares += np.square(batch).sum(axis=(0, 2))
        _, spectrum = welch(batch, fs=100, nperseg=256, axis=-1)
        psd += spectrum.sum(axis=0)
        seen += len(batch)
    if seen != count or not seen:
        raise ValueError("Incomplete physical statistics")
    mean = sums / (seen * 1000)
    return dict(
        mean=mean, std=np.sqrt(np.maximum(squares / (seen * 1000) - mean**2, 0)), psd=psd / seen
    )


def keys(y, annotations=None):
    return [
        "/".join("unknown" if not np.isfinite(v) else str(int(v)) for v in row)
        + ("/" + demographic_key(a["age"], a["sex"]) if annotations is not None else "")
        for row, a in zip(y, annotations if annotations is not None else [{}] * len(y), strict=True)
    ]


def differences(source, pool):
    return {
        k: None if source[k] is None or pool[k] is None else source[k] - pool[k]
        for k in ("AP", "AUROC")
    }


def execute(family, domains=DOMAINS):
    if family not in ("scratch", *VARIANTS):
        raise ValueError("Only the fixed M4 source families")
    if not domains or not set(domains) <= set(DOMAINS) or len(set(domains)) != len(domains):
        raise PermissionError("Only declared adaptation pools")
    scope = runtime_scope()
    torch.set_num_threads(4)
    folder = RUN / "decomposition"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    data = Source(2)
    source_ids = data.source.records["source_stop"]["ids"]
    annotations = source_fold9(ROOT / "data/raw/ptbxl_v1_0_3/ptbxl_database.csv", source_ids, scope)
    sy = data.y["source_stop"]
    sx = data.source.x["source_stop"]
    source_stats = streaming_statistics(sx, len(sy))
    source_strict = np.array([[r["strict"]] for r in annotations])
    # Runtime projection verifies all source IDs are fold9 before raw signals.
    for domain in domains:
        t = target(domain)
        ids = list(t.records)
        ix = t.index(ids)  # Exact membership before pool label/signal access.
        ty = np.asarray(t._y[ix]).copy()
        ta = pool_annotations(t, domain, scope)
        strict_y = np.array([[r["strict"]] for r in ta])
        dest_stats = streaming_statistics(t.x, len(ids))
        labels = ty.shape[1]
        source_y = sy[:, :labels]
        use_demographics = any(a["age"] is not None or a["sex"] is not None for a in ta)
        weights, weight_diagnostics = case_mix_weights(keys(source_y), keys(ty))
        if use_demographics:
            demographic_weights, demo_diagnostics = case_mix_weights(
                keys(source_y, annotations), keys(ty, ta)
            )
        for seed in SOURCE_SEEDS:
            name = f"{family}_s{seed}_{domain}"
            report, predfile = folder / (name + ".json"), folder / (name + ".npz")
            model, source, cp, _ = read_source(family, "M4", 2, seed, scope)
            recipe = dict(
                family=family,
                seed=seed,
                domain=domain,
                checkpoint_sha256=sha(cp),
                target_identity=t.identity,
                compute=code_binding(),
                analysis_code={
                    p.name: sha(p)
                    for p in (
                        ROOT / "src/dmvmat_ecg/phase7/label_signal.py",
                        ROOT / "src/dmvmat_ecg/phase7/decomposition.py",
                        ROOT / "src/dmvmat_ecg/phase7/annotations.py",
                    )
                },
            )
            if report.exists():
                old = json.loads(report.read_text())
                if old["recipe"] != recipe or sha(predfile) != old["predictions_sha256"]:
                    raise PermissionError("Existing descriptive analysis changed")
                continue
            started = folder / (name + ".started.json")
            if started.exists() or predfile.exists():
                raise FileExistsError("Partial descriptive operation preserved")
            new_json(started, dict(recipe=recipe, started=time.time()))
            tick = time.monotonic()
            norm = source["normalization"]
            sp = infer(model, lambda i: features(np.asarray(sx[i]).copy(), norm), len(sy))[
                :, :labels
            ]
            tp = infer(model, lambda i: features(t.x[i], norm), len(ty))[:, :labels]
            altered_sp = infer(
                model,
                lambda i: features(match_signals(sx[i], source_stats, dest_stats), norm),
                len(sy),
            )[:, :labels]
            altered_tp = infer(
                model,
                lambda i: features(match_signals(t.x[i], dest_stats, source_stats), norm),
                len(ty),
            )[:, :labels]
            source_metric, target_metric = ranking(source_y, sp), ranking(ty, tp)
            gap = differences(source_metric, target_metric)
            case_mix_gap = differences(ranking(source_y, sp, weights), target_metric)
            strict_gap = differences(
                ranking(source_strict, sp[:, :1]), ranking(strict_y, tp[:, :1])
            )
            # Broad CD comparator uses the same observed strict subsets, to avoid
            # mistaking ambiguous-code exclusions for a mapping-only effect.
            source_observed = np.isfinite(source_strict[:, 0])
            target_observed = np.isfinite(strict_y[:, 0])
            broad_cd_gap = differences(
                ranking(sy[source_observed, :1], sp[source_observed, :1]),
                ranking(ty[target_observed, :1], tp[target_observed, :1]),
            )
            source_signal = ranking(source_y, altered_sp)
            target_signal = ranking(ty, altered_tp)
            result = dict(
                recipe=recipe,
                role="validation, descriptive; not test",
                source=source_metric,
                target=target_metric,
                gap=gap,
                label_harmonisation=dict(
                    estimand="CD only, exact recorded codes; unknown subtypes excluded",
                    strict_gap=strict_gap,
                    broad_CD_gap_same_subset=broad_cd_gap,
                    source_observed=int(source_observed.sum()),
                    target_observed=int(target_observed.sum()),
                    source_unknown=int((~source_observed).sum()),
                    target_unknown=int((~target_observed).sum()),
                    clinical_equivalence_established=False,
                    share={
                        k: gap_share(
                            broad_cd_gap[k],
                            None
                            if broad_cd_gap[k] is None or strict_gap[k] is None
                            else broad_cd_gap[k] - strict_gap[k],
                        )
                        for k in gap
                    },
                    CODE_subtype_specificity="CODE RBBB/LBBB columns do not independently prove complete subtypes; operational comparison only"
                    if domain == "CODE-15%"
                    else None,
                ),
                case_mix=dict(
                    gap=case_mix_gap,
                    diagnostics=weight_diagnostics,
                    share={
                        k: gap_share(
                            gap[k],
                            None
                            if gap[k] is None or case_mix_gap[k] is None
                            else gap[k] - case_mix_gap[k],
                        )
                        for k in gap
                    },
                ),
                signal=dict(
                    source_after_matching=source_signal,
                    target_after_matching=target_signal,
                    source_drop_share={
                        k: gap_share(
                            gap[k],
                            None
                            if source_metric[k] is None or source_signal[k] is None
                            else source_metric[k] - source_signal[k],
                        )
                        for k in gap
                    },
                    target_recovery_share={
                        k: gap_share(
                            gap[k],
                            None
                            if target_metric[k] is None or target_signal[k] is None
                            else target_signal[k] - target_metric[k],
                        )
                        for k in gap
                    },
                ),
                source_records=len(sy),
                target_records=len(ty),
                parts_additive=False,
                causal=False,
                test_access=False,
                runtime_seconds=time.monotonic() - tick,
            )
            if use_demographics:
                demo_gap = differences(ranking(source_y, sp, demographic_weights), target_metric)
                result["case_mix_demographic"] = dict(
                    gap=demo_gap,
                    diagnostics=demo_diagnostics,
                    share={
                        k: gap_share(
                            gap[k],
                            None if gap[k] is None or demo_gap[k] is None else gap[k] - demo_gap[k],
                        )
                        for k in gap
                    },
                )
            array(
                predfile, source=sp, target=tp, source_matched=altered_sp, target_matched=altered_tp
            )
            result["predictions_sha256"] = sha(predfile)
            new_json(report, result)
            print("PHASE7_DECOMPOSITION_VALIDATION_COMPLETE", family, seed, domain, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", choices=("scratch", *VARIANTS), required=True)
    parser.add_argument("--domains", nargs="+", choices=DOMAINS, default=list(DOMAINS))
    a = parser.parse_args()
    execute(a.family, a.domains)
