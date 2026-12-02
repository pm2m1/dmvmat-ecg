"""Lead-II delineation, complete-case interval measures and enrichment."""

import warnings

import numpy as np

SEGMENTS = ("P", "QRS", "ST", "T", "ST+T")
MEASURES = ("heart_rate_bpm", "QRS_ms", "QTc_Bazett_ms", "PR_ms")


def masks_from_waves(waves, n=1000):
    bounds = {
        "P": ("ECG_P_Onsets", "ECG_P_Offsets"),
        "QRS": ("ECG_R_Onsets", "ECG_R_Offsets"),
        "ST": ("ECG_R_Offsets", "ECG_T_Onsets"),
        "T": ("ECG_T_Onsets", "ECG_T_Offsets"),
    }
    masks = {key: np.zeros(n, bool) for key in bounds}
    for key, (left, right) in bounds.items():
        for a, b in zip(waves.get(left, []), waves.get(right, []), strict=False):
            if np.isfinite(a) and np.isfinite(b) and 0 <= a < b < n:
                masks[key][int(a) : int(b)] = True
    occupied = np.zeros(n, bool)
    for key in ("QRS", "ST", "T", "P"):
        masks[key] &= ~occupied
        occupied |= masks[key]
    masks["ST+T"] = masks["ST"] | masks["T"]
    return np.stack([masks[s] for s in SEGMENTS])


def delineate(wave):
    import neurokit2 as nk

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            clean = nk.ecg_clean(wave[1], sampling_rate=100, method="neurokit")
            _, peaks = nk.ecg_peaks(clean, sampling_rate=100, method="neurokit")
            r = np.asarray(peaks["ECG_R_Peaks"])
            if len(r) < 3:
                raise ValueError("fewer_than_three_R_peaks")
            _, waves = nk.ecg_delineate(
                clean, rpeaks=r, sampling_rate=100, method="dwt", show=False, check=True
            )
        masks = masks_from_waves(waves)
        rr = np.median(np.diff(r)) / 100

        def duration(left, right):
            a, b = np.asarray(waves.get(left, [])), np.asarray(waves.get(right, []))
            if len(a) != len(b):
                return np.nan
            d = (b - a) / 100
            d = d[np.isfinite(d) & (d > 0)]
            return float(np.median(d)) if len(d) else np.nan

        qrs = duration("ECG_R_Onsets", "ECG_R_Offsets")
        qt = duration("ECG_R_Onsets", "ECG_T_Offsets")
        pr = duration("ECG_P_Onsets", "ECG_R_Onsets")
        measures = [
            60 / (np.mean(np.diff(r)) / 100),
            qrs * 1000,
            qt / np.sqrt(rr) * 1000,
            pr * 1000,
        ]
        return masks, np.array(measures), "COMPLETE" if masks.any() else "NO_VALID_BOUNDARIES"
    except (ValueError, IndexError, ZeroDivisionError, TypeError) as exc:
        return np.zeros((5, 1000), bool), np.full(4, np.nan), type(exc).__name__


def enrich(maps, masks):
    """maps [N,C,T], masks [N,segment,T]; zero mass/coverage yields NaN."""
    total = maps.sum(-1)
    mass = np.einsum("nct,nst->ncs", maps, masks.astype(float))
    time = masks.mean(-1)
    denominator = total[:, :, None] * time[:, None, :]
    return np.divide(mass, denominator, out=np.full(mass.shape, np.nan), where=denominator > 0)
