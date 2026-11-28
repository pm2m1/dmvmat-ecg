"""Label-blind physical audit and uniform first-ten-second eligibility.

No labels, model states, predictions or outcome decoding are used. This
module cannot resume the failed prediction operation or unlock scoring.
"""

from pathlib import Path

import numpy as np
from scipy.io import loadmat

from dmvmat_ecg.phase3.signals import to_100hz_first10
from dmvmat_ecg.phase3b_eval.signals import physical_metadata
from dmvmat_ecg.phase4c_confirm.provider import signal_only_mat

FAILURE_TYPES = (
    "missing_file",
    "wrong_length",
    "wrong_fs",
    "nan_inf",
    "flat_lead",
    "read_error",
    "path_mismatch",
    "other",
)


def physical_conditions(metadata, values, expected_name):
    """Return independent flags; flat leads are diagnostic, NOT exclusions.

    Positive integer sampling rates are resampled, not required to equal 100.
    No padding, rounding duration upward, or renaming signal files is allowed.
    """
    flags = []
    fs, samples = metadata["fs"], metadata["samples"]
    if not np.isfinite(fs) or fs <= 0 or fs != int(fs):
        flags.append("wrong_fs")
    if metadata["signal_file"] != expected_name:
        flags.append("path_mismatch")
    if values.ndim != 2 or values.shape != (12, samples):
        flags.append("wrong_length")
    elif "wrong_fs" not in flags and samples < 10 * fs:
        flags.append("wrong_length")
    if not np.issubdtype(values.dtype, np.number) or np.iscomplexobj(values):
        flags.append("other")
    elif not np.isfinite(values).all():
        flags.append("nan_inf")
    elif values.ndim == 2 and (np.ptp(values, axis=1) == 0).any():
        flags.append("flat_lead")
    return flags


def audit_record(raw_root, record_id, redacted_header):
    """Read only 13 unbuffered physical header lines and signal-only MAT val.

    The original header is never hashed or decoded as a whole. Redacted header
    creation is exclusive in a fresh private directory. Unsafe MAT containers
    are refused before loading any payload. No directory discovery is used.
    """
    root = Path(raw_root).resolve()
    rid = Path(record_id)
    if rid.is_absolute() or ".." in rid.parts:
        raise PermissionError("Unsafe record identifier")
    hp, mp = root / (record_id + ".hea"), root / (record_id + ".mat")
    if any(p.resolve() != p for p in (hp, mp)):
        raise PermissionError("Symlinked physical input")
    if not hp.is_file():
        return dict(flags=["missing_file"], eligible=False, short=False)
    try:
        meta = physical_metadata(hp, redacted_header)
    except (ValueError, TypeError, IndexError, KeyError, OverflowError) as error:
        # Only local parser errors; no original annotation payload is retained.
        msg = str(error).lower()
        flag = "wrong_fs" if "sampling" in msg or "frequency" in msg else "other"
        return dict(flags=[flag], eligible=False, short=False)
    except OSError:
        return dict(flags=["read_error"], eligible=False, short=False)
    path_flags = []
    if not mp.is_file():
        path_flags.append("missing_file")
    if hp.parent / meta["signal_file"] != mp:
        path_flags.append("path_mismatch")
    if path_flags:
        return dict(
            flags=path_flags, eligible=False, short=False, samples=meta["samples"], fs=meta["fs"]
        )
    try:
        signal_only_mat(mp)
        values = loadmat(mp, variable_names=["val"])["val"]
        flags = physical_conditions(meta, values, mp.name)
        short = values.shape == (12, meta["samples"]) and meta["samples"] < 10 * meta["fs"]
        fatal = set(flags) - {"flat_lead", "wrong_length"}
        if "wrong_length" in flags and not short:
            fatal.add("wrong_length")
        if not fatal and not short:
            wave = (values.astype(np.float64) - np.asarray(meta["baseline"])[:, None]) / np.asarray(
                meta["gain"]
            )[:, None]
            wave *= np.asarray(meta["factors_to_mV"])[:, None]
            to_100hz_first10(wave[meta["order"]], meta["fs"])
        return dict(
            flags=flags,
            eligible=not fatal and not short,
            short=bool(short),
            samples=meta["samples"],
            fs=meta["fs"],
            fatal=sorted(fatal),
        )
    except (OSError, ValueError, KeyError, PermissionError, TypeError):
        return dict(flags=["read_error"], eligible=False, short=False)


def retain_physical_cohort(record_ids, groups, audit):
    """Amendment-2 repair: enforce existing physical predicates uniformly.

    Exclude verified short records or a missing canonical MAT combined with a
    header path mismatch. Isolated missing files, unexplained mismatches and
    malformed/nonfinite inputs still stop. Flat leads are retained, as before.
    Preserve original row order and whole known groups.
    Returned IDs are a proposal only; this function grants no execution authority.
    """
    if len(record_ids) != len(groups) or len(set(record_ids)) != len(record_ids):
        raise ValueError("Invalid record/group roster")
    if set(audit) != set(record_ids):
        raise ValueError("Audit must cover exactly the frozen roster")
    decisions = {}
    for rid in record_ids:
        row = audit[rid]
        if row.get("eligible"):
            if set(row["flags"]) - {"flat_lead"}:
                raise PermissionError("Inconsistent eligible audit row")
            decisions[rid] = True
        elif row.get("short") and set(row["flags"]) <= {"wrong_length", "flat_lead"}:
            decisions[rid] = False
        elif set(row["flags"]) == {"missing_file", "path_mismatch"}:
            decisions[rid] = False
        else:
            raise PermissionError("Unresolved physical failure; no new exclusion rule")
    group_decisions = {}
    for rid, group in zip(record_ids, groups, strict=True):
        if group in group_decisions and group_decisions[group] != decisions[rid]:
            raise PermissionError("Physical exclusion would split a known duplicate group")
        group_decisions[group] = decisions[rid]
    return [rid for rid in record_ids if decisions[rid]]
