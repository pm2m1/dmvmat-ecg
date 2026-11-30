"""Invented physical waves: streaming statistics and identity signal matching."""

import numpy as np

from dmvmat_ecg.phase7.decomposition import match_signals, signal_statistics
from dmvmat_ecg.phase7.label_signal import keys, streaming_statistics


def test_streaming_matches_whole_array_moments_and_welch():
    x = np.random.default_rng(78).normal(0, 0.2, (17, 12, 1000)).astype(np.float32)
    expected = signal_statistics(x.astype(np.float64))
    actual = streaming_statistics(x, len(x), chunk=4)
    for k in expected:
        np.testing.assert_allclose(actual[k], expected[k], rtol=1e-12, atol=1e-12)
    transformed = match_signals(x, actual, actual)
    assert transformed.shape == x.shape and np.isfinite(transformed).all()
    np.testing.assert_allclose(transformed.mean((0, 2)), actual["mean"], atol=1e-7)
    np.testing.assert_allclose(transformed.std((0, 2)), actual["std"], rtol=1e-5)


def test_case_mix_unknowns_are_explicit_not_imputed():
    y = np.array([[0.0, 1.0], [1.0, np.nan]])
    assert keys(y) == ["0/1", "1/unknown"]
    a = [dict(age=50, sex="M"), dict(age=None, sex=None)]
    assert keys(y, a) == ["0/1/40-59/M", "1/unknown/unknown/unknown"]
