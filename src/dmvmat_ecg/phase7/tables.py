"""Aggregate-only exports; preserve exact mean counts and undefined metrics."""

import csv
from fractions import Fraction
from pathlib import Path

import numpy as np

from dmvmat_ecg.phase6.metrics import METRICS

COUNTS = ("TP", "TN", "FP", "FN")
FORBIDDEN_FIELDS = {
    "exam_id",
    "patient_id",
    "ecg_id",
    "record_id",
    "participant_id",
    "prediction",
    "score_vector",
}


def mean_rows(rows):
    if not rows:
        raise ValueError("No empty mean")
    result = {}
    for field in METRICS:
        values = [r[field] for r in rows]
        result[field] = float(np.mean(values)) if all(x is not None for x in values) else None
    if "N" in rows[0]:
        ns = [r["N"] for r in rows]
        if len(set(ns)) != 1:
            raise ValueError("Cannot pool different cohort denominators")
        result["N"] = ns[0]
        for k in COUNTS:
            result[k] = sum(Fraction(r[k]) for r in rows) / len(rows)
        if sum(result[k] for k in COUNTS) != result["N"]:
            raise ValueError("Mean counts do not reconcile")
    return result


def value(x):
    if x is None:
        return "N/A"
    if isinstance(x, Fraction):
        return str(x.numerator) if x.denominator == 1 else str(x)
    if isinstance(x, float):
        return f"{x:.9g}"
    return str(x)


def tex_value(x):
    s = value(x)
    for a, b in (("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$")):
        s = s.replace(a, b)
    return s.replace("−", "-").replace("–", "--")


def export(root, name, rows, columns, caption):
    if not rows or FORBIDDEN_FIELDS & set(columns):
        raise PermissionError("Aggregate table required")
    if Path(name).name != name:
        raise ValueError("Unsafe table name")
    for row in rows:
        if {"N", *COUNTS} <= set(row):
            if sum(Fraction(row[k]) for k in COUNTS) != Fraction(row["N"]):
                raise ValueError("Count row does not sum to N")
    root = Path(root)
    csvpath = root / "tables" / (name + ".csv")
    latex = root / "tables_latex" / (name + ".tex")
    csvpath.parent.mkdir(parents=True, exist_ok=True)
    latex.parent.mkdir(parents=True, exist_ok=True)
    with csvpath.open("x", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        for row in rows:
            w.writerow([value(row.get(k)) for k in columns])
    lines = [
        r"\begin{table}[htbp]",
        r"\centering",
        r"\resizebox{\linewidth}{!}{%",
        r"\begin{tabular}{" + "l" * len(columns) + "}",
        r"\toprule",
        " & ".join(tex_value(k) for k in columns) + r" \\",
        r"\midrule",
    ]
    lines += [" & ".join(tex_value(row.get(k)) for k in columns) + r" \\" for row in rows]
    lines += [
        r"\bottomrule",
        r"\end{tabular}}",
        r"\caption{" + tex_value(caption) + "}",
        r"\end{table}",
    ]
    with latex.open("x") as f:
        f.write("\n".join(lines) + "\n")
    md = ["| " + " | ".join(columns) + " |", "|" + "|".join("---" for _ in columns) + "|"]
    md += ["| " + " | ".join(value(row.get(k)) for k in columns) + " |" for row in rows]
    return "\n".join(md)
