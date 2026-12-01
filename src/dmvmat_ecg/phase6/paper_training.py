"""Isolated paper-based additions; never modify the running classification code."""

import copy
import json
import math
import time

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader

from dmvmat_ecg.evaluation.metrics import thresholds_from_validation
from dmvmat_ecg.phase2.adaptation import masked_bce, state_hash
from dmvmat_ecg.phase3b.protocol import adopted_settings, seed
from dmvmat_ecg.phase4.safety import digest, new_json, sha
from dmvmat_ecg.phase4b.train_alignment import TargetStream

from .data import Source, Target
from .metrics import measure
from .models import build
from .paper import BASE_NAME, module_loss, module_mask
from .reuse import historical_target
from .safety import ROOT, RUN, Scope
from .serialization import validated_metadata
from .train import array, binding, checkpoint, historical_transfer, infer, logits
from .transfer import fixed_fit


def paper_binding():
    values = binding()
    for p in (
        ROOT / "src/dmvmat_ecg/phase6/paper.py",
        ROOT / "src/dmvmat_ecg/phase6/reuse.py",
        __file__,
        ROOT / "docs/phase6/BASE_FIDELITY_REVIEW.md",
    ):
        from pathlib import Path

        p = Path(p)
        values[str(p.relative_to(ROOT))] = sha(p)
    for name in (
        "src/dmvmat_ecg/phase2/adaptation.py",
        "src/dmvmat_ecg/phase4c_placebo/target.py",
        "src/dmvmat_ecg/phase3b/models.py",
        "src/dmvmat_ecg/phase3b/roles.py",
    ):
        values[name] = sha(ROOT / name)
    return values


def source_name(variant, outputs, s, domain, mode="aligned"):
    return f"paper_{variant}_{outputs}_{s}_" + (
        "classification"
        if outputs == 5
        else "placebo"
        if mode == "placebo"
        else "aligned1_" + domain
    )


def reuse_lambda1(variant, s, scope, data):
    if variant != "M4":
        return None
    folder = ROOT / "private/phase4b_run"
    path = folder / "aligned_sources" / f"lambda1_{s}.json"
    scope.extra_files.add(path)
    r = json.loads(path.read_text())
    cp = folder / r["checkpoint"]
    scope.extra_files.add(cp)
    if sha(cp) != r["sha256"] or r["lambda_value"] != 1 or r["source_seed"] != s:
        raise PermissionError("Historical lambda1 source differs")
    saved = torch.load(cp, map_location="cpu", weights_only=True)
    if any(saved["normalization"][k] != data.stats[k] for k in ("mean", "std")):
        raise PermissionError("Normalization differs from existing lambda1 source")
    model = build("M4", 2, s)
    model.load_state_dict(saved["state"], strict=True)
    model.eval()
    if state_hash(model) != r["state_hash"]:
        raise PermissionError("Existing lambda1 state differs")
    with torch.no_grad():
        p = (
            model(**data.batch("source_stop", np.arange(len(data.y["source_stop"]))))
            .sigmoid()
            .numpy()
        )
    if digest(p.tolist()) != r["fold9_predictions_sha256"]:
        raise RuntimeError("Existing lambda1 fold9 replay differs")
    return p, dict(
        checkpoint=str(cp.relative_to(ROOT)),
        checkpoint_sha256=sha(cp),
        selected_epoch=r["selected_epoch"],
        state_hash=r["state_hash"],
        normalization=saved["normalization"],
        thresholds=[0.5, 0.5],
        metrics=measure(data.y["source_stop"], p, [0.5, 0.5], ("CD", "STTC")),
        reused=True,
        runtime_seconds=0,
        validation_replay_bitwise=True,
    )


def source_job(variant, outputs, s, domain=None, mode="aligned"):
    if variant not in ("base", "M4", "M5") or outputs not in (2, 5):
        raise ValueError("Finite paper roster")
    if outputs == 5 and (variant != "base" or s not in (101, 202, 303) or domain is not None):
        raise ValueError("Only Base classification needs a new paper-engine fit")
    if outputs == 2 and (
        s not in (15101, 15102, 15103)
        or mode not in ("aligned", "placebo")
        or (mode == "aligned" and domain not in ("CPSC", "Georgia", "Chapman-Ningbo"))
        or (mode == "placebo" and (domain is not None or variant == "base"))
    ):
        raise ValueError("Unknown source seed/domain")
    torch.set_num_threads(4)
    scope = Scope()
    scope.install()
    name = source_name(variant, outputs, s, domain, mode)
    folder = RUN / "sources"
    folder.mkdir(mode=0o700, exist_ok=True)
    report = folder / (name + ".json")
    pred = folder / (name + "_fold9.npz")
    cp = folder / (name + ".pt")
    code = paper_binding()
    recipe = dict(
        variant=variant,
        outputs=outputs,
        seed=s,
        mode="classification" if outputs == 5 else mode,
        domain=domain,
        domain_coefficient=0 if outputs == 5 else 0.1 if mode == "placebo" else 1,
        code=code,
        engine="paper-reimplementation",
    )
    if report.exists():
        r = json.loads(report.read_text())
        scope.extra_files.add(ROOT / r["checkpoint"])
        if (
            r["recipe"] != recipe
            or sha(pred) != r["predictions_sha256"]
            or sha(ROOT / r["checkpoint"]) != r["checkpoint_sha256"]
        ):
            raise PermissionError("Paper source resume differs")
        return name
    start = folder / (name + ".started.json")
    if any(p.exists() for p in (cp, pred, start)):
        raise FileExistsError("Partial paper fit preserved")
    data = Source(outputs)
    target = Target(domain) if outputs == 2 and mode == "aligned" else None
    if target:
        excluded = set(target.split["A"] + target.split["B"])
        target.u = [
            r for r in target.records if r not in excluded
        ]  # preserve historical U ordering
    new_json(start, dict(recipe=recipe, started_unix=time.time()))
    tick = time.monotonic()
    old = (
        historical_transfer(variant, s, "placebo", None, scope, data)
        if outputs == 2 and mode == "placebo"
        else reuse_lambda1(variant, s, scope, data)
        if outputs == 2 and domain == "CPSC"
        else None
    )
    if old:
        p, r = old
    else:
        model = build(variant, outputs, s).cpu().float()
        optimizer = torch.optim.AdamW(model.parameters(), **adopted_settings()["source_optimizer"])
        y = torch.tensor(data.y["source_train"])
        vy = data.y["source_stop"]
        schedule = torch.optim.lr_scheduler.OneCycleLR(
            optimizer,
            max_lr=0.01,
            epochs=50,
            steps_per_epoch=math.ceil(len(y) / 128),
            **adopted_settings()["source_schedule"],
        )
        sg = torch.Generator().manual_seed(s)
        stream = TargetStream(
            len(target.u) if target else len(y), torch.Generator().manual_seed(seed([20261126, s]))
        )
        if outputs == 2:
            torch.manual_seed(s)
        history = []
        best = None
        selected = None
        labels = ("NORM", "MI", "STTC", "CD", "HYP") if outputs == 5 else ("CD", "STTC")
        for epoch in range(50):
            model.train()
            if outputs == 5:
                batches = DataLoader(
                    np.arange(len(y)),
                    batch_size=128,
                    shuffle=True,
                    num_workers=0,
                    generator=torch.Generator().manual_seed(s + 100003 * epoch),
                )
            else:
                order = torch.randperm(len(y), generator=sg)
                batches = [order[i : i + 128] for i in range(0, len(y), 128)]
            losses = []
            domains = []
            for ix in batches:
                optimizer.zero_grad(set_to_none=True)
                reps = model.representations(**data.batch("source_train", ix.numpy()))
                source_logits = logits(model, reps)
                loss = (
                    nn.functional.binary_cross_entropy_with_logits(source_logits, y[ix])
                    if outputs == 5
                    else masked_bce(source_logits, y[ix], torch.ones_like(y[ix], dtype=torch.bool))
                )
                if outputs == 2:
                    if target:
                        ids = [target.u[i] for i in stream.take(32)]
                        second = model.representations(**target.batch(ids, data.stats))
                    else:
                        second = model.representations(
                            **data.batch("source_train", stream.take(32))
                        )
                    domain_loss = module_loss(reps, second)
                    loss = loss + (0.1 if mode == "placebo" else 1) * domain_loss
                    domains.append(float(domain_loss.detach()))
                if not torch.isfinite(loss):
                    raise FloatingPointError("Nonfinite paper source loss")
                loss.backward()
                torch.nn.utils.clip_grad_norm_(
                    model.parameters(), float("inf"), error_if_nonfinite=True
                )
                optimizer.step()
                schedule.step()
                losses.append(float(loss.detach()))
            if outputs == 5:
                p = infer(model, lambda ix: data.batch("source_stop", ix), len(vy))
            else:
                model.eval()
                with torch.no_grad():
                    val_logits = model(**data.batch("source_stop", np.arange(len(vy))))
                    p = val_logits.sigmoid().numpy()
            stats = measure(vy, p, [0.5] * outputs, labels)
            if outputs == 2:
                with torch.no_grad():
                    bce = float(
                        masked_bce(
                            val_logits, torch.tensor(vy), torch.ones(vy.shape, dtype=torch.bool)
                        )
                    )
            else:
                bce = float(
                    nn.functional.binary_cross_entropy(
                        torch.tensor(p).clamp(1e-7, 1 - 1e-7), torch.tensor(vy)
                    )
                )
            criterion = (stats["macro"]["AUROC"],) if outputs == 5 else (stats["macro"]["AP"], -bce)
            if best is None or (
                criterion > best
                if outputs == 5
                else criterion[0] > best[0] + 1e-12
                or (abs(criterion[0] - best[0]) <= 1e-12 and criterion[1] > best[1] + 1e-12)
            ):
                best = criterion
                state = copy.deepcopy(model.state_dict())
                retained = p.copy()
                selected = epoch + 1
            history.append(
                dict(
                    epoch=epoch + 1,
                    loss=float(np.mean(losses)),
                    domain_MMD=float(np.mean(domains)) if domains else 0,
                    macro=stats["macro"],
                    validation_BCE=bce,
                )
            )
            print(
                f"PHASE6_PAPER_SOURCE {name} epoch={epoch + 1}/50 seconds={time.monotonic() - tick:.1f}",
                flush=True,
            )
        model.load_state_dict(state)
        model.eval()
        p = retained
        threshold = thresholds_from_validation(vy, p) if outputs == 5 else [0.5, 0.5]
        checkpoint(
            cp, dict(state=state, normalization=data.stats, selected_epoch=selected, recipe=recipe)
        )
        r = dict(
            checkpoint=str(cp.relative_to(ROOT)),
            checkpoint_sha256=sha(cp),
            selected_epoch=selected,
            state_hash=state_hash(model),
            normalization=data.stats,
            thresholds=threshold,
            history=history,
            metrics=measure(vy, p, threshold, labels),
            runtime_seconds=time.monotonic() - tick,
            reused=False,
        )
    if paper_binding() != code:
        raise PermissionError("Paper implementation changed during source fit")
    array(pred, p=p)
    r.update(
        recipe=recipe,
        status="COMPLETE",
        predictions_sha256=sha(pred),
        validation_records=len(p),
        parameter_count=sum(p.numel() for p in build(variant, outputs, s).parameters()),
        display_name=BASE_NAME if variant == "base" else variant,
    )
    new_json(report, r)
    print("PHASE6_PAPER_SOURCE_COMPLETE", name, flush=True)
    return name


def target_job(source_name, domain, s, d, budget, selection="full"):
    torch.set_num_threads(4)
    scope = Scope()
    scope.install()
    r = json.loads((RUN / "sources" / (source_name + ".json")).read_text())
    if r["recipe"]["outputs"] != 2 or r["recipe"]["seed"] != s or selection not in ("full", "mat"):
        raise PermissionError("Invalid paper transfer recipe")
    cp = ROOT / r["checkpoint"]
    scope.extra_files.add(cp)
    if sha(cp) != r["checkpoint_sha256"]:
        raise PermissionError("Source weights changed")
    model = build(r["recipe"]["variant"], 2, s)
    saved = torch.load(cp, map_location="cpu", weights_only=True)
    model.load_state_dict(saved["state"], strict=True)
    model.eval()
    target = Target(domain)
    code = paper_binding()
    name = f"{source_name}__{domain}_d{d}_b{budget}_{selection}"
    folder = RUN / "targets"
    folder.mkdir(mode=0o700, exist_ok=True)
    rp = folder / (name + ".json")
    pp = folder / (name + ".npz")
    start = folder / (name + ".started.json")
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
        engine="paper-MAT",
    )
    if rp.exists():
        old = json.loads(rp.read_text())
        if old["recipe"] != recipe or sha(pp) != old["predictions_sha256"]:
            raise PermissionError("Stored target binding differs")
        return name
    if start.exists() or pp.exists():
        raise FileExistsError("Partial target preserved")
    new_json(start, dict(recipe=recipe, started_unix=time.time()))
    mask = evidence = None
    if selection == "mat":
        source = Source(2)
        anchor = np.random.default_rng(80203 + s).choice(
            len(source.y["source_train"]), 128, replace=False
        )
        ids = target.ids("F", d, budget) + target.ids("G", d, budget)
        yy = np.concatenate([target.labels("F", d, budget), target.labels("G", d, budget)])
        with torch.no_grad():
            a = model.representations(**source.batch("source_train", anchor))
            b = model.representations(**target.batch(ids, r["normalization"]))
        mask, evidence = module_mask(a, b, yy)
    old = historical_target(r, target, domain, s, d, budget, scope, selection)
    if old:
        predictions, info = old
    elif selection == "full" and r["recipe"]["variant"] in ("M4", "M5"):
        from dmvmat_ecg.phase3b.roles import Normalization
        from dmvmat_ecg.phase4c_placebo.target import full_fit

        model.input_schema = "ecg-12x1000"
        _, predictions, info = full_fit(
            target, s, d, budget, model, Normalization(**r["normalization"]), sha(cp)
        )
    else:
        predictions, info = fixed_fit(model, target, r["normalization"], s, d, budget, mask)
    array(pp, **predictions)
    if paper_binding() != code:
        raise PermissionError("Changed paper transfer code")
    new_json(
        rp,
        validated_metadata(
            info,
            dict(
                recipe=recipe,
                status="COMPLETE",
                predictions_sha256=sha(pp),
                source_seed=s,
                draw_seed=d,
                budget=budget,
                normalization=r["normalization"],
                evidence=evidence,
                metrics={
                    role: measure(target.labels(role), p, [0.5, 0.5], ("CD", "STTC"))
                    for role, p in predictions.items()
                },
            ),
        ),
    )
    print("PHASE6_PAPER_TARGET_COMPLETE", name, flush=True)
    return name
