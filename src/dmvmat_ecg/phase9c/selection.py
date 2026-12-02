"""Project only the already selected Phase9 development-validation patients."""

import json
import mmap
from pathlib import Path

from dmvmat_ecg.phase9.data import fields, skip


def sampled_development_rows(path, selected):
    wanted = {int(r["index"]): r for r in selected}
    if len(wanted) != len(selected):
        raise PermissionError("Duplicate saved selection index")
    result = {}
    index = 0
    with Path(path).open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as b:
        top = fields(b, 0)
        i, end = top["rows"]
        i += 1
        while i < end:
            while b[i] in b" \r\n\t,":
                i += 1
            if b[i] == 93:
                break
            if index in wanted:
                spans = fields(b, i)

                def decode(k):
                    return json.loads(b[slice(*spans[k])])

                if decode("split") != "validation" or decode("role") not in ("ssl", "pool"):
                    raise PermissionError("Selected outcome outside development validation")
                identity = wanted[index]
                if (
                    decode("exam_id") != identity["exam_id"]
                    or decode("patient_id") != identity["patient_id"]
                ):
                    raise PermissionError("Saved selected identity differs")
                result[index] = {
                    k: decode(k)
                    for k in (
                        "exam_id",
                        "patient_id",
                        "role",
                        "event",
                        "time",
                        "age",
                        "sex",
                        "normal",
                    )
                } | {"index": index}
            i = skip(b, i)
            index += 1
    if set(result) != set(wanted):
        raise PermissionError("Missing selected validation outcomes")
    rows = [result[int(r["index"])] for r in selected]
    if len({r["patient_id"] for r in rows}) != len(rows):
        raise PermissionError("Repeated selected patient")
    return rows
