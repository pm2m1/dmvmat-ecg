"""Patient bootstrap, descriptive OLS and unchanged Phase8 concordance kernel."""

import ctypes
import shutil
import subprocess
from functools import lru_cache

import numpy as np

from dmvmat_ecg.phase4.safety import sha
from dmvmat_ecg.phase8.bootstrap import WeightedC as PreparedC

from .inputs import ROOT, RUN


def interval(values):
    values = np.asarray(values, float)
    finite = values[np.isfinite(values)]
    low, high = np.quantile(finite, [0.025, 0.975]) if len(finite) >= 950 else (np.nan, np.nan)
    return dict(CI95_low=float(low), CI95_high=float(high), finite_bootstrap=len(finite))


def prevalence(flag, group, weights):
    flag, group = np.asarray(flag, bool), np.asarray(group, bool)
    n = int(group.sum())
    positive = int((flag & group).sum())
    numerator = weights @ (flag & group).astype(float)
    denominator = weights @ group.astype(float)
    boot = np.divide(
        numerator, denominator, out=np.full(len(weights), np.nan), where=denominator > 0
    )
    return dict(
        N=n, flagged_n=positive, value=positive / n if n else np.nan, **interval(boot)
    ), boot


def adjusted_effect(flag, age, sex, risk, weights):
    """Unpenalised descriptive OLS; coefficient remains in log-risk units."""
    flag, age, sex, risk = map(lambda x: np.asarray(x, float), (flag, age, sex, risk))
    use = np.isfinite(age) & np.isfinite(sex) & np.isfinite(risk).all(0)
    n = int(use.sum())
    if n < 4:
        return np.full(risk.shape[0], np.nan), np.full((len(weights), risk.shape[0]), np.nan), n
    x = np.column_stack((np.ones(n), flag[use], (age[use] - age[use].mean()) / 10, sex[use]))
    y = risk[:, use].T
    ns = y.shape[1]
    if np.linalg.matrix_rank(x) != 4:
        return np.full(ns, np.nan), np.full((len(weights), ns), np.nan), n
    point = np.linalg.lstsq(x, y, rcond=None)[0][1]
    w = weights[:, use]
    a = (w @ (x[:, :, None] * x[:, None, :]).reshape(n, 16)).reshape(-1, 4, 4)
    b = (w @ (x[:, :, None] * y[:, None, :]).reshape(n, 4 * ns)).reshape(-1, 4, ns)
    boot = np.full((len(weights), ns), np.nan)
    valid = np.linalg.matrix_rank(a) == 4
    boot[valid] = np.linalg.solve(a[valid], b[valid])[:, 1]
    return point, boot, n


@lru_cache(maxsize=1)
def native():
    source = ROOT / "src/dmvmat_ecg/phase8/concordance.cpp"
    out = RUN / "native" / f"concordance_{sha(source)}.dylib"
    out.parent.mkdir(exist_ok=True, parents=True, mode=0o700)
    if not out.exists():
        compiler = shutil.which("clang++") or shutil.which("g++")
        if compiler is None:
            raise RuntimeError("Compiler required for the unchanged Phase8 estimator")
        subprocess.run(
            [compiler, "-std=c++11", "-O3", "-shared", "-fPIC", str(source), "-o", str(out)],
            check=True,
        )
    function = ctypes.CDLL(str(out)).phase8_concordance
    integer = np.ctypeslib.ndpointer(dtype=np.int32, flags="C_CONTIGUOUS")
    real = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    function.argtypes = [ctypes.c_int, ctypes.c_int] + [integer] * 6 + [real]
    function.restype = ctypes.c_double
    return function


class WeightedC(PreparedC):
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


def concordance(event, time, risk, weights):
    points, boots = [], []
    for score in risk:
        if len(time) == 0:
            points.append(np.nan)
            boots.append(np.full(len(weights), np.nan))
            continue
        f = WeightedC(event, time, score)
        points.append(f(np.ones(len(time))))
        boots.append(np.array([f(w) for w in weights]))
    return np.asarray(points), np.asarray(boots).T
