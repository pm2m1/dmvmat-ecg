"""Unchanged Phase6/7 encoders with new scalar Cox heads."""

import json

import torch
from torch import nn

from dmvmat_ecg.phase4.safety import sha
from dmvmat_ecg.phase6.models import build

from .safety import ROOT

CONDITIONS = (
    ("M4", "E1", "scratch"),
    ("M4", "E1", "P-patient"),
    ("M4", "E2", "scratch"),
    ("M4", "E2", "P-patient"),
    ("flat", "E2", "scratch"),
    ("flat", "E2", "P-patient"),
)


def ssl_reference(architecture):
    path = ROOT / "private/phase7_run/ssl" / f"{architecture}_P-patient.json"
    r = json.loads(path.read_text())
    cp = ROOT / r["checkpoint"]
    if (
        r["status"] != "COMPLETE"
        or sha(cp) != r["checkpoint_sha256"]
        or cp != path.with_suffix(".pt")
    ):
        raise PermissionError("Original SSL checkpoint identity differs")
    return cp, r


class CoxEncoder(nn.Module):
    def __init__(self, architecture, mode, seed, encoder_state=None):
        super().__init__()
        if (architecture, mode) not in {("M4", "E1"), ("M4", "E2"), ("flat", "E2")}:
            raise ValueError("Only prespecified prognosis architectures")
        self.encoder = build(architecture, 2, seed)
        self.encoder.prediction_head = nn.Identity()
        if encoder_state is not None:
            self.encoder.load_state_dict(encoder_state, strict=True)
        self.mode = mode
        self.cox_head = nn.Linear(66 if mode == "E2" else 64, 1, bias=False)

    def forward(self, wave, rhythm, spectrum, covariates):
        z = self.encoder.representations(wave, rhythm, spectrum)["fusion_2"]
        if self.mode == "E2":
            z = torch.cat([z, covariates], dim=1)
        return self.cox_head(z).squeeze(1)


def initialize(architecture, mode, initialization, seed):
    state = None
    if initialization == "P-patient":
        cp, _ = ssl_reference(architecture)
        state = torch.load(cp, map_location="cpu", weights_only=True)["encoder"]
    elif initialization != "scratch":
        raise ValueError("No unregistered initializer")
    return CoxEncoder(architecture, mode, seed, state)
