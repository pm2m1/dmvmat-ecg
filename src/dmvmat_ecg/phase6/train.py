"""Finite validation-only source jobs; completed fits are never repeated."""

import copy
import io
import json
import math
import os
import time
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader

from dmvmat_ecg.evaluation.metrics import thresholds_from_validation
from dmvmat_ecg.phase2.adaptation import state_hash
from dmvmat_ecg.phase3b.protocol import adopted_settings, seed
from dmvmat_ecg.phase4.safety import digest, new_json, sha
from dmvmat_ecg.phase4b.alignment import mk_mmd
from dmvmat_ecg.phase4b.train_alignment import TargetStream

from .data import Source, Target
from .metrics import measure
from .models import build
from .safety import CPSC, ROOT, RUN, Scope

VARIANTS = ("base", "M1", "M2", "M3", "M4", "M5", "flat", "xresnet")


def binding():
    paths = [
        Path(__file__).with_name(name)
        for name in ("models.py", "data.py", "train.py", "transfer.py", "metrics.py", "safety.py")
    ] + [ROOT / "docs/phase6/PHASE6_VALIDATION_PLAN.md"]
    paths += [
        ROOT / p
        for p in (
            "src/dmvmat_ecg/phase4b/alignment.py",
            "src/dmvmat_ecg/phase4b/train_alignment.py",
            "src/dmvmat_ecg/preprocessing/signals.py",
            "src/dmvmat_ecg/models/networks.py",
            "src/dmvmat_ecg/phase3b/protocol.py",
        )
    ]
    return {str(p.relative_to(ROOT)): sha(p) for p in sorted(paths)}


def array(path, **arrays):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        np.savez_compressed(f, **arrays)
        f.flush()
        os.fsync(f.fileno())


def checkpoint(path, payload):
    b = io.BytesIO()
    torch.save(payload, b)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(b.getvalue())
        f.flush()
        os.fsync(f.fileno())


def infer(model, batches, records):
    model.eval()
    chunks = []
    with torch.no_grad():
        for start in range(0, records, 128):
            p = model(**batches(np.arange(start, min(start + 128, records)))).sigmoid().numpy()
            chunks.append(p)
    p = np.concatenate(chunks)
    if not np.isfinite(p).all():
        raise FloatingPointError("Nonfinite validation prediction")
    return p


def representation_loss(a, b):
    if set(a) != set(b):
        raise ValueError("MMD module identities differ")
    return sum(mk_mmd(a[k], b[k]) for k in a)


def logits(model, features):
    if "fusion_2" in features:
        z = features["fusion_2"]
    else:
        z = torch.cat(list(features.values()), dim=1)
    return model.prediction_head(z)


def historical_classification(variant, s, scope, data):
    if variant not in ("M4", "flat", "xresnet") or s not in (101, 202):
        return None
    model_name = {"M4": "multiview", "flat": "flat_cnn", "xresnet": "xresnet101"}[variant]
    found = []
    for p in (ROOT / ("results/multiview" if variant == "M4" else "results/baseline")).glob(
        "*.json"
    ):
        r = json.loads(p.read_text())
        if r["model"] == model_name and r["stage"] == "full" and r["seed"] == s:
            found.append((p, r))
    if len(found) != 1:
        raise PermissionError("Ambiguous/missing historical report fit")
    p, r = found[0]
    cp = ROOT / "private/runs" / p.stem / "best.pt"
    val = cp.with_name("validation_best.npz")
    scope.extra_files.update((cp, val))
    if sha(cp) != r["best_hash"]:
        raise PermissionError("Historical source checkpoint differs")
    with np.load(val, allow_pickle=False) as a:
        y, pred, groups = a["y"], a["p"], a["patient_id"]
    if not np.array_equal(y, data.y["source_stop"]) or not np.array_equal(
        groups, data.groups["source_stop"]
    ):
        raise PermissionError("Historical fold9 membership/order differs")
    stats = measure(y, pred, r["thresholds"], ("NORM", "MI", "STTC", "CD", "HYP"))
    if abs(stats["macro"]["AUROC"] - r["validation_macro_auroc"]) > 1e-12:
        raise PermissionError("Historical validation metric does not reconcile")
    from dmvmat_ecg.data.store import CropDataset
    from dmvmat_ecg.training.engine import predict

    model = build(variant, 5, s)
    model.load_state_dict(torch.load(cp, map_location="cpu", weights_only=True), strict=True)
    ds = CropDataset(
        data.source.x["source_stop"],
        y,
        [int(v) for v in data.source.records["source_stop"]["ids"]],
        data.stats,
        training=False,
        multiview=variant == "M4",
        augmentation=False,
        seed=s,
        window=250 if variant == "xresnet" else 1000,
    )
    replay, _ = predict(model, ds, "cpu", 128)
    if (
        replay.dtype != pred.dtype
        or replay.shape != pred.shape
        or replay.tobytes() != pred.tobytes()
    ):
        raise RuntimeError("Historical fold9 replay differs; never replace an existing fit")
    return pred, dict(
        reused=True,
        checkpoint=str(cp.relative_to(ROOT)),
        checkpoint_sha256=sha(cp),
        selected_epoch=r["best_epoch"],
        state_hash=None,
        metrics=stats,
        thresholds=r["thresholds"],
        runtime_seconds=0,
        normalization=data.stats,
        validation_replay_bitwise=True,
    )


def historical_transfer(variant, s, mode, domain, scope, data):
    if variant != "M4" or (mode == "aligned" and domain != "CPSC"):
        return None
    if mode == "original":
        entries = json.loads((CPSC / "sources.json").read_text())
        entry = entries[str(s)]
        cp = CPSC / entry["checkpoint"]
        if sha(cp) != entry["sha256"]:
            raise PermissionError("Original Experiment4 source hash differs")
        model = build("M4", 2, s)
        saved = torch.load(cp, map_location="cpu", weights_only=True)
        model.load_state_dict(saved["state"], strict=True)
        if state_hash(model) != entry["state_hash"]:
            raise PermissionError("Original source state differs")
        if any(saved["normalization"][k] != data.stats[k] for k in ("mean", "std")):
            raise PermissionError("Original source normalization differs")
        p = infer(model, lambda ix: data.batch("source_stop", ix), len(data.y["source_stop"]))
        return p, dict(
            reused=True,
            checkpoint=str(cp.relative_to(ROOT)),
            checkpoint_sha256=sha(cp),
            state_hash=state_hash(model),
            selected_epoch=saved.get("selected_epoch"),
            metrics=measure(data.y["source_stop"], p, [0.5, 0.5], ("CD", "STTC")),
            thresholds=[0.5, 0.5],
            runtime_seconds=0,
            normalization=saved["normalization"],
        )
    if mode in ("plain", "placebo"):
        folder = ROOT / (
            "private/phase4c_retrain_run" if mode == "plain" else "private/phase4c_placebo_run"
        )
        name = ("retrain" if mode == "plain" else "placebo") + f"_s{s}"
        report = folder / "source_models" / (name + ".json")
        pred = folder / "source_models" / (name + "_fold9.npz")
        scope.extra_files.update((report, pred))
        old = json.loads(report.read_text())
        cp = folder / old["checkpoint"]
    elif mode == "aligned":
        folder = ROOT / "private/phase4b_run"
        report = folder / "aligned_sources" / f"lambda0.1_{s}.json"
        scope.extra_files.add(report)
        old = json.loads(report.read_text())
        cp = folder / old["checkpoint"]
        pred = None
    else:
        return None
    scope.extra_files.add(cp)
    if (
        sha(cp) != old["sha256"]
        or old["source_seed"] != s
        or old["lambda_value"] != (0 if mode == "plain" else 0.1)
    ):
        raise PermissionError("Existing source identity differs")
    if any(old["normalization"][key] != data.stats[key] for key in ("mean", "std")):
        raise PermissionError("Source normalization differs from frozen inputs")
    if pred is not None:
        with np.load(pred, allow_pickle=False) as a:
            p = a["p"]
    else:
        model = build("M4", 2, s)
        saved = torch.load(cp, map_location="cpu", weights_only=True)
        model.load_state_dict(saved["state"], strict=True)
        if state_hash(model) != old["state_hash"]:
            raise PermissionError("Existing source state differs")
        p = infer(model, lambda ix: data.batch("source_stop", ix), len(data.y["source_stop"]))
    if digest(p.tolist()) != old["fold9_predictions_sha256"]:
        raise PermissionError("Historical source validation array differs")
    return p, dict(
        reused=True,
        checkpoint=str(cp.relative_to(ROOT)),
        checkpoint_sha256=sha(cp),
        selected_epoch=old["selected_epoch"],
        state_hash=old["state_hash"],
        metrics=measure(data.y["source_stop"], p, [0.5, 0.5], ("CD", "STTC")),
        thresholds=[0.5, 0.5],
        runtime_seconds=0,
        normalization=old["normalization"],
    )


def source_job(variant, outputs, s, mode="classification", domain=None):
    if variant not in VARIANTS or outputs not in (2, 5):
        raise ValueError("Finite architecture roster only")
    if (
        outputs == 5
        and (mode != "classification" or domain is not None or s not in (101, 202, 303))
    ) or (
        outputs == 2
        and (
            mode not in ("aligned", "placebo", "plain", "original")
            or s not in (15101, 15102, 15103)
        )
    ):
        raise ValueError("Unregistered source recipe")
    if mode == "aligned" and domain not in ("CPSC", "Georgia", "Chapman-Ningbo"):
        raise ValueError("Aligned sources need the declared adaptation pool")
    torch.set_num_threads(4)
    scope = Scope()
    scope.install()
    name = f"{variant}_{outputs}_{s}_{mode}" + ("_domain_" + domain if domain else "")
    folder = RUN / "sources"
    folder.mkdir(mode=0o700, exist_ok=True)
    report = folder / (name + ".json")
    predpath = folder / (name + "_fold9.npz")
    cp = folder / (name + ".pt")
    code = binding()
    recipe = dict(variant=variant, outputs=outputs, seed=s, mode=mode, domain=domain, code=code)
    if report.exists():
        r = json.loads(report.read_text())
        if r.get("reused"):
            historical = ROOT / r["checkpoint"]
            if historical.suffix != ".pt" or not historical.is_relative_to(ROOT / "private"):
                raise PermissionError("Unsafe historical checkpoint reference")
            scope.extra_files.add(historical)
        if (
            r["recipe"] != recipe
            or sha(predpath) != r["predictions_sha256"]
            or sha(ROOT / r["checkpoint"]) != r["checkpoint_sha256"]
        ):
            raise PermissionError("Completed source identity differs")
        return name
    started = folder / (name + ".started.json")
    if any(p.exists() for p in (predpath, cp, started)):
        raise FileExistsError("Partial source preserved; no automatic repeat")
    new_json(started, dict(recipe=recipe, started_unix=time.time()))
    tick = time.monotonic()
    data = Source(outputs)
    old = (
        historical_classification(variant, s, scope, data)
        if outputs == 5
        else historical_transfer(variant, s, mode, domain, scope, data)
    )
    if old:
        p, r = old
    else:
        if variant == "base":
            raise PermissionError(
                "Base paper/Algorithm1 fidelity unresolved; no purported unchanged-base fit"
            )
        model = build(variant, outputs, s).cpu().float()
        optimizer = torch.optim.AdamW(model.parameters(), **adopted_settings()["source_optimizer"])
        schedule = torch.optim.lr_scheduler.OneCycleLR(
            optimizer,
            max_lr=0.01,
            epochs=50,
            steps_per_epoch=math.ceil(len(data.y["source_train"]) / 128),
            **adopted_settings()["source_schedule"],
        )
        target = Target(domain) if mode == "aligned" else None
        y = torch.tensor(data.y["source_train"], dtype=torch.float32)
        stream = TargetStream(
            len(target.u) if target else len(y), torch.Generator().manual_seed(seed([20261126, s]))
        )
        source_generator = torch.Generator().manual_seed(s)
        if outputs == 2:
            torch.manual_seed(s)
        history = []
        best = None
        best_state = None
        for epoch in range(50):
            model.train()
            losses = []
            g = torch.Generator().manual_seed(s + 100003 * epoch)
            if outputs == 5:
                loader = DataLoader(
                    np.arange(len(y)), batch_size=128, shuffle=True, generator=g, num_workers=0
                )
            else:
                order = torch.randperm(len(y), generator=source_generator)
                loader = [order[start : start + 128] for start in range(0, len(y), 128)]
            for ix in loader:
                optimizer.zero_grad(set_to_none=True)
                reps = model.representations(**data.batch("source_train", ix.numpy()))
                bce = nn.functional.binary_cross_entropy_with_logits(logits(model, reps), y[ix])
                loss = bce
                if outputs == 2 and mode != "original":
                    if target:
                        ids = [target.u[i] for i in stream.take(32)]
                        z = model.representations(**target.batch(ids, data.stats))
                    else:
                        z = model.representations(**data.batch("source_train", stream.take(32)))
                    if mode != "plain":
                        loss = loss + 0.1 * representation_loss(reps, z)
                if not torch.isfinite(loss):
                    raise FloatingPointError("Nonfinite source loss")
                loss.backward()
                torch.nn.utils.clip_grad_norm_(
                    model.parameters(), float("inf"), error_if_nonfinite=True
                )
                optimizer.step()
                schedule.step()
                losses.append(float(loss.detach()))
            p = infer(model, lambda ix: data.batch("source_stop", ix), len(data.y["source_stop"]))
            labels = ("NORM", "MI", "STTC", "CD", "HYP") if outputs == 5 else ("CD", "STTC")
            stats = measure(data.y["source_stop"], p, [0.5] * outputs, labels)
            bce_val = float(
                nn.functional.binary_cross_entropy(
                    torch.tensor(p).clamp(1e-7, 1 - 1e-7), torch.tensor(data.y["source_stop"])
                )
            )
            criterion = (
                (stats["macro"]["AUROC"],) if outputs == 5 else (stats["macro"]["AP"], -bce_val)
            )
            if any(v is None for v in criterion):
                raise ValueError("Unsupported source validation classes")
            improved = best is None or (
                criterion > best
                if outputs == 5
                else (
                    criterion[0] > best[0] + 1e-12
                    or (abs(criterion[0] - best[0]) <= 1e-12 and criterion[1] > best[1] + 1e-12)
                )
            )
            if improved:
                best = criterion
                best_state = copy.deepcopy(model.state_dict())
                best_p = p.copy()
                best_epoch = epoch + 1
            history.append(
                dict(
                    epoch=epoch + 1,
                    loss=float(np.mean(losses)),
                    macro=stats["macro"],
                    validation_BCE=bce_val,
                )
            )
            print(
                f"PHASE6_SOURCE {name} epoch={epoch + 1}/50 seconds={time.monotonic() - tick:.1f}",
                flush=True,
            )
        model.load_state_dict(best_state)
        model.eval()
        p = best_p
        thresholds = (
            thresholds_from_validation(data.y["source_stop"], p)
            if outputs == 5
            else [0.5] * outputs
        )
        checkpoint(
            cp,
            dict(
                state=best_state, normalization=data.stats, selected_epoch=best_epoch, recipe=recipe
            ),
        )
        r = dict(
            reused=False,
            checkpoint=str(cp.relative_to(ROOT)),
            checkpoint_sha256=sha(cp),
            selected_epoch=best_epoch,
            state_hash=state_hash(model),
            thresholds=thresholds,
            normalization=data.stats,
            history=history,
            metrics=measure(data.y["source_stop"], p, thresholds, labels),
            runtime_seconds=time.monotonic() - tick,
        )
    if binding() != code:
        raise PermissionError("Code changed during fit")
    array(predpath, p=p)
    r.update(
        recipe=recipe,
        predictions_sha256=sha(predpath),
        status="COMPLETE",
        validation_records=len(p),
        parameter_count=sum(v.numel() for v in build(variant, outputs, s).parameters()),
    )
    new_json(report, r)
    print("PHASE6_SOURCE_COMPLETE", name, flush=True)
    return name


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("variant", choices=VARIANTS)
    ap.add_argument("seed", type=int)
    ap.add_argument("--outputs", type=int, default=5)
    ap.add_argument(
        "--mode",
        default="classification",
        choices=("classification", "plain", "placebo", "aligned", "original"),
    )
    ap.add_argument("--domain", choices=("CPSC", "Georgia", "Chapman-Ningbo"))
    args = ap.parse_args()
    source_job(args.variant, args.outputs, args.seed, args.mode, args.domain)
