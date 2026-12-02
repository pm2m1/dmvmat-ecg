"""Patient-bootstrap arithmetic, identifiable OLS and exact concordance checks."""

import numpy as np
import pytest

from dmvmat_ecg.phase9f.statistics import adjusted_effect, prevalence


def test_descriptive_ols_recovers_unstandardised_flag_effect():
    rng = np.random.default_rng(2)
    n = 100
    flag, sex = rng.integers(0, 2, (2, n))
    age = rng.uniform(20, 80, n)
    risk = np.stack([0.2 * flag + 0.01 * age + 0.3 * sex + i for i in range(3)])
    w = rng.multinomial(n, np.full(n, 1 / n), size=1000).astype(float)
    point, boot, used = adjusted_effect(flag, age, sex, risk, w)
    assert used == n and np.allclose(point, 0.2) and np.allclose(boot, 0.2)
    point, boot, _ = adjusted_effect(np.ones(n), age, sex, risk, w)
    assert np.isnan(point).all() and np.isnan(boot).all()


def test_prevalence_denominators_and_undefined_groups():
    flag = np.array([1, 0, 1, 0], bool)
    group = np.array([1, 1, 0, 0], bool)
    weights = np.tile([2, 1, 0, 1], (1000, 1))
    r, b = prevalence(flag, group, weights)
    assert r["N"] == 2 and r["flagged_n"] == 1 and r["value"] == 0.5
    assert np.allclose(b, 2 / 3)
    r, b = prevalence(flag, np.zeros(4, bool), weights)
    assert r["N"] == 0 and np.isnan(r["value"]) and np.isnan(b).all()


def test_concordance_kernel_matches_censored_tied_weighted_pairs(tmp_path, monkeypatch):
    from dmvmat_ecg.phase9f import statistics

    monkeypatch.setattr(statistics, "RUN", tmp_path)
    statistics.native.cache_clear()
    event = np.array([1, 0, 1, 1, 0], bool)
    time = np.array([1, 2, 2, 3, 4], float)
    risk = np.array([4, 2, 2, 1, 3], float)
    weights = np.array([2, 1, 3, 1, 2], float)
    numerator = denominator = 0
    for i in range(len(time)):
        for j in range(len(time)):
            if event[i] and (time[j] > time[i] or time[j] == time[i] and not event[j]):
                weight = weights[i] * weights[j]
                denominator += weight
                numerator += weight * (0.5 if abs(risk[i] - risk[j]) <= 1e-8 else risk[i] > risk[j])
    f = statistics.WeightedC(event, time, risk)
    assert f(weights) == pytest.approx(numerator / denominator)
    statistics.native.cache_clear()
