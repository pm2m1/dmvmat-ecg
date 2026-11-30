"""Role-guarded CODE signal projection; no diagnosis or mortality access."""

import numpy as np

from dmvmat_ecg.phase3.signals import to_100hz_first10

from .contract import require_role
from .units import STORED_TO_MV


class PhysicalInvalid(ValueError):
    """Physically unusable exam; never padded, imputed or negative-labelled."""


def index_exam_ids(raw_ids, expected):
    """Join by actual exam IDs; publisher's unassigned ID0 is not a clinical row.

    Never inspect the signal attached to an unassigned row. Unknown nonzero IDs,
    duplicate actual IDs and missing CSV exams all fail closed.
    """
    index = {}
    unassigned = 0
    for i, value in enumerate(raw_ids):
        rid = str(int(value))
        if rid == "0" and rid not in expected:
            unassigned += 1
            continue
        if rid not in expected or rid in index:
            raise PermissionError("Unexpected or duplicate real HDF exam identity")
        index[rid] = i
    if set(index) != set(expected):
        raise PermissionError("HDF is missing CSV exams")
    return index, unassigned


def unpad(values):
    """Find edge zero padding across ALL12 leads, never per-lead trimming.

    Publisher lengths are2800/4000, centered in4096. The 2800-sample layout is
    checked first so a seven-second ECG
    is never mistaken for a padded ten-second ECG. Ambiguous all-lead zero
    margins are treated conservatively as short, without padding to ten.
    """
    values = np.asarray(values)
    if values.shape != (4096, 12):
        raise ValueError("Malformed CODE array geometry")
    if not np.isfinite(values).all():
        raise PhysicalInvalid("nonfinite_signal")
    for length in (2800, 4000):
        pad = (4096 - length) // 2
        if not values[:pad].any() and not values[pad + length :].any():
            inner = values[pad : pad + length]
            if inner.any():
                return inner, length
    active = np.flatnonzero(np.any(values != 0, axis=1))
    if not len(active):
        raise PhysicalInvalid("all_zero_no_observed_duration")
    # Actual allowed-file audit also found unpadded and left-padded recordings.
    # Remove ONLY joint exact-zero edge margins, never an internal zero interval.
    start, end = int(active[0]), int(active[-1]) + 1
    return values[start:end], end - start


def convert(values, *, stored_to_mv=STORED_TO_MV):
    if stored_to_mv != STORED_TO_MV:
        raise ValueError("CODE units amendment requires the single1024/2000 conversion")
    inner, length = unpad(values)
    if length < 4000:
        return None, dict(eligible=False, reason="shorter_than_ten_real_seconds", samples=length)
    wave = to_100hz_first10((inner * stored_to_mv).T, 400)
    return wave, dict(
        eligible=True, samples=length, flat_lead=bool((np.ptp(inner, axis=0) == 0).any())
    )


class GuardedHDF:
    def __init__(self, path, guard, index):
        import h5py

        self.path, self.guard, self.index = path, guard, index
        with h5py.File(path, "r") as f:
            self.keys = tuple(f.keys())
            if len(self.keys) != 2:
                raise PermissionError("Unexpected HDF contents; no arbitrary dataset reads")
            waves = [
                k
                for k in self.keys
                if k in ("tracings", "signal") and f[k].ndim == 3 and f[k].shape[1:] == (4096, 12)
            ]
            ids = [k for k in self.keys if k in ("exam_id", "id_exam") and f[k].ndim == 1]
            if len(waves) != 1 or len(ids) != 1 or len(f[ids[0]]) != len(f[waves[0]]):
                raise ValueError("Ambiguous/malformed actual HDF schema")
            self.wave_key, self.id_key = waves[0], ids[0]
            self.shape, self.dtype = tuple(f[self.wave_key].shape), str(f[self.wave_key].dtype)

    def read(self, ids, role):
        import h5py

        require_role(role)
        self.guard.check(ids, role)
        positions = [self.index[r] for r in ids]
        with h5py.File(self.path, "r") as f:
            # Row checks happen BEFORE each payload selection; never [:] on signals.
            for rid, i in zip(ids, positions, strict=True):
                if str(int(f[self.id_key][i])) != str(rid):
                    raise PermissionError("HDF index/identity mismatch before signal access")
            return np.stack([f[self.wave_key][i] for i in positions])
