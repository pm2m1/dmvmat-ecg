"""Invented tensors, paths and groups only. Never open a real data bundle."""

import copy
import os

import numpy as np
import pytest
import torch

from dmvmat_ecg.models.networks import FiveViewECG
from dmvmat_ecg.phase3b.models import fresh_model
from dmvmat_ecg.phase5.geometry_split import allocate, episodes, validation
from dmvmat_ecg.phase6.metrics import decide_m5, decide_m6, measure
from dmvmat_ecg.phase6.models import build, parameter_counts
from dmvmat_ecg.phase6.safety import ROOT, Scope, require_source_folds
from dmvmat_ecg.phase6.transfer import fixed_fit, mat_mask


@pytest.fixture(autouse=True)
def cpu_threads():
    torch.set_num_threads(2)


@pytest.mark.parametrize("variant", ("base", "M1", "M2", "M3", "M4", "M5"))
@pytest.mark.parametrize("outputs", (2, 5))
def test_architecture_forward_backward(variant, outputs):
    torch.manual_seed(1)
    x = dict(
        wave=torch.randn(2, 12, 1000),
        rhythm=torch.randn(2, 3, 1000),
        spectrum=torch.randn(2, 12, 396),
    )
    m = build(variant, outputs, 101)
    y = m(**x)
    assert y.shape == (2, outputs)
    y.square().mean().backward()
    assert all(torch.isfinite(p.grad).all() for p in m.parameters() if p.grad is not None)


def test_capacity_and_exact_report_initialization():
    counts = parameter_counts()
    assert counts["M4"] == {"5": 212261, "2": 212066}
    assert counts["M5"] == {"5": 214771, "2": 214576}
    assert abs(counts["M5"]["5"] / 212261 - 1) < 0.02
    for outputs in (2, 5):
        m = build("M4", outputs, 101)
        torch.manual_seed(101)
        old = FiveViewECG() if outputs == 5 else fresh_model(101)
        assert all(
            torch.equal(a, b)
            for a, b in zip(m.state_dict().values(), old.state_dict().values(), strict=True)
        )


@pytest.mark.parametrize(
    "name",
    [
        "private/phase4c_confirm_run/ANALYSIS.json",
        "private/phase5_georgia_confirm_run/outcomes.npy",
        "private/cache/test_meta.npz",
        "data/raw/ptbxl_v1_0_3/records100/INVENTED_fold10.dat",
        "data/raw/cinc2021_v1_0_3/training/georgia/INVENTED.mat",
        "data/raw/cinc2021_v1_0_3/training/cpsc_2018/INVENTED.hea",
        "data/raw/cinc2021_v1_0_3/training/ningbo/INVENTED.hea",
    ],
)
def test_test_paths_denied(name):
    with pytest.raises(PermissionError):
        Scope().check("open", (str(ROOT / name), "rb", os.O_RDONLY))


def test_only_pool_paths_enabled_in_builder():
    s = Scope(builder=True)
    pool = ROOT / "data/raw/cinc2021_v1_0_3/training/ningbo/INVENTED_POOL.hea"
    test = pool.with_name("INVENTED_TEST.hea")
    s.pool_paths = {pool}
    s.check("open", (str(pool), "rb", os.O_RDONLY))
    with pytest.raises(PermissionError):
        s.check("open", (str(test), "rb", os.O_RDONLY))
    with pytest.raises(PermissionError):
        s.check("socket.connect", ())


def test_folds_before_payload():
    require_source_folds([1, 8], "source_train")
    require_source_folds([9], "source_stop")
    for folds, role in (([10], "source_stop"), ([9], "source_train"), ([1], "test")):
        with pytest.raises(PermissionError):
            require_source_folds(folds, role)


def test_historical_source_report_directory_is_readable_but_test_results_are_not():
    scope = Scope()
    scope.check("os.scandir", (str(ROOT / "results/baseline"),))
    scope.check("os.scandir", (str(ROOT / "results/multiview"),))
    with pytest.raises(PermissionError):
        scope.check("os.scandir", (str(ROOT / "results"),))


def test_count_orientation_undefined_precision_and_unknown():
    y = np.array([[0, 1], [0, 0], [1, np.nan], [1, 1.0]])
    p = np.array([[0.1, 0.7], [0.8, 0.4], [0.2, 0.3], [0.6, 0.9]])
    r = measure(y, p, [0.5, 0.5], ("CD", "STTC"))
    assert [r["per_label"][0][k] for k in ("TN", "FP", "FN", "TP")] == [1, 1, 1, 1]
    assert r["per_label"][1]["unknown"] == 1 and r["per_label"][1]["N"] == 3
    z = measure(y, p, [1, 1], ("CD", "STTC"))
    assert z["per_label"][0]["precision"] is None
    assert z["per_label"][0]["NPV"] == 0.5
    assert r["macro"]["AP"] == z["macro"]["AP"]


def test_selection_rules_cannot_treat_missing_as_acceptance():
    assert decide_m5(None, None, None)["status"] == "UNRESOLVED"
    base = dict(AUROC=0.7, AP=0.5)
    better = dict(AUROC=0.71, AP=0.51)
    ci = {k: dict(valid=10000, interval=[-0.01, 0.02]) for k in base}
    assert decide_m5(base, better, ci)["included"] is False
    ci["AP"]["interval"] = [0.001, 0.02]
    assert decide_m5(base, better, ci)["included"] is True
    assert decide_m5(base, dict(AUROC=0.69, AP=0.51), ci)["included"] is False
    evidence = {(d, s): 0.01 for d in ("CPSC", "Georgia", "Chapman-Ningbo") for s in ("A", "B")}
    assert decide_m6(evidence)["included"] is True
    evidence["Georgia", "B"] = 0
    assert decide_m6(evidence)["included"] is False
    del evidence["Chapman-Ningbo", "A"]
    assert decide_m6(evidence)["status"] == "UNRESOLVED"


def test_label_blind_assignment_and_pool_only_validation():
    survey = [f"S{i}" for i in range(20)]
    rest = [f"R{i}" for i in range(4000)]
    pool, test = allocate(survey, rest)
    assert set(survey) <= set(pool) and not set(pool) & set(test)
    ep = episodes(pool)
    y = np.tile([[0, 0], [0, 1], [1, 0], [1, 1]], (len(pool) // 4 + 1, 1))[: len(pool)]
    splits = validation(pool, y, ep)
    used = {r for e in ep.values() for k in ("F", "G") for r in e[k]}
    assert len(splits["A"]) == len(splits["B"]) == 500
    assert not used & (set(splits["A"]) | set(splits["B"]))
    assert not set(splits["A"]) & set(splits["B"])


def test_mat_abstains_on_unsupported_geometry():
    z = {k: torch.ones(8, 4) for k in ("G1", "G2")}
    mask, r = mat_mask(z, z, np.zeros((8, 2)))
    assert mask == {"G1": False, "G2": False} and r["status"] == "ABSTAIN_UNSUPPORTED_GEOMETRY"


class Toy(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.view_1 = torch.nn.Sequential(torch.nn.Linear(2, 3), torch.nn.BatchNorm1d(3))
        self.prediction_head = torch.nn.Linear(3, 2)

    def selectable_modules(self):
        return dict(view_1=self.view_1)

    def forward(self, wave):
        return self.prediction_head(self.view_1(wave))


class InventedTarget:
    def __init__(self):
        self.x = torch.arange(240, dtype=torch.float32).reshape(120, 2) / 240

    def ids(self, role, d=None, b=None):
        return (
            list(range(16))
            if role == "F"
            else list(range(16, 32))
            if role == "G"
            else list(range(32, 76))
            if role == "A"
            else list(range(76, 120))
        )

    def labels(self, role, d=None, b=None):
        ix = self.ids(role, d, b)
        return np.array([[i % 2, (i // 2) % 2] for i in ix], np.float32)

    def batch(self, ids, stats):
        return dict(wave=self.x[ids])


def test_repeated_fit_bitwise_and_frozen_bn():
    torch.manual_seed(88)
    model = Toy()
    before = copy.deepcopy(model.view_1.state_dict())
    a = copy.deepcopy(model)
    b = copy.deepcopy(model)
    t = InventedTarget()
    pa, ra = fixed_fit(a, t, {}, 15101, 16101, 64, dict(view_1=False))
    pb, rb = fixed_fit(b, t, {}, 15101, 16101, 64, dict(view_1=False))
    assert ra["history"] == rb["history"] and ra["state_hash"] == rb["state_hash"]
    assert all(np.array_equal(pa[k], pb[k]) for k in ("A", "B"))
    assert all(torch.equal(v, a.view_1.state_dict()[k]) for k, v in before.items())
    assert not torch.equal(model.prediction_head.weight, a.prediction_head.weight)
