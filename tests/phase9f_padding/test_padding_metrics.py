"""Invented edge values only; no dataset access."""

import numpy as np
import pytest

from dmvmat_ecg.phase9f_padding.metrics import model_metrics, raw_metrics, storage_prefix


def interior():
    return np.tile(np.arange(4096, dtype=np.float32)[:, None] / 100, (1, 12)) + 2


def test_original_exact_zero_layout_stays_short():
    x = interior()
    x[:648] = 0
    x[-648:] = 0
    r = raw_metrics(x)
    assert r["legacy_native"] == 2800 and not r["legacy_eligible"]
    assert r["native_zero"] == 2800 and r["native_constant"] == 2800


def test_nonzero_constant_margins_bypass_old_exact_zero_check():
    x = interior()
    x[:648] = np.arange(12, dtype=np.float32) / 100 + 0.1
    x[-648:] = np.arange(12, dtype=np.float32) / 100 + 0.2
    r = raw_metrics(x)
    assert r["legacy_eligible"] and r["legacy_native"] == 4096
    assert r["nonzero_left"] == 648 and r["nonzero_right"] == 648
    assert r["native_constant"] == 2800


def test_centered_4000_shortcut_can_accept_short_exact_zero_interval():
    x = interior()
    x[:581] = 0
    x[-581:] = 0
    r = raw_metrics(x)
    assert r["zero_left"] == 581 and r["zero_right"] == 581
    assert r["native_zero"] == 2934
    assert r["legacy_native"] == 4000 and r["legacy_eligible"]


def test_one_float32_step_means_range_not_two_sided_tolerance():
    x = np.ones((4096, 12), np.float32)
    x[100:] = np.nextafter(np.float32(1), np.float32(2))
    assert storage_prefix(x) == 4096
    x[200:] = np.nextafter(x[200:], np.float32(2))
    assert storage_prefix(x) == 200


def test_reference_step_sensitivity_is_explicit_and_not_exact_padding():
    x = interior()
    x[:600] = np.linspace(0.00001, 0.00002, 600, dtype=np.float32)[:, None]
    x[-600:] = np.linspace(0.00001, 0.00002, 600, dtype=np.float32)[:, None]
    r = raw_metrics(x, [0.0076171875, 0.009765625])
    assert r["legacy_eligible"] and r["zero_left"] == 0 and r["nonzero_left"] == 0
    assert r["native_nominal_low"] == 2896
    assert r["native_nominal_high"] == 2896


def test_joint_edges_require_all_leads_and_internal_is_separate():
    x = np.tile(np.arange(1000, dtype=np.float32), (12, 1)) + 1
    x[0, :100] = 2
    assert not model_metrics(x)["joint_edge"]
    x[:, :100] = 2
    x[:, 300:360] = np.arange(12)[:, None]
    r = model_metrics(x)
    assert r["joint_left"] == 100 and r["joint_edge"] and r["joint_internal"]
    assert r["any_lead_internal"]


def test_overlapping_whole_trace_margins_and_nonfinite_status():
    r = raw_metrics(np.ones((4096, 12), np.float32))
    assert r["native_constant"] == 0 and r["native_ulp"] == 0
    assert r["legacy_eligible"]
    r = raw_metrics(np.zeros((4096, 12), np.float32))
    assert r["native_zero"] == 0 and not r["legacy_eligible"]
    assert not raw_metrics(np.full((4096, 12), np.nan, np.float32))["finite"]
    with pytest.raises(ValueError):
        raw_metrics(np.zeros((1000, 12), np.float32))
