import json

import numpy as np
import pytest
from sklearn.metrics import average_precision_score, roc_auc_score

from dmvmat_ecg.phase8.bootstrap import WeightedC
from dmvmat_ecg.phase8s.inputs import Scope, project_rows
from dmvmat_ecg.phase8s.metrics import PRIMARY, Horizon, bootstrap, native_length, verdict


def test_joint_zero_rule_not_legacy_or_single_lead():
    x = np.ones((4096, 12), np.float32)
    x[:581] = 0
    x[-581:] = 0
    assert native_length(x) == 2934
    x[:] = 1
    x[:48] = x[-48:] = 0
    assert native_length(x) == 4000
    x[:, 0] = 0
    assert native_length(x) == 4000
    x[:48] = 2  # A flat NONZERO margin is not trimmed.
    assert native_length(x) == 4048
    x[:] = 0
    assert native_length(x) == 0
    x[100:200] = 1
    x[300:500] = 1
    assert native_length(x) == 400  # Internal zeros are retained.


@pytest.mark.parametrize(
    "bad",
    [
        np.ones((12, 4096), np.float32),
        np.ones((4096, 12), float),
        np.full((4096, 12), np.nan, np.float32),
    ],
)
def test_malformed_raw_rejected(bad):
    with pytest.raises(ValueError):
        native_length(bad)


def test_outcome_gate_and_immutable_sources(tmp_path):
    root = tmp_path
    op = root / "private/new_operation"
    op.mkdir(parents=True)
    cohort = root / "private/phase8_run/confirm_99af645/MORTALITY_COHORT.json"
    cohort.parent.mkdir(parents=True)
    cohort.write_text("{}")
    scope = Scope(root, op)
    scope.exact.add(cohort)
    with pytest.raises(PermissionError, match="before flag seal"):
        scope.check("open", (str(cohort), "r", 0))
    assert scope.outcome_opens == 0
    scope.sealed = True
    scope.check("open", (str(cohort), "r", 0))
    assert scope.outcome_opens == 1
    with pytest.raises(PermissionError, match="read-only"):
        scope.check("open", (str(cohort), "w", 0x200))
    with pytest.raises(PermissionError):
        scope.check("open", (str(root / "data/exams.csv"), "r", 0))
    with pytest.raises(PermissionError):
        scope.check("open", (str(op / "new_model.pt"), "w", 0x200))
    with pytest.raises(PermissionError, match="Only flag vectors"):
        scope.check("open", (str(op / "new_predictions.npz"), "w", 0x200))


def test_projection_skips_outcomes(tmp_path):
    p = tmp_path / "index.json"
    p.write_text(
        json.dumps(
            dict(rows=[dict(exam_id="x", patient_id="p", death="DO_NOT_DECODE", timey="FORBIDDEN")])
        )
    )
    assert project_rows(p, "rows", ("exam_id", "patient_id")) == [dict(exam_id="x", patient_id="p")]


def test_weighted_horizon_matches_expanded_ties():
    y = np.array([1, 0, 1, 0, 1, 0])
    risk = np.array([0.8, 0.8, 0.4, 0.3, 0.3, 0.1])
    w = np.array([2, 1, 0, 3, 1, 2])
    expanded = np.repeat(np.arange(len(y)), w)
    observed = Horizon(y, risk)(w)
    expected = [
        roc_auc_score(y[expanded], risk[expanded]),
        average_precision_score(y[expanded], risk[expanded]),
    ]
    np.testing.assert_allclose(observed, expected, atol=1e-14)
    assert np.isnan(Horizon(np.ones(2), [0.1, 0.3])(np.ones(2))).all()


def test_paired_groups_and_mean_seed_estimand():
    rng = np.random.default_rng(2)
    n = 40
    event, times = rng.integers(0, 2, n).astype(bool), rng.uniform(0.1, 6, n)
    predictions = {
        name: [
            dict(seed=s, eta=rng.normal(size=n), risk3=rng.uniform(0, 1, n))
            for s in (101, 202, 303)
        ]
        for name in {a for arms in PRIMARY.values() for a in arms}
    }
    padded = np.arange(n) % 2 == 0
    stats, point, samples, contrasts = bootstrap(
        event, times, predictions, padded, draws=2, seed=98211
    )
    weights = np.random.default_rng(98211).multinomial(n, np.full(n, 1 / n)).astype(float)
    for group, use in (("padded", padded), ("unpadded", ~padded)):
        for name in predictions:
            np.testing.assert_allclose(samples[group][name][0], stats[group](weights)[name])
            expected = np.mean(
                [
                    WeightedC(event[use], times[use], a["eta"][use])(np.ones(use.sum()))
                    for a in predictions[name]
                ]
            )
            assert point[group][name][0] == expected
    for p in PRIMARY:
        assert (
            contrasts["padded_minus_unpadded"][p]["point"]
            == contrasts["padded"][p]["point"] - contrasts["unpadded"][p]["point"]
        )


def test_decision_requires_adjusted_lower_bound():
    x = {"unpadded": {"P1": {"CI9875": [-0.001, 0.02], "CI95": [0.001, 0.019]}}}
    assert verdict(x) == "not shown in unpadded ECGs"
    x["unpadded"]["P1"]["CI9875"] = [0.0001, 0.02]
    assert verdict(x) == "robust"
    x["unpadded"]["P1"]["CI9875"] = None
    assert verdict(x) == "not shown in unpadded ECGs"
