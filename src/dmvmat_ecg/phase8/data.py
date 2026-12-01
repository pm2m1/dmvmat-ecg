"""Immutable first-exam development features; no raw or locked-test loader."""

import json
import os

import numpy as np
import torch
from numpy.lib.format import open_memmap

from dmvmat_ecg.phase4.safety import digest, new_json, sha
from dmvmat_ecg.phase7.datasets import CodeWaves
from dmvmat_ecg.preprocessing.signals import normalize, views

from .cohort import prepare
from .models import ssl_reference
from .safety import RUN
from .survival import fixed_horizons, structured


def prepare_features():
    path = RUN / "FEATURES_READY.json"
    if path.exists():
        r = json.loads(path.read_text())
        if sha(RUN / "DEVELOPMENT_COHORT.json") != r["cohort_sha256"]:
            raise PermissionError("Development cohort changed")
        for name, h in r["files"].items():
            if sha(RUN / "features" / name) != h:
                raise PermissionError("Development feature cache changed")
        return r
    if (RUN / "FEATURES_STARTED.json").exists():
        raise FileExistsError("Partial feature preparation preserved; no silent overwrite")
    cohort = prepare()
    new_json(
        RUN / "FEATURES_STARTED.json", dict(cohort_sha256=sha(RUN / "DEVELOPMENT_COHORT.json"))
    )
    rows = cohort["rows"]
    _, ref = ssl_reference("M4")
    _, flat = ssl_reference("flat")
    stats = ref["recipe"]["normalization"]
    if stats != flat["recipe"]["normalization"]:
        raise PermissionError("Encoders have inconsistent source normalization")
    folder = RUN / "features"
    folder.mkdir(mode=0o700)
    sample = views(normalize(np.zeros((1, 12, 1000), np.float32), stats))
    arrays = {}
    for name, value in zip(("wave", "rhythm", "spectrum"), sample, strict=True):
        p = folder / (name + ".npy")
        if p.exists():
            raise FileExistsError("Never overwrite development features")
        arrays[name] = open_memmap(
            p, mode="w+", dtype=np.float32, shape=(len(rows), *value.shape[1:])
        )
        os.chmod(p, 0o600)
    for role in ("ssl", "pool"):
        cache = CodeWaves(role)
        use = [i for i, r in enumerate(rows) if r["role"] == role]
        for start in range(0, len(use), 256):
            ix = use[start : start + 256]
            ids = [rows[i]["exam_id"] for i in ix]
            cache.guard.check(ids, role)
            raw = cache[[cache.lookup[r] for r in ids]]
            for name, v in zip(arrays, views(normalize(raw, stats)), strict=True):
                arrays[name][ix] = v
        print("PHASE8_FEATURE_ROLE_COMPLETE", role, len(use), flush=True)
    for value in arrays.values():
        value.flush()
    files = {p.name: sha(p) for p in folder.glob("*.npy")}
    train = [r for r in rows if r["split"] == "train"]
    ages = np.array([r["age"] for r in train], float)
    result = dict(
        schema="phase8-features-v1",
        files=files,
        normalization=stats,
        age_mean=float(ages.mean()),
        age_std=float(ages.std()),
        cohort_sha256=sha(RUN / "DEVELOPMENT_COHORT.json"),
        row_order_sha256=digest([r["exam_id"] for r in rows]),
        horizons=fixed_horizons(
            structured([r["event"] for r in train], [r["time"] for r in train])
        ),
    )
    new_json(path, result)
    return result


class Development:
    def __init__(self):
        self.receipt = json.loads((RUN / "FEATURES_READY.json").read_text())
        cohort = json.loads((RUN / "DEVELOPMENT_COHORT.json").read_text())
        if sha(RUN / "DEVELOPMENT_COHORT.json") != self.receipt["cohort_sha256"]:
            raise PermissionError("Cohort/feature identity mismatch")
        self.rows = cohort["rows"]
        self.parts = {
            role: np.array([i for i, r in enumerate(self.rows) if r["split"] == role])
            for role in ("train", "validation")
        }
        self.event = np.array([r["event"] for r in self.rows], bool)
        self.time = np.array([r["time"] for r in self.rows], float)
        self.covariates = np.array(
            [
                [(r["age"] - self.receipt["age_mean"]) / self.receipt["age_std"], r["sex"]]
                for r in self.rows
            ],
            np.float32,
        )
        self.arrays = {
            name: np.load(RUN / "features" / f"{name}.npy", mmap_mode="r", allow_pickle=False)
            for name in ("wave", "rhythm", "spectrum")
        }
        self.horizons = self.receipt["horizons"]
        if len({r["patient_id"] for r in self.rows}) != len(self.rows):
            raise PermissionError("One first exam per development patient required")

    def batch(self, indices):
        ix = np.asarray(indices, int)
        if (ix < 0).any() or (ix >= len(self.rows)).any():
            raise PermissionError("Outside development-only prefix")
        return {k: torch.from_numpy(np.array(v[ix], copy=True)) for k, v in self.arrays.items()} | {
            "covariates": torch.from_numpy(self.covariates[ix].copy())
        }
