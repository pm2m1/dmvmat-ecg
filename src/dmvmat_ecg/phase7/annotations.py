"""Validation-only exact-code/demographic projection with explicit membership."""

import ast
import csv
import io
import json
import mmap

import numpy as np

from dmvmat_ecg.phase4b.source_data import cell_spans, csv_spans

from .contract import CODE, ROOT
from .csv_projection import cell

STRICT_SNOMED = frozenset(("270492004", "713427006", "733534002"))
AMBIGUOUS_SNOMED = frozenset(("59118001", "233917008", "164909002"))
STRICT_SCP = frozenset(("1AVB", "CRBBB", "CLBBB"))


def strict_cd(codes, *, source=False):
    if not codes:
        return np.nan
    values = set(codes)
    if values & (STRICT_SCP if source else STRICT_SNOMED):
        return 1.0
    if not source and values & AMBIGUOUS_SNOMED:
        return np.nan
    # Recorded exact-code absence only, never confirmed clinical absence.
    return 0.0


def age_value(value):
    try:
        age = float(value)
    except (TypeError, ValueError):
        return None
    return age if np.isfinite(age) and 0 <= age <= 120 else None


def sex_value(value):
    return {
        "male": "M",
        "m": "M",
        "1": "M",
        "true": "M",
        "female": "F",
        "f": "F",
        "0": "F",
        "false": "F",
    }.get(str(value).lower().strip())


def demographic_key(age, sex):
    age = age_value(age)
    band = (
        "unknown"
        if age is None
        else "<40"
        if age < 40
        else ("40-59" if age < 60 else "60-79" if age < 80 else "80+")
    )
    return band + "/" + (sex_value(sex) or "unknown")


def source_fold9(path, ids, scope):
    """Only fold9 cells; no fold10 ID/annotation/signal field is decoded."""
    ids = list(ids)
    scope.extra_files.add(path)
    wanted = set(ids)
    rows = {}
    with path.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        spans = iter(csv_spans(data))
        a, b = next(spans)
        names = next(csv.reader(io.StringIO(data[a:b].decode("utf-8-sig"))))
        fields = ("ecg_id", "strat_fold", "scp_codes", "age", "sex")
        ix = {n: names.index(n) for n in fields}
        for a, b in spans:
            if a == b:
                continue
            cells = cell_spans(data, a, b)
            if len(cells) != len(names):
                raise ValueError("Malformed source CSV")
            if int(cell(data, cells[ix["strat_fold"]])) != 9:
                continue
            rid = str(int(cell(data, cells[ix["ecg_id"]])))
            if rid not in wanted:
                continue
            if rid in rows:
                raise ValueError("Duplicate fold9 ID")
            codes = ast.literal_eval(cell(data, cells[ix["scp_codes"]]))
            if not isinstance(codes, dict):
                raise ValueError("SCP dictionary required")
            active = [c for c, v in codes.items() if float(v) > 0]
            rows[rid] = dict(
                strict=strict_cd(active, source=True),
                age=age_value(cell(data, cells[ix["age"]])),
                # PTB sex:0 female,1 male.
                sex=sex_value(cell(data, cells[ix["sex"]])),
            )
    if set(rows) != wanted:
        raise PermissionError("Fold9 exact membership missing")
    return [rows[r] for r in ids]


def pool_annotations(target, domain, scope):
    """Raw diagnosis access is restricted to previously guarded pool headers."""
    if domain == "CODE-15%":
        labels = json.loads((CODE / "POOL_LABELS.json").read_text())
        target.x.guard.check(target.records, "pool")
        return [
            dict(
                strict=labels[r]["y"],
                age=age_value(labels[r]["age"]),
                sex=sex_value(labels[r]["is_male"]),
            )
            for r in target.records
        ]
    raw = ROOT / "data/raw/cinc2021_v1_0_3"
    result = []
    for rid in target.records:
        target.guard.check([rid])
        path = raw / (rid + ".hea")
        if not path.is_relative_to(raw) or path.resolve() != path:
            raise PermissionError("Pool header escapes namespace")
        scope.extra_files.add(path)
        # Do not use a recursive raw scan or a header parser on unassigned IDs.
        age, sex, codes = None, None, None
        with path.open("r") as f:
            for line in f:
                if not line.startswith("#") or ":" not in line:
                    continue
                name, value = line[1:].split(":", 1)
                if name.strip().lower() == "age":
                    age = age_value(value.strip())
                elif name.strip().lower() == "sex":
                    sex = sex_value(value.strip())
                elif name.strip().lower() == "dx":
                    codes = [c.strip() for c in value.split(",") if c.strip()]
        if codes is None or not all(c.isdigit() for c in codes):
            raise ValueError("Pool recorded codes missing")
        result.append(dict(strict=strict_cd(codes), age=age, sex=sex))
    return result
