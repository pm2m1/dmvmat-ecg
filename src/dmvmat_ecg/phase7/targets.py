"""Phase6-equivalent fixed-update fits with explicit one-label CODE projection."""

import copy
import itertools
import time

import numpy as np
import torch

from dmvmat_ecg.phase2.adaptation import masked_bce, state_hash
from dmvmat_ecg.phase3b.models import inputs
from dmvmat_ecg.phase3b.protocol import OPTIMIZER, seed
from dmvmat_ecg.phase6.models import build


def policy_mask(model, architecture, method, s, d, b):
    owners = model.selectable_modules()
    if method == "full":
        return {n: True for n in owners}, dict(parameter_error=0)
    if method == "head":
        return {n: False for n in owners}, dict(parameter_error=0)
    if method != "random":
        raise ValueError("Only full/head/fixed random baseline")
    reference = build("M4", 2, s).selectable_modules()
    names = list(reference)
    chosen = names[int(np.random.default_rng(seed([97105, s, d, b])).integers(7))]
    cost = sum(p.numel() for p in reference[chosen].parameters())
    if architecture == "M4":
        mask = {n: n == chosen for n in owners}
    else:
        options = list(itertools.product((False, True), repeat=len(owners)))
        costs = [
            sum(
                sum(p.numel() for p in owners[n].parameters()) * v
                for n, v in zip(owners, option, strict=True)
            )
            for option in options
        ]
        ix = min(range(len(options)), key=lambda i: (abs(costs[i] - cost), i))
        mask = dict(zip(owners, options[ix], strict=True))
    actual = sum(p.numel() for n, m in owners.items() if mask[n] for p in m.parameters())
    return mask, dict(
        reference_module=chosen,
        reference_parameters=cost,
        adapted_parameters=actual,
        parameter_error=abs(actual - cost),
        exactly_parameter_matched=actual == cost,
    )


def fit(model, target, norm, s, d, budget, mask, *, loss_style="masked"):
    """No checkpoint selection; exactly200 updates and replacement batch32."""
    if budget not in (64, 128, 256) or loss_style not in ("masked", "dense"):
        raise ValueError("Unregistered adaptation settings")
    torch.set_num_threads(4)
    model = copy.deepcopy(model)
    owners = model.selectable_modules()
    if set(owners) != set(mask) or any(type(v) is not bool for v in mask.values()):
        raise ValueError("Complete Boolean module mask required")
    for n, m in owners.items():
        m.requires_grad_(mask[n])
    model.prediction_head.requires_grad_(True)
    for p in model.parameters():
        p.grad = None
    frozen = {n: copy.deepcopy(m.state_dict()) for n, m in owners.items() if not mask[n]}
    train = target.ids("F", d, budget) + target.ids("G", d, budget)
    yy = np.concatenate([target.labels("F", d, budget), target.labels("G", d, budget)])
    if (
        len(yy) != budget
        or yy.ndim != 2
        or yy.shape[1] not in (1, 2)
        or not np.isin(yy, [0, 1]).all()
    ):
        raise ValueError("Observed labelled budget; no unknown-to-negative conversion")
    outputs = yy.shape[1]
    y = torch.tensor(yy, dtype=torch.float32)
    observed = torch.ones(y.shape, dtype=torch.bool)
    xx = inputs(model, norm.transform(target.x[target.index(train)]))
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], **OPTIMIZER)
    fit_seed = seed([78501, s, d, budget])
    losses = []
    start = time.monotonic()
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(fit_seed)
        generator = torch.Generator().manual_seed(fit_seed)
        for _ in range(200):
            batch = torch.randint(budget, (32,), generator=generator)
            model.train()
            for n, m in owners.items():
                if not mask[n]:
                    m.eval()
            opt.zero_grad(set_to_none=True)
            logits = model(**{k: v[batch] for k, v in xx.items()})[:, :outputs]
            loss = (
                masked_bce(logits, y[batch], observed[batch])
                if loss_style == "masked"
                else torch.nn.functional.binary_cross_entropy_with_logits(logits, y[batch])
            )
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite adaptation loss")
            loss.backward()
            if any(
                p.grad is not None and not torch.isfinite(p.grad).all() for p in model.parameters()
            ):
                raise FloatingPointError("Nonfinite adaptation gradient")
            opt.step()
            if any(not torch.isfinite(p).all() for p in model.parameters()):
                raise FloatingPointError("Nonfinite adapted state")
            for n, state in frozen.items():
                if any(not torch.equal(v, owners[n].state_dict()[k]) for k, v in state.items()):
                    raise RuntimeError("Frozen parameter/BN drift")
            losses.append(float(loss.detach()))
    model.eval()
    predictions = {}
    for role in ("A", "B"):
        ids = target.ids(role)
        indices = target.index(ids)
        rows = []
        with torch.no_grad():
            for start_index in range(0, len(ids), 128):
                x = inputs(
                    model, norm.transform(target.x[indices[start_index : start_index + 128]])
                )
                rows.append(model(**x).sigmoid().numpy()[:, :outputs])
        p = np.concatenate(rows)
        if p.shape != (len(ids), outputs) or not np.isfinite(p).all():
            raise ValueError("Invalid validation-only probabilities")
        predictions[role] = p
    return (
        model,
        predictions,
        dict(
            fit_seed=fit_seed,
            updates=200,
            mask=mask,
            history=losses,
            state_hash=state_hash(model),
            runtime_seconds=time.monotonic() - start,
            outputs=outputs,
            code_head_projection="CD logit only" if outputs == 1 else "CD/STTC",
            loss_style=loss_style,
            frozen_parameters_and_bn_verified=True,
            head_always_trainable=True,
        ),
    )
