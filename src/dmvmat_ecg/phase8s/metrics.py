"""Pure exact-zero flag and paired frozen-score subgroup statistics."""

import numpy as np

from dmvmat_ecg.phase8.bootstrap import WeightedC, interval

PRIMARY = {
    "P1": ("M4 E2 P-patient", "B0"),
    "P2": ("M4 E1 P-patient", "B0"),
    "P3": ("M4 E2 P-patient", "M4 E2 scratch"),
    "P4": ("M4 E2 P-patient", "flat E2 P-patient"),
}


def native_length(wave):
    wave = np.asarray(wave)
    if wave.shape != (4096, 12) or wave.dtype != np.float32 or not np.isfinite(wave).all():
        raise ValueError("Finite original float32 4096-by-12 raw trace required")
    active = np.flatnonzero(np.any(wave != 0, axis=1))
    return int(active[-1] - active[0] + 1) if len(active) else 0


class Horizon:
    """Weighted tied-score AUROC and non-interpolated AP, no record access."""

    def __init__(self, y, risk):
        self.y = np.asarray(y, bool)
        _, self.rank = np.unique(np.asarray(risk), return_inverse=True)
        self.n = int(self.rank.max() + 1) if len(self.rank) else 0

    def __call__(self, weights):
        if not self.n:
            return np.full(2, np.nan)
        pos = np.bincount(self.rank[self.y], weights=weights[self.y], minlength=self.n)
        neg = np.bincount(self.rank[~self.y], weights=weights[~self.y], minlength=self.n)
        p, n = pos.sum(), neg.sum()
        if not p or not n:
            return np.full(2, np.nan)
        auc = np.sum(pos * (np.cumsum(neg) - 0.5 * neg)) / (p * n)
        tp = np.cumsum(pos[::-1])
        total = np.cumsum((pos + neg)[::-1])
        precision = np.divide(tp, total, out=np.zeros_like(tp), where=total > 0)
        ap = np.sum((pos[::-1] / p) * precision)
        return np.array([auc, ap])


class Statistics:
    def __init__(self, event, time, predictions, subgroup):
        self.n = len(time)
        self.functions = {}
        for name, items in predictions.items():
            functions = []
            for item in items:
                use = subgroup & np.isfinite(item["eta"]) & np.isfinite(item["risk3"])
                ix = np.flatnonzero(use)
                known = event[ix] | (time[ix] >= 3)
                horizon_ix = ix[known]
                y = event[horizon_ix] & (time[horizon_ix] <= 3)
                c = WeightedC(event[ix], time[ix], item["eta"][ix]) if len(ix) else None
                h = Horizon(y, item["risk3"][horizon_ix])
                functions.append((ix, horizon_ix, c, h))
            self.functions[name] = functions

    def by_seed(self, weights):
        result = {}
        for name, functions in self.functions.items():
            result[name] = np.array(
                [[c(weights[ix]) if c else np.nan, *h(weights[hi])] for ix, hi, c, h in functions]
            )
        return result

    def __call__(self, weights):
        return {name: values.mean(0) for name, values in self.by_seed(weights).items()}


def bootstrap(event, time, predictions, padded, *, draws=10000, seed=98211, progress=None):
    """Full-cohort patient draws, identical weights for both subgroups/all fits."""
    groups = {"padded": padded, "unpadded": ~padded}
    stats = {g: Statistics(event, time, predictions, use) for g, use in groups.items()}
    unit = np.ones(len(time))
    point = {g: s(unit) for g, s in stats.items()}
    samples = {g: {m: np.empty((draws, 3)) for m in predictions} for g in groups}
    rng = np.random.default_rng(seed)
    for b in range(draws):
        w = rng.multinomial(len(time), np.full(len(time), 1 / len(time))).astype(float)
        for g, s in stats.items():
            for m, values in s(w).items():
                samples[g][m][b] = values
        if progress and (b + 1) % 1000 == 0:
            progress(b + 1)
    contrasts = {g: {} for g in (*groups, "padded_minus_unpadded")}
    for p, (left, right) in PRIMARY.items():
        for g in groups:
            delta = samples[g][left][:, 0] - samples[g][right][:, 0]
            contrasts[g][p] = dict(point=point[g][left][0] - point[g][right][0], **interval(delta))
        delta_p = samples["padded"][left][:, 0] - samples["padded"][right][:, 0]
        delta_u = samples["unpadded"][left][:, 0] - samples["unpadded"][right][:, 0]
        contrasts["padded_minus_unpadded"][p] = dict(
            point=contrasts["padded"][p]["point"] - contrasts["unpadded"][p]["point"],
            **interval(delta_p - delta_u),
        )
    return stats, point, samples, contrasts


def verdict(contrasts):
    row = contrasts["unpadded"]["P1"]
    bounds = row["CI9875"]
    return "robust" if bounds is not None and bounds[0] > 0 else "not shown in unpadded ECGs"
