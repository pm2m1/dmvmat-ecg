"""Finite prognosis fits; no continuation into test prediction or scoring."""

import copy
import json
import math
import time
from pathlib import Path

import numpy as np
import torch

from dmvmat_ecg.phase2.adaptation import state_hash
from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase6.train import array, checkpoint

from .data import Development
from .models import CONDITIONS, CoxEncoder, initialize
from .safety import DOCS, ROOT, RUN, SEEDS
from .survival import baseline, cindex, cox_loss, evaluate, fit_cox, structured

OPTIMIZER = dict(lr=0.0003, weight_decay=0.01, betas=(0.9, 0.99), eps=1e-8)


def binding():
    paths = (
        list(Path(__file__).parent.glob("*.py"))
        + list(Path(__file__).parent.glob("*.cpp"))
        + [Path(__file__).with_name("requirements.txt")]
    )
    paths += [DOCS / "PHASE8_DEVELOPMENT_PLAN.md"]
    for folder in ("models", "preprocessing"):
        paths += list((ROOT / "src/dmvmat_ecg" / folder).rglob("*.py"))
    paths += [ROOT / "src/dmvmat_ecg/phase6/models.py", ROOT / "src/dmvmat_ecg/phase7/ssl.py"]
    # Later aggregate reporting code is not a numeric fit dependency.
    paths = [
        p for p in paths if p.name not in {"report.py", "protocol.py", "pipeline.py", "hashes.py"}
    ]
    return {str(p.relative_to(ROOT)): sha(p) for p in sorted(paths)}


def infer(model, data, indices):
    model.eval()
    parts = []
    with torch.no_grad():
        for start in range(0, len(indices), 512):
            parts.append(model(**data.batch(indices[start : start + 512])).numpy())
    result = np.concatenate(parts)
    if not np.isfinite(result).all():
        raise FloatingPointError("Nonfinite prognosis risk score")
    return result


def benchmark(ntrain, nval):
    path = RUN / "COMPUTE_BENCHMARK.json"
    if path.exists():
        return json.loads(path.read_text())
    torch.set_num_threads(4)
    torch.use_deterministic_algorithms(True)
    rng = np.random.default_rng(98102)
    batch = dict(
        wave=torch.tensor(rng.normal(size=(512, 12, 1000)), dtype=torch.float32),
        rhythm=torch.tensor(rng.normal(size=(512, 3, 1000)), dtype=torch.float32),
        spectrum=torch.tensor(rng.normal(size=(512, 12, 396)), dtype=torch.float32),
        covariates=torch.tensor(rng.normal(size=(512, 2)), dtype=torch.float32),
    )
    event, t = torch.tensor(rng.random(512) < 0.1), torch.tensor(rng.uniform(0, 8, 512))
    timings = {}
    for arch in ("M4", "flat"):
        model = CoxEncoder(arch, "E2", 101)
        opt = torch.optim.AdamW(model.parameters(), **OPTIMIZER)
        train_times, val_times = [], []
        for step in range(7):
            tick = time.monotonic()
            model.train()
            opt.zero_grad(set_to_none=True)
            loss = cox_loss(model(**batch), event, t)
            loss.backward()
            opt.step()
            train_seconds = time.monotonic() - tick
            tick = time.monotonic()
            model.eval()
            with torch.no_grad():
                model(**batch)
            if step >= 2:
                train_times.append(train_seconds)
                val_times.append(time.monotonic() - tick)
        timings[arch] = dict(
            train_batch_seconds=max(train_times),
            validation_batch_seconds=max(val_times),
            parameters=sum(p.numel() for p in model.parameters()),
        )

    # 2x contention allowance for two workers plus ten seconds per epoch for C-index/I/O.
    def estimate(n):
        return {
            a: 30
            * (
                2
                * (
                    math.ceil(n / 512) * v["train_batch_seconds"]
                    + math.ceil(nval / 512) * v["validation_batch_seconds"]
                )
                + 10
            )
            for a, v in timings.items()
        }

    full = estimate(ntrain)
    cap = ntrain
    if max(full.values()) > 21600:
        while cap > 512 and max(estimate(cap).values()) > 21600:
            cap -= 512
        if max(estimate(cap).values()) > 21600:
            raise RuntimeError("Validation overhead alone exceeds six hours; stop before fitting")
    result = dict(
        ntrain_available=ntrain,
        nvalidation=nval,
        training_cap=cap,
        subset_seed=98102,
        batch=512,
        epochs_max=30,
        workers=2,
        threads_each=4,
        timings=timings,
        full_estimate_seconds=full,
        adopted_estimate_seconds=estimate(cap),
        numeric_binding=binding(),
    )
    new_json(path, result)
    text = "# Fixed runtime benchmark before fitting\n\n"
    text += f"Training patients available: {ntrain}; validation: {nval}. "
    text += f"Common training cap: {cap}; label-blind PCG64 seed98102.\n\n"
    text += "Conservative maximum-30epoch seconds (two-worker contention allowance):\n\n"
    text += "| Architecture | Full cohort | Adopted cohort |\n|---|---:|---:|\n"
    for a in timings:
        text += f"|{a}|{full[a]:.1f}|{estimate(cap)[a]:.1f}|\n"
    text += "\nNo performance outcome was used for this resource decision.\n"
    (DOCS / "COMPUTE_PLAN.md").write_text(text)
    return result


def train_indices(data, bench):
    ix = data.parts["train"]
    if bench["training_cap"] < len(ix):
        ix = np.sort(np.random.default_rng(98102).choice(ix, bench["training_cap"], replace=False))
    return ix


def job(architecture, mode, initialization, seed):
    if (architecture, mode, initialization) not in CONDITIONS or seed not in SEEDS:
        raise ValueError("Unregistered prognosis fit")
    torch.set_num_threads(4)
    torch.use_deterministic_algorithms(True)
    name = f"{architecture}_{mode}_{initialization}_{seed}"
    folder = RUN / "fits"
    folder.mkdir(parents=True, mode=0o700, exist_ok=True)
    receipt, cp, pred = [folder / (name + suffix) for suffix in (".json", ".pt", ".npz")]
    recipe = dict(
        architecture=architecture,
        mode=mode,
        initialization=initialization,
        seed=seed,
        code=binding(),
        optimizer=OPTIMIZER,
        batch=512,
        max_epochs=30,
        cohort_sha256=sha(RUN / "DEVELOPMENT_COHORT.json"),
        benchmark_sha256=sha(RUN / "COMPUTE_BENCHMARK.json"),
    )
    # JSON normalization makes tuples explicit lists for a stable recipe comparison.
    recipe = json.loads(json.dumps(recipe))
    if receipt.exists():
        r = json.loads(receipt.read_text())
        if (
            r["recipe"] != recipe
            or sha(cp) != r["checkpoint_sha256"]
            or sha(pred) != r["predictions_sha256"]
        ):
            raise PermissionError("Existing prognosis fit differs")
        return name
    started = folder / (name + ".STARTED.json")
    if any(p.exists() for p in (cp, pred, started)):
        raise FileExistsError("Partial prognosis fit preserved; do not overwrite or retry silently")
    new_json(started, dict(recipe=recipe, started_unix=time.time()))
    tick = time.monotonic()
    data = Development()
    bench = json.loads((RUN / "COMPUTE_BENCHMARK.json").read_text())
    train = train_indices(data, bench)
    val = data.parts["validation"]
    model = initialize(architecture, mode, initialization, seed)
    opt = torch.optim.AdamW(model.parameters(), **OPTIMIZER)
    history, best, best_state, selected, stale = [], -np.inf, None, None, 0
    for epoch in range(30):
        order = np.random.default_rng(seed + 100003 * epoch).permutation(train)
        model.train()
        losses = []
        skipped = 0
        for start in range(0, len(order), 512):
            ix = order[start : start + 512]
            if not data.event[ix].any():
                skipped += 1
                continue
            opt.zero_grad(set_to_none=True)
            loss = cox_loss(
                model(**data.batch(ix)),
                torch.from_numpy(data.event[ix]),
                torch.from_numpy(data.time[ix]),
            )
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite Cox loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(
                model.parameters(), float("inf"), error_if_nonfinite=True
            )
            opt.step()
            losses.append(float(loss.detach()))
        eta = infer(model, data, val)
        score = cindex(data.event[val], data.time[val], eta)
        if score is None:
            raise ValueError("No comparable validation pairs")
        history.append(
            dict(
                epoch=epoch + 1,
                train_loss=float(np.mean(losses)),
                Harrell_C=score,
                event_free_batches_skipped=skipped,
                elapsed_seconds=time.monotonic() - tick,
            )
        )
        print("PHASE8_EPOCH", name, json.dumps(history[-1]), flush=True)
        if score > best + 1e-12:
            best, best_state, selected, stale = (
                score,
                copy.deepcopy(model.state_dict()),
                epoch + 1,
                0,
            )
        else:
            stale += 1
        if stale >= 5:
            break
    model.load_state_dict(best_state, strict=True)
    eta_val = infer(model, data, val)
    eta_train = infer(model, data, train)
    base = baseline(data.event[train], data.time[train], eta_train)
    train_y = structured(data.event[train], data.time[train])
    metrics, risk3 = evaluate(
        train_y, data.event[val], data.time[val], eta_val, base, data.horizons
    )
    checkpoint(
        cp,
        dict(
            state=model.state_dict(),
            baseline={
                k: np.asarray(v).tolist() if isinstance(v, np.ndarray) else v
                for k, v in base.items()
            },
            threshold=metrics["threshold"],
            recipe=recipe,
        ),
    )
    array(
        pred,
        eta=eta_val,
        risk3=risk3,
        train_eta=eta_train,
        train_indices=train,
        validation_indices=val,
    )
    new_json(
        receipt,
        dict(
            status="COMPLETE",
            recipe=recipe,
            history=history,
            selected_epoch=selected,
            metrics=metrics,
            state_hash=state_hash(model),
            checkpoint_sha256=sha(cp),
            predictions_sha256=sha(pred),
            runtime_seconds=time.monotonic() - tick,
        ),
    )
    print("PHASE8_FIT_COMPLETE", name, metrics["Harrell_C"], flush=True)
    return name


def gap_coordinates(x, training):
    """Numerical preconditioning of an unpenalized one-variable Cox model."""
    center, scale = float(np.mean(x[training, 0])), float(np.std(x[training, 0]))
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError("External age gap has no finite training variation")
    return (x - center) / scale, dict(mean=center, std=scale)


def preserve_array(path, **values):
    """Reuse a complete partial-operation artifact only after bitwise equality."""
    if path.exists():
        with np.load(path, allow_pickle=False) as old:
            if set(old.files) != set(values) or any(
                old[k].dtype != v.dtype
                or old[k].shape != v.shape
                or old[k].tobytes() != v.tobytes()
                for k, v in values.items()
            ):
                raise PermissionError("Existing baseline array differs; preserved unchanged")
    else:
        array(path, **values)


def baseline_jobs():
    path = RUN / "BASELINES.json"
    if path.exists():
        return json.loads(path.read_text())
    data = Development()
    bench = json.loads((RUN / "COMPUTE_BENCHMARK.json").read_text())
    train, val = train_indices(data, bench), data.parts["validation"]
    results = {}
    for name in ("B0", "external_age_gap"):
        use_train, use_val = train.copy(), val.copy()
        coordinates = None
        if name == "B0":
            x = data.covariates.astype(float)
        else:
            x = np.array([[np.nan if r["age_gap"] is None else r["age_gap"]] for r in data.rows])
            use_train = use_train[np.isfinite(x[use_train, 0])]
            use_val = use_val[np.isfinite(x[use_val, 0])]
            x, coordinates = gap_coordinates(x, use_train)
        beta, fit = fit_cox(x[use_train], data.event[use_train], data.time[use_train])
        eta_train, eta = x[use_train] @ beta, x[use_val] @ beta
        base = baseline(data.event[use_train], data.time[use_train], eta_train)
        metrics, risk3 = evaluate(
            structured(data.event[use_train], data.time[use_train]),
            data.event[use_val],
            data.time[use_val],
            eta,
            base,
            data.horizons,
        )
        preserve_array(
            RUN / f"{name}_validation.npz", eta=eta, risk3=risk3, validation_indices=use_val
        )
        results[name] = dict(
            beta=beta.tolist(),
            gap_coordinates=coordinates,
            fit=fit,
            metrics=metrics,
            training_N=len(use_train),
            validation_N=len(use_val),
            baseline={
                k: np.asarray(v).tolist() if isinstance(v, np.ndarray) else v
                for k, v in base.items()
            },
        )
    new_json(path, results)
    return results
