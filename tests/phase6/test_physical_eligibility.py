"""Invented signals only; no clinical paths or outcome access."""

import io

import numpy as np
import pytest
from scipy.io import savemat

from dmvmat_ecg.phase3b_eval.signals import prefix_only
from dmvmat_ecg.phase6.physical_eligibility import (
    audit_record,
    physical_conditions,
    retain_physical_cohort,
)


def metadata(samples=1000, fs=100, name="record.mat"):
    return dict(samples=samples, fs=fs, signal_file=name)


def row(eligible=True, short=False, flags=()):
    return dict(eligible=eligible, short=short, flags=list(flags))


def test_exact_ten_seconds_and_longer_are_valid():
    for fs in (100, 250, 500):
        for seconds in (10, 12):
            values = np.tile(np.arange(fs * seconds), (12, 1))
            assert physical_conditions(metadata(len(values[0]), fs), values, "record.mat") == []


def test_one_sample_short_is_not_rounded_or_padded():
    values = np.tile(np.arange(4999), (12, 1))
    assert physical_conditions(metadata(4999, 500), values, "record.mat") == ["wrong_length"]


@pytest.mark.parametrize("fs", [0, -1, 100.5, float("nan"), float("inf")])
def test_invalid_frequency(fs):
    assert "wrong_fs" in physical_conditions(metadata(fs=fs), np.ones((12, 1000)), "record.mat")


def test_path_shape_nonfinite_and_flat_are_distinct():
    x = np.tile(np.arange(1000, dtype=float), (12, 1))
    assert physical_conditions(metadata(), x, "other.mat") == ["path_mismatch"]
    assert "wrong_length" in physical_conditions(metadata(), x[:, :-1], "record.mat")
    for value in (float("nan"), float("inf")):
        y = x.copy()
        y[0, 0] = value
        assert physical_conditions(metadata(), y, "record.mat") == ["nan_inf"]
    x[0] = 0
    assert physical_conditions(metadata(), x, "record.mat") == ["flat_lead"]


def test_uniform_filter_preserves_order_and_does_not_exclude_flat():
    records = ["b", "a", "c"]
    audit = {"a": row(False, True, ["wrong_length"]), "b": row(), "c": row(flags=["flat_lead"])}
    assert retain_physical_cohort(records, records, audit) == ["b", "c"]


@pytest.mark.parametrize(
    "flag",
    ["missing_file", "path_mismatch", "wrong_fs", "nan_inf", "read_error", "other", "wrong_length"],
)
def test_unresolved_failures_stop_instead_of_silent_exclusion(flag):
    with pytest.raises(PermissionError):
        retain_physical_cohort(["a"], ["a"], {"a": row(False, False, [flag])})


def test_known_duplicate_group_must_not_split():
    audit = {"a": row(), "b": row(False, True, ["wrong_length"])}
    with pytest.raises(PermissionError, match="duplicate group"):
        retain_physical_cohort(["a", "b"], ["same", "same"], audit)


def test_missing_canonical_mat_and_mismatch_excluded_for_every_arm():
    audit = {"a": row(), "b": row(False, False, ["missing_file", "path_mismatch"])}
    for _ in range(4):  # same ordered cohort for all four registered methods
        assert retain_physical_cohort(["a", "b"], ["a", "b"], audit) == ["a"]


def test_existing_alias_is_not_substituted_or_read(tmp_path):
    from dmvmat_ecg.phase3.signals import LEADS

    (tmp_path / "record.hea").write_text(
        "record 12 100 1000\n"
        + "".join(f"alias.mat 16 1000/mV 16 0 0 0 0 {lead}\n" for lead in LEADS)
        + "#DO_NOT_READ\n"
    )
    (tmp_path / "alias.mat").write_bytes(b"not a MAT; must not be opened")
    result = audit_record(tmp_path, "record", tmp_path / "redacted" / "record.hea")
    assert result["flags"] == ["missing_file", "path_mismatch"]
    assert not result["eligible"]


def test_complete_roster_required():
    with pytest.raises(ValueError):
        retain_physical_cohort(["a", "b"], ["a", "b"], {"a": row()})


def test_prefix_never_reads_comment_line():
    class Sentinel(io.BytesIO):
        def readline(self, *args):
            if self.tell() >= len(prefix):
                raise AssertionError("Beyond physical prefix")
            return super().readline(*args)

    prefix = b"record 12 100 1000\n" + b"record.mat 16 1000/mV 16 0 0 0 0 I\n" * 12
    assert prefix_only(Sentinel(prefix + b"#DO_NOT_READ\n")) == prefix


@pytest.mark.parametrize("samples,eligible", [(999, False), (1000, True)])
def test_real_reader_on_invented_header_and_mat(tmp_path, samples, eligible):
    from dmvmat_ecg.phase3.signals import LEADS

    hp = tmp_path / "record.hea"
    hp.write_text(
        f"record 12 100 {samples}\n"
        + "".join(f"record.mat 16 1000/mV 16 0 0 0 0 {lead}\n" for lead in LEADS)
        + "#DO_NOT_READ\n"
    )
    savemat(tmp_path / "record.mat", {"val": np.tile(np.arange(samples), (12, 1))})
    result = audit_record(tmp_path, "record", tmp_path / "redacted" / "record.hea")
    assert result["eligible"] == eligible
    assert result["short"] == (not eligible)
    assert b"#" not in (tmp_path / "redacted" / "record.hea").read_bytes()


def test_reader_rejects_missing_and_unsafe_paths(tmp_path):
    assert audit_record(tmp_path, "missing", tmp_path / "r.hea")["flags"] == ["missing_file"]
    with pytest.raises(PermissionError):
        audit_record(tmp_path, "../outside", tmp_path / "r.hea")
