"""Patient-weighted bootstrap with exact weighted concordance and tied AUC."""

import ctypes
import shutil
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np

from dmvmat_ecg.phase4.safety import sha

from .safety import RUN


@lru_cache(maxsize=1)
def native():
    source = Path(__file__).with_name("concordance.cpp")
    out = RUN / "native" / ("concordance_" + sha(source) + ".dylib")
    out.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if not out.exists():
        compiler = shutil.which("clang++") or shutil.which("g++")
        if compiler is None:
            raise RuntimeError("A C++ compiler is required for the exact bootstrap kernel")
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


class WeightedC:
    def __init__(self, event, time, risk):
        self.event = np.ascontiguousarray(event, dtype=np.int32)
        time, risk = np.asarray(time, float), np.asarray(risk, float)
        self.order = np.ascontiguousarray(np.argsort(-time, kind="stable"), dtype=np.int32)
        sorted_time = time[self.order]
        ends = np.r_[np.flatnonzero(np.diff(sorted_time) != 0) + 1, len(time)]
        self.end = np.ascontiguousarray(np.repeat(ends, np.diff(np.r_[0, ends])), dtype=np.int32)
        unique = np.unique(risk)
        self.rank = np.ascontiguousarray(np.searchsorted(unique, risk), dtype=np.int32)
        self.lower = np.ascontiguousarray(
            np.searchsorted(unique, risk - 1e-8, side="left"), dtype=np.int32
        )
        self.upper = np.ascontiguousarray(
            np.searchsorted(unique, risk + 1e-8, side="right"), dtype=np.int32
        )
        self.nrank = len(unique)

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
            np.ascontiguousarray(weights, dtype=np.float64),
        )


class WeightedAUC:
    def __init__(self, y, score):
        self.y = np.asarray(y, bool)
        _, self.inverse = np.unique(score, return_inverse=True)
        self.ngroup = int(self.inverse.max() + 1)

    def __call__(self, weights):
        pos = np.bincount(self.inverse[self.y], weights=weights[self.y], minlength=self.ngroup)
        neg = np.bincount(self.inverse[~self.y], weights=weights[~self.y], minlength=self.ngroup)
        denom = pos.sum() * neg.sum()
        return float(np.sum(pos * (np.cumsum(neg) - 0.5 * neg)) / denom) if denom else float("nan")


def interval(values):
    values = np.asarray(values, float)
    valid = values[np.isfinite(values)]
    if len(valid) < 9500:
        return dict(valid=len(valid), requested=len(values), CI95=None, CI9875=None)
    return dict(
        valid=len(valid),
        requested=len(values),
        CI95=np.quantile(valid, [0.025, 0.975]).tolist(),
        CI9875=np.quantile(valid, [0.00625, 0.99375]).tolist(),
    )


def patient_intervals(event, time, etas, risk3, draws=10000, seed=98211):
    """Same patient weights across seeded fits; mean seed-wise statistics."""
    from .survival import horizon_status

    known, y = horizon_status(event, time)
    c = [WeightedC(event, time, eta) for eta in etas]
    a = [WeightedAUC(y, p[known]) for p in risk3]
    rng = np.random.default_rng(seed)
    cs, aucs = [], []
    n = len(time)
    for _ in range(draws):
        w = rng.multinomial(n, np.full(n, 1 / n)).astype(float)
        cs.append(np.mean([f(w) for f in c]))
        aucs.append(np.mean([f(w[known]) for f in a]))
    return dict(Harrell_C=interval(cs), AUROC_3y=interval(aucs))
