"""Invented physical references; fixed author rule, no empirical labels."""

import numpy as np
import pytest

from dmvmat_ecg.phase7.code_signals import convert
from dmvmat_ecg.phase7.units import STORED_PER_MV, STORED_TO_MV, evaluate
from dmvmat_ecg.phase7.units_reuse import same_recipe


def waves():
    t = np.arange(4096) / 400
    return np.stack([np.sin(2 * np.pi * (j + 1) * t) * np.hanning(4096) for j in range(12)], axis=1)


def test_fixed_scale_and_all_leads_pass_without_fitted_gain_or_lag():
    x = waves()
    assert STORED_PER_MV == 2 * 4000 / 4096 == 1.953125
    assert STORED_TO_MV == 1024 / 2000
    result = evaluate(x * STORED_PER_MV, x)
    assert result["passed"] and len(result["leads"]) == 12
    assert all(r["best_lag_samples"] == 0 for r in result["leads"])
    assert max(r["rms_residual_percent"] for r in result["leads"]) < 1e-10
    assert result["lag_or_gain_fitted_for_acceptance"] is False


def test_amplitude_failure_cannot_be_fitted_away():
    x = waves()
    result = evaluate(x * STORED_PER_MV * 1.1, x)
    assert not result["passed"]
    assert all(r["pearson"] >= 0.99 for r in result["leads"])
    assert all(r["rms_residual_percent"] > 5 for r in result["leads"])


def test_two_sample_lag_fails_without_aligning_reference():
    t = np.arange(4096) / 400
    x = np.tile((np.sin(2 * np.pi * t) * np.hanning(4096))[:, None], (1, 12))
    result = evaluate(np.roll(x, 2, axis=0) * STORED_PER_MV, x)
    assert all(r["pearson"] > 0.99 and r["rms_residual_percent"] < 5 for r in result["leads"])
    assert not result["passed"] and all(abs(r["best_lag_samples"]) == 2 for r in result["leads"])


def test_flat_reference_is_undefined_not_automatic_acceptance():
    x = waves()
    x[:, 0] = 0
    result = evaluate(x * STORED_PER_MV, x)
    assert not result["passed"] and result["leads"][0]["pearson"] is None


def test_new_conversion_is_exact_and_old_factor_refused():
    x = np.zeros((4096, 12), np.float64)
    x[48:4048] = STORED_PER_MV
    out, audit = convert(x)
    assert audit["eligible"] and out.shape == (12, 1000)
    np.testing.assert_allclose(out, 1, atol=1e-7)
    with pytest.raises(ValueError, match="1024/2000"):
        convert(x, stored_to_mv=0.5)


def test_reuse_does_not_allow_changed_native_inputs_or_fit_settings():
    old = dict(code={"old": "a"}, source_sha256="source", target_binding="pool", budget=128)
    new = dict(old, code={"amended": "b"})
    assert same_recipe(old, new)
    assert not same_recipe(old, dict(new, budget=64))
    assert not same_recipe(old, dict(new, source_sha256="different"))
    assert not same_recipe(old, dict(new, target_binding="changed"))
