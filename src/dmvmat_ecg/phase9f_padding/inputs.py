"""Strict signals/identity-only access, metadata projection and no cache writers."""

import json
import mmap
import os
import sys
from pathlib import Path

from dmvmat_ecg.phase4.safety import new_json, project_json, sha
from dmvmat_ecg.phase7.contract import CODE, RAW, ROOT
from dmvmat_ecg.phase7.units import CACHE_NAME, STORED_PER_MV
from dmvmat_ecg.phase9.data import fields, skip

RUN = ROOT / "private/code_padding_audit"
DEV = ROOT / "private/phase8_run"


class Scope:
    def __init__(self):
        self.exact = {
            CODE / n
            for n in (
                "ASSIGNMENT.json",
                "ADAPTATION_AND_SSL_READY.json",
                "ssl_ELIGIBLE_INDEX.json",
                "pool_ELIGIBLE_INDEX.json",
            )
        }
        self.exact |= {
            DEV / n for n in ("FEATURES_READY.json", "DEVELOPMENT_COHORT.json", "features/wave.npy")
        }
        self.exact |= {
            ROOT / f"private/phase7_run/ssl/{a}_{v}.json"
            for a in ("M4", "flat")
            for v in ("P-inst", "P-patient")
        }
        for rid in ("2905463", "2834", "286512"):
            self.exact |= {
                CODE / "publisher_references" / rid / name
                for name in ("PHYSICAL_REFERENCE.json", f"TNMG{rid}_N1.hea")
            }
        for part in range(18):
            self.exact.add(RAW / f"exams_part{part}.hdf5")
            self.exact |= {
                CODE / CACHE_NAME / str(part) / n
                for n in (
                    "COMPLETE.json",
                    "ssl_records.json",
                    "pool_records.json",
                    "ssl_x.npy",
                    "pool_x.npy",
                )
            }
        self.access = set()

    def install(self):
        RUN.mkdir(parents=True, exist_ok=True, mode=0o700)
        sys.addaudithook(self.check)

    def check(self, event, args):
        if event == "socket.connect":
            raise PermissionError("Padding audit is offline")
        if (
            event not in ("open", "os.listdir", "os.scandir")
            or not args
            or not isinstance(args[0], (str, bytes, os.PathLike))
        ):
            return
        p = Path(os.fsdecode(args[0])).absolute()
        if not any(p.is_relative_to(ROOT / n) for n in ("private", "data", "results")):
            return
        if p.resolve() != p:
            raise PermissionError("Symlinked audit input")
        if p.is_relative_to(RUN):
            return
        writing = (
            event == "open"
            and isinstance(args[2], int)
            and bool(args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        )
        if not writing and event == "open" and p in self.exact:
            self.access.add(str(p.relative_to(ROOT)))
            return
        raise PermissionError("Outside label-blind raw/SSL/pool/dev identity-and-signal allowlist")


def development_metadata(path):
    result = []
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

            def decode(k):
                return json.loads(b[slice(*spans[k])])

            role, split = decode("role"), decode("split")
            if role not in ("ssl", "pool") or split not in ("train", "validation"):
                raise PermissionError("Nondevelopment role before identity projection")
            result.append(
                dict(
                    exam_id=decode("exam_id"),
                    patient_id=decode("patient_id"),
                    role=role,
                    split=split,
                    index=len(result),
                )
            )
            # All diagnosis/outcome/covariate spans are skipped, never decoded.
            i = skip(b, i)
    return result


def prepare():
    scope = Scope()
    scope.install()
    path = RUN / "METADATA.json"
    if path.exists():
        r = json.loads((RUN / "METADATA.sha.json").read_text())
        if sha(path) != r["sha256"]:
            raise PermissionError("Existing audit metadata changed")
        return
    p = CODE / "ADAPTATION_AND_SSL_READY.json"
    wanted = ("ASSIGNMENT.json", "ssl_ELIGIBLE_INDEX.json", "pool_ELIGIBLE_INDEX.json")
    bindings = project_json(p, [("files", n) for n in wanted])
    for n in wanted:
        if sha(CODE / n) != bindings[("files", n)]:
            raise PermissionError("Historical role/identity hash changed")
    assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
    if (
        assignment["seed"] != 97101
        or not assignment["label_blind"]
        or any(set(r) != {"exam_id", "patient_id", "trace_file"} for r in assignment["rows"])
    ):
        raise PermissionError("Original label-blind identity schema required")
    ready = project_json(
        DEV / "FEATURES_READY.json", [("cohort_sha256",), ("normalization",), ("files", "wave.npy")]
    )
    if sha(DEV / "DEVELOPMENT_COHORT.json") != ready[("cohort_sha256",)]:
        raise PermissionError("Frozen development metadata changed")
    dev = development_metadata(DEV / "DEVELOPMENT_COHORT.json")
    if len(dev) != 181593 or len({r["patient_id"] for r in dev}) != len(dev):
        raise PermissionError("Frozen development identity count differs")
    if sha(DEV / "features/wave.npy") != ready[("files", "wave.npy")]:
        raise PermissionError("Frozen development wave hash differs")
    for a in ("M4", "flat"):
        for v in ("P-inst", "P-patient"):
            stats = project_json(
                ROOT / f"private/phase7_run/ssl/{a}_{v}.json", [("recipe", "normalization")]
            )[("recipe", "normalization")]
            if stats != ready[("normalization",)]:
                raise PermissionError(
                    "SSL and development normalisation differs; no assumption permitted"
                )
    from dmvmat_ecg.phase7.patients import RowGuard

    guard = RowGuard(assignment)
    steps = []
    for rid in ("2905463", "2834", "286512"):
        role = next((role for role in ("ssl", "pool") if rid in guard.allowed[role]), None)
        guard.check([rid], role)
        folder = CODE / "publisher_references" / rid
        header = folder / f"TNMG{rid}_N1.hea"
        r = project_json(folder / "PHYSICAL_REFERENCE.json", [("source_prefix_sha256",)])
        if sha(header) != r[("source_prefix_sha256",)]:
            raise PermissionError("Sanitised physical header changed")
        with header.open() as f:
            n = int(f.readline().split()[1])
            for _ in range(n):
                line = f.readline()
                if not line or line.startswith("#"):
                    raise PermissionError("Nonphysical header field refused")
                gain = float(line.split()[2].split("(")[0].split("/")[0])
                steps.append(STORED_PER_MV / gain)
    payload = dict(
        assignment=assignment,
        development=dev,
        normalization=ready[("normalization",)],
        nominal_steps=[min(steps), max(steps)],
        eligible={
            role: json.loads((CODE / f"{role}_ELIGIBLE_INDEX.json").read_text())
            for role in ("ssl", "pool")
        },
        cohort_sha256=ready[("cohort_sha256",)],
        development_wave_sha256=ready[("files", "wave.npy")],
        assignment_sha256=sha(CODE / "ASSIGNMENT.json"),
        plan_sha256=sha(ROOT / "docs/phase7/PADDING_AUDIT_PLAN.md"),
    )
    new_json(path, payload)
    new_json(RUN / "METADATA.sha.json", dict(sha256=sha(path), labels_or_outcomes_decoded=False))
    print(
        "PADDING_IDENTITY_METADATA_READY",
        len(dev),
        "development records; no outcomes/covariates decoded",
        flush=True,
    )
