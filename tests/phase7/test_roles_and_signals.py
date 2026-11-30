"""Invented CODE fixtures; no clinical source, private cache or locked records."""

import h5py
import numpy as np
import pytest

from dmvmat_ecg.phase7.code_signals import GuardedHDF, convert, unpad
from dmvmat_ecg.phase7.csv_projection import pool_label, project
from dmvmat_ecg.phase7.patients import RowGuard, assign, pool_roles
from dmvmat_ecg.phase7.units import STORED_PER_MV


def allocation():
    return dict(exams=dict(ssl=["1"], pool=["2"], test=["3"]))


def csv_fixture(path):
    path.write_bytes(
        b"exam_id,patient_id,trace_file,1dAVb,RBBB,LBBB,age,is_male,death,timey\n"
        b"1,p1,exams_part0.hdf5,\xff,\xff,\xff,\xff,\xff,\xff,\xff\n"
        b"2,p2,exams_part0.hdf5,False,True,False,60,True,\xff,\xff\n"
        b"3,p3,exams_part0.hdf5,\xff,\xff,\xff,\xff,\xff,\xff,\xff\n"
    )


def test_identity_projection_never_decodes_diagnoses_or_reserved_cells(tmp_path):
    p = tmp_path / "exams.csv"
    csv_fixture(p)
    rows = list(project(p))
    assert len(rows) == 3 and all(set(r) == {"exam_id", "patient_id", "trace_file"} for r in rows)


def test_only_pool_labels_decoded_and_st_not_used(tmp_path):
    p = tmp_path / "exams.csv"
    csv_fixture(p)
    rows = list(project(p, pool_ids=["2"], guard=RowGuard(allocation())))
    assert len(rows) == 1 and pool_label(rows[0]) == 1
    assert "death" not in rows[0] and "timey" not in rows[0]


@pytest.mark.parametrize("ids", [["1"], ["3"], ["1", "2"], ["unknown"]])
def test_label_guard_precedes_even_opening_file(tmp_path, ids):
    with pytest.raises(PermissionError):
        list(project(tmp_path / "nonexistent.csv", pool_ids=ids, guard=RowGuard(allocation())))


def test_pool_projection_requires_explicit_guard(tmp_path):
    with pytest.raises(PermissionError):
        list(project(tmp_path / "none.csv", pool_ids=["2"]))


def test_unknown_diagnosis_is_not_negative():
    with pytest.raises(ValueError):
        pool_label(dict(zip(("1dAVb", "RBBB", "LBBB"), ("", "False", "False"))))


def test_patient_allocation_uses_no_label_and_keeps_every_repeat_together():
    rows = [dict(exam_id=str(i), patient_id=str(i // 3), trace_file="part") for i in range(300)]
    a = assign(rows)
    b = assign([dict(r, arbitrary_label=i % 2) for i, r in enumerate(rows)])
    assert a == b and a == assign(rows)
    assert {k: len(v) for k, v in a["patients"].items()} == dict(ssl=70, pool=10, test=20)
    for x in ("ssl", "pool", "test"):
        for y in ("ssl", "pool", "test"):
            if x != y:
                assert not set(a["patients"][x]) & set(a["patients"][y])


def test_patient_disjoint_ab_and_all_nested_draws():
    rows = [dict(exam_id=str(i), patient_id=str(i // 2)) for i in range(6000)]
    roles = pool_roles(rows)
    ep = roles["episodes"]
    by_id = {r["exam_id"]: r["patient_id"] for r in rows}
    used = {by_id[x] for v in ep.values() for role in ("F", "G") for x in v[role]}
    aa = {by_id[r] for r in roles["split"]["A"]}
    bb = {by_id[r] for r in roles["split"]["B"]}
    assert len(aa) == len(bb) == 500 and not aa & bb and not used & (aa | bb)
    for draw in (16101, 16102, 16103):
        sets = []
        for b in (64, 128, 256):
            e = ep[f"{draw}/B{b}"]
            assert len(e["F"]) + len(e["G"]) == b
            sets.append(set(e["F"] + e["G"]))
        assert sets[0] < sets[1] < sets[2]


@pytest.mark.parametrize("length", [2800, 4000])
def test_zero_padding_never_supplies_missing_seconds(length):
    values = np.zeros((4096, 12))
    pad = (4096 - length) // 2
    values[pad : pad + length] = np.random.default_rng(1).normal(size=(length, 12))
    _, found = unpad(values)
    assert found == length
    wave, audit = convert(values)
    if length == 2800:
        assert wave is None and not audit["eligible"]
    else:
        assert wave.shape == (12, 1000) and audit["eligible"]


def test_flat_individual_lead_retained_and_physical_scale_exact():
    v = np.zeros((4096, 12))
    v[48:4048] = STORED_PER_MV
    v[:, 0] = 0.0
    wave, audit = convert(v)
    assert audit["eligible"] and audit["flat_lead"]
    np.testing.assert_allclose(wave[1:], 1.0)
    assert np.all(wave[0] == 0.0)


@pytest.mark.parametrize("problem", ["allzero", "nan", "shape"])
def test_physical_invalids_fail_closed(problem):
    v = np.zeros((4096, 12))
    if problem == "nan":
        v[100, 0] = np.nan
    elif problem == "shape":
        v = v[:4000]
    with pytest.raises(ValueError):
        convert(v)


@pytest.mark.parametrize("names", [("tracings", "exam_id"), ("signal", "id_exam")])
def test_actual_hdf_names_inspected_with_guarded_rows(tmp_path, names):
    p = tmp_path / "invented.hdf5"
    v = np.zeros((3, 4096, 12), np.float32)
    v[0, 48:4048] = 1
    v[1, 48:4048] = 2
    v[2] = np.nan
    with h5py.File(p, "w") as f:
        f.create_dataset(names[0], data=v)
        f.create_dataset(names[1], data=[1, 2, 3])
    reader = GuardedHDF(p, RowGuard(allocation()), {"1": 0, "2": 1, "3": 2})
    assert set(reader.keys) == set(names)
    assert np.isfinite(reader.read(["1"], "ssl")).all()
    with pytest.raises(PermissionError):
        reader.read(["3"], "ssl")
    with pytest.raises(PermissionError):
        reader.read(["3"], "test")
    reader.index["1"] = 2
    with pytest.raises(PermissionError, match="identity"):
        reader.read(["1"], "ssl")


def test_no_arbitrary_hdf_dataset_guessed_as_identity(tmp_path):
    p = tmp_path / "invented.hdf5"
    with h5py.File(p, "w") as f:
        f.create_dataset("tracings", shape=(3, 4096, 12))
        f.create_dataset("unreviewed_labels", data=[1, 2, 3])
    with pytest.raises(ValueError):
        GuardedHDF(p, RowGuard(allocation()), {})


def test_unassigned_zero_storage_row_never_enters_exam_index():
    from dmvmat_ecg.phase7.code_signals import index_exam_ids

    index, n = index_exam_ids(np.array([0, 15, 27]), {"15", "27"})
    assert index == {"15": 1, "27": 2} and n == 1
    with pytest.raises(PermissionError):
        index_exam_ids(np.array([0, 15, 15]), {"15", "27"})
    with pytest.raises(PermissionError):
        index_exam_ids(np.array([0, 15, 99]), {"15", "27"})


def test_development_scope_has_no_locked_test_capability():
    from dmvmat_ecg.phase7.contract import ROOT
    from dmvmat_ecg.phase7.scope import Scope

    scope = Scope()
    for name in (
        "private/cache/test_meta.npz",
        "private/cache/test_x.npy",
        "private/phase6_confirm_run/predictions/x.npy",
        "private/phase6_amendment2_continuation_v2/ANALYSIS.json",
        "private/phase5_confirm_run/outcomes.npy",
    ):
        with pytest.raises(PermissionError):
            scope.check("open", (str(ROOT / name), "r", 0))
    scope.check("open", (str(ROOT / "private/cache/validation_meta.npz"), "r", 0))


def test_unpadded_and_asymmetric_zero_margins_use_observed_duration():
    values = np.ones((4096, 12))
    wave, audit = convert(values)
    assert wave.shape == (12, 1000) and audit["eligible"]
    values[:100] = 0
    wave, audit = convert(values)
    assert wave is None and audit["samples"] == 3996
    values[:100] = 1
    values[:50] = 0
    wave, audit = convert(values)
    assert wave.shape == (12, 1000) and audit["samples"] == 4046
