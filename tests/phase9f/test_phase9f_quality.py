"""Invented signals/outcomes only; never clinical files."""

import os

import numpy as np
import pytest

from dmvmat_ecg.phase9f.inputs import OLD, ROOT, Scope
from dmvmat_ecg.phase9f.quality import (
    horizon_groups,
    interpretation,
    lead_features,
    record_features,
)


def test_exact_flat_threshold_and_no_tolerance():
    x = np.arange(1000, dtype=np.float32) + 10
    x[:49] = 0
    assert not lead_features(x)["flagged"]
    x[:50] = 0
    r = lead_features(x)
    assert r == dict(flagged=True, longest=50, start=True, end=False, internal=False, runs=1)
    tiny_ramp = np.arange(1000, dtype=np.float32) * 1e-7 + 0.001
    assert not lead_features(tiny_ramp)["flagged"]


def test_nonzero_constant_and_multiple_edge_internal_runs_count_lead_once():
    wave = np.tile(np.arange(1000, dtype=np.float32) + 100, (12, 1))
    wave[0, :50] = -2
    wave[0, 200:260] = 3
    wave[0, -50:] = 5
    r = record_features(wave)
    assert r["flagged"].sum() == 1
    assert r["start"][0] and r["end"][0] and r["internal"][0]
    assert r["longest"][0] == 60 and r["runs"][0] == 3
    z = lead_features(np.zeros(1000))
    assert z["longest"] == 1000 and z["start"] and z["end"] and not z["internal"]
    with pytest.raises(ValueError):
        lead_features(np.full(1000, np.nan))


def test_three_year_groups_keep_later_deaths_and_exclude_early_censoring():
    died, alive, unknown = horizon_groups(np.array([1, 1, 0, 0, 1]), np.array([2, 4, 2, 3, 3]))
    assert np.array_equal(died, [1, 0, 0, 0, 1])
    assert np.array_equal(alive, [0, 1, 0, 1, 0])
    assert np.array_equal(unknown, [0, 0, 1, 0, 0])


def test_fixed_rule_boundaries_and_validation_scope():
    assert interpretation(0.1, 0.5, 0.2) == "no evidence of shortcut"
    assert interpretation(0.11, 0.5, 0.5) == "no evidence of shortcut"
    assert interpretation(0.11, 0.5, 0.2) == "possible recording-quality shortcut"
    assert interpretation(np.nan, 0.5, 0.2) == "rule not evaluable"
    scope = Scope()
    with pytest.raises(PermissionError):
        scope.check("open", (str(ROOT / "private/locked_test.npy"), "r", 0))
    with pytest.raises(PermissionError):
        scope.check("open", (str(OLD / "SAMPLING.json"), "w", os.O_WRONLY))
    with pytest.raises(PermissionError):
        scope.check("socket.connect", ())
