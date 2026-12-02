"""Resumable checkpoint-only validation explanations, guarded at every job."""

import argparse
import copy
import json
import os
import time
import traceback
from pathlib import Path

import numpy as np
import torch

from dmvmat_ecg.phase2.adaptation import state_hash
from dmvmat_ecg.phase4.safety import new_json, sha

from .attribution import (
    ablated,
    cam,
    forward,
    from_wave,
    integrated_gradients,
    perturb,
    randomize,
    reset_groups,
    time_map,
    view_means,
)
from .clinical import delineate
from .data import DOCS, RUN, Diagnosis, Prognosis, Scope, load_model, seal
from .statistics import correlation

BATCH = 16


def atomic_npz(path, **values):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if path.exists():
        raise FileExistsError("An existing analysis artifact is never overwritten")
    temp = path.with_suffix(".partial")
    if temp.exists():
        raise FileExistsError("Partial array preserved for explicit review")
    with temp.open("xb") as f:
        np.savez(f, **values)
        f.flush()
        os.fsync(f.fileno())
    temp.rename(path)


def binding():
    return {
        str(p.relative_to(DOCS.parents[1])): sha(p)
        for p in [*Path(__file__).parent.glob("*.py"), DOCS / "XAI_ANALYSIS_PLAN.md"]
    }


def dataset(kind):
    return Diagnosis() if kind in ("M4", "M5") else Prognosis()


def clinical_job(task):
    scope = Scope()
    scope.install()
    seal(scope)
    folder = RUN / f"clinical_{task}"
    folder.mkdir(parents=True, exist_ok=True)
    if (folder / "COMPLETE.json").exists():
        print("CLINICAL_ALREADY_COMPLETE", task, flush=True)
        return
    data = dataset("M5" if task == "diagnosis" else "E2")
    masks, measures, status = [], [], []
    for i, raw in enumerate(data.raw):
        m, v, s = delineate(raw)
        masks.append(m)
        measures.append(v)
        status.append(s)
        if (i + 1) % 250 == 0:
            print("DELINEATION", task, i + 1, "/", data.n, flush=True)
    path = folder / "segments.npz"
    atomic_npz(
        path,
        masks=np.array(masks),
        measures=np.array(measures),
        status=np.array(status, dtype="U64"),
    )
    new_json(
        folder / "COMPLETE.json",
        dict(
            N=data.n,
            file_sha256=sha(path),
            test_access=False,
            status_counts={s: status.count(s) for s in set(status)},
        ),
    )
    print("CLINICAL_COMPLETE", task, data.n, flush=True)


def perturbation_predictions(model, batch, result, absolute_start):
    c = result["logits"].shape[1]
    salient = np.zeros((2, 3, 2, len(batch["wave"]), c), np.float32)
    control = np.zeros((3, 2, len(batch["wave"]), c), np.float32)
    with torch.no_grad():
        zero = from_wave(model, batch["wave"] * 0, batch).numpy()
        for ki, k in enumerate((0.05, 0.1, 0.2)):
            for insertion in (False, True):
                # Global record index seeds, invariant to analysis batch size.
                random_wave = torch.cat(
                    [
                        perturb(
                            batch["wave"][i : i + 1],
                            np.zeros((1, 1000)),
                            k,
                            insertion=insertion,
                            random=True,
                            seed=99102 + absolute_start + i,
                        )
                        for i in range(len(batch["wave"]))
                    ]
                )
                control[ki, int(insertion)] = from_wave(model, random_wave, batch).numpy()
                for mi, method in enumerate(("CAM", "IG")):
                    maps = time_map(result, method)
                    for j in range(c):
                        altered = perturb(batch["wave"], maps[:, j], k, insertion=insertion)
                        salient[mi, ki, int(insertion), :, j] = from_wave(model, altered, batch)[
                            :, j
                        ]
    return dict(salient=salient, control=control, zero=zero)


def sanity(model, data, kind, folder):
    dest = folder / "sanity.npz"
    if dest.exists():
        return
    indices = np.sort(np.random.default_rng(99103).choice(data.n, 64, replace=False))
    batches = [indices[start : start + 8] for start in range(0, 64, 8)]
    original = []
    for ix in batches:
        b = data.batch(ix)
        r = cam(model, b)
        r["ig"] = integrated_gradients(model, b)[0]
        original.append(r)
    randomized = copy.deepcopy(model)
    output = []
    names = []
    for stage, (name, group) in enumerate(reset_groups(randomized)):
        randomize(group, 99102 + stage)
        current = []
        for ix, old in zip(batches, original, strict=True):
            b = data.batch(ix)
            r = cam(randomized, b)
            r["ig"] = integrated_gradients(randomized, b)[0]
            current.append(
                np.stack(
                    [
                        correlation(time_map(old, method), time_map(r, method))
                        for method in ("CAM", "IG")
                    ],
                    0,
                )
            )
        output.append(np.concatenate(current, axis=1))
        names.append(name)
        print("SANITY_STAGE", kind, folder.name, stage + 1, "/", 8, flush=True)
    atomic_npz(dest, correlations=np.stack(output), stages=np.array(names))


def job(kind, seed):
    scope = Scope()
    scope.install()
    seal(scope)  # All twelve hashes pass before loading any checkpoint.
    torch.set_num_threads(4)
    torch.use_deterministic_algorithms(True)
    folder = RUN / f"{kind}_{seed}"
    folder.mkdir(parents=True, exist_ok=True)
    complete = folder / "COMPLETE.json"
    if complete.exists():
        r = json.loads(complete.read_text())
        for name, h in r["files"].items():
            if sha(folder / name) != h:
                raise PermissionError("Completed XAI output changed")
        print("XAI_ALREADY_COMPLETE", kind, seed, flush=True)
        return
    start = time.monotonic()
    model, report = load_model(scope, kind, seed)
    original_state = state_hash(model)
    data = dataset(kind)
    p = folder / "training_means.npz"
    if not p.exists():
        means, count = view_means(model, data.training())
        atomic_npz(p, means=means, training_N=np.array(count))
    else:
        with np.load(p, allow_pickle=False) as a:
            means, count = a["means"], int(a["training_N"])
    print("TRAINING_EMBEDDING_MEANS", kind, seed, count, flush=True)
    for begin in range(0, data.n, BATCH):
        dest = folder / f"batch_{begin:06d}.npz"
        if dest.exists():
            if (
                not dest.with_suffix(".json").exists()
                or sha(dest) != json.loads(dest.with_suffix(".json").read_text())["sha256"]
            ):
                raise PermissionError("Unverified partial batch preserved")
            continue
        ix = np.arange(begin, min(begin + BATCH, data.n))
        batch = data.batch(ix)
        with torch.no_grad():
            exact = forward(model, batch)
            adapted = from_wave(model, batch["wave"], batch)
            if not torch.allclose(exact, adapted, atol=1e-4, rtol=1e-4):
                raise ArithmeticError("Differentiable view adapter does not match original model")
        r = cam(model, batch)
        r["ig"], r["ig_delta"], r["output_difference"] = integrated_gradients(model, batch)
        r["ablation"] = np.stack([ablated(model, batch, means, view) for view in range(5)])
        if kind in ("E1", "E2"):
            perm = np.random.default_rng(99102).permutation(data.n)
            results = []
            for col in range(2):
                altered = dict(batch)
                altered["covariates"] = batch["covariates"].clone()
                altered["covariates"][:, col] = torch.tensor(data.covariates[perm[ix], col])
                with torch.no_grad():
                    results.append(forward(model, altered).numpy())
            r["permutation"] = np.stack(results)
        r.update(perturbation_predictions(model, batch, r, begin))
        atomic_npz(dest, **r)
        new_json(dest.with_suffix(".json"), dict(sha256=sha(dest), first_index=begin, N=len(ix)))
        print(
            "XAI_BATCH",
            kind,
            seed,
            min(begin + BATCH, data.n),
            "/",
            data.n,
            "elapsed_s",
            round(time.monotonic() - start, 1),
            flush=True,
        )
    sanity(model, data, kind, folder)
    if state_hash(model) != original_state:
        raise PermissionError("Original model parameters/BatchNorm state changed during analysis")
    new_json(
        complete,
        dict(
            model=kind,
            seed=seed,
            N=data.n,
            training_mean_N=count,
            seconds=time.monotonic() - start,
            checkpoint_verified=True,
            model_state_unchanged=True,
            sampling=getattr(data, "sampling", None),
            files={p.name: sha(p) for p in folder.glob("*.npz")},
            public_binding=binding(),
            no_training=True,
            no_test_access=True,
            protected_input_opens=sorted(scope.access),
        ),
    )
    print("XAI_MODEL_COMPLETE", kind, seed, round(time.monotonic() - start, 1), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("job", "clinical"))
    p.add_argument("--kind", choices=("M5", "M4", "E2", "E1"))
    p.add_argument("--seed", type=int, choices=(101, 202, 303))
    p.add_argument("--task", choices=("diagnosis", "prognosis"))
    a = p.parse_args()
    try:
        if a.stage == "job":
            job(a.kind, a.seed)
        else:
            clinical_job(a.task)
    except Exception:
        RUN.mkdir(parents=True, exist_ok=True)
        p = RUN / f"FAILURE_{time.time_ns()}.txt"
        p.write_text(traceback.format_exc())
        raise


if __name__ == "__main__":
    main()
