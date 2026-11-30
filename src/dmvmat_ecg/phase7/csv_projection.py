"""Decode only explicitly permitted CSV cells; never materialize reserved values."""

import csv
import io
import mmap
from pathlib import Path

from dmvmat_ecg.phase4b.source_data import cell_spans, csv_spans

from .contract import IDENTITY_COLUMNS, POOL_COLUMNS, RESERVED_COLUMNS


def cell(data, span):
    a, b = span
    return next(csv.reader(io.StringIO(data[a:b].decode("utf-8-sig"))))[0]


def project(path, *, pool_ids=None, guard=None):
    """IDs first; pool-only additional cells. Unselected cells remain byte spans.

    Downloading/hashing opaque CSV bytes is separate from decoding columns. The
    scanner locates boundaries without constructing strings for unselected data.
    It never decodes a whole data row, including one permitted pool row.
    """
    pool_ids = None if pool_ids is None else set(pool_ids)
    if pool_ids is not None:
        if guard is None:
            raise PermissionError("A persisted pool role guard is required before labels")
        guard.check(list(pool_ids), "pool")
    with Path(path).open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        rows = iter(csv_spans(data))
        a, b = next(rows)
        names = next(csv.reader(io.StringIO(data[a:b].decode("utf-8-sig"))))
        if len(set(names)) != len(names) or not IDENTITY_COLUMNS <= set(names):
            raise ValueError("Unexpected CODE identity CSV schema")
        wanted = IDENTITY_COLUMNS | (POOL_COLUMNS if pool_ids is not None else set())
        if not wanted <= set(names) or wanted & RESERVED_COLUMNS:
            raise PermissionError("Outside allowed CODE CSV projection")
        lookup = {name: names.index(name) for name in wanted}
        for a, b in rows:
            if a == b:
                continue
            spans = cell_spans(data, a, b)
            if len(spans) != len(names):
                raise ValueError("Malformed CSV row")
            rid = cell(data, spans[lookup["exam_id"]])
            if pool_ids is not None and rid not in pool_ids:
                continue
            yield {name: cell(data, spans[column]) for name, column in lookup.items()}


def binary(value):
    if value in ("True", "true", "1", "1.0"):
        return 1
    if value in ("False", "false", "0", "0.0"):
        return 0
    raise ValueError("Unknown CODE diagnostic value; never negative-impute")


def pool_label(row):
    return int(any(binary(row[k]) for k in ("1dAVb", "RBBB", "LBBB")))
