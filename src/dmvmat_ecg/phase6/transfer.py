"""Declared provisional MAT/GMM interpretation and fixed validation-only FT."""

import copy
import json
import time

import numpy as np
import torch
from sklearn.mixture import GaussianMixture

from dmvmat_ecg.phase2.adaptation import state_hash
from dmvmat_ecg.phase3b.protocol import OPTIMIZER, seed
from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase4b.alignment import mk_mmd

from .data import Source, Target
from .metrics import measure
from .models import build
from .safety import ROOT, RUN, Scope
from .train import array, binding, infer


def class_ratio(z, y):
    ratios = []
    for j in range(y.shape[1]):
        if not np.isin(y[:, j], [0, 1]).all() or len(np.unique(y[:, j])) != 2:
            return None
        a, b = z[y[:, j] == 0], z[y[:, j] == 1]
        ca, cb = a.mean(0), b.mean(0)
        inter = float(np.square(ca - cb).mean())
        if inter <= 1e-12:
            return None
        within = (float(np.square(a - ca).mean()) + float(np.square(b - cb).mean())) / 2
        ratios.append(within / inter)
    return float(np.mean(ratios))


def mat_mask(source_reps, target_reps, y, random_seed=80202):
    """Explicit assumption, not certified as the unretrieved paper Algorithm 1."""
    names = list(source_reps)
    if names != list(target_reps) or len(names) < 2:
        raise ValueError("At least two consistently ordered modules required")
    scores = []
    for name in names:
        a, b = source_reps[name], target_reps[name]
        sc = class_ratio(b.detach().numpy(), y)
        if sc is None:
            return {n: False for n in names}, dict(
                status="ABSTAIN_UNSUPPORTED_GEOMETRY", scores=None
            )
        scores.append([float(mk_mmd(a, b)), sc])
    scores = np.asarray(scores)
    if not np.isfinite(scores).all():
        raise ValueError("Nonfinite module scores")
    scale = scores.std(0)
    if np.all(scale < 1e-12):
        return {n: False for n in names}, dict(
            status="ABSTAIN_IDENTICAL_SCORES", scores=scores.tolist()
        )
    standardized = (scores - scores.mean(0)) / np.maximum(scale, 1e-12)
    gmm = GaussianMixture(
        n_components=2,
        covariance_type="full",
        reg_covar=1e-6,
        n_init=10,
        random_state=random_seed,
        max_iter=200,
    ).fit(standardized)
    if not gmm.converged_:
        raise RuntimeError("GMM did not converge; no changed settings")
    assigned = gmm.predict(standardized)
    adapt = int(np.argmax(gmm.means_.sum(1)))
    return {n: bool(c == adapt) for n, c in zip(names, assigned, strict=True)}, dict(
        status="PROVISIONAL_PHASE6_GMM",
        scores=scores.tolist(),
        standardized=standardized.tolist(),
        assignments=assigned.tolist(),
        adapt_component=adapt,
        assumption="z-scored MMD/intra-inter ratio; higher sum centroid adapts; unverified paper fidelity",
    )


def fixed_fit(model, target, stats, s, d, budget, mask=None):
    started = time.monotonic()
    owners = model.selectable_modules()
    if mask is None:
        mask = {k: True for k in owners}
    if set(mask) != set(owners):
        raise ValueError("Mask/module identity mismatch")
    for name, module in owners.items():
        for p in module.parameters():
            p.requires_grad_(mask[name])
    for p in model.prediction_head.parameters():
        p.requires_grad_(True)
    original = {
        name: copy.deepcopy(module.state_dict())
        for name, module in owners.items()
        if not mask[name]
    }
    ids = target.ids("F", d, budget) + target.ids("G", d, budget)
    yy = torch.tensor(
        np.concatenate([target.labels("F", d, budget), target.labels("G", d, budget)]),
        dtype=torch.float32,
    )
    xx = target.batch(ids, stats)
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], **OPTIMIZER)
    losses = []
    fit_seed = seed([78501, s, d, budget])
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(fit_seed)
        generator = torch.Generator().manual_seed(fit_seed)
        for _ in range(200):
            batch = torch.randint(len(yy), (32,), generator=generator)
            model.train()
            for name, module in owners.items():
                if not mask[name]:
                    module.eval()
            optimizer.zero_grad(set_to_none=True)
            loss = torch.nn.functional.binary_cross_entropy_with_logits(
                model(**{k: v[batch] for k, v in xx.items()}), yy[batch]
            )
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite fixed-update loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(
                model.parameters(), float("inf"), error_if_nonfinite=True
            )
            optimizer.step()
            losses.append(float(loss.detach()))
            for name, state in original.items():
                if any(not torch.equal(v, owners[name].state_dict()[k]) for k, v in state.items()):
                    raise RuntimeError("Frozen parameter/BN drift")
    predictions = {}
    for role in ("A", "B"):
        ids = target.ids(role)
        predictions[role] = infer(
            model, lambda ix: target.batch([ids[i] for i in ix], stats), len(ids)
        )
    return predictions, dict(
        fit_seed=fit_seed,
        updates=200,
        mask=mask,
        history=losses,
        state_hash=state_hash(model),
        runtime_seconds=time.monotonic() - started,
    )


def target_job(source_name, domain, s, d, budget, selection="full"):
    torch.set_num_threads(4)
    scope = Scope()
    scope.install()
    if (
        domain not in ("CPSC", "Georgia", "Chapman-Ningbo")
        or d not in (16101, 16102, 16103)
        or budget not in (64, 128, 256)
    ):
        raise ValueError("Finite target roster only")
    if selection not in ("full", "mat"):
        raise ValueError("Only declared transfer policies")
    path = RUN / "sources" / (source_name + ".json")
    r = json.loads(path.read_text())
    variant = r["recipe"]["variant"]
    if r["recipe"]["seed"] != s or r["recipe"]["outputs"] != 2:
        raise PermissionError("Wrong source head/seed")
    cp = ROOT / r["checkpoint"]
    scope.extra_files.add(cp)
    if sha(cp) != r["checkpoint_sha256"]:
        raise PermissionError("Source checkpoint differs")
    name = f"{source_name}__{domain}_d{d}_b{budget}_{selection}"
    folder = RUN / "targets"
    folder.mkdir(mode=0o700, exist_ok=True)
    report = folder / (name + ".json")
    pred = folder / (name + ".npz")
    start = folder / (name + ".started.json")
    target = Target(domain)
    code = binding()
    recipe = dict(
        source_name=source_name,
        source_sha256=sha(cp),
        domain=domain,
        s=s,
        d=d,
        budget=budget,
        selection=selection,
        target_bundle=target.identity,
        code=code,
    )
    if report.exists():
        old = json.loads(report.read_text())
        if old["recipe"] != recipe or sha(pred) != old["predictions_sha256"]:
            raise PermissionError("Completed target binding differs")
        return name
    if start.exists() or pred.exists():
        raise FileExistsError("Partial target preserved")
    new_json(start, dict(recipe=recipe, started_unix=time.time()))
    saved = torch.load(cp, map_location="cpu", weights_only=True)
    model = build(variant, 2, s)
    model.load_state_dict(saved["state"], strict=True)
    model.eval()
    mask = None
    evidence = None
    if selection == "mat":
        source = Source(2)
        anchors = np.random.default_rng(80203 + s).choice(
            len(source.y["source_train"]), 128, replace=False
        )
        with torch.no_grad():
            a = model.representations(**source.batch("source_train", anchors))
            b = model.representations(
                **target.batch(target.ids("G", d, budget), r["normalization"])
            )
        mask, evidence = mat_mask(a, b, target.labels("G", d, budget))
    predictions, info = fixed_fit(model, target, r["normalization"], s, d, budget, mask)
    array(pred, **predictions)
    if binding() != code:
        raise PermissionError("Code changed during target fit")
    new_json(
        report,
        dict(
            recipe=recipe,
            status="COMPLETE",
            predictions_sha256=sha(pred),
            source_seed=s,
            draw_seed=d,
            budget=budget,
            normalization=r["normalization"],
            metrics={
                role: measure(target.labels(role), p, [0.5, 0.5], ("CD", "STTC"))
                for role, p in predictions.items()
            },
            evidence=evidence,
            **info,
        ),
    )
    print("PHASE6_TARGET_COMPLETE", name, flush=True)
    return name
