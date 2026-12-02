"""New saliency controls, frozen M5 models and PTB-XL fold9 only."""

import argparse
import copy
import json
import time
import traceback

import numpy as np
import torch

from dmvmat_ecg.phase2.adaptation import state_hash
from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.attribution import from_wave, perturb, randomize, reset_groups
from dmvmat_ecg.phase9.data import load_model
from dmvmat_ecg.phase9.run import atomic_npz
from dmvmat_ecg.phase9.statistics import correlation
from dmvmat_ecg.phase9b.inputs import Fold9

from .gradients import saliency
from .inputs import RUN, Scope, recorded


def predictions(model, batch, maps):
    output = np.zeros((2, 3, 2, len(batch["wave"]), 5), np.float32)
    with torch.no_grad():
        for method, values in enumerate(maps):
            times = values.mean(2)
            for ki, k in enumerate((0.05, 0.1, 0.2)):
                for op in (0, 1):
                    for j in range(5):
                        wave = perturb(batch["wave"], times[:, j], k, insertion=bool(op))
                        output[method, ki, op, :, j] = from_wave(model, wave, batch)[:, j].numpy()
    return output


def randomisation(model, data, folder):
    path = folder / "sanity.npz"
    if path.exists():
        if sha(path) != json.loads(path.with_suffix(".json").read_text())["sha256"]:
            raise PermissionError("New sanity cache changed")
        return
    ix = np.sort(np.random.default_rng(99103).choice(data.n, 64, replace=False))
    original = []
    for index in ix:
        begin = index // 16 * 16
        with np.load(folder / f"batch_{begin:06d}.npz", allow_pickle=False) as a:
            original.append(
                np.stack([a[k][index - begin].mean(1) for k in ("gradient", "smoothgrad")])
            )
    original = np.stack(original, 1)  # [method, record, class, time]
    randomized = copy.deepcopy(model)
    correlations = []
    for stage, (name, group) in enumerate(reset_groups(randomized)):
        randomize(group, 99102 + stage)
        maps = []
        for begin in range(0, len(ix), 8):
            selected = ix[begin : begin + 8]
            maps.append(
                np.stack(
                    [
                        m.mean(2)
                        for m in saliency(randomized, data.convert(data.raw[selected]), selected)
                    ]
                )
            )
        maps = np.concatenate(maps, axis=1)
        correlations.append(correlation(original, maps))
        print("PHASE9C_RANDOMISATION", folder.name, name, flush=True)
    atomic_npz(path, correlations=np.stack(correlations), indices=ix)
    new_json(path.with_suffix(".json"), dict(sha256=sha(path)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, choices=(101, 202, 303), required=True)
    seed = parser.parse_args().seed
    scope = Scope()
    scope.install()
    torch.set_num_threads(4)
    torch.use_deterministic_algorithms(True)
    recorded(scope, "M5", seed)
    folder = RUN / f"M5_{seed}"
    folder.mkdir(exist_ok=True)
    if (folder / "COMPLETE.json").exists():
        r = json.loads((folder / "COMPLETE.json").read_text())
        if any(sha(folder / p) != h for p, h in r["files"].items()):
            raise PermissionError("Completed new control artifacts changed")
        print("PHASE9C_CONTROLS_ALREADY_COMPLETE", seed, flush=True)
        return
    data = Fold9()
    model, _ = load_model(scope, "M5", seed)
    original = state_hash(model)
    start = time.monotonic()
    for begin in range(0, data.n, 16):
        path = folder / f"batch_{begin:06d}.npz"
        if path.exists():
            if sha(path) != json.loads(path.with_suffix(".json").read_text())["sha256"]:
                raise PermissionError("New batch changed")
            continue
        indices = np.arange(begin, min(begin + 16, data.n))
        batch = data.convert(data.raw[indices])
        gradient, smooth = saliency(model, batch, indices)
        altered = predictions(model, batch, (gradient, smooth))
        atomic_npz(path, gradient=gradient, smoothgrad=smooth, salient=altered)
        new_json(
            path.with_suffix(".json"), dict(sha256=sha(path), first_index=begin, N=len(indices))
        )
        print(
            "PHASE9C_BATCH",
            seed,
            begin + len(indices),
            "/",
            data.n,
            "seconds",
            round(time.monotonic() - start, 1),
            flush=True,
        )
    randomisation(model, data, folder)
    if state_hash(model) != original:
        raise PermissionError("Original model parameters or BatchNorm state changed")
    new_json(
        folder / "COMPLETE.json",
        dict(
            seed=seed,
            N=data.n,
            seconds=time.monotonic() - start,
            model_state_unchanged=True,
            files={p.name: sha(p) for p in folder.glob("*.npz")},
        ),
    )
    print("PHASE9C_CONTROL_COMPLETE", seed, flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        RUN.mkdir(exist_ok=True, parents=True)
        (RUN / f"FAILURE_{time.time_ns()}.txt").write_text(traceback.format_exc())
        raise
