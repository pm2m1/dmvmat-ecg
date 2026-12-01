"""First-exam mortality projection: reject test IDs before decoding any outcome."""

import csv
import io
import json
import mmap
from collections import Counter

import numpy as np

from dmvmat_ecg.phase4.safety import digest, new_json, sha
from dmvmat_ecg.phase4b.source_data import cell_spans, csv_spans
from dmvmat_ecg.phase7.csv_projection import binary
from dmvmat_ecg.phase7.csv_projection import cell as historical_cell
from dmvmat_ecg.phase7.patients import RowGuard

from .safety import CODE, CSV, RUN

FIELDS = {
    "exam_id",
    "patient_id",
    "death",
    "timey",
    "age",
    "is_male",
    "normal_ecg",
    "nn_predicted_age",
}
MISSING = {"", "nan", "NaN", "NA", "null", "None"}


def cell(data, span):
    """Empty mortality cells are missing, not malformed CSV records."""
    return "" if span[0] == span[1] else historical_cell(data, span)


def development_projection(path, assignment):
    """Unselected cells remain structural byte spans, never whole decoded rows."""
    guard = RowGuard(assignment)
    owner = {p: role for role in ("ssl", "pool") for p in assignment["patients"][role]}
    allowed = {r: role for role in ("ssl", "pool") for r in assignment["exams"][role]}
    expected = {
        r["exam_id"]: r["patient_id"] for r in assignment["rows"] if r["exam_id"] in allowed
    }
    seen = set()
    with open(path, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        rows = iter(csv_spans(data))
        a, b = next(rows)
        names = next(csv.reader(io.StringIO(data[a:b].decode("utf-8-sig"))))
        if len(set(names)) != len(names) or not FIELDS <= set(names):
            raise ValueError("Unexpected mortality projection schema")
        index = {k: names.index(k) for k in FIELDS}
        for a, b in rows:
            if a == b:
                continue
            spans = cell_spans(data, a, b)
            if len(spans) != len(names):
                raise ValueError("Malformed CSV structure")
            rid = cell(data, spans[index["exam_id"]])
            if rid not in allowed:
                continue  # No test patient/outcome/covariate cell is decoded.
            role = allowed[rid]
            guard.check([rid], role)
            patient = cell(data, spans[index["patient_id"]])
            if patient != expected[rid] or owner.get(patient) != role or rid in seen:
                raise PermissionError("Development identity mismatch")
            seen.add(rid)
            yield {k: cell(data, spans[j]) for k, j in index.items()} | {"role": role}
    if seen != set(allowed):
        raise PermissionError("Missing development exams")


def first_exams(rows, patients, eligible):
    """One publisher mortality-bearing first exam; never replace short first exams."""
    selected = {}
    for r in rows:
        if r["death"] in MISSING and r["timey"] in MISSING:
            continue
        p = r["patient_id"]
        if p in selected:
            raise ValueError("Multiple mortality-bearing first exams for one patient")
        selected[p] = r
    exclusions = Counter()
    accepted = []
    for patient in patients:
        r = selected.get(patient)
        if r is None:
            exclusions["first_exam_unknown_both_outcomes_missing"] += 1
            continue
        if r["death"] in MISSING or r["timey"] in MISSING:
            exclusions["incomplete_outcome_pair"] += 1
            continue
        event, duration = binary(r["death"]), float(r["timey"])
        if not np.isfinite(duration) or duration < 0:
            raise ValueError("Malformed nonmissing mortality follow-up")
        if r["exam_id"] not in eligible:
            exclusions["first_exam_physical_ineligible"] += 1
            continue
        if r["age"] in MISSING or r["is_male"] in MISSING:
            exclusions["age_or_sex_missing"] += 1
            continue
        age, sex = float(r["age"]), binary(r["is_male"])
        if not np.isfinite(age):
            raise ValueError("Malformed nonmissing age")
        normal = None if r["normal_ecg"] in MISSING else binary(r["normal_ecg"])
        predicted = None if r["nn_predicted_age"] in MISSING else float(r["nn_predicted_age"])
        if predicted is not None and not np.isfinite(predicted):
            raise ValueError("Malformed external predicted age")
        accepted.append(
            dict(
                exam_id=r["exam_id"],
                patient_id=patient,
                role=r["role"],
                event=event,
                time=duration,
                age=age,
                sex=sex,
                normal=normal,
                age_gap=None if predicted is None else predicted - age,
            )
        )
    if len(accepted) + sum(exclusions.values()) != len(patients):
        raise AssertionError("Cohort accounting")
    return accepted, dict(exclusions)


def split_patients(patients, seed=98101):
    patients = sorted(patients)
    order = np.random.default_rng(seed).permutation(len(patients))
    cut = len(patients) * 4 // 5
    return {patients[int(i)]: ("train" if j < cut else "validation") for j, i in enumerate(order)}


def summarize(rows):
    time = np.array([r["time"] for r in rows])
    return dict(
        N=len(rows),
        events=sum(r["event"] for r in rows),
        zero_followup=int((time == 0).sum()),
        followup_years_quantiles={
            str(q): float(np.quantile(time, q)) for q in (0, 0.25, 0.5, 0.75, 0.95, 1)
        },
        known_3y=sum(r["event"] == 1 or r["time"] >= 3 for r in rows),
        censored_before_3y=sum(r["event"] == 0 and r["time"] < 3 for r in rows),
        events_by_3y=sum(r["event"] == 1 and r["time"] <= 3 for r in rows),
        normal=sum(r["normal"] == 1 for r in rows),
        abnormal=sum(r["normal"] == 0 for r in rows),
        normal_unknown=sum(r["normal"] is None for r in rows),
        age_gap_missing=sum(r["age_gap"] is None for r in rows),
    )


def prepare():
    output = RUN / "DEVELOPMENT_COHORT.json"
    if output.exists():
        return json.loads(output.read_text())
    assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
    if assignment["seed"] != 97101 or not assignment["label_blind"]:
        raise PermissionError("Original patient allocation required")
    patients = assignment["patients"]["ssl"] + assignment["patients"]["pool"]
    split = split_patients(patients)
    eligible = set()
    for role in ("ssl", "pool"):
        eligible.update(
            r["exam_id"] for r in json.loads((CODE / f"{role}_ELIGIBLE_INDEX.json").read_text())
        )
    rows, exclusions = first_exams(
        development_projection(CSV, assignment), sorted(patients), eligible
    )
    for r in rows:
        r["split"] = split[r["patient_id"]]
    if set(r["patient_id"] for r in rows) & set(assignment["patients"]["test"]):
        raise PermissionError("Test patient exclusion failed")
    result = dict(
        schema="phase8-development-cohort-v1",
        rows=rows,
        exclusions=exclusions,
        assignment_sha256=sha(CODE / "ASSIGNMENT.json"),
        allocated={k: sum(v == k for v in split.values()) for k in ("train", "validation")},
        summary={
            k: summarize([r for r in rows if r["split"] == k]) for k in ("train", "validation")
        },
        partition_summary={
            k: summarize([r for r in rows if r["role"] == k]) for k in ("ssl", "pool")
        },
        row_order_sha256=digest([r["exam_id"] for r in rows]),
        no_test_outcomes_decoded=True,
        no_diagnosis_columns_decoded=True,
    )
    new_json(output, result)
    return result
