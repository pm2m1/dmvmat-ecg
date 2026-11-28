"""Existing non-test caches only; explicit membership before payload access."""

import json

import numpy as np
import torch

from dmvmat_ecg.phase4.safety import RecordGuard, sha
from dmvmat_ecg.phase4b.source_data import SourceData
from dmvmat_ecg.preprocessing.signals import normalize, views

from .safety import CHAPMAN, CPSC, GEORGIA, ROOT, SOURCE, require_source_folds


class Source:
    def __init__(self, outputs):
        for role in ("source_train", "source_stop"):
            r = json.loads((SOURCE / (role + "_records.json")).read_text())
            require_source_folds(r["folds"], role)
        self.source = SourceData()
        self.stats = json.loads((ROOT / "private/cache/standardization.json").read_text())
        self.y = {}
        self.groups = {}
        for role, original in (("source_train", "train"), ("source_stop", "validation")):
            with np.load(ROOT / f"private/cache/{original}_meta.npz", allow_pickle=False) as meta:
                require_source_folds(meta["fold"].tolist(), role)
                if [str(r) for r in meta["ecg_id"]] != self.source.records[role]["ids"]:
                    raise PermissionError("Original source label order differs")
                if not np.isin(meta["y"], [0, 1]).all() or meta["y"].shape != (
                    len(meta["fold"]),
                    5,
                ):
                    raise PermissionError("Source label schema differs")
                self.y[role] = meta["y"].astype(np.float32)
                self.groups[role] = meta["patient_id"].copy()
            if outputs == 2:
                # The frozen transfer proxy unions intentionally do not exhaust
                # the five-class benchmark's broad diagnostic superclasses.
                self.y[role] = self.source.y[role].copy()
        self.outputs = outputs
        self.cached = None
        if outputs == 2:
            from dmvmat_ecg.phase4c_placebo.data import SourceInputs

            self.cached = SourceInputs(self.source)
            self.stats = self.cached.norm.__dict__

    def batch(self, role, ix):
        if role not in ("source_train", "source_stop"):
            raise PermissionError("No fold10 data interface")
        if self.cached is not None:
            return self.cached.batch(role, ix)
        wave = normalize(np.array(self.source.x[role][ix], copy=True), self.stats)
        return {
            k: torch.tensor(v, dtype=torch.float32)
            for k, v in zip(("wave", "rhythm", "spectrum"), views(wave), strict=True)
        }


class Target:
    def __init__(self, domain):
        folders = {"CPSC": CPSC, "Georgia": GEORGIA, "Chapman-Ningbo": CHAPMAN}
        if domain not in folders:
            raise PermissionError("Only declared adaptation domains")
        self.folder = folders[domain]
        manifest = json.loads((self.folder / "MANIFEST.json").read_text())
        for name, h in manifest["files"].items():
            p = self.folder / name
            if not p.resolve().is_relative_to(self.folder) or p.resolve() != p or sha(p) != h:
                raise PermissionError("Adaptation bundle integrity differs")
        self.records = json.loads((self.folder / "records.json").read_text())
        self.guard = RecordGuard(
            self.records, json.loads((self.folder / "exclusion_hashes.json").read_text())
        )
        self.lookup = {r: i for i, r in enumerate(self.records)}
        split_path = (
            ROOT / "private/phase4_oracle_run/split.json"
            if domain == "CPSC"
            else self.folder / "split.json"
        )
        self.split = json.loads(split_path.read_text())
        if domain == "CPSC" and self.split["bundle_sha256"] != sha(self.folder / "MANIFEST.json"):
            raise PermissionError("Original CPSC validation split binding differs")
        self.episodes = json.loads((self.folder / "episodes.json").read_text())
        self.guard.check(self.records)
        used = {r for e in self.episodes.values() for k in ("F", "G") for r in e[k]}
        selected = set(self.split["A"] + self.split["B"])
        if (
            len(selected) != 1000
            or len(self.split["A"]) != 500
            or len(self.split["B"]) != 500
            or used & selected
        ):
            raise PermissionError("Validation/optimization overlap")
        self.guard.check(list(used | selected))
        self.u = sorted(set(self.records) - selected)
        self.x = np.load(self.folder / "signals.npy", mmap_mode="r", allow_pickle=False)
        self._y = np.load(self.folder / "labels.npy", mmap_mode="r", allow_pickle=False)
        self.identity = sha(self.folder / "MANIFEST.json")

    def ids(self, role, draw=None, budget=None):
        if role in ("A", "B"):
            return self.split[role]
        if role == "U":
            return self.u
        if role in ("F", "G") and draw in (16101, 16102, 16103) and budget in (64, 128, 256):
            return self.episodes[f"{draw}/B{budget}"][role]
        raise PermissionError("Unknown/out-of-scope target role")

    def index(self, ids):
        self.guard.check(ids)
        return np.array([self.lookup[r] for r in ids], int)

    def labels(self, role, draw=None, budget=None):
        if role == "U":
            raise PermissionError("Unlabelled target labels forbidden")
        y = np.array(self._y[self.index(self.ids(role, draw, budget))], copy=True)
        if role in ("F", "G") and not np.isin(y, [0, 1]).all():
            raise PermissionError("Unknown training labels cannot become negatives")
        return y

    def batch(self, ids, stats):
        ix = self.index(ids)
        wave = normalize(np.array(self.x[ix], copy=True), stats)
        return {
            k: torch.tensor(v, dtype=torch.float32)
            for k, v in zip(("wave", "rhythm", "spectrum"), views(wave), strict=True)
        }
