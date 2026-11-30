"""Bitwise numerical parity against the existing fixed-update M4 engine."""

import copy

import numpy as np
import torch
from torch import nn

from dmvmat_ecg.phase3b.roles import Normalization
from dmvmat_ecg.phase4c_placebo.target import full_fit
from dmvmat_ecg.phase7.targets import fit

NAMES = tuple(f"view_{i}" for i in range(1, 6)) + ("fusion_1", "fusion_2")


class Tiny(nn.Module):
    input_schema = "fictional-vector"

    def __init__(self):
        super().__init__()
        for n in NAMES[:5]:
            setattr(
                self,
                n,
                nn.Sequential(nn.Linear(8, 4), nn.BatchNorm1d(4), nn.ReLU(), nn.Dropout(0.2)),
            )
        self.fusion_1 = nn.Sequential(nn.Linear(4, 4), nn.BatchNorm1d(4), nn.ReLU())
        self.fusion_2 = nn.Sequential(nn.Linear(4, 4), nn.ReLU())
        self.prediction_head = nn.Linear(4, 2)

    def selectable_modules(self):
        return {n: getattr(self, n) for n in NAMES}

    def forward(self, wave):
        z = sum(getattr(self, n)(wave) for n in NAMES[:5])
        return self.prediction_head(self.fusion_2(self.fusion_1(z)))


class Fiction:
    def __init__(self, outputs=2):
        rng = np.random.default_rng(133)
        self.x = rng.normal(size=(1256, 8)).astype(np.float32)
        self.y = np.column_stack([self.x[:, 0] > 0, self.x[:, 1] > 0]).astype(np.float32)[
            :, :outputs
        ]

    def ids(self, role, d=None, b=None):
        if role == "A":
            return list(range(256, 756))
        if role == "B":
            return list(range(756, 1256))
        return list(range(b // 2)) if role == "F" else list(range(128, 128 + b // 2))

    def index(self, ids):
        return np.array(ids, int)

    def labels(self, role, d=None, b=None):
        return self.y[self.index(self.ids(role, d, b))]


def test_full_ft_exactly_reproduces_committed_validation_engine():
    torch.manual_seed(15)
    m = Tiny()
    t = Fiction()
    norm = Normalization(0.0, 1.0, "invented", "synthetic")
    old, p, a = full_fit(t, 15101, 16101, 64, copy.deepcopy(m), norm, "invented")
    new, q, b = fit(m, t, norm, 15101, 16101, 64, {n: True for n in NAMES})
    assert a["history"] == b["history"] and a["state_hash"] == b["state_hash"]
    for role in ("A", "B"):
        assert p[role].tobytes() == q[role].tobytes()
    for k, v in old.state_dict().items():
        assert torch.equal(v, new.state_dict()[k])


def test_code_single_label_does_not_invent_sttc_and_head_only_freezes_bn():
    torch.manual_seed(15)
    m = Tiny()
    t = Fiction(1)
    norm = Normalization(0.0, 1.0, "invented", "synthetic")
    original = copy.deepcopy(m.state_dict())
    trained, p, r = fit(m, t, norm, 15101, 16101, 64, {n: False for n in NAMES})
    assert p["A"].shape == (500, 1) and r["updates"] == 200
    for k, v in original.items():
        if not k.startswith("prediction_head."):
            assert torch.equal(v, trained.state_dict()[k])
    assert not torch.equal(
        original["prediction_head.weight"], trained.state_dict()["prediction_head.weight"]
    )
