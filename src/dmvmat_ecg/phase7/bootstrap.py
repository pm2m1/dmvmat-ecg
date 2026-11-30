"""Paired, group-resampled fixed-fit uncertainty; pure arrays, no data reader."""

import numpy as np

from dmvmat_ecg.evaluation.bootstrap import weighted_ranking
from dmvmat_ecg.phase3b_eval.statistics import confidence

from .output_contract import BONFERRONI_LEVEL, BOOTSTRAP_REPLICATES, BOOTSTRAP_SEED


def group_weights(groups, draws, seed, chunk):
    groups = np.asarray(groups)
    if groups.ndim != 1 or not len(groups) or not 0 < chunk <= 100:
        raise ValueError("Known groups and bounded bootstrap chunks required")
    unique, inverse = np.unique(groups, return_inverse=True)
    rng = np.random.default_rng(seed)
    for start in range(0, draws, chunk):
        n = min(chunk, draws - start)
        counts = rng.multinomial(len(unique), np.full(len(unique), 1 / len(unique)), size=n)
        yield start, counts[:, inverse]


def rankings(y, predictions, groups, *, draws=BOOTSTRAP_REPLICATES, seed=BOOTSTRAP_SEED, chunk=16):
    """Same group resample for every arm, fixed source seed/draw and label.

    Records are not independently resampled inside a patient. A record's weight
    is its whole group's multiplicity. Undefined class support is retained as
    NaN; no redraw, missing-to-negative conversion or nanmean across labels.
    """
    y = np.asarray(y)
    if y.ndim != 2 or len(groups) != len(y) or not len(predictions) or draws < 1:
        raise ValueError("Aligned outcomes, fitted predictions and groups required")
    observed = np.isfinite(y)
    if not np.isin(y[observed], [0, 1]).all():
        raise ValueError("Observed outcomes must be binary")
    p = {k: np.asarray(v) for k, v in predictions.items()}
    for values in p.values():
        if values.ndim != 3 or values.shape[1:] != y.shape or not len(values):
            raise ValueError("Fit x record x label predictions required")
        if not np.isfinite(values).all() or ((values < 0) | (values > 1)).any():
            raise ValueError("Finite probability scores required")
    result = {name: {k: np.full(draws, np.nan) for k in ("AP", "AUROC")} for name in p}
    for start, weights in group_weights(groups, draws, seed, chunk):
        n = len(weights)
        for name, values in p.items():
            total = {k: np.zeros((n, y.shape[1])) for k in ("AP", "AUROC")}
            for fit in values:
                for j in range(y.shape[1]):
                    use = observed[:, j]
                    if not use.any():
                        total["AP"][:, j] = total["AUROC"][:, j] = np.nan
                        continue
                    yy, w = y[use, j], weights[:, use]
                    a, b = weighted_ranking(yy, fit[use, j], w)
                    valid = (w @ yy > 0) & (w @ (1 - yy) > 0)
                    total["AUROC"][:, j] += np.where(valid, a, np.nan) / len(values)
                    total["AP"][:, j] += np.where(valid, b, np.nan) / len(values)
            for k in total:
                result[name][k][start : start + n] = total[k].mean(axis=1)
    return result


def intervals(values, *, minimum_valid=9500):
    return dict(
        CI95=confidence(values, 0.95, minimum_valid),
        Bonferroni=confidence(values, BONFERRONI_LEVEL, minimum_valid),
    )


def verdict(bounds):
    if bounds is None:
        return "NOT_ESTABLISHED_UNDEFINED_BOOTSTRAP"
    if bounds[0] > 0:
        return "POSITIVE_CONTRAST_SUPPORTED"
    if bounds[1] < 0:
        return "NEGATIVE_CONTRAST_SUPPORTED"
    return "INTERVAL_INCLUDES_ZERO"
