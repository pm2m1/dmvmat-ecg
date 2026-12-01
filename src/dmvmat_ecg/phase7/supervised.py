"""Initialize only encoders from SSL, then run the fixed Phase6 source recipe."""

import copy
import math
import time

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader

from dmvmat_ecg.evaluation.metrics import thresholds_from_validation
from dmvmat_ecg.phase2.adaptation import state_hash
from dmvmat_ecg.phase3b.protocol import adopted_settings
from dmvmat_ecg.phase6.metrics import measure
from dmvmat_ecg.phase6.models import build
from dmvmat_ecg.phase6.train import infer


def initialize(architecture, outputs, seed, encoder_state):
    model = build(architecture, outputs, seed).cpu().float()
    expected = {k for k in model.state_dict() if not k.startswith("prediction_head.")}
    if set(encoder_state) != expected:
        raise ValueError("SSL encoder/fusion key set differs; projection/head never transfer")
    own = model.state_dict()
    for k, v in encoder_state.items():
        if own[k].shape != v.shape:
            raise ValueError("Pretraining encoder shape differs")
        own[k] = v.detach().clone()
    model.load_state_dict(own, strict=True)
    return model


def train_source(model, data, seed, outputs, progress=None):
    """One BCE forward per update, as Phase6 original sources; no MMD term."""
    torch.set_num_threads(4)
    cfg = adopted_settings()
    opt = torch.optim.AdamW(model.parameters(), **cfg["source_optimizer"])
    schedule = torch.optim.lr_scheduler.OneCycleLR(
        opt,
        max_lr=0.01,
        epochs=50,
        steps_per_epoch=math.ceil(len(data.y["source_train"]) / 128),
        **cfg["source_schedule"],
    )
    y = torch.tensor(data.y["source_train"], dtype=torch.float32)
    source_generator = torch.Generator().manual_seed(seed)
    if outputs == 2:
        torch.manual_seed(seed)
    history = []
    best = None
    best_state = None
    start = time.monotonic()
    for epoch in range(50):
        model.train()
        losses = []
        if outputs == 5:
            loader = DataLoader(
                np.arange(len(y)),
                batch_size=128,
                shuffle=True,
                generator=torch.Generator().manual_seed(seed + 100003 * epoch),
                num_workers=0,
            )
        else:
            order = torch.randperm(len(y), generator=source_generator)
            loader = [order[i : i + 128] for i in range(0, len(y), 128)]
        for ix in loader:
            opt.zero_grad(set_to_none=True)
            loss = nn.functional.binary_cross_entropy_with_logits(
                model(**data.batch("source_train", ix.numpy())), y[ix]
            )
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite supervised source loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(
                model.parameters(), float("inf"), error_if_nonfinite=True
            )
            opt.step()
            schedule.step()
            losses.append(float(loss.detach()))
        p = infer(model, lambda ix: data.batch("source_stop", ix), len(data.y["source_stop"]))
        labels = ("NORM", "MI", "STTC", "CD", "HYP") if outputs == 5 else ("CD", "STTC")
        m = measure(data.y["source_stop"], p, [0.5] * outputs, labels)
        bce = float(
            nn.functional.binary_cross_entropy(
                torch.tensor(p).clamp(1e-7, 1 - 1e-7), torch.tensor(data.y["source_stop"])
            )
        )
        criterion = (m["macro"]["AUROC"],) if outputs == 5 else (m["macro"]["AP"], -bce)
        if any(v is None for v in criterion):
            raise ValueError("Unsupported source validation label")
        improved = best is None or (
            criterion > best
            if outputs == 5
            else criterion[0] > best[0] + 1e-12
            or (abs(criterion[0] - best[0]) <= 1e-12 and criterion[1] > best[1] + 1e-12)
        )
        if improved:
            best = criterion
            best_state = copy.deepcopy(model.state_dict())
            best_p = p.copy()
            best_epoch = epoch + 1
        history.append(
            dict(epoch=epoch + 1, loss=float(np.mean(losses)), macro=m["macro"], validation_BCE=bce)
        )
        if progress:
            progress(epoch + 1, time.monotonic() - start)
    model.load_state_dict(best_state)
    model.eval()
    thresholds = (
        thresholds_from_validation(data.y["source_stop"], best_p) if outputs == 5 else [0.5, 0.5]
    )
    return (
        model,
        best_p,
        dict(
            selected_epoch=best_epoch,
            history=history,
            thresholds=thresholds,
            state_hash=state_hash(model),
            runtime_seconds=time.monotonic() - start,
            metrics=measure(data.y["source_stop"], best_p, thresholds, labels),
        ),
    )
