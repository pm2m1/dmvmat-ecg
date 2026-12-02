"""Exact sample equality; no signal transformation or model inference."""

import numpy as np

LEADS = ("I", "II", "III", "aVR", "aVL", "aVF", "V1", "V2", "V3", "V4", "V5", "V6")


def lead_features(x):
    x = np.asarray(x)
    if x.shape != (1000,) or not np.isfinite(x).all():
        raise ValueError("A finite original 100-Hz, ten-second lead is required")
    boundaries = np.r_[0, np.flatnonzero(x[1:] != x[:-1]) + 1, len(x)]
    starts, ends = boundaries[:-1], boundaries[1:]
    lengths = ends - starts
    flat = (lengths >= 2) | (x[starts] == 0)
    long = lengths >= 50
    return dict(
        flagged=bool(long.any()),
        longest=int(lengths[flat].max()) if flat.any() else 0,
        start=bool(np.any(long & (starts == 0))),
        end=bool(np.any(long & (ends == len(x)))),
        internal=bool(np.any(long & (starts > 0) & (ends < len(x)))),
        runs=int(long.sum()),
    )


def record_features(wave):
    if np.shape(wave) != (12, 1000):
        raise ValueError("Original twelve-lead input required")
    rows = [lead_features(x) for x in wave]
    return {key: np.array([r[key] for r in rows]) for key in rows[0]}


def horizon_groups(event, time):
    event, time = np.asarray(event, bool), np.asarray(time, float)
    if event.shape != time.shape or not np.isfinite(time).all() or np.any(time < 0):
        raise ValueError("Aligned finite selected-validation outcomes required")
    died = event & (time <= 3)
    alive = (time >= 3) & ~died
    unknown = ~event & (time < 3)
    if not np.all(died | alive | unknown):
        raise ValueError("Unassigned horizon status")
    return died, alive, unknown


def interpretation(beta, death_prevalence, alive_prevalence):
    if not np.isfinite([beta, death_prevalence, alive_prevalence]).all():
        return "rule not evaluable"
    return (
        "possible recording-quality shortcut"
        if beta > 0.1 and death_prevalence > alive_prevalence
        else "no evidence of shortcut"
    )
