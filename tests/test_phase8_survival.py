import csv

import numpy as np
import pytest
import torch

from dmvmat_ecg.phase8.cohort import FIELDS, development_projection, first_exams, split_patients
from dmvmat_ecg.phase8.survival import (
    baseline,
    cindex,
    classification,
    cox_loss,
    evaluate,
    fit_cox,
    fixed_horizons,
    horizon_status,
    structured,
    survival_probability,
    youden,
)


def row(patient="a", exam="1", **kwargs):
    return (
        dict(
            patient_id=patient,
            exam_id=exam,
            death="1",
            timey="2",
            age="60",
            is_male="True",
            normal_ecg="False",
            nn_predicted_age="65",
            role="ssl",
        )
        | kwargs
    )


def test_first_exam_no_later_replacement():
    r, exc = first_exams([row(), row(exam="2", death="", timey="")], ["a"], {"2"})
    assert not r and exc == {"first_exam_physical_ineligible": 1}


def test_first_exam_duplicate_fails():
    with pytest.raises(ValueError, match="Multiple"):
        first_exams([row(), row(exam="2")], ["a"], {"1", "2"})


@pytest.mark.parametrize(
    "kwargs,reason",
    [
        ({"death": "", "timey": ""}, "first_exam_unknown_both_outcomes_missing"),
        ({"timey": ""}, "incomplete_outcome_pair"),
        ({"age": ""}, "age_or_sex_missing"),
    ],
)
def test_fixed_missing_rules(kwargs, reason):
    r, exc = first_exams([row(**kwargs)], ["a"], {"1"})
    assert r == [] and exc[reason] == 1


def test_zero_followup_retained():
    r, _ = first_exams([row(timey="0")], ["a"], {"1"})
    assert r[0]["time"] == 0


def test_projection_test_cells_not_decoded(tmp_path):
    names = list(FIELDS) + ["ST", "death_reserved"]
    path = tmp_path / "exams.csv"
    with path.open("w") as f:
        w = csv.DictWriter(f, names, extrasaction="ignore")
        w.writeheader()
        w.writerow(row() | {"ST": "FORBIDDEN", "death_reserved": "FORBIDDEN"})
        w.writerow(row(patient="t", exam="99", death="DO_NOT_DECODE", timey="DO_NOT_DECODE"))
    assignment = dict(
        patients={"ssl": ["a"], "pool": [], "test": ["t"]},
        exams={"ssl": ["1"], "pool": [], "test": ["99"]},
        rows=[{"exam_id": "1", "patient_id": "a"}, {"exam_id": "99", "patient_id": "t"}],
    )
    got = list(development_projection(path, assignment))
    assert len(got) == 1 and got[0]["death"] == "1"
    assert "ST" not in got[0]


def test_split_label_blind_deterministic():
    a = split_patients([str(i) for i in range(100)])
    assert a == split_patients(list(reversed([str(i) for i in range(100)])))
    assert list(a.values()).count("train") == 80


def test_breslow_loss_ties_and_gradient():
    eta = torch.tensor([0.2, 0.5, -0.3], requires_grad=True)
    event, time = torch.tensor([True, True, False]), torch.tensor([1.0, 1.0, 3.0])
    loss = cox_loss(eta, event, time)
    expected = torch.logsumexp(eta, 0) - eta[:2].mean()
    torch.testing.assert_close(loss.float(), expected)
    loss.backward()
    assert torch.isfinite(eta.grad).all()
    with pytest.raises(ValueError, match="Event-free"):
        cox_loss(eta, torch.zeros(3, dtype=torch.bool), time)


def test_cox_fit_direction_and_baseline():
    rng = np.random.default_rng(1)
    x = rng.normal(size=(500, 1))
    time = rng.exponential(np.exp(-x[:, 0]))
    event = np.ones(500, bool)
    beta, _ = fit_cox(x, event, time)
    assert 0.7 < beta[0] < 1.3
    b = baseline(event, time, x[:, 0])
    s = survival_probability(b, [-1, 0, 1], [1, 3])
    assert (np.diff(s, axis=0) < 0).all() and (np.diff(s, axis=1) < 0).all()


def test_horizon_boundary_and_undefined_precision():
    e, t = np.array([1, 0, 0, 1]), np.array([3.0, 3.0, 2.0, 4.0])
    known, y = horizon_status(e, t)
    assert known.tolist() == [True, True, False, True]
    assert y.tolist() == [1, 0, 0]
    m = classification(e, t, np.zeros(4), 0.5)
    assert m["precision"] is None and m["N"] == 3 and m["censored_before_3y"] == 1
    assert sum(m[k] for k in ["TP", "TN", "FP", "FN"]) == 3


def test_metric_integration_matches_established_brier_auc():
    from dmvmat_ecg.phase8.safety import dependencies

    dependencies()
    from sksurv.metrics import brier_score, cumulative_dynamic_auc

    rng = np.random.default_rng(2)
    time = rng.uniform(0.1, 8, 1000)
    event = rng.random(1000) < 0.5
    train = structured(event, time)
    eta = rng.normal(size=1000)
    b = baseline(event, time, eta)
    h = fixed_horizons(train)
    m, risk = evaluate(train, event, time, eta, b, h)
    _, ref = brier_score(train, train, survival_probability(b, eta, [1, 3]), [1, 3])
    from dmvmat_ecg.phase8.survival import censor_model, ipcw_weights

    c = censor_model(train)
    for j, tau in enumerate([1, 3]):
        case, ctrl, w = ipcw_weights(c, event, time, tau)
        s = survival_probability(b, eta, [tau])[:, 0]
        manual = np.mean(w * np.where(case, s * s, np.where(ctrl, (1 - s) ** 2, 0)))
        assert abs(manual - ref[j]) < 1e-12
    ref_auc, _ = cumulative_dynamic_auc(train, train, eta, [1, 3])
    assert abs(m["time_AUROC_3y"] - ref_auc[1]) < 1e-12
    assert 0 < m["Harrell_C"] < 1 and 0 < m["Uno_C"] < 1
    assert youden(event, time, risk) == m["threshold"]


def test_harrell_orientation():
    assert cindex([1, 1, 1], [1, 2, 3], [3, 2, 1]) == 1
    assert cindex([1, 1, 1], [1, 2, 3], [1, 2, 3]) == 0


def test_unquoted_empty_mortality_cell():
    from dmvmat_ecg.phase8.cohort import cell

    assert cell(b"a,,b", (2, 2)) == ""
    assert cell(b'""', (0, 2)) == ""


def test_weighted_concordance_equals_expanded_patients():
    from sklearn.metrics import roc_auc_score

    from dmvmat_ecg.phase8.bootstrap import WeightedAUC, WeightedC

    rng = np.random.default_rng(5)
    for _ in range(10):
        t = rng.integers(0, 8, 100).astype(float)
        e = rng.random(100) < 0.5
        risk = rng.integers(0, 10, 100).astype(float)
        weights = rng.multinomial(100, np.full(100, 0.01))
        ix = np.repeat(np.arange(100), weights)
        assert abs(WeightedC(e, t, risk)(weights) - cindex(e[ix], t[ix], risk[ix])) < 1e-12
        assert (
            abs(WeightedAUC(e, risk)(weights) - roc_auc_score(e, risk, sample_weight=weights))
            < 1e-12
        )
