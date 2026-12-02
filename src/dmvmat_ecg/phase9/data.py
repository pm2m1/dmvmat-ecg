"""Exact read-only input allowlist and validation-only XAI data interfaces."""

import ast
import csv
import io
import json
import mmap
import os
import sys
from pathlib import Path

import numpy as np
import torch

from dmvmat_ecg.phase4.safety import new_json, project_json, sha
from dmvmat_ecg.phase4b.source_data import cell_spans, csv_spans
from dmvmat_ecg.phase6.models import build
from dmvmat_ecg.phase8.models import CoxEncoder
from dmvmat_ecg.preprocessing.signals import normalize, views

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "private/phase9_run"
DOCS = ROOT / "docs/phase9"
SOURCE = ROOT / "private/phase4b_source_bundle"
PROG = ROOT / "private/phase8_run"
DEPS = ROOT / "private/phase9_dependencies"
SEEDS = (101, 202, 303)
LABELS = ("NORM", "MI", "STTC", "CD", "HYP")
KINDS = ("M5", "M4", "E2", "E1")


def records():
    return [(kind, seed) for kind in KINDS for seed in SEEDS]


def report_path(kind, seed):
    if kind in ("M4", "M5"):
        return (
            ROOT / f"private/phase6_validation_run_v2/sources/{kind}_5_{seed}_classification.json"
        )
    return PROG / f"fits/M4_{kind}_P-patient_{seed}.json"


class Scope:
    def __init__(self):
        self.exact = {report_path(k, s) for k, s in records()}
        self.exact |= {
            SOURCE / f"{role}_{suffix}"
            for role in ("source_train", "source_stop")
            for suffix in ("x.npy", "records.json")
        }
        self.exact |= {
            SOURCE / "MANIFEST.json",
            ROOT / "private/cache/validation_meta.npz",
            ROOT / "private/cache/standardization.json",
            ROOT / "data/raw/ptbxl_v1_0_3/ptbxl_database.csv",
        }
        self.exact |= {
            PROG / x
            for x in ("FEATURES_READY.json", "DEVELOPMENT_COHORT.json", "COMPUTE_BENCHMARK.json")
        }
        self.exact |= {PROG / f"features/{k}.npy" for k in ("wave", "rhythm", "spectrum")}
        self.access = set()

    def install(self):
        os.umask(0o077)
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        if str(DEPS) not in sys.path:
            sys.path.insert(0, str(DEPS))
        sys.addaudithook(self.check)

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Phase9 has no network or test execution capability")
        if event not in ("open", "os.listdir", "os.scandir") or not args:
            return
        if not isinstance(args[0], (str, bytes, os.PathLike)):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not any(p.is_relative_to(ROOT / d) for d in ("private", "data", "results")):
            return
        if p.resolve() != p:
            raise PermissionError("Symlinked clinical input")
        if p.is_relative_to(RUN):
            return
        writing = (
            event == "open"
            and isinstance(args[2], int)
            and bool(args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        )
        if not writing and (p.is_relative_to(DEPS) or (p in self.exact and event == "open")):
            self.access.add(str(p.relative_to(ROOT)))
            return
        raise PermissionError("Phase9 outside exact validation/training-mean input allowlist")


def prepare_checkpoint(scope, kind, seed):
    p = report_path(kind, seed)
    if kind in ("M4", "M5"):
        fields = [("checkpoint",), ("checkpoint_sha256",), ("normalization",), ("thresholds",)]
        fields += [("status",), ("recipe", "variant"), ("recipe", "outputs"), ("recipe", "seed")]
        r = project_json(p, fields)
        if (
            r[("status",)] != "COMPLETE"
            or r[("recipe", "variant")] != kind
            or r[("recipe", "outputs")] != 5
            or r[("recipe", "seed")] != seed
        ):
            raise PermissionError("Diagnostic fit identity mismatch")
        cp = ROOT / r[("checkpoint",)]
        allowed = (
            (ROOT / "private/phase6_validation_run_v2/sources")
            if kind == "M5" or seed == 303
            else ROOT / "private/runs"
        )
        if not cp.is_relative_to(allowed) or cp.suffix != ".pt" or cp.resolve() != cp:
            raise PermissionError("Unexpected diagnostic checkpoint descriptor")
    else:
        fields = [("checkpoint_sha256",), ("selected_epoch",), ("status",)]
        fields += [("recipe", k) for k in ("architecture", "mode", "initialization", "seed")]
        r = project_json(p, fields)
        if (
            r[("status",)] != "COMPLETE"
            or r[("recipe", "architecture")] != "M4"
            or r[("recipe", "mode")] != kind
            or r[("recipe", "initialization")] != "P-patient"
            or r[("recipe", "seed")] != seed
        ):
            raise PermissionError("Prognosis fit identity mismatch")
        cp = PROG / f"fits/M4_{kind}_P-patient_{seed}.pt"
    scope.exact.add(cp)
    if sha(cp) != r[("checkpoint_sha256",)]:
        raise PermissionError(f"Checkpoint authentication failed: {kind}/{seed}")
    return cp, r


def load_model(scope, kind, seed):
    cp, r = prepare_checkpoint(scope, kind, seed)
    saved = torch.load(cp, map_location="cpu", weights_only=True)
    model = build(kind, 5, seed) if kind in ("M4", "M5") else CoxEncoder("M4", kind, seed)
    state = saved["state"] if "state" in saved else saved
    model.load_state_dict(state, strict=True)
    model.eval()
    return model, r


# Structural JSON projection: training outcomes are skipped, not decoded.
def skip(data, i):
    while data[i] in b" \r\n\t":
        i += 1
    if data[i] == 34:
        i += 1
        while True:
            if data[i] == 92:
                i += 2
            elif data[i] == 34:
                return i + 1
            else:
                i += 1
    if data[i] in (123, 91):
        close = 125 if data[i] == 123 else 93
        i += 1
        while True:
            while data[i] in b" \r\n\t,:":
                i += 1
            if data[i] == close:
                return i + 1
            i = skip(data, i)
    while data[i] not in b",]} \r\n\t":
        i += 1
    return i


def fields(data, start):
    result = {}
    i = start + 1
    while True:
        while data[i] in b" \r\n\t,":
            i += 1
        if data[i] == 125:
            return result
        end = skip(data, i)
        key = json.loads(data[i:end])
        if key in result:
            raise ValueError("Duplicate JSON key")
        i = end
        while data[i] in b" \r\n\t:":
            i += 1
        end = skip(data, i)
        result[key] = (i, end)
        i = end


def development_rows(path):
    train, validation, count = [], [], 0
    with path.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as b:
        top = fields(b, 0)
        i, end = top["rows"]
        i += 1
        while i < end:
            while b[i] in b" \r\n\t,":
                i += 1
            if b[i] == 93:
                break
            spans = fields(b, i)
            role = json.loads(b[slice(*spans["split"])])
            if role == "train":
                train.append(count)  # No training outcome or identity value decoded.
            elif role == "validation":
                declared_role = json.loads(b[slice(*spans["role"])])
                if declared_role not in ("ssl", "pool"):
                    raise PermissionError("Locked CODE patient forbidden before outcome decoding")
                allowed = ("exam_id", "patient_id", "role", "event", "time", "age", "sex", "normal")
                validation.append(
                    {k: json.loads(b[slice(*spans[k])]) for k in allowed} | {"index": count}
                )
            else:
                raise PermissionError("Non-development role in cohort")
            count += 1
            i = skip(b, i)
    if len({r["patient_id"] for r in validation}) != len(validation):
        raise PermissionError("Repeated development-validation patient")
    return np.array(train), validation, count


def validation_codes(path, wanted):
    """Decode only fold then ID then SCP keys; no fold10 ID/label/report values."""
    result = {}
    with path.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as b:
        spans = iter(csv_spans(b))
        start, end = next(spans)
        header = next(csv.reader(io.StringIO(b[start:end].decode("utf-8-sig"))))
        columns = {k: header.index(k) for k in ("strat_fold", "ecg_id", "scp_codes")}

        def cell(span):
            return next(csv.reader(io.StringIO(b[slice(*span)].decode())))[0]

        for start, end in spans:
            if start == end:
                continue
            cells = cell_spans(b, start, end)
            if int(cell(cells[columns["strat_fold"]])) != 9:
                continue
            rid = str(int(cell(cells[columns["ecg_id"]])))
            if rid not in wanted:
                continue
            if rid in result:
                raise PermissionError("Duplicate fold9 annotation")
            result[rid] = {"codes": ast.literal_eval(cell(cells[columns["scp_codes"]]))}
    if set(result) != wanted:
        raise PermissionError("Incomplete fixed fold9 SCP annotations")
    return result


class Diagnosis:
    labels = LABELS

    def __init__(self):
        manifest = json.loads((SOURCE / "MANIFEST.json").read_text())
        for name in (
            "source_train_x.npy",
            "source_stop_x.npy",
            "source_train_records.json",
            "source_stop_records.json",
        ):
            if sha(SOURCE / name) != manifest["files"][name]:
                raise PermissionError("Original folds1-9 bundle changed")
        self.stats = json.loads((ROOT / "private/cache/standardization.json").read_text())
        self.train_records = json.loads((SOURCE / "source_train_records.json").read_text())
        self.val_records = json.loads((SOURCE / "source_stop_records.json").read_text())
        if (
            any(f not in range(1, 9) for f in self.train_records["folds"])
            or set(self.val_records["folds"]) != {9}
            or len(self.val_records["ids"]) != 2146
        ):
            raise PermissionError("Only original folds1-8 means and fold9 evaluation")
        with np.load(ROOT / "private/cache/validation_meta.npz", allow_pickle=False) as meta:
            if (
                not np.all(meta["fold"] == 9)
                or [str(x) for x in meta["ecg_id"]] != self.val_records["ids"]
            ):
                raise PermissionError("Fold9 label alignment failed")
            self.y = meta["y"].copy()
            self.groups = meta["patient_id"].copy()
        self.x = np.load(SOURCE / "source_stop_x.npy", mmap_mode="r", allow_pickle=False)
        self.train_x = np.load(SOURCE / "source_train_x.npy", mmap_mode="r", allow_pickle=False)
        self.codes = validation_codes(
            ROOT / "data/raw/ptbxl_v1_0_3/ptbxl_database.csv", set(self.val_records["ids"])
        )
        self.n = len(self.y)
        if (
            self.y.shape != (2146, 5)
            or not np.isin(self.y, [0, 1]).all()
            or self.x.shape != (2146, 12, 1000)
            or self.train_x.shape != (len(self.train_records["ids"]), 12, 1000)
        ):
            raise PermissionError("Original fold9 data dimensions differ")
        self.normal = self.y[:, 0] == 1
        self.raw = np.array(self.x, copy=True)

    def batch(self, ix):
        ix = np.asarray(ix, int)
        if (ix < 0).any() or (ix >= self.n).any():
            raise PermissionError("Outside fold9 validation")
        return self.convert(self.x[ix])

    def convert(self, wave):
        return {
            k: torch.tensor(v)
            for k, v in zip(
                ("wave", "rhythm", "spectrum"), views(normalize(wave, self.stats)), strict=True
            )
        }

    def training(self, batch=128):
        for start in range(0, len(self.train_x), batch):
            yield self.convert(self.train_x[start : start + batch])


class Prognosis:
    labels = ("risk",)

    def __init__(self):
        self.receipt = json.loads((PROG / "FEATURES_READY.json").read_text())
        if sha(PROG / "DEVELOPMENT_COHORT.json") != self.receipt["cohort_sha256"]:
            raise PermissionError("Original development cache changed")
        self.train, val, total = development_rows(PROG / "DEVELOPMENT_COHORT.json")
        if len(val) != 36294:
            raise PermissionError("Original development-validation size differs")
        deaths = [i for i, r in enumerate(val) if r["event"]]
        survivors = [i for i, r in enumerate(val) if not r["event"]]
        selected = sorted(
            deaths + np.random.default_rng(99101).choice(survivors, 4000, replace=False).tolist()
        )
        self.rows = [val[i] for i in selected]
        self.indices = np.array([r["index"] for r in self.rows])
        if len(deaths) != 1326 or len(self.rows) != 5326:
            raise PermissionError("Fixed prognosis sample mismatch")
        bench = json.loads((PROG / "COMPUTE_BENCHMARK.json").read_text())
        if bench["training_cap"] < len(self.train):
            self.train = np.sort(
                np.random.default_rng(98102).choice(
                    self.train, bench["training_cap"], replace=False
                )
            )
        self.arrays = {}
        for k in ("wave", "rhythm", "spectrum"):
            p = PROG / f"features/{k}.npy"
            if sha(p) != self.receipt["files"][k + ".npy"]:
                raise PermissionError("Development feature hash mismatch")
            self.arrays[k] = np.load(p, mmap_mode="r", allow_pickle=False)
            if len(self.arrays[k]) != total:
                raise PermissionError("Development array row mismatch")
        self.covariates = np.array(
            [
                [(r["age"] - self.receipt["age_mean"]) / self.receipt["age_std"], r["sex"]]
                for r in self.rows
            ],
            np.float32,
        )
        self.groups = np.array([r["patient_id"] for r in self.rows])
        self.event = np.array([r["event"] for r in self.rows], bool)
        self.time = np.array([r["time"] for r in self.rows], float)
        self.normal = np.array([r["normal"] == 1 for r in self.rows])
        self.n = len(self.rows)
        self.stats = self.receipt["normalization"]
        self.raw = (
            np.array(self.arrays["wave"][self.indices]) * self.stats["std"] + self.stats["mean"]
        )
        self.sampling = dict(
            validation=len(val),
            deaths=len(deaths),
            available_survivors=len(survivors),
            sampled_survivors=4000,
            selected=self.n,
            seed=99101,
            normal=int(self.normal.sum()),
        )

    def batch(self, ix):
        ix = np.asarray(ix, int)
        if (ix < 0).any() or (ix >= self.n).any():
            raise PermissionError("Outside development-validation sample")
        return {
            k: torch.tensor(np.array(v[self.indices[ix]], copy=True))
            for k, v in self.arrays.items()
        } | {"covariates": torch.tensor(self.covariates[ix])}

    def training(self, batch=128):
        for start in range(0, len(self.train), batch):
            ix = self.train[start : start + batch]
            yield {k: torch.tensor(np.array(v[ix], copy=True)) for k, v in self.arrays.items()}


def seal(scope):
    entries = []
    for kind, seed in records():
        cp, r = prepare_checkpoint(scope, kind, seed)
        entries.append(
            dict(
                model=kind,
                seed=seed,
                checkpoint=str(cp.relative_to(ROOT)),
                sha256=r[("checkpoint_sha256",)],
                verified=True,
            )
        )
    path = RUN / "CHECKPOINT_VERIFICATION.json"
    if not path.exists():
        new_json(path, dict(entries=entries, test_access=False))
    return entries
