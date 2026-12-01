"""Complete label-wise metrics and frozen validation decisions, no test reader."""

import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score

from dmvmat_ecg.phase3b_eval.statistics import confidence, weighted_ranking

METRICS = (
    "AUROC",
    "AP",
    "accuracy",
    "precision",
    "recall",
    "specificity",
    "F1",
    "balanced_accuracy",
    "NPV",
)


def ratio(a, b):
    return float(a / b) if b else None


def strict(values):
    return float(np.mean(values)) if all(v is not None and np.isfinite(v) for v in values) else None


def measure(y, p, thresholds, labels):
    y, p = np.asarray(y), np.asarray(p)
    if y.shape != p.shape or p.ndim != 2 or p.shape[1] != len(labels):
        raise ValueError("Aligned label/score matrices required")
    if not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError("Finite probability scores required")
    rows = []
    for j, label in enumerate(labels):
        use = np.isfinite(y[:, j])
        a, s = y[use, j], p[use, j]
        if not np.isin(a, [0, 1]).all():
            raise ValueError("Observed values must be binary")
        z = s >= thresholds[j]
        tp, tn, fp, fn = [
            int(v.sum()) for v in ((a == 1) & z, (a == 0) & ~z, (a == 0) & z, (a == 1) & ~z)
        ]
        recall, specificity = ratio(tp, tp + fn), ratio(tn, tn + fp)
        rows.append(
            dict(
                label=label,
                N=len(a),
                unknown=int((~use).sum()),
                threshold=float(thresholds[j]),
                TP=tp,
                TN=tn,
                FP=fp,
                FN=fn,
                AUROC=float(roc_auc_score(a, s)) if len(np.unique(a)) == 2 else None,
                AP=float(average_precision_score(a, s)) if len(np.unique(a)) == 2 else None,
                accuracy=ratio(tp + tn, len(a)),
                precision=ratio(tp, tp + fp),
                recall=recall,
                specificity=specificity,
                F1=ratio(2 * tp, 2 * tp + fp + fn),
                balanced_accuracy=(recall + specificity) / 2
                if recall is not None and specificity is not None
                else None,
                NPV=ratio(tn, tn + fn),
            )
        )
        assert tp + tn + fp + fn == len(a)
    return dict(per_label=rows, macro={k: strict([r[k] for r in rows]) for k in METRICS})


def decide_m5(base, candidate, comparisons):
    if base is None or candidate is None or comparisons is None:
        return dict(status="UNRESOLVED", included=None)
    improvements = [candidate[k] > base[k] for k in ("AUROC", "AP")]
    supported = all(
        comparisons[k]["valid"] >= 9500 and comparisons[k]["interval"] is not None
        for k in ("AUROC", "AP")
    )
    passed = (
        all(improvements)
        and supported
        and any(comparisons[k]["interval"][0] > 0 for k in ("AUROC", "AP"))
    )
    return dict(
        status="INCLUDE" if passed else "DO_NOT_INCLUDE" if supported else "UNRESOLVED",
        included=passed if supported else None,
    )


def decide_m6(evidence):
    expected = {
        (domain, split) for domain in ("CPSC", "Georgia", "Chapman-Ningbo") for split in ("A", "B")
    }
    if set(evidence) != expected or any(v is None or not np.isfinite(v) for v in evidence.values()):
        return dict(status="UNRESOLVED", included=None)
    passed = all(v > 0 for v in evidence.values())
    return dict(
        status="INCLUDE" if passed else "DO_NOT_INCLUDE",
        included=passed,
        definition="M6: replace source–target MMD with target-free MMD regulariser",
    )


def paired_source_validation(y, left, right, groups, draws=10000, seed=80201):
    if len(left) != 3 or len(right) != 3 or y.shape[1] != 5:
        raise ValueError("Exactly three paired five-class predictors required")
    groups = np.asarray(groups)
    if groups.shape != (len(y),):
        raise ValueError("Fold9 patient groups required")
    _, inverse = np.unique(groups, return_inverse=True)
    rng = np.random.default_rng(seed)
    weights = rng.multinomial(
        len(np.unique(groups)),
        np.full(len(np.unique(groups)), 1 / len(np.unique(groups))),
        size=draws,
    )[:, inverse]
    values = {k: np.zeros(draws) for k in ("AUROC", "AP")}
    for a, b in zip(left, right, strict=True):
        for j in range(5):
            for start in range(0, draws, 100):
                w = weights[start : start + 100]
                la, lp = weighted_ranking(y[:, j], a[:, j], w)
                ra, rp = weighted_ranking(y[:, j], b[:, j], w)
                valid = ((w @ y[:, j]) > 0) & ((w @ (1 - y[:, j])) > 0)
                values["AUROC"][start : start + len(w)] += np.where(valid, la - ra, np.nan) / 15
                values["AP"][start : start + len(w)] += np.where(valid, lp - rp, np.nan) / 15
    return {k: confidence(v, minimum_valid=9500) for k, v in values.items()}
