import numpy as np
import torch

from dmvmat_ecg.phase8.models import CoxEncoder
from dmvmat_ecg.phase8.survival import cox_loss


def test_scalar_cox_heads_encoder_transfer_and_determinism():
    torch.set_num_threads(2)
    for arch in ("M4", "flat"):
        model = CoxEncoder(arch, "E2", 101)
        state = model.encoder.state_dict()
        other = CoxEncoder(arch, "E2", 101, state)
        x = dict(
            wave=torch.ones(4, 12, 1000),
            rhythm=torch.ones(4, 3, 1000),
            spectrum=torch.ones(4, 12, 396),
            covariates=torch.zeros(4, 2),
        )
        model.eval()
        other.eval()
        a, b = model(**x), other(**x)
        assert a.shape == (4,) and np.array_equal(a.detach().numpy(), b.detach().numpy())
        model.train()
        loss = cox_loss(model(**x), torch.tensor([1, 0, 1, 0]), torch.tensor([1.0, 2.0, 3.0, 4.0]))
        loss.backward()
        assert all(p.grad is not None for p in model.parameters())
        assert model.cox_head.bias is None


def test_pipeline_job_argument_unpacking(monkeypatch):
    import sys

    from dmvmat_ecg.phase8 import pipeline, train

    called = []
    monkeypatch.setattr(sys, "argv", ["pipeline", "--job", "M4", "E2", "scratch", "101"])
    monkeypatch.setattr(pipeline, "install_scope", lambda: None)
    monkeypatch.setattr(train, "job", lambda *args: called.append(args))
    pipeline.main()
    assert called == [("M4", "E2", "scratch", 101)]


def test_mean_counts_preserve_exact_fraction_and_total():
    from fractions import Fraction

    from dmvmat_ecg.phase8.report import mean_counts

    a = dict(N=3, TP=1, TN=1, FP=0, FN=1, seed=101)
    b = dict(N=3, TP=0, TN=2, FP=0, FN=1, seed=202)
    r = mean_counts([a, b])
    assert r["TP"] == Fraction(1, 2)
    assert sum(r[k] for k in ("TP", "TN", "FP", "FN")) == 3


def test_gap_preconditioning_is_training_only_and_same_cox_model():
    from dmvmat_ecg.phase8.survival import baseline, fit_cox, survival_probability
    from dmvmat_ecg.phase8.train import gap_coordinates

    rng = np.random.default_rng(8)
    x = rng.normal(5, 11, (500, 1))
    t = rng.exponential(np.exp(-0.04 * x[:, 0]))
    e = np.ones(500, bool)
    z, coordinates = gap_coordinates(x, np.arange(400))
    assert abs(z[:400].mean()) < 1e-12 and abs(z[:400].std() - 1) < 1e-12
    assert coordinates["mean"] == float(x[:400].mean())
    b, _ = fit_cox(x, e, t)
    bz, fit = fit_cox(z, e, t)
    p = survival_probability(baseline(e, t, x @ b), x @ b, [1, 3])
    pz = survival_probability(baseline(e, t, z @ bz), z @ bz, [1, 3])
    np.testing.assert_allclose(p, pz, atol=1e-6)
    assert fit["max_gradient"] < 1e-6


def test_partial_baseline_array_never_overwritten(tmp_path):
    import pytest

    from dmvmat_ecg.phase4.safety import sha
    from dmvmat_ecg.phase8.train import preserve_array

    path = tmp_path / "invented.npz"
    preserve_array(path, eta=np.array([1.0, 2.0]))
    before = sha(path)
    preserve_array(path, eta=np.array([1.0, 2.0]))
    assert sha(path) == before
    with pytest.raises(PermissionError, match="preserved unchanged"):
        preserve_array(path, eta=np.array([9.0, 2.0]))
    assert sha(path) == before


def test_dynamic_auc_bootstrap_is_distinct_from_known_status_auc():
    from dmvmat_ecg.phase8.report import dynamic_auc_interval
    from dmvmat_ecg.phase8.survival import structured

    rng = np.random.default_rng(21)
    t = rng.uniform(0.1, 8, 120)
    e = rng.random(120) < 0.5
    eta = -t + rng.normal(size=120)
    result = dynamic_auc_interval(structured(e, t), e, t, [eta], draws=10000)
    assert result["valid"] == 10000
    assert 0 <= result["CI95"][0] <= result["CI95"][1] <= 1
