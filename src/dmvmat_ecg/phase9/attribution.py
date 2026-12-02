"""Grad-CAM, input IG and fixed embedding interventions; no fitting code."""

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

VIEWS = ("limb", "V1-V3", "V4-V6", "temporal", "frequency")


def encoder(model):
    return model.encoder if hasattr(model, "cox_head") else model


def tensor_views(wave):
    """Differentiate through the same temporal/FFT definitions as frozen inputs."""
    n = wave.shape[-1]
    rms = torch.linalg.vector_norm(wave, dim=1) / np.sqrt(12)
    derivative = torch.abs(torch.diff(wave, dim=-1, prepend=wave[..., :1])).mean(1)
    rhythm = torch.stack((wave[:, 1], rms, derivative), dim=1)
    window = torch.tensor(np.hanning(n), dtype=torch.float64, device=wave.device)
    frequency = torch.fft.rfftfreq(n, d=0.01, device=wave.device)
    z = torch.fft.rfft(wave.double() * window, dim=-1)
    spectrum = torch.log1p(z.abs()[..., (frequency >= 0.5) & (frequency <= 40)] / np.sqrt(n)).to(
        wave.dtype
    )
    return dict(wave=wave, rhythm=rhythm, spectrum=spectrum)


def forward(model, batch):
    out = model(**batch)
    return out[:, None] if out.ndim == 1 else out


def from_wave(model, wave, batch):
    inputs = tensor_views(wave)
    if "covariates" in batch:
        inputs["covariates"] = batch["covariates"]
    return forward(model, inputs)


def cam(model, batch):
    """Return unnormalised positive CAM, embedding attribution and logits."""
    enc = encoder(model)
    acts, embeds, hooks = {}, {}, []
    for i in range(5):
        view = getattr(enc, f"view_{i + 1}")
        layer = (
            view.features[-1]
            if view.__class__.__name__ == "MultiScaleEncoder"
            else [m for m in view.features.modules() if isinstance(m, nn.Conv1d)][-1]
        )
        hooks.append(layer.register_forward_hook(lambda m, a, z, i=i: acts.__setitem__(i, z)))
        hooks.append(view.register_forward_hook(lambda m, a, z, i=i: embeds.__setitem__(i, z)))
    try:
        with torch.enable_grad():
            out = forward(model, batch)
            times, frequencies, importance = [], [], []
            for c in range(out.shape[1]):
                gradients = torch.autograd.grad(
                    out[:, c].sum(),
                    [acts[i] for i in range(5)] + [embeds[i] for i in range(5)],
                    retain_graph=c + 1 < out.shape[1],
                )
                maps = [
                    torch.relu((gradients[i].mean(-1, keepdim=True) * acts[i]).sum(1))
                    for i in range(5)
                ]
                times.append(
                    torch.stack(
                        [
                            F.interpolate(
                                z[:, None], size=1000, mode="linear", align_corners=False
                            )[:, 0]
                            for z in maps[:4]
                        ],
                        dim=1,
                    )
                    .detach()
                    .numpy()
                )
                frequencies.append(
                    F.interpolate(maps[4][:, None], size=396, mode="linear", align_corners=False)[
                        :, 0
                    ]
                    .detach()
                    .numpy()
                )
                importance.append(
                    torch.stack(
                        [(gradients[5 + i] * embeds[i]).abs().mean(1) for i in range(5)], dim=1
                    )
                    .detach()
                    .numpy()
                )
            return dict(
                cam=np.stack(times, 1),
                frequency=np.stack(frequencies, 1),
                gradact=np.stack(importance, 1),
                logits=out.detach().numpy(),
            )
    finally:
        for h in hooks:
            h.remove()


def integrated_gradients(model, batch, steps=50, chunk=5):
    if steps != 50:
        raise ValueError("The fixed analysis requires 50 integration nodes")
    wave = batch["wave"]
    with torch.no_grad():
        high, low = from_wave(model, wave, batch), from_wave(model, wave * 0, batch)
    result = torch.zeros((len(wave), high.shape[1], *wave.shape[1:]), dtype=wave.dtype)
    for start in range(0, steps, chunk):
        alpha = (torch.arange(start, min(start + chunk, steps), dtype=wave.dtype) + 0.5) / steps
        x = (alpha[:, None, None, None] * wave[None]).reshape(-1, *wave.shape[1:])
        x = x.detach().requires_grad_(True)
        expanded = dict(batch)
        if "covariates" in batch:
            expanded["covariates"] = batch["covariates"].repeat(len(alpha), 1)
        out = from_wave(model, x, expanded)
        for c in range(high.shape[1]):
            grad = torch.autograd.grad(out[:, c].sum(), x, retain_graph=c + 1 < high.shape[1])[0]
            result[:, c] += grad.reshape(len(alpha), *wave.shape).sum(0).detach() / steps
    result *= wave[:, None]
    delta = result.flatten(2).sum(-1) - (high - low)
    return result.numpy(), delta.numpy(), (high - low).numpy()


def view_means(model, batches):
    total, n = np.zeros((5, 64), np.float64), 0
    with torch.no_grad():
        for batch in batches:
            z = encoder(model).representations(
                **{k: batch[k] for k in ("wave", "rhythm", "spectrum")}
            )
            for i in range(5):
                total[i] += z[f"view_{i + 1}"].double().sum(0).numpy()
            n += len(batch["wave"])
    if not n:
        raise ValueError("No original training records")
    return (total / n).astype(np.float32), n


def ablated(model, batch, means, view):
    if not 0 <= view < 5 or np.asarray(means).shape != (5, 64):
        raise ValueError("Five 64-dimensional training means required")
    target = getattr(encoder(model), f"view_{view + 1}")
    mean = torch.tensor(means[view])
    hook = target.register_forward_hook(
        lambda m, a, z: mean.to(dtype=z.dtype, device=z.device)[None].expand_as(z)
    )
    try:
        with torch.no_grad():
            return forward(model, batch).numpy()
    finally:
        hook.remove()


def time_map(result, method):
    return result["cam"].mean(2) if method == "CAM" else np.abs(result["ig"]).mean(2)


def perturb(wave, maps, fraction, *, insertion=False, random=False, seed=99102):
    """Exact equal-length segment budget across all leads, no interpolation."""
    n = wave.shape[-1]
    if n != 1000 or fraction not in (0.05, 0.1, 0.2):
        raise ValueError("Fixed 100Hz/10s perturbation contract")
    score = np.asarray(maps).reshape(len(wave), 100, 10).mean(-1)
    order = (
        np.argsort(-score, axis=1, kind="stable")
        if not random
        else np.stack([np.random.default_rng(seed + i).permutation(100) for i in range(len(wave))])
    )
    selected = np.zeros((len(wave), 100), bool)
    np.put_along_axis(selected, order[:, : round(100 * fraction)], True, axis=1)
    selected = np.repeat(selected, 10, axis=1)
    keep = selected if insertion else ~selected
    return wave * torch.tensor(keep[:, None], dtype=wave.dtype)


def reset_groups(model):
    e = encoder(model)
    return [
        ("head", model.cox_head if hasattr(model, "cox_head") else e.prediction_head),
        ("fusion_2", e.fusion_2),
        ("fusion_1", e.fusion_1),
    ] + [(f"view_{i}", getattr(e, f"view_{i}")) for i in range(5, 0, -1)]


def randomize(module, seed):
    torch.manual_seed(seed)
    for m in module.modules():
        if hasattr(m, "reset_parameters"):
            m.reset_parameters()
    module.eval()
