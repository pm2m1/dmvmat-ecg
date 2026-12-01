"""Invented groups and arrays; no original or locked cohort inputs."""

import numpy as np

from dmvmat_ecg.phase7.bootstrap import group_weights, intervals, rankings, verdict


def test_group_weights_keep_repeated_patients_together_and_chunk_invariance():
    groups = np.repeat(np.arange(12), 2)
    a = np.concatenate([w for _, w in group_weights(groups, 60, 71, 8)])
    b = np.concatenate([w for _, w in group_weights(groups, 60, 71, 20)])
    np.testing.assert_array_equal(a, b)
    np.testing.assert_array_equal(a[:, 0::2], a[:, 1::2])
    assert np.all(a.sum(axis=1) == 24)


def test_paired_identical_arms_zero_and_mean_metrics_not_mean_scores():
    y = np.array([[0], [1], [0], [1]] * 6, float)
    p = np.tile(np.array([[0.1], [0.9], [0.2], [0.8]]), (6, 1))
    fits = np.stack([p, 1 - p])
    result = rankings(y, dict(a=fits, b=fits), np.arange(len(y)), draws=80, chunk=8)
    np.testing.assert_array_equal(result["a"]["AP"], result["b"]["AP"])
    np.testing.assert_allclose(result["a"]["AUROC"], 0.5)
    ci = intervals(result["a"]["AP"] - result["b"]["AP"], minimum_valid=75)
    assert ci["CI95"]["interval"] == [0, 0]
    assert ci["Bonferroni"]["level"] == 1 - 0.05 / 7
    assert verdict(ci["Bonferroni"]["interval"]) == "INTERVAL_INCLUDES_ZERO"


def test_undefined_label_support_never_redrawn_or_averaged_away():
    y = np.column_stack([np.arange(20) % 2, np.zeros(20)])
    p = np.full((2, 20, 2), 0.4)
    result = rankings(y, dict(a=p), np.arange(20), draws=30)
    assert np.isnan(result["a"]["AP"]).all()
    assert intervals(result["a"]["AP"], minimum_valid=20)["CI95"]["interval"] is None
