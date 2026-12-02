"""Invented ECGs and metadata only; never read clinical data/checkpoints."""

import json

import numpy as np
import pytest
import torch
from torch import nn

from dmvmat_ecg.phase6.models import build
from dmvmat_ecg.phase9.attribution import (
    ablated,
    cam,
    forward,
    integrated_gradients,
    perturb,
    tensor_views,
)
from dmvmat_ecg.phase9.clinical import enrich, masks_from_waves
from dmvmat_ecg.phase9.data import ROOT, Scope, development_rows
from dmvmat_ecg.phase9.statistics import correlation
from dmvmat_ecg.preprocessing.signals import views


@pytest.mark.parametrize("kind", ["M4", "M5"])
def test_cam_shapes_and_embedding_ablation_restores_hooks(kind):
    torch.set_num_threads(2)
    model = build(kind, 5, 101).eval()
    wave = torch.tensor(np.random.default_rng(1).normal(size=(2, 12, 1000)), dtype=torch.float32)
    batch = tensor_views(wave)
    before = {k: v.clone() for k, v in model.state_dict().items()}
    result = cam(model, batch)
    assert result["cam"].shape == (2, 5, 4, 1000)
    assert result["frequency"].shape == (2, 5, 396)
    assert result["gradact"].shape == (2, 5, 5)
    original = forward(model, batch).detach().numpy()
    changed = ablated(model, batch, np.full((5, 64), 3.0), 0)
    assert not np.array_equal(changed, original)
    assert np.array_equal(original, forward(model, batch).detach().numpy())
    assert all(torch.equal(v, model.state_dict()[k]) for k, v in before.items())


def test_differentiable_views_match_frozen_preprocessing():
    x = np.random.default_rng(3).normal(size=(2, 12, 1000)).astype(np.float32)
    got = tensor_views(torch.tensor(x))
    for name, expected in zip(("wave", "rhythm", "spectrum"), views(x), strict=True):
        np.testing.assert_allclose(got[name].numpy(), expected, rtol=1e-5, atol=1e-6)


def test_ig_linear_completeness_all_leads_and_covariates_held_fixed():
    class Linear(nn.Module):
        def forward(self, wave, rhythm, spectrum, covariates):
            return wave.sum((1, 2)) + covariates[:, 0] * 7

    x = torch.ones(2, 12, 1000)
    batch = tensor_views(x) | {"covariates": torch.ones(2, 2)}
    ig, delta, diff = integrated_gradients(Linear(), batch)
    assert ig.shape == (2, 1, 12, 1000)
    np.testing.assert_allclose(ig, 1, atol=1e-6)
    np.testing.assert_allclose(delta, 0, atol=0.01)
    np.testing.assert_allclose(diff, 12000)
    with pytest.raises(ValueError):
        integrated_gradients(Linear(), batch, steps=49)


def test_perturbation_exact_disjoint_segments_and_insertion_complement():
    x = torch.ones(2, 12, 1000)
    maps = np.tile(np.arange(1000), (2, 1))
    for k in (0.05, 0.1, 0.2):
        deleted = perturb(x, maps, k)
        inserted = perturb(x, maps, k, insertion=True)
        assert (deleted[0, 0] == 0).sum() == round(1000 * k)
        assert torch.equal(deleted + inserted, x)
        random = perturb(x, maps, k, random=True)
        assert (random == 0).sum() == (deleted == 0).sum()


def test_guard_refuses_locked_and_historical_writes():
    scope = Scope()
    for name in [
        "private/cache/test_meta.npz",
        "private/phase8_run/confirm_99af645/MORTALITY_COHORT.json",
        "data/raw/code15_4916206/exams.csv",
        "private/phase6_confirm_run/PTB-XL/outcomes.npy",
    ]:
        with pytest.raises(PermissionError):
            scope.check("open", (str(ROOT / name), "r", 0))
    with pytest.raises(PermissionError):
        scope.check("open", (str(ROOT / "private/cache/validation_meta.npz"), "w", 577))


def test_cohort_projection_skips_training_outcomes(tmp_path, monkeypatch):
    from dmvmat_ecg.phase9 import data

    rows = [
        {"split": "train", "event": "FORBIDDEN_TRAIN_OUTCOME"},
        dict(
            split="validation",
            exam_id="fake",
            patient_id="fake_patient",
            role="pool",
            event=1,
            time=4,
            age=50,
            sex=0,
            normal=True,
        ),
    ]
    path = tmp_path / "development.json"
    path.write_text(json.dumps(dict(rows=rows)))
    loads = json.loads

    def projected(payload, *a, **kw):
        assert b"FORBIDDEN_TRAIN_OUTCOME" not in payload
        return loads(payload, *a, **kw)

    monkeypatch.setattr(data.json, "loads", projected)
    train, validation, n = development_rows(path)
    assert train.tolist() == [0] and n == 2
    assert validation[0]["index"] == 1 and validation[0]["event"] == 1


def test_segments_disjoint_and_uniform_enrichment_one():
    w = dict(
        ECG_P_Onsets=[10],
        ECG_P_Offsets=[20],
        ECG_R_Onsets=[30],
        ECG_R_Offsets=[40],
        ECG_T_Onsets=[50],
        ECG_T_Offsets=[70],
    )
    masks = masks_from_waves(w)
    assert masks[:4].sum(0).max() == 1
    assert masks[1].sum() == 10 and masks[4].sum() == 30
    np.testing.assert_allclose(enrich(np.ones((1, 1, 1000)), masks[None]), 1)
    assert np.isnan(enrich(np.zeros((1, 1, 1000)), masks[None])).all()
    assert np.isnan(correlation(np.zeros((1, 1000)), np.ones((1, 1000)))).all()


def test_guard_allows_isolated_dependency_directory_scans_only():
    from dmvmat_ecg.phase9.data import DEPS

    scope = Scope()
    scope.check("os.listdir", (str(DEPS),))
    with pytest.raises(PermissionError):
        scope.check("os.listdir", (str(ROOT / "private/phase8_run"),))
    with pytest.raises(PermissionError):
        scope.check("open", (str(DEPS / "forbidden_write"), "w", 577))


def test_fold9_code_projection_never_decodes_fold10_codes(tmp_path):
    from dmvmat_ecg.phase9.data import validation_codes

    p = tmp_path / "invented.csv"
    p.write_text(
        "ecg_id,strat_fold,scp_codes\n1,9,\"{'IMI': 100}\"\n"
        "2,10,THIS_IS_NOT_A_DECODEABLE_DIAGNOSIS\n"
    )
    assert validation_codes(p, {"1"}) == {"1": {"codes": {"IMI": 100}}}


def test_weighted_bootstrap_metric_arithmetic_and_determinism(tmp_path, monkeypatch):
    from dmvmat_ecg.phase9 import statistics as st

    monkeypatch.setattr(st, "RUN", tmp_path)
    st.native.cache_clear()
    f = st.WeightedC(
        np.array([True, True, False]), np.array([1.0, 2.0, 3.0]), np.array([3.0, 2.0, 1.0])
    )
    assert f(np.ones(3)) == pytest.approx(1.0)
    assert st.mean_interval([1.0, 2.0, 3.0]) == st.mean_interval([1.0, 2.0, 3.0])
    assert (
        st.mean_interval(np.array([[1.0, 2.0, 3.0], [1.0, 2.0, 3.0]]), groups=np.array([0, 0, 1]))[
            "N"
        ]
        == 2
    )
    st.native.cache_clear()


def test_paired_group_bootstrap_direction_and_macro():
    from dmvmat_ecg.phase9.statistics import MetricBootstrap

    class Invented:
        n = 16
        labels = ("a", "b")
        groups = np.repeat(np.arange(8), 2)
        y = np.column_stack((np.tile([0, 1], 8), np.tile([1, 0], 8)))

    d = Invented()
    good = np.repeat((0.1 + 0.8 * d.y)[None], 3, axis=0)
    bad = 1 - good
    rows = MetricBootstrap(d).difference(good, bad)
    assert len(rows) == 6
    for row in rows:
        assert row["finite_bootstrap"] == 1000
        assert row["difference"] == pytest.approx(1 if row["metric"] == "AUROC" else 0.5)
        assert row["N"] == 16


def test_true_positive_threshold_dtype_matches_frozen_metric_reader():
    from dmvmat_ecg.phase6.metrics import measure
    from dmvmat_ecg.phase9.report import threshold_positives

    p = np.array([[[0.51], [0.2]]], np.float32)
    th = [[0.51]]
    selected = threshold_positives(p, th)
    original = measure(np.array([[1], [0]]), p[0], th[0], ["invented"])
    assert int(selected.sum()) == original["per_label"][0]["TP"] == 1
    assert not (p >= np.asarray(th)[:, None])[0, 0, 0]
