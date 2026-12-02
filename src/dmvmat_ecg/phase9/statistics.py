"""Paired validation bootstrap and descriptive correlations; no data readers."""

import ctypes
import shutil
import subprocess
from functools import lru_cache

import numpy as np
from scipy.stats import rankdata

from dmvmat_ecg.evaluation.bootstrap import weighted_ranking
from dmvmat_ecg.phase8.bootstrap import WeightedC as OriginalWeightedC

from .data import ROOT, RUN


@lru_cache(maxsize=1)
def native():
    source = ROOT / "src/dmvmat_ecg/phase8/concordance.cpp"
    out = RUN / "native/concordance.dylib"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        compiler = shutil.which("clang++") or shutil.which("g++")
        if compiler is None:
            raise RuntimeError("Concordance bootstrap needs C++ compiler")
        subprocess.run(
            [compiler, "-std=c++11", "-O3", "-shared", "-fPIC", str(source), "-o", str(out)],
            check=True,
        )
    lib = ctypes.CDLL(str(out))
    function = lib.phase8_concordance
    integer = np.ctypeslib.ndpointer(dtype=np.int32, flags="C_CONTIGUOUS")
    real = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    function.argtypes = [ctypes.c_int, ctypes.c_int] + [integer] * 6 + [real]
    function.restype = ctypes.c_double
    return function


class WeightedC(OriginalWeightedC):
    def __call__(self, weights):
        return native()(
            len(self.order),
            self.nrank,
            self.order,
            self.end,
            self.event,
            self.rank,
            self.lower,
            self.upper,
            np.ascontiguousarray(weights, float),
        )


def ci(values, minimum=950):
    values = np.asarray(values, float)
    good = values[np.isfinite(values)]
    bounds = np.quantile(good, [0.025, 0.975]).tolist() if len(good) >= minimum else [None, None]
    return dict(CI95_low=bounds[0], CI95_high=bounds[1], finite_bootstrap=len(good))


def correlation(a, b):
    """Row-wise Spearman, constant maps remain NaN."""
    a, b = rankdata(a, axis=-1), rankdata(b, axis=-1)
    a, b = a - a.mean(-1, keepdims=True), b - b.mean(-1, keepdims=True)
    denom = np.linalg.norm(a, axis=-1) * np.linalg.norm(b, axis=-1)
    return np.divide((a * b).sum(-1), denom, out=np.full(denom.shape, np.nan), where=denom > 0)


def mean_interval(values, seed=99102, median=False, groups=None):
    v = np.asarray(values, float)
    if v.ndim > 1:
        n = np.isfinite(v).sum(0)
        v = np.divide(np.nansum(v, 0), n, out=np.full(n.shape, np.nan), where=n > 0)
    if groups is not None:
        groups = np.asarray(groups)
        v = np.array(
            [
                np.mean(v[(groups == g) & np.isfinite(v)])
                if np.any((groups == g) & np.isfinite(v))
                else np.nan
                for g in np.unique(groups)
            ]
        )
    v = v[np.isfinite(v)]
    if not len(v):
        return dict(value=None, N=0, CI95_low=None, CI95_high=None, finite_bootstrap=0)
    fn = np.median if median else np.mean
    rng = np.random.default_rng(seed)
    result = []
    for _ in range(1000):
        result.append(fn(v[rng.integers(0, len(v), len(v))]))
    return dict(value=float(fn(v)), N=len(v), **ci(result))


def partial_spearman(x, risk, age, sex, return_bootstrap=False):
    x, risk, age, sex = map(np.asarray, (x, risk, age, sex))
    valid = np.isfinite(x) & np.isfinite(risk) & np.isfinite(age) & np.isfinite(sex)
    x, risk, age, sex = (v[valid] for v in (x, risk, age, sex))
    if len(x) < 10:
        return dict(value=None, N=len(x), CI95_low=None, CI95_high=None, finite_bootstrap=0)

    def adjusted(ix):
        cov = np.column_stack((np.ones(len(ix)), rankdata(age[ix]), sex[ix]))
        a, b = rankdata(x[ix]), rankdata(risk[ix])
        a -= cov @ np.linalg.lstsq(cov, a, rcond=None)[0]
        b -= cov @ np.linalg.lstsq(cov, b, rcond=None)[0]
        denom = np.linalg.norm(a) * np.linalg.norm(b)
        return float(a @ b / denom) if denom else float("nan")

    rng = np.random.default_rng(99102)
    values = [adjusted(rng.integers(0, len(x), len(x))) for _ in range(1000)]
    result = dict(value=adjusted(np.arange(len(x))), N=len(x), **ci(values))
    if return_bootstrap:
        result["_bootstrap"] = values
    return result


class MetricBootstrap:
    def __init__(self, data, use=None):
        self.data = data
        self.use = np.arange(data.n) if use is None else np.flatnonzero(use)
        groups = data.groups[self.use]
        unique, inverse = np.unique(groups, return_inverse=True)
        self.weights = np.random.default_rng(99102).multinomial(
            len(unique), np.full(len(unique), 1 / len(unique)), size=1000
        )[:, inverse]
        self.weights = np.vstack((np.ones((1, len(groups))), self.weights))
        self.prognosis = hasattr(data, "event")

    def measure(self, predictions):
        # Predictions are [seeds, records, outputs], logits for prognosis only.
        p = np.asarray(predictions)[:, self.use]
        if self.prognosis:
            result = []
            for scores in p:
                f = WeightedC(self.data.event[self.use], self.data.time[self.use], scores[:, 0])
                result.append([f(w) for w in self.weights])
            return {("risk", "Harrell_C"): np.mean(result, axis=0)}
        result = {}
        for j, label in enumerate(self.data.labels):
            arrays = [
                weighted_ranking(self.data.y[self.use, j], scores[:, j], self.weights)
                for scores in p
            ]
            for k, metric in enumerate(("AUROC", "AP")):
                result[label, metric] = np.mean([v[k] for v in arrays], axis=0)
        for metric in ("AUROC", "AP"):
            result["macro", metric] = np.mean(
                [result[label, metric] for label in self.data.labels], 0
            )
        return result

    def difference(self, left, right):
        a, b = self.measure(left), self.measure(right)
        return [
            dict(
                label=label,
                metric=metric,
                difference=float((a[label, metric] - b[label, metric])[0]),
                baseline=float(a[label, metric][0]),
                changed=float(b[label, metric][0]),
                N=len(self.use),
                **ci((a[label, metric] - b[label, metric])[1:]),
            )
            for label, metric in a
        ]
