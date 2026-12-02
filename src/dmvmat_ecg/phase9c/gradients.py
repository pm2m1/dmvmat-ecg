"""Frozen-model gradients and fixed SmoothGrad; never model fitting."""

import numpy as np
import torch

from dmvmat_ecg.phase9.attribution import from_wave


def derivatives(model, wave, batch):
    x = wave.detach().requires_grad_(True)
    out = from_wave(model, x, batch)
    gradients = []
    for j in range(out.shape[1]):
        gradients.append(
            torch.autograd.grad(out[:, j].sum(), x, retain_graph=j + 1 < out.shape[1])[0].detach()
        )
    return torch.stack(gradients, 1)


def saliency(model, batch, indices, *, samples=25, chunk=5):
    if samples != 25:
        raise ValueError("Fixed Phase9c SmoothGrad sample count")
    wave = batch["wave"]
    clean = derivatives(model, wave, batch)
    # Same per-record noise for every model seed and randomisation stage.
    noise = np.stack(
        [
            np.random.default_rng(np.random.SeedSequence([99105, int(i)])).standard_normal(
                (samples, 12, 1000), dtype=np.float32
            )
            for i in indices
        ]
    )
    sigma = 0.1 * wave.std(-1, correction=0, keepdim=True)
    smooth = torch.zeros_like(clean)
    for start in range(0, samples, chunk):
        z = torch.from_numpy(noise[:, start : start + chunk]).permute(1, 0, 2, 3)
        x = (wave[None] + z * sigma[None]).reshape(-1, 12, 1000)
        g = derivatives(model, x, batch).reshape(len(z), len(wave), clean.shape[1], 12, 1000)
        smooth += g.sum(0) / samples
    return clean.abs().numpy(), smooth.abs().numpy()
