"""Exact joint margins and explicitly defined float32-storage-step sensitivity."""

import numpy as np

from dmvmat_ecg.phase7.code_signals import PhysicalInvalid, unpad
from dmvmat_ecg.phase9f.quality import record_features


def prefix(mask):
    mask = np.asarray(mask, bool)
    return len(mask) if mask.all() else int(np.argmin(mask))


def range_prefix(v, q):
    if not np.isfinite(q).all() or np.any(q <= 0):
        raise ValueError("No finite float32 edge storage step")
    a = v.astype(np.float64)
    close = np.all(np.abs(a - a[0]) <= q, axis=1)
    n = prefix(close)
    if n < 2 and np.any(v[0] != 0):
        return 0
    if n == 0 or np.all(np.ptp(a[:n], axis=0) <= q):
        return n
    # Anchored +/-one-step differences can span two steps; enforce RANGE<=one.
    lo, hi = 1, n
    while lo < hi:
        middle = (lo + hi + 1) // 2
        if np.all(np.ptp(a[:middle], axis=0) <= q):
            lo = middle
        else:
            hi = middle - 1
    return lo if lo >= 2 or not np.any(v[0] != 0) else 0


def storage_prefix(v):
    q = np.spacing(np.abs(v[0]).astype(np.float32)).astype(np.float64)
    return range_prefix(v, q)


def raw_metrics(v, nominal_steps=()):
    v = np.asarray(v)
    if v.shape != (4096, 12) or v.dtype != np.float32:
        raise ValueError("Original float32 HDF geometry required")
    if not np.isfinite(v).all():
        return dict(finite=False, legacy_eligible=False, legacy_native=-1)
    result = dict(finite=True)
    for side, x in (("left", v), ("right", v[::-1])):
        zero = prefix(np.all(x == 0, axis=1))
        constant = prefix(np.all(x == x[0], axis=1))
        nonzero = constant if np.any(x[0] != 0) and constant >= 2 else 0
        result[f"zero_{side}"] = zero
        result[f"nonzero_{side}"] = nonzero
        result[f"ulp_{side}"] = storage_prefix(x)
        for name, q in zip(("nominal_low", "nominal_high"), nominal_steps, strict=False):
            result[f"{name}_{side}"] = range_prefix(x, np.full(12, q))
    methods = ("zero", "constant", "ulp") + (
        ("nominal_low", "nominal_high") if nominal_steps else ()
    )
    for method in methods:
        if method == "constant":
            left = max(result["zero_left"], result["nonzero_left"])
            right = max(result["zero_right"], result["nonzero_right"])
        else:
            left, right = result[f"{method}_left"], result[f"{method}_right"]
        result[f"native_{method}"] = max(0, 4096 - left - right)
    try:
        _, length = unpad(v)
        result.update(legacy_native=length, legacy_eligible=length >= 4000)
    except PhysicalInvalid:
        result.update(legacy_native=0, legacy_eligible=False)
    return result


def model_metrics(wave):
    wave = np.asarray(wave)
    if wave.shape != (12, 1000) or not np.isfinite(wave).all():
        raise ValueError("Finite actual 100Hz base input required")
    left = prefix(np.all(wave == wave[:, :1], axis=0))
    right = prefix(np.all(wave == wave[:, -1:], axis=0)[::-1])
    if left < 2 and np.any(wave[:, 0] != 0):
        left = 0
    if right < 2 and np.any(wave[:, -1] != 0):
        right = 0
    bounds = np.r_[0, np.flatnonzero(np.any(wave[:, 1:] != wave[:, :-1], axis=0)) + 1, 1000]
    length = np.diff(bounds)
    internal = (length >= 50) & (bounds[:-1] > 0) & (bounds[1:] < 1000)
    per_lead = record_features(wave)
    return dict(
        joint_left=int(left),
        joint_right=int(right),
        joint_edge=left >= 50 or right >= 50,
        joint_internal=bool(internal.any()),
        any_lead_internal=bool(per_lead["internal"].any()),
    )
