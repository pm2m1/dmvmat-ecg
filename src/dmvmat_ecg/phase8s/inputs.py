"""Exact read-only inputs and an outcome-access gate tied to the flag seal."""

import json
import mmap
import os
import re
import subprocess
import sys
from pathlib import Path

from dmvmat_ecg.phase4.safety import digest, project_json, sha
from dmvmat_ecg.phase9.data import fields, skip

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "private/phase8_padding_sensitivity"
OLD = ROOT / "private/phase8_run/confirm_99af645"
DEV = ROOT / "private/phase8_run"
AUDIT = ROOT / "private/code_padding_audit"
XAI = ROOT / "private/phase9_run"
CODE = ROOT / "private/phase7_code15"
RAW = ROOT / "data/raw/code15_4916206"
DOCS = ROOT / "docs/phase8"
PROTOCOL = DOCS / "PADDING_SENSITIVITY_PROTOCOL.md"
COMMIT = "3d65756dac9685df6e482df15113d7e170fe89e6"
PREDICTION_SHA = "7aaf1af07cd5640ea4a76ed44d78591fcb5d2f4fde73b9e63f266ac353ab7af3"
SEEDS = (101, 202, 303)


class Scope:
    def __init__(self, root=ROOT, run=RUN):
        self.root, self.run = Path(root), Path(run)
        self.exact = set()
        self.outcomes = {
            self.root / "private/phase8_run/confirm_99af645/MORTALITY_COHORT.json",
            self.root / "private/phase8_run/DEVELOPMENT_COHORT.json",
        }
        self.sealed = False
        self.opens = set()
        self.outcome_opens = 0

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Padding sensitivity is offline")
        if event not in {"open", "os.listdir", "os.scandir"} or not args:
            return
        if not isinstance(args[0], (str, bytes, os.PathLike)):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not any(p.is_relative_to(self.root / n) for n in ("private", "data", "results")):
            return
        if p.resolve() != p:
            raise PermissionError("Symlinked protected input")
        writing = (
            event == "open"
            and isinstance(args[2], int)
            and bool(args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        )
        if p.is_relative_to(self.run):
            if writing and p.suffix in {".pt", ".pth", ".h5", ".hdf5"}:
                raise PermissionError("No checkpoint, signal or fitted-state writers")
            if (
                writing
                and p.suffix in {".npy", ".npz"}
                and p.name
                not in {
                    "TEST_PADDING_FLAGS.npz",
                    "VALIDATION_PADDING_FLAGS.npz",
                    "TEST_BOOTSTRAP_AGGREGATES.npz",
                }
            ):
                raise PermissionError("Only flag vectors and bootstrap aggregates may be saved")
            return
        if event != "open" or writing or p not in self.exact:
            raise PermissionError("Outside exact read-only sensitivity allowlist")
        if p in self.outcomes:
            if not self.sealed:
                raise PermissionError("No outcome-bearing file access before flag seal")
            self.outcome_opens += 1
        self.opens.add(str(p.relative_to(self.root)))

    def install(self):
        sys.addaudithook(self.check)


def project_rows(path, key, selected):
    """Decode only chosen fields, structurally skip every other field."""
    result = []
    with Path(path).open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as b:
        i, end = fields(b, 0)[key]
        i += 1
        while i < end:
            while b[i] in b" \r\n\t,":
                i += 1
            if b[i] == 93:
                break
            spans = fields(b, i)
            result.append({name: json.loads(b[slice(*spans[name])]) for name in selected})
            i = skip(b, i)
    return result


def command(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def code_hashes():
    paths = list((ROOT / "src/dmvmat_ecg/phase8s").glob("*.py"))
    paths += list((ROOT / "tests/phase8s").glob("*.py"))
    # Pin every reused numerical/identity implementation as well.
    paths += [
        ROOT / name
        for name in (
            "src/dmvmat_ecg/phase8/bootstrap.py",
            "src/dmvmat_ecg/phase8/concordance.cpp",
            "src/dmvmat_ecg/phase8/survival.py",
            "src/dmvmat_ecg/phase9/data.py",
            "src/dmvmat_ecg/phase9c/selection.py",
            "src/dmvmat_ecg/phase4/safety.py",
            "src/dmvmat_ecg/phase7/tables.py",
            "src/dmvmat_ecg/phase7/code_signals.py",
        )
    ]
    paths.append(PROTOCOL)
    return {str(p.relative_to(ROOT)): sha(p) for p in sorted(paths)}


def verify_public():
    if (
        command("rev-parse", "HEAD") != COMMIT
        or command("branch", "--show-current") != "phase9-xai"
    ):
        raise PermissionError("Author protocol commit/branch differs")
    original = subprocess.check_output(
        ["git", "show", f"{COMMIT}:docs/phase8/PADDING_SENSITIVITY_PROTOCOL.md"], cwd=ROOT
    )
    if PROTOCOL.read_bytes() != original:
        raise PermissionError("Protocol differs from author commit")
    # New implementation is permitted and frozen before any signal/outcome access.
    allowed = ("src/dmvmat_ecg/phase8s/", "tests/phase8s/")
    for line in command("status", "--porcelain").splitlines():
        if not line[3:].startswith(allowed):
            raise PermissionError("Unexpected working-tree modification")
    if command("diff", "--cached", "--name-only"):
        raise PermissionError("Nothing may be staged")
    for name in (
        "docs/phase7/PADDING_AUDIT_HASHES.json",
        "docs/phase9/SOURCE_AND_AGGREGATE_HASHES.json",
    ):
        for path, expected in json.loads((ROOT / name).read_text())["files"].items():
            if sha(ROOT / path) != expected:
                raise PermissionError("Historical audit/XAI public hash changed")


def preflight(scope):
    for folder, names in (
        (OLD, ("PREDICTION_MANIFEST.json", "TEST_SIGNAL_INDEX.json")),
        (AUDIT, ("METADATA.json", "METADATA.sha.json")),
        (CODE, ("ASSIGNMENT.json",)),
        (DEV, ("FEATURES_READY.json",)),
        (XAI, ("SAMPLING.json",)),
        (ROOT / "private/phase9f_run", ("INPUT_VERIFICATION.json",)),
        (ROOT / "private/phase8_scoring_recovery_1_preparation", ("INPUT_BINDING.json",)),
    ):
        scope.exact.update(folder / n for n in names)
    scope.exact.update(scope.outcomes)
    path = OLD / "PREDICTION_MANIFEST.json"
    if sha(path) != PREDICTION_SHA:
        raise PermissionError("Sealed mortality prediction manifest changed")
    manifest = json.loads(path.read_text())
    wanted = {
        (f"{arch} {mode} {init}", s)
        for arch, mode, init in (
            ("M4", "E1", "P-patient"),
            ("M4", "E2", "scratch"),
            ("M4", "E2", "P-patient"),
            ("flat", "E2", "P-patient"),
        )
        for s in SEEDS
    } | {("B0", "deterministic"), ("external_age_gap", "deterministic")}
    if (
        manifest["unique_prediction_arrays"] != 14
        or len(manifest["entries"]) != 14
        or {(e["model"], e["seed"]) for e in manifest["entries"]} != wanted
        or manifest["aliases"] != {f"B0_{s}": "B0" for s in SEEDS}
    ):
        raise PermissionError("Original prediction roster/aliases changed")
    for e in manifest["entries"]:
        p = (OLD / e["file"]).absolute()
        if not p.is_relative_to(OLD) or p.suffix != ".npz":
            raise PermissionError("Unexpected frozen prediction descriptor")
        scope.exact.add(p)
        if sha(p) != e["sha256"]:
            raise PermissionError("Frozen prediction bytes changed")
    index = OLD / "TEST_SIGNAL_INDEX.json"
    if sha(index) != manifest["signal_index_sha256"]:
        raise PermissionError("Sealed signal index changed")
    rows = project_rows(index, "rows", ("exam_id", "patient_id", "part", "index"))
    if (
        digest([r["exam_id"] for r in rows]) != manifest["row_order_sha256"]
        or digest([r["patient_id"] for r in rows]) != manifest["patient_order_sha256"]
        or len({r["exam_id"] for r in rows}) != len(rows)
        or any(e["N"] != len(rows) for e in manifest["entries"])
    ):
        raise PermissionError("Prediction row/group binding differs")
    sources = project_json(index, [("source_hashes",)])[("source_hashes",)]
    if (
        sha(AUDIT / "METADATA.json")
        != json.loads((AUDIT / "METADATA.sha.json").read_text())["sha256"]
    ):
        raise PermissionError("Audit identity metadata changed")
    meta = json.loads((AUDIT / "METADATA.json").read_text())
    if sha(CODE / "ASSIGNMENT.json") != meta["assignment_sha256"]:
        raise PermissionError("Original patient allocation changed")
    assignment = meta["assignment"]
    owner = {r["exam_id"]: r for r in assignment["rows"]}
    locked = set(assignment["exams"]["test"])
    patients = set(assignment["patients"]["test"])
    for r in rows:
        if (
            r["exam_id"] not in locked
            or r["patient_id"] not in patients
            or owner[r["exam_id"]]["patient_id"] != r["patient_id"]
            or owner[r["exam_id"]]["trace_file"] != f"exams_part{r['part']}.hdf5"
        ):
            raise PermissionError("Signal request outside original sealed CODE rows")
    validation_binding = json.loads(
        (ROOT / "private/phase9f_run/INPUT_VERIFICATION.json").read_text()
    )
    if sha(XAI / "SAMPLING.json") != validation_binding["selection_sha256"]:
        raise PermissionError("Saved validation sample changed")
    selected = project_rows(XAI / "SAMPLING.json", "selected", ("index", "exam_id", "patient_id"))
    dev_index = {r["exam_id"]: r for r in meta["development"]}
    if len(selected) != 5326 or len({r["patient_id"] for r in selected}) != 5326:
        raise PermissionError("Validation sample size/uniqueness differs")
    for r in selected:
        d = dev_index[r["exam_id"]]
        if d["split"] != "validation" or any(d[k] != r[k] for k in ("index", "patient_id")):
            raise PermissionError("Selected validation identity differs")
    ready = project_json(DEV / "FEATURES_READY.json", [("cohort_sha256",)])[("cohort_sha256",)]
    if ready != validation_binding["cohort_sha256"] or ready != meta["cohort_sha256"]:
        raise PermissionError("Development cohort binding differs")
    receipts = {}
    for s in SEEDS:
        folder = XAI / f"E2_{s}"
        scope.exact.add(folder / "COMPLETE.json")
        receipt = json.loads((folder / "COMPLETE.json").read_text())
        if (receipt["model"], receipt["seed"], receipt["N"]) != ("E2", s, 5326) or not all(
            receipt[k]
            for k in (
                "checkpoint_verified",
                "model_state_unchanged",
                "no_test_access",
                "no_training",
            )
        ):
            raise PermissionError("Saved E2 validation identity differs")
        for name, h in receipt["files"].items():
            if not re.fullmatch(r"batch_\d{6}\.npz|training_means\.npz|sanity\.npz", name):
                raise PermissionError("Unexpected XAI array descriptor")
            scope.exact.add(folder / name)
            if sha(folder / name) != h:
                raise PermissionError("Saved explanation array changed")
        cp = DEV / f"fits/M4_E2_P-patient_{s}.pt"
        cp_report = cp.with_suffix(".json")
        scope.exact.update((cp, cp_report))
        expected = project_json(cp_report, [("checkpoint_sha256",)])[("checkpoint_sha256",)]
        original = next(
            e["source_checkpoint_sha256"]
            for e in manifest["entries"]
            if (e["model"], e["seed"]) == ("M4 E2 P-patient", s)
        )
        recorded = next(c["sha256"] for c in validation_binding["checkpoints"] if c["seed"] == s)
        if sha(cp) != expected or expected != original or expected != recorded:
            raise PermissionError("Original E2 checkpoint changed")
        receipts[s] = receipt
    binding = json.loads(
        (ROOT / "private/phase8_scoring_recovery_1_preparation/INPUT_BINDING.json").read_text()
    )
    if binding["original_manifest_sha256"] != PREDICTION_SHA:
        raise PermissionError("Mortality cohort binding refers to another prediction seal")
    cohort_hash = binding["files"][str((OLD / "MORTALITY_COHORT.json").relative_to(ROOT))]
    for part in range(18):
        scope.exact.add(RAW / f"exams_part{part}.hdf5")
        scope.exact.update(AUDIT / f"part_{part:02d}" / n for n in ("COMPLETE.json", "metrics.npz"))
    return dict(
        manifest=manifest,
        rows=rows,
        sources=sources,
        meta=meta,
        selected=selected,
        receipts=receipts,
        cohort_hash=cohort_hash,
        development_hash=ready,
    )
