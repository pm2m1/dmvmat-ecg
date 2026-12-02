"""Pure arithmetic; no model or clinical-data readers."""

import numpy as np

LEADS = ("I", "II", "III", "aVR", "aVL", "aVF", "V1", "V2", "V3", "V4", "V5", "V6")
TERRITORIES = {
    "inferior": (1, 2, 5),
    "high_lateral": (0, 4),
    "septal": (6, 7),
    "anterior": (8, 9),
    "low_lateral": (10, 11),
    "aVR": (3,),
}


def lead_shares(absolute_mass, signal_mass):
    """Undefined rows stay NaN; no stabilising epsilon changes observed ratios."""
    mass, signal = np.broadcast_arrays(
        np.asarray(absolute_mass, float), np.asarray(signal_mass, float)
    )
    if mass.shape[-1] != 12 or np.any(mass < 0) or np.any(signal < 0):
        raise ValueError("Expected twelve nonnegative lead masses")
    total, amp = mass.sum(-1, keepdims=True), signal.sum(-1, keepdims=True)
    raw = np.divide(mass, total, out=np.full(mass.shape, np.nan), where=total > 0)
    amplitude = np.divide(signal, amp, out=np.full(signal.shape, np.nan), where=amp > 0)
    ratio = np.divide(raw, amplitude, out=np.zeros_like(raw), where=amplitude > 0)
    bad = ((amplitude == 0) & (raw > 0)).any(-1) | ~np.isfinite(raw).all(-1) | (amp[..., 0] == 0)
    den = ratio.sum(-1, keepdims=True)
    adjusted = np.divide(ratio, den, out=np.full(ratio.shape, np.nan), where=den > 0)
    adjusted[bad] = np.nan
    return raw, adjusted


def territory_shares(shares):
    return np.stack([np.asarray(shares)[..., ix].sum(-1) for ix in TERRITORIES.values()], -1)


def finite_mean(a, axis=0):
    a = np.asarray(a, float)
    count = np.isfinite(a).sum(axis)
    return np.divide(np.nansum(a, axis), count, out=np.full(count.shape, np.nan), where=count > 0)


def patient_values(values, patients):
    """[seed,record,...] -> available seed mean, record mean, equal patients."""
    values = finite_mean(values, 0)
    patients = np.asarray(patients)
    return np.stack([finite_mean(values[patients == p], 0) for p in np.unique(patients)])


def interval(values, seed=99102):
    """One-dimensional patient observations, pointwise percentile interval."""
    a = np.asarray(values, float)
    a = a[np.isfinite(a)]
    if not len(a):
        return dict(value=None, N_patients=0, CI95_low=None, CI95_high=None)
    rng = np.random.default_rng(seed)
    boot = np.array([a[rng.integers(0, len(a), len(a))].mean() for _ in range(1000)])
    lo, hi = np.quantile(boot, [0.025, 0.975])
    return dict(value=float(a.mean()), N_patients=len(a), CI95_low=float(lo), CI95_high=float(hi))


def expectation_vectors(values, group):
    """Return the fixed directional contrasts, never choose a test threshold."""
    t = territory_shares(values)
    if group == "IMI_only":
        return {"inferior_minus_largest_other": t[..., 0, None] - t[..., 1:]}
    if group == "AMI_ASMI_only":
        return {
            "septal_anterior_minus_largest_other": (t[..., 2] + t[..., 3])[..., None]
            - t[..., [0, 1, 4, 5]]
        }
    if group == "CD":
        return {"septal_minus_uniform": t[..., 2] - 2 / 12}
    if group == "HYP":
        return {
            "septal_minus_uniform": t[..., 2] - 2 / 12,
            "low_lateral_minus_uniform": t[..., 4] - 2 / 12,
        }
    return {}


def directional_interval(vectors):
    """For highest-territory claims, minimum paired mean difference, not mean max."""
    a = np.asarray(vectors, float)
    if a.ndim == 1:
        return interval(a)
    a = a[np.isfinite(a).all(-1)]
    if not len(a):
        return dict(value=None, N_patients=0, CI95_low=None, CI95_high=None)
    rng = np.random.default_rng(99102)
    boot = [a[rng.integers(0, len(a), len(a))].mean(0).min() for _ in range(1000)]
    lo, hi = np.quantile(boot, [0.025, 0.975])
    return dict(
        value=float(a.mean(0).min()), N_patients=len(a), CI95_low=float(lo), CI95_high=float(hi)
    )


def delete_leads(wave, pairs):
    """Zero exactly two distinct physical channels per record; preserve input."""
    wave, pairs = np.asarray(wave), np.asarray(pairs)
    if pairs.shape != (len(wave), 2) or np.any(pairs[:, 0] == pairs[:, 1]):
        raise ValueError("Two distinct leads per record required")
    if not np.issubdtype(pairs.dtype, np.integer) or np.any((pairs < 0) | (pairs >= 12)):
        raise ValueError("Invalid lead indices")
    out = wave.copy()
    out[np.arange(len(out))[:, None], pairs] = 0
    return out


def complete_windows(peaks, n=1000):
    r = np.asarray(peaks, int)
    r = r[(r >= 25) & (r + 45 < n)]
    return r[:, None] + np.arange(-25, 46)[None]
