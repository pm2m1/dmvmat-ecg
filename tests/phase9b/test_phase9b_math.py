import numpy as np
import pytest

from dmvmat_ecg.phase9b.lead_math import (
    TERRITORIES,
    complete_windows,
    delete_leads,
    directional_interval,
    expectation_vectors,
    lead_shares,
    patient_values,
    territory_shares,
)


def test_territories_partition_all_twelve_leads():
    assert sorted(i for ix in TERRITORIES.values() for i in ix) == list(range(12))
    shares = np.ones((2, 12)) / 12
    actual = territory_shares(shares)
    np.testing.assert_allclose(actual, np.broadcast_to(np.array([3, 2, 2, 2, 2, 1]) / 12, (2, 6)))
    np.testing.assert_allclose(actual.sum(-1), 1)


def test_amplitude_adjustment_removes_proportional_signal_mass():
    amplitude = np.arange(1, 13, dtype=float)
    raw, adjusted = lead_shares(amplitude[None] * 3, amplitude)
    np.testing.assert_allclose(raw.sum(-1), 1)
    np.testing.assert_allclose(adjusted, np.ones((1, 12)) / 12)


def test_zero_denominators_are_not_replaced_with_fabricated_zero_shares():
    raw, adjusted = lead_shares(np.zeros((1, 12)), np.ones(12))
    assert np.isnan(raw).all() and np.isnan(adjusted).all()
    _, adjusted = lead_shares(np.ones((1, 12)), np.r_[0, np.ones(11)])
    assert np.isnan(adjusted).all()
    raw, adjusted = lead_shares(np.r_[0, np.ones(11)], np.r_[0, np.ones(11)])
    assert adjusted[0] == 0 and np.isclose(adjusted.sum(), 1)
    assert raw[0] == 0


def test_seed_record_patient_hierarchy_is_equal_patient_not_equal_ecg():
    values = np.array([[[1.0], [3.0], [10.0]], [[3.0], [5.0], [np.nan]]])
    np.testing.assert_allclose(patient_values(values, np.array([1, 1, 2]))[:, 0], [3, 10])


def test_deletion_preserves_input_and_matches_two_leads():
    wave = np.arange(2 * 12 * 10, dtype=float).reshape(2, 12, 10) + 1
    before = wave.copy()
    changed = delete_leads(wave, np.array([[1, 5], [6, 7]]))
    np.testing.assert_array_equal(wave, before)
    assert (changed[0, [1, 5]] == 0).all() and (changed[1, [6, 7]] == 0).all()
    np.testing.assert_array_equal(changed[0, [0, 2, 3]], before[0, [0, 2, 3]])
    with pytest.raises(ValueError):
        delete_leads(wave, np.array([[1, 1], [6, 7]]))


def test_complete_beat_windows_do_not_pad_record_edges():
    windows = complete_windows([0, 24, 25, 954, 955, 999])
    assert windows.shape == (2, 71)
    assert windows[0, 0] == 0 and windows[-1, -1] == 999


def test_fixed_directional_contrasts():
    x = np.zeros((1, 12))
    x[0, [1, 2, 5]] = 1 / 3
    np.testing.assert_allclose(
        expectation_vectors(x, "IMI_only")["inferior_minus_largest_other"], 1
    )
    x[:] = 0
    x[0, [6, 7, 8, 9]] = 0.25
    np.testing.assert_allclose(
        expectation_vectors(x, "AMI_ASMI_only")["septal_anterior_minus_largest_other"], 1
    )
    assert set(expectation_vectors(x, "HYP")) == {
        "septal_minus_uniform",
        "low_lateral_minus_uniform",
    }


def test_highest_territory_is_a_cohort_mean_not_mean_of_patient_winners():
    # Both mean contrasts are zero; averaging the row minima would incorrectly give -1.
    result = directional_interval(np.array([[1.0, -1.0], [-1.0, 1.0]]))
    assert result["value"] == 0


def test_phase9b_guard_rejects_locked_inputs_and_original_array_writes():
    import os

    from dmvmat_ecg.phase9b.inputs import ORIGINAL, ROOT, Scope

    scope = Scope()
    for p in (ROOT / "private/cache/test_meta.npz", ROOT / "data/locked_test.npy"):
        with pytest.raises(PermissionError):
            scope.check("open", (str(p), "r", os.O_RDONLY))
    p = ORIGINAL / "M5_101/batch_000000.npz"
    scope.exact.add(p)
    scope.check("open", (str(p), "r", os.O_RDONLY))
    with pytest.raises(PermissionError):
        scope.check("open", (str(p), "w", os.O_WRONLY))
