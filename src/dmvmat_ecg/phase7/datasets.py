"""Processed CODE role caches plus the unchanged existing adaptation bundles."""

import json

import numpy as np

from dmvmat_ecg.phase4.safety import digest, sha
from dmvmat_ecg.phase6.data import Target as HistoricalTarget

from .contract import CODE
from .patients import RowGuard
from .ssl import features
from .units import CACHE_NAME, STORED_TO_MV


class CodeWaves:
    def __init__(self, role):
        if role not in ("ssl", "pool"):
            raise PermissionError("No test cache in Part A")
        ready = json.loads((CODE / "ADAPTATION_AND_SSL_READY.json").read_text())
        if (
            ready["summary"].get("cache_version") != CACHE_NAME
            or ready["summary"].get("physical_factor_to_mv") != STORED_TO_MV
        ):
            raise PermissionError("CODE cache does not implement the adopted units amendment")
        for name, h in ready["files"].items():
            if sha(CODE / name) != h:
                raise PermissionError("CODE identity/role binding changed")
        assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
        self.guard = RowGuard(assignment)
        self.role = role
        self.rows = json.loads((CODE / (role + "_ELIGIBLE_INDEX.json")).read_text())
        self.records = [r["exam_id"] for r in self.rows]
        self.patients = [r["patient_id"] for r in self.rows]
        self.guard.check(self.records, role)
        self.lookup = {r: i for i, r in enumerate(self.records)}
        self.arrays = {}
        for part in {r["part"] for r in self.rows}:
            folder = CODE / CACHE_NAME / str(part)
            manifest = json.loads((folder / "COMPLETE.json").read_text())
            name = role + "_x.npy"
            if sha(folder / name) != manifest["files"][name]:
                raise PermissionError("CODE role waveform cache differs")
            self.arrays[part] = np.load(folder / name, mmap_mode="r", allow_pickle=False)
        self.identity = sha(CODE / "ADAPTATION_AND_SSL_READY.json")

    def __len__(self):
        return len(self.records)

    def __getitem__(self, indices):
        scalar = np.isscalar(indices)
        indices = [int(indices)] if scalar else [int(i) for i in indices]
        if any(i < 0 or i >= len(self.rows) for i in indices):
            raise PermissionError("Outside eligible role prefix")
        self.guard.check([self.records[i] for i in indices], self.role)
        rows = [self.rows[i] for i in indices]
        result = np.stack([self.arrays[r["part"]][r["index"]] for r in rows])
        return result[0] if scalar else result


class CodeTarget:
    def __init__(self):
        self.x = CodeWaves("pool")
        self.records = self.x.records
        self.lookup = self.x.lookup
        self.identity = self.x.identity
        roles = json.loads((CODE / "POOL_ROLES.json").read_text())
        self.split, self.episodes = roles["split"], roles["episodes"]
        labels = json.loads((CODE / "POOL_LABELS.json").read_text())
        if set(labels) != set(self.records):
            raise PermissionError("Pool labels/physical IDs mismatch")
        self._y = np.array([[labels[r]["y"]] for r in self.records], np.float32)
        groups = {r: g for r, g in zip(self.records, self.x.patients, strict=True)}
        used = {groups[r] for e in self.episodes.values() for k in ("F", "G") for r in e[k]}
        a = {groups[r] for r in self.split["A"]}
        b = {groups[r] for r in self.split["B"]}
        if a & b or used & (a | b):
            raise PermissionError("CODE patient leakage")
        self.u = [r for r in self.records if groups[r] not in a | b]

    def ids(self, role, draw=None, budget=None):
        if role in ("A", "B"):
            return self.split[role]
        if role in ("F", "G"):
            return self.episodes[f"{draw}/B{budget}"][role]
        if role == "U":
            return self.u
        raise PermissionError("Unknown CODE role")

    def index(self, ids):
        self.x.guard.check(ids, "pool")
        return np.array([self.lookup[r] for r in ids], int)

    def labels(self, role, draw=None, budget=None):
        if role == "U":
            raise PermissionError("No unlabelled-data outcome access")
        return self._y[self.index(self.ids(role, draw, budget))].copy()

    def batch(self, ids, stats):
        return features(self.x[self.index(ids)], stats)


def target(domain):
    if domain == "CODE-15%":
        return CodeTarget()
    return HistoricalTarget(domain)


def role_binding(t):
    return digest(dict(identity=t.identity, split=t.split, episodes=t.episodes))
