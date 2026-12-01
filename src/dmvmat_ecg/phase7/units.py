"""Author-adopted, label-blind CODE units amendment; no dataset reader."""

import numpy as np
from scipy.signal import correlate, correlation_lags, welch

from dmvmat_ecg.phase3.signals import LEADS

STORED_TO_MV = 1024 / 2000
STORED_PER_MV = 1 / STORED_TO_MV
CACHE_NAME = "shards_v3_units"
COMPARISON_NAME = "UNITS_AMENDMENT_COMPARISON.json"
RULE = dict(
    minimum_correlation=0.99, maximum_absolute_lag_samples=1, maximum_rms_residual_percent=5.0
)


def accepts(result):
    rows = result.get("leads", [])
    return (
        result.get("stored_to_mv") == STORED_TO_MV
        and result.get("expected_stored_per_mv") == STORED_PER_MV
        and result.get("acceptance_rule") == RULE
        and [r.get("lead") for r in rows] == list(LEADS)
        and result.get("passed") is True
        and all(
            r.get("pearson") is not None
            and r["pearson"] >= 0.99
            and r.get("best_lag_samples") is not None
            and abs(r["best_lag_samples"]) <= 1
            and r.get("rms_residual_percent") is not None
            and 0 <= r["rms_residual_percent"] <= 5
            and r.get("passed") is True
            for r in rows
        )
    )


def evaluate(stored, reference):
    """Fixed conversion, no fitted gain/lag adjustment, no trimming or labels.

    Reference traces are already physically decoded, canonically ordered and
    resampled to400Hz. All4096 samples, including the same padding, are retained.
    Fits of gain are diagnostics ONLY; RMS uses the fixed author-specified gain.
    """
    a, b = np.asarray(stored, np.float64), np.asarray(reference, np.float64)
    if a.shape != (4096, 12) or b.shape != a.shape or not np.isfinite([a, b]).all():
        raise ValueError("Aligned finite4096-by12 reference traces required")
    rows = []
    for j, lead in enumerate(LEADS):
        x, y = b[:, j], a[:, j] * STORED_TO_MV
        energy = float(np.mean(x * x))
        defined = energy > 0 and np.std(x) > 0 and np.std(y) > 0
        gain = float(np.sum(x * a[:, j]) / np.sum(x * x)) if energy else None
        corr = float(np.clip(np.corrcoef(x, y)[0, 1], -1, 1)) if defined else None
        lag = None
        if defined:
            cross = correlate(y - y.mean(), x - x.mean(), mode="full", method="fft")
            lags = correlation_lags(len(y), len(x), mode="full")
            lag = int(lags[int(np.argmax(cross))])
        rms = float(100 * np.sqrt(np.mean((y - x) ** 2) / energy)) if energy else None
        freq, psd = welch(y - x, fs=400, nperseg=1024)
        power = float(psd.sum())
        high = float(psd[freq >= 40].sum() / power) if power else 0.0
        median = float(freq[np.searchsorted(np.cumsum(psd), power / 2)]) if power else 0.0
        passed = (
            defined
            and corr >= RULE["minimum_correlation"]
            and abs(lag) <= RULE["maximum_absolute_lag_samples"]
            and rms <= RULE["maximum_rms_residual_percent"]
        )
        rows.append(
            dict(
                lead=lead,
                gain=gain,
                pearson=corr,
                best_lag_samples=lag,
                rms_residual_percent=rms,
                residual_power_ge40Hz_fraction=high,
                residual_median_Hz=median,
                passed=bool(passed),
            )
        )
    gains = [r["gain"] for r in rows]
    summary = (
        dict(
            mean=float(np.mean(gains)),
            sd=float(np.std(gains, ddof=1)),
            minimum=float(min(gains)),
            maximum=float(max(gains)),
        )
        if all(g is not None for g in gains)
        else None
    )
    return dict(
        passed=all(r["passed"] for r in rows),
        stored_to_mv=STORED_TO_MV,
        expected_stored_per_mv=STORED_PER_MV,
        acceptance_rule=RULE,
        gain_summary=summary,
        leads=rows,
        lag_or_gain_fitted_for_acceptance=False,
    )
