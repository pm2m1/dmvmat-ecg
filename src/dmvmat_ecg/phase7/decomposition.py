"""Prespecified descriptive, non-additive signal/case-mix associations."""

import numpy as np
from scipy.signal import welch
from sklearn.metrics import average_precision_score, roc_auc_score


def ranking(y, p, weights=None):
    y, p = np.asarray(y), np.asarray(p)
    if y.shape != p.shape or y.ndim != 2:
        raise ValueError("Aligned label/score matrices required")
    output = {"AP": [], "AUROC": []}
    for j in range(y.shape[1]):
        use = np.isfinite(y[:, j])
        a = y[use, j]
        s = p[use, j]
        w = None if weights is None else np.asarray(weights)[use]
        for name, fun in (("AP", average_precision_score), ("AUROC", roc_auc_score)):
            output[name].append(
                float(fun(a, s, sample_weight=w)) if len(np.unique(a)) == 2 else None
            )
    return {
        k: float(np.mean(v)) if all(x is not None for x in v) else None for k, v in output.items()
    }


def case_mix_weights(source_keys, target_keys, cap=20, pseudocount=0.5):
    """Keys are supported annotation/demographic strata, never test outcomes."""
    from collections import Counter

    if not source_keys or not target_keys or cap != 20 or pseudocount != 0.5:
        raise ValueError("Fixed supported weighting inputs required")
    source, target = Counter(source_keys), Counter(target_keys)
    keys = set(source) | set(target)
    k = len(keys)
    ratio = {
        v: ((target[v] + pseudocount) / (len(target_keys) + pseudocount * k))
        / ((source[v] + pseudocount) / (len(source_keys) + pseudocount * k))
        for v in keys
    }
    raw = np.array([ratio[v] for v in source_keys])
    w = np.minimum(raw, cap)
    return w, dict(
        effective_sample_size=float(w.sum() ** 2 / np.square(w).sum()),
        capped_share=float((raw > cap).mean()),
        target_unsupported_share=sum(target[v] for v in target if v not in source)
        / len(target_keys),
    )


def signal_statistics(waves):
    x = np.asarray(waves)
    if x.ndim != 3 or x.shape[1:] != (12, 1000) or not np.isfinite(x).all():
        raise ValueError("Only finite permitted physical-mV recordings")
    _, psd = welch(x, fs=100, nperseg=256, axis=-1)
    return dict(mean=x.mean(axis=(0, 2)), std=x.std(axis=(0, 2)), psd=psd.mean(0))


def match_signals(waves, origin, destination):
    x = np.asarray(waves, dtype=np.float64)
    if x.ndim != 3 or x.shape[1:] != (12, 1000):
        raise ValueError("Invalid waveform geometry")
    f = np.fft.rfftfreq(1000, 1 / 100)
    g = np.fft.rfftfreq(256, 1 / 100)
    ratio = np.sqrt(np.maximum(destination["psd"], 1e-8) / np.maximum(origin["psd"], 1e-8))
    gains = np.stack([np.interp(f, g, row) for row in np.clip(ratio, 0.1, 10)])
    centered = x - np.asarray(origin["mean"])[None, :, None]
    z = np.fft.irfft(np.fft.rfft(centered, axis=-1) * gains[None, :, :], n=1000, axis=-1)
    z -= z.mean(axis=-1, keepdims=True)
    scale = np.maximum(z.std(axis=-1, keepdims=True), 1e-8)
    z = (
        z / scale * np.asarray(destination["std"])[None, :, None]
        + np.asarray(destination["mean"])[None, :, None]
    )
    if not np.isfinite(z).all():
        raise ValueError("Invalid physical signal transform")
    return z.astype(np.float32)


def gap_share(gap, change):
    if gap is None or change is None or abs(gap) < 1e-8:
        return None
    return change / gap  # Deliberately not clamped: not additive or causal.
