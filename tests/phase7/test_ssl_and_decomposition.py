"""Synthetic numerical checks, independent of controlled clinical inputs."""

import numpy as np
import pytest
import torch

from dmvmat_ecg.phase7.contract import DOMAINS, choose_ssl
from dmvmat_ecg.phase7.decomposition import case_mix_weights, gap_share, ranking
from dmvmat_ecg.phase7.ssl import SSLModel, augment_physical, features, nt_xent, positive_pair
from dmvmat_ecg.phase7.supervised import initialize


def test_ntxent_correct_positive_indices_and_differentiability():
    a = torch.eye(8, requires_grad=True)
    b = torch.eye(8, requires_grad=True)
    good = nt_xent(a, b)
    bad = nt_xent(a, b.roll(1, 0))
    assert good < bad
    good.backward()
    assert a.grad is not None and torch.isfinite(a.grad).all()
    ix = torch.tensor([3, 7, 1, 6, 2, 0, 5, 4])
    torch.testing.assert_close(good, nt_xent(a[ix], b[ix]))


@pytest.mark.parametrize("variant", ["P-inst", "P-patient"])
def test_positive_pair_semantics(variant):
    rng = np.random.default_rng(42)
    for _ in range(20):
        a, b = positive_pair(["a", "b", "c"], variant, rng)
        assert (a == b) == (variant == "P-inst")
    assert positive_pair(["only"], variant, rng) == ("only", "only")


def test_fixed_augmentation_deterministic_finite_and_no_inplace():
    x = np.random.default_rng(3).normal(size=(8, 12, 1000)).astype(np.float32)
    before = x.copy()
    a = augment_physical(x, np.random.default_rng(5))
    b = augment_physical(x, np.random.default_rng(5))
    np.testing.assert_array_equal(a, b)
    np.testing.assert_array_equal(x, before)
    assert np.isfinite(a).all() and a.dtype == np.float32 and not np.array_equal(a, x)


@pytest.mark.parametrize("architecture", ["M4", "flat"])
def test_ssl_all_feature_groups_train_and_classification_head_is_excluded(architecture):
    torch.set_num_threads(2)
    model = SSLModel(architecture)
    x = np.random.default_rng(1).normal(size=(4, 12, 1000)).astype(np.float32)
    a = features(x, dict(mean=0, std=1))
    b = features(x * 0.9, dict(mean=0, std=1))
    loss = nt_xent(model(**a), model(**b))
    loss.backward()
    for module in model.encoder.selectable_modules().values():
        assert any(p.grad is not None and torch.isfinite(p.grad).all() for p in module.parameters())
    assert all(
        not p.requires_grad and p.grad is None for p in model.encoder.prediction_head.parameters()
    )
    state = model.encoder_state()
    assert not any(k.startswith("prediction_head") for k in state)
    downstream = initialize(architecture, 5, 101, state)
    for k, v in state.items():
        torch.testing.assert_close(downstream.state_dict()[k], v)
    assert downstream.prediction_head.out_features == 5


def test_ssl_gate_complete_equal_target_means_and_tie_rule():
    x = {v: {h: np.full((9, 2), 0.5) for h in DOMAINS} for v in ("P-inst", "P-patient")}
    assert choose_ssl(x)["selected"] == "P-inst"
    x["P-patient"]["CODE-15%"][:] = 0.6
    assert choose_ssl(x)["selected"] == "P-patient"
    del x["P-inst"]["Georgia"]
    with pytest.raises(ValueError):
        choose_ssl(x)


def test_weighted_prevalence_and_noncausal_share_not_clamped():
    w, report = case_mix_weights(["a"] * 50 + ["b"] * 50, ["a"] * 10 + ["b"] * 90)
    assert np.isclose(w.sum(), 100)
    assert np.isclose(w[50:].sum() / w.sum(), 90.5 / 101)
    assert report["effective_sample_size"] < 100
    assert gap_share(0, 0.1) is None and gap_share(0.1, 0.2) == 2
    y = np.array([[0], [1], [0], [1]], float)
    p = np.array([[0.1], [0.9], [0.2], [0.8]])
    assert ranking(y, p, w[:4]) == dict(AP=1.0, AUROC=1.0)
