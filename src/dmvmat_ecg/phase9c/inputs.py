"""Exact read-only historical inputs and selected-validation-only CODE labels."""

import csv
import io
import json
import mmap
import os
import sys
from pathlib import Path

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, project_json, sha
from dmvmat_ecg.phase4b.source_data import cell_spans, csv_spans
from dmvmat_ecg.phase7.csv_projection import binary, cell
from dmvmat_ecg.phase9.data import (
    DEPS,
    PROG,
    ROOT,
    SEEDS,
    prepare_checkpoint,
    report_path,
)
from dmvmat_ecg.phase9.data import RUN as OLD
from dmvmat_ecg.phase9b.inputs import Scope as OldScope

RUN = ROOT / "private/phase9c_run"
DOCS = ROOT / "docs/phase9"
CODECSV = ROOT / "data/raw/code15_4916206/exams.csv"
ASSIGNMENT = ROOT / "private/phase7_code15/ASSIGNMENT.json"
PHENOTYPES = ("ST", "SB", "AF", "1dAVb", "RBBB", "LBBB")


class Scope(OldScope):
    def __init__(self):
        super().__init__()
        self.exact |= {report_path("E2", seed) for seed in SEEDS}
        self.exact |= {OLD / f"E2_{seed}/COMPLETE.json" for seed in SEEDS}
        self.exact |= {
            OLD / f"clinical_{task}/{name}"
            for task in ("diagnosis", "prognosis")
            for name in ("COMPLETE.json", "segments.npz")
        }
        self.exact |= {PROG / name for name in ("FEATURES_READY.json", "DEVELOPMENT_COHORT.json")}
        self.exact |= {
            ROOT / "private/phase9b_run" / name
            for name in ("BEAT_GEOMETRY.npz", "BEAT_GEOMETRY.json")
        }
        self.exact |= {CODECSV, ASSIGNMENT}

    def install(self):
        os.umask(0o077)
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        sys.path.insert(0, str(DEPS))
        sys.addaudithook(self.check)

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Phase9c cannot access network or locked tests")
        if (
            event not in ("open", "os.listdir", "os.scandir")
            or not args
            or not isinstance(args[0], (str, bytes, os.PathLike))
        ):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not any(p.is_relative_to(ROOT / name) for name in ("private", "data", "results")):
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
        if not writing and (p.is_relative_to(DEPS) or event == "open" and p in self.exact):
            self.access.add(str(p.relative_to(ROOT)))
            return
        raise PermissionError("Outside Phase9c read-only validation allowlist")


def recorded(scope, kind, seed):
    folder = OLD / f"{kind}_{seed}"
    receipt = json.loads((folder / "COMPLETE.json").read_text())
    expected_n = 2146 if kind == "M5" else 5326
    if receipt["model"] != kind or receipt["seed"] != seed or receipt["N"] != expected_n:
        raise PermissionError("Saved explanation identity mismatch")
    for name, expected in receipt["files"].items():
        if Path(name).name != name or not name.endswith(".npz"):
            raise PermissionError("Invalid recorded explanation descriptor")
        p = folder / name
        scope.exact.add(p)
        if sha(p) != expected:
            raise PermissionError("Recorded explanation SHA-256 mismatch")
    prepare_checkpoint(scope, kind, seed)
    return receipt


def master_authentication(scope):
    entries = []
    for kind in ("M5", "E2"):
        for seed in SEEDS:
            receipt = recorded(scope, kind, seed)
            cp, info = prepare_checkpoint(scope, kind, seed)
            entries.append(
                dict(
                    model=kind,
                    seed=seed,
                    recorded_arrays=len(receipt["files"]),
                    receipt_sha256=sha(OLD / f"{kind}_{seed}/COMPLETE.json"),
                    checkpoint_sha256=info[("checkpoint_sha256",)],
                    files=receipt["files"],
                )
            )
    for task in ("diagnosis", "prognosis"):
        p = OLD / f"clinical_{task}"
        r = json.loads((p / "COMPLETE.json").read_text())
        if sha(p / "segments.npz") != r["file_sha256"]:
            raise PermissionError("Original clinical cache changed")
    p = ROOT / "private/phase9b_run/BEAT_GEOMETRY.npz"
    if sha(p) != json.loads(p.with_suffix(".json").read_text())["sha256"]:
        raise PermissionError("Original beat geometry changed")
    path = RUN / "INPUT_VERIFICATION.json"
    payload = dict(
        entries=entries,
        no_test_access=True,
        recorded_arrays=sum(r["recorded_arrays"] for r in entries),
    )
    if path.exists():
        if json.loads(path.read_text()) != payload:
            raise PermissionError("Existing Phase9c input binding changed")
    else:
        new_json(path, payload)
    return entries


def selected_code_labels(path, rows, assignment):
    """Read IDs first, then six labels for authenticated development-validation IDs only."""
    expected = {r["exam_id"]: r for r in rows}
    if len(expected) != len(rows):
        raise PermissionError("Repeated selected validation exam")
    for r in rows:
        role = r["role"]
        if (
            role not in ("ssl", "pool")
            or r["exam_id"] not in assignment["exams"][role]
            or r["patient_id"] not in assignment["patients"][role]
        ):
            raise PermissionError("Diagnosis access outside authenticated validation patients")
    output = {}
    with Path(path).open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        iterator = iter(csv_spans(data))
        a, b = next(iterator)
        names = next(csv.reader(io.StringIO(data[a:b].decode("utf-8-sig"))))
        wanted = ("exam_id", "patient_id", *PHENOTYPES)
        if len(set(names)) != len(names) or not set(wanted) <= set(names):
            raise ValueError("Missing requested CODE phenotype schema")
        lookup = {name: names.index(name) for name in wanted}
        for a, b in iterator:
            if a == b:
                continue
            spans = cell_spans(data, a, b)
            if len(spans) != len(names):
                raise ValueError("Malformed CSV structure")
            exam = cell(data, spans[lookup["exam_id"]])
            if exam not in expected:
                continue
            if (
                exam in output
                or cell(data, spans[lookup["patient_id"]]) != expected[exam]["patient_id"]
            ):
                raise PermissionError("Selected CODE identity mismatch")
            values = []
            for name in PHENOTYPES:
                value = cell(data, spans[lookup[name]])
                values.append(
                    np.nan if value in ("", "nan", "NaN", "NA", "None", "null") else binary(value)
                )
            output[exam] = values
    if set(output) != set(expected):
        raise PermissionError("Missing selected validation diagnoses")
    return np.array([output[r["exam_id"]] for r in rows], float)


def allowed_assignment():
    fields = [(group, role) for group in ("exams", "patients") for role in ("ssl", "pool")]
    values = project_json(ASSIGNMENT, fields)
    return {
        group: {role: set(values[group, role]) for role in ("ssl", "pool")}
        for group in ("exams", "patients")
    }
