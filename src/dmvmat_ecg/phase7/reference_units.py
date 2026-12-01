"""Publisher raw/HDF physical calibration, only for allowed CODE-role records."""

import argparse
import json
import math
import os
import zipfile

import numpy as np
import wfdb
from scipy.signal import resample_poly

from dmvmat_ecg.phase3.signals import LEADS, unit_factor
from dmvmat_ecg.phase4.safety import new_json, sha

from .code_signals import GuardedHDF, index_exam_ids
from .contract import CODE, RAW, ROOT
from .patients import RowGuard
from .units import COMPARISON_NAME, RULE, STORED_PER_MV, STORED_TO_MV, accepts, evaluate

REFERENCE_IDS = ("2905463", "2834", "286512")


def seal_calibration():
    """Require all three predeclared publisher references, never cherry-pick."""
    assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
    guard = RowGuard(assignment)
    evidence = {}
    for rid in REFERENCE_IDS:
        folder = CODE / "publisher_references" / rid
        reference = json.loads((folder / "PHYSICAL_REFERENCE.json").read_text())
        guard.check([rid], reference["role"])
        comparison = folder / COMPARISON_NAME
        r = json.loads(comparison.read_text())
        if (
            not accepts(r)
            or r["reference_sha256"] != sha(folder / "expected_physical_mv.npy")
            or r["original_failed_comparison_sha256"] != sha(folder / "CALIBRATION_COMPARISON.json")
        ):
            raise PermissionError("Publisher physical reference failed; no training")
        evidence[rid] = sha(comparison)
    new_json(
        CODE / "PHYSICAL_SCALE_CONFIRMED.json",
        dict(
            passed=True,
            stored_to_mv=STORED_TO_MV,
            acceptance_rule=RULE,
            expected_stored_per_mv=STORED_PER_MV,
            references=evidence,
            test_records_read=0,
            labels_read=False,
            method="author-adopted units amendment; all36 leads pass fixed physical criteria",
            amendment_sha256=sha(ROOT / "docs/phase7/UNITS_AMENDMENT.md"),
        ),
    )
    print("CODE_PHYSICAL_SCALE_CONFIRMED", flush=True)


def prepare_reference(exam_id):
    os.umask(0o077)
    allocation = json.loads((CODE / "ASSIGNMENT.json").read_text())
    guard = RowGuard(allocation)
    role = next((k for k in ("ssl", "pool") if exam_id in guard.allowed[k]), None)
    if role is None:
        raise PermissionError("No locked-test or unassigned reference access")
    guard.check([exam_id], role)
    rows = [r for r in allocation["rows"] if r["exam_id"] == exam_id]
    if len(rows) != 1:
        raise ValueError("Ambiguous identity")
    folder = CODE / "publisher_references" / exam_id
    folder.mkdir(parents=True, mode=0o700)
    stem = "TNMG" + exam_id + "_N1"
    with zipfile.ZipFile(RAW / "publisher_reference_examples.zip") as z:
        wanted = {
            suffix: [name for name in z.namelist() if name.split("/")[-1] == stem + suffix]
            for suffix in (".hea", ".dat")
        }
        if any(len(names) != 1 for names in wanted.values()):
            raise ValueError("Reference not uniquely supplied by publisher")
        with z.open(wanted[".hea"][0]) as f:
            first = f.readline()
            fields = first.split()
            n = int(fields[1])
            if n not in (8, 12):
                raise ValueError("Unexpected reference physical geometry")
            prefix = [first]
            for _ in range(n):
                line = f.readline()
                if not line or line.startswith(b"#"):
                    raise ValueError("Malformed reference prefix")
                prefix.append(line)
        with (folder / (stem + ".hea")).open("xb") as f:
            f.write(b"".join(prefix))
        with z.open(wanted[".dat"][0]) as source, (folder / (stem + ".dat")).open("xb") as f:
            for chunk in iter(lambda: source.read(1024**2), b""):
                f.write(chunk)
    # WFDB can only see the sanitized physical prefix, not original comments.
    record = wfdb.rdrecord(str(folder / stem))
    wave = record.p_signal.T * np.asarray([unit_factor(u) for u in record.units])[:, None]
    names = [
        {"DI": "I", "DII": "II", "DIII": "III"}.get(n.upper(), n.upper()) for n in record.sig_name
    ]
    fs = int(record.fs)
    g = math.gcd(fs, 400)
    wave = resample_poly(wave, 400 // g, fs // g, axis=-1) if fs != 400 else wave
    leads = {n: v for n, v in zip(names, wave, strict=True)}
    leads["III"] = leads["II"] - leads["I"]
    leads["AVR"] = -(leads["I"] + leads["II"]) / 2
    leads["AVL"] = (leads["I"] - leads["III"]) / 2
    leads["AVF"] = (leads["II"] + leads["III"]) / 2
    physical = np.stack([leads[k] for k in LEADS])
    length = physical.shape[1]
    if length < 4096:
        result = np.zeros((12, 4096))
        pad = (4096 - length) // 2
        result[:, pad : pad + length] = physical
    else:
        extra = (length - 4096) // 2
        result = physical[:, extra : extra + 4096]
    with (folder / "expected_physical_mv.npy").open("xb") as f:
        np.save(f, result.T, allow_pickle=False)
    new_json(
        folder / "PHYSICAL_REFERENCE.json",
        dict(
            role=role,
            trace_file=rows[0]["trace_file"],
            physical_units="mV",
            source_sampling_rate=fs,
            source_leads=n,
            source_samples=record.sig_len,
            source_prefix_sha256=sha(folder / (stem + ".hea")),
            source_signal_sha256=sha(folder / (stem + ".dat")),
            expected_mv_sha256=sha(folder / "expected_physical_mv.npy"),
            source_diagnosis_or_mortality_read=False,
        ),
    )
    print("PERMITTED_PUBLISHER_PHYSICAL_REFERENCE_PREPARED; no diagnosis fields", flush=True)


def compare(exam_id):
    a = json.loads((CODE / "ASSIGNMENT.json").read_text())
    guard = RowGuard(a)
    folder = CODE / "publisher_references" / exam_id
    r = json.loads((folder / "PHYSICAL_REFERENCE.json").read_text())
    guard.check([exam_id], r["role"])
    path = RAW / r["trace_file"]
    reader = GuardedHDF(path, guard, {})
    expected = {row["exam_id"] for row in a["rows"] if row["trace_file"] == path.name}
    import h5py

    with h5py.File(path, "r") as f:
        reader.index, _ = index_exam_ids(f[reader.id_key][:], expected)
    actual = reader.read([exam_id], r["role"])[0]
    mv = np.load(folder / "expected_physical_mv.npy", allow_pickle=False)
    if sha(folder / "expected_physical_mv.npy") != r["expected_mv_sha256"]:
        raise PermissionError("Frozen physical reference changed")
    result = evaluate(actual, mv)
    new_json(
        folder / COMPARISON_NAME,
        dict(
            **result,
            original_failed_comparison_sha256=sha(folder / "CALIBRATION_COMPARISON.json"),
            reference_sha256=sha(folder / "expected_physical_mv.npy"),
            labels_read=False,
            test_records_read=0,
        ),
    )
    print(
        "PUBLISHER_PHYSICAL_SCALE_COMPARISON",
        result["passed"],
        "gain_mean",
        result["gain_summary"]["mean"],
        flush=True,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("prepare", "compare", "seal"))
    p.add_argument("--exam-id")
    a = p.parse_args()
    if a.stage == "seal":
        if a.exam_id:
            p.error("Seal uses the complete fixed reference roster, not a selected exam")
        seal_calibration()
        return
    if a.exam_id not in REFERENCE_IDS:
        p.error("Only the three predeclared allowed-role references")
    (prepare_reference if a.stage == "prepare" else compare)(a.exam_id)


if __name__ == "__main__":
    main()
