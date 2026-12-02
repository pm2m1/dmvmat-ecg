"""Shared patient bootstrap, with no model fitting or clinical-data readers."""

import ctypes
import shutil
import subprocess
from functools import lru_cache

import numpy as np

from dmvmat_ecg.phase8.bootstrap import WeightedC as PreparedC
from dmvmat_ecg.phase9b.lead_math import patient_values

from .inputs import ROOT, RUN


class SharedPatients:
    def __init__(self, patients):
        self.patients = np.asarray(patients)
        self.unique = np.unique(self.patients)
        self.weights = (
            np.random.default_rng(99102)
            .multinomial(
                len(self.unique), np.full(len(self.unique), 1 / len(self.unique)), size=1000
            )
            .astype(float)
        )

    def observations(self, v):
        return patient_values(v, self.patients)

    def contrast(self, case, control):
        a, b = map(lambda x: np.asarray(x, float), (case, control))
        if a.ndim == 1:
            a = a[:, None]
        if b.ndim == 1:
            b = b[:, None]
        if a.shape != b.shape or len(a) != len(self.unique):
            raise ValueError("Aligned shared-patient observations required")

        def means(v):
            valid = np.isfinite(v)
            n = valid.sum(0)
            point = np.divide(np.nansum(v, 0), n, out=np.full(n.shape, np.nan), where=n > 0)
            den = self.weights @ valid.astype(float)
            boot = np.divide(
                self.weights @ np.nan_to_num(v), den, out=np.full(den.shape, np.nan), where=den > 0
            )
            return point, boot, n

        av, ab, an = means(a)
        bv, bb, bn = means(b)
        diff = ab - bb
        low, high = [], []
        for j in range(a.shape[1]):
            finite = diff[np.isfinite(diff[:, j]), j]
            bounds = np.quantile(finite, [0.025, 0.975]) if len(finite) >= 950 else [np.nan, np.nan]
            low.append(bounds[0])
            high.append(bounds[1])
        return dict(
            case=av,
            control=bv,
            difference=av - bv,
            CI95_low=np.array(low),
            CI95_high=np.array(high),
            N_case=an,
            N_NORM=bn,
        )


@lru_cache(maxsize=1)
def native():
    out = RUN / "native/concordance.dylib"
    out.parent.mkdir(exist_ok=True, parents=True)
    source = ROOT / "src/dmvmat_ecg/phase8/concordance.cpp"
    if not out.exists():
        compiler = shutil.which("clang++") or shutil.which("g++")
        if compiler is None:
            raise RuntimeError("C++ compiler required for the existing concordance kernel")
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
