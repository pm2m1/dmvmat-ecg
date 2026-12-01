"""Fixed instance/patient-positive contrastive learning; never accept labels."""

import time

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from dmvmat_ecg.phase6.models import build
from dmvmat_ecg.preprocessing.signals import normalize, views

from .contract import SSL_BATCH, SSL_SEED, SSL_STEPS, TEMPERATURE


class SSLModel(nn.Module):
    def __init__(self, architecture, seed=SSL_SEED):
        super().__init__()
        if architecture not in ("M4", "flat"):
            raise ValueError("Only the two prespecified encoders")
        self.encoder = build(architecture, 2, seed)
        for p in self.encoder.prediction_head.parameters():
            p.requires_grad_(False)
        self.projection = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 64))

    def forward(self, wave, rhythm, spectrum):
        z = self.encoder.representations(wave, rhythm, spectrum)["fusion_2"]
        return F.normalize(self.projection(z), dim=1)

    def encoder_state(self):
        return {
            k: v.detach().cpu().clone()
            for k, v in self.encoder.state_dict().items()
            if not k.startswith("prediction_head.")
        }


def nt_xent(a, b, temperature=TEMPERATURE):
    if a.shape != b.shape or a.ndim != 2 or len(a) < 2 or temperature != 0.1:
        raise ValueError("Aligned fixed-temperature paired embeddings required")
    z = F.normalize(torch.cat([a, b]), dim=1)
    logits = z @ z.T / temperature
    logits = logits.masked_fill(torch.eye(len(z), dtype=torch.bool, device=z.device), float("-inf"))
    targets = (torch.arange(len(z), device=z.device) + len(a)) % len(z)
    return F.cross_entropy(logits, targets)


def augment_physical(waves, rng):
    x = np.asarray(waves, dtype=np.float32).copy()
    if x.ndim != 3 or x.shape[1:] != (12, 1000) or not np.isfinite(x).all():
        raise ValueError("Finite physical-mV100Hz signals required")
    x *= rng.uniform(0.8, 1.2, (len(x), 1, 1)).astype(np.float32)
    rms = np.sqrt(np.mean(x * x, axis=(1, 2), keepdims=True))
    snr = rng.uniform(25, 40, (len(x), 1, 1))
    x += (rng.normal(size=x.shape) * (rms / 10 ** (snr / 20))).astype(np.float32)
    t = np.arange(1000, dtype=np.float32) / 100
    freq = rng.uniform(0.05, 0.49, (len(x), 1, 1))
    phase = rng.uniform(0, 2 * np.pi, (len(x), 12, 1))
    amp = rng.uniform(0, 0.05, (len(x), 1, 1))
    x += (amp * np.sin(2 * np.pi * freq * t + phase)).astype(np.float32)
    for row in x:
        k = int(rng.integers(0, 4))
        if k:
            row[rng.choice(12, k, replace=False)] = 0
        length = int(rng.integers(0, 101))
        if length:
            start = int(rng.integers(0, 1001 - length))
            row[:, start : start + length] = 0
    return x


def features(waves, stats):
    return {
        k: torch.tensor(v, dtype=torch.float32)
        for k, v in zip(("wave", "rhythm", "spectrum"), views(normalize(waves, stats)), strict=True)
    }


def positive_pair(exams, variant, rng):
    if variant not in ("P-inst", "P-patient") or not exams:
        raise ValueError("An allowed patient with eligible exams is required")
    a = exams[int(rng.integers(len(exams)))]
    alternatives = [r for r in exams if r != a]
    b = (
        alternatives[int(rng.integers(len(alternatives)))]
        if variant == "P-patient" and alternatives
        else a
    )
    return a, b


def benchmark():
    """Discarded invented-data optimizer timing, no CODE or clinical labels."""
    torch.set_num_threads(4)
    rng = np.random.default_rng(SSL_SEED)
    x = rng.normal(0, 0.15, (SSL_BATCH, 12, 1000)).astype(np.float32)
    stats = dict(mean=0.0, std=0.232)
    timings = {}
    for architecture in ("M4", "flat"):
        model = SSLModel(architecture)
        opt = torch.optim.AdamW(
            [p for p in model.parameters() if p.requires_grad],
            lr=0.0003,
            weight_decay=0.01,
            betas=(0.9, 0.99),
            eps=1e-8,
        )
        step_times = []
        for i in range(25):
            started = time.monotonic()
            a = features(augment_physical(x, rng), stats)
            b = features(augment_physical(x, rng), stats)
            model.train()
            opt.zero_grad(set_to_none=True)
            loss = nt_xent(model(**a), model(**b))
            loss.backward()
            opt.step()
            if i >= 5:
                step_times.append(time.monotonic() - started)
        timings[architecture] = dict(
            step_seconds=float(np.mean(step_times)),
            maximum_step_seconds=max(step_times),
            projected_compute_seconds=SSL_STEPS * float(np.mean(step_times)) * 1.5,
            steps=SSL_STEPS,
            batch=SSL_BATCH,
            threads=4,
            trainable_parameters=sum(p.numel() for p in model.parameters() if p.requires_grad),
        )
    return timings
