"""CODE identity-only split then permitted-row physical preparation; no test reads."""

import argparse
import json
import os
from collections import Counter

from dmvmat_ecg.phase4.safety import digest, new_json, sha

from .acquire import verify
from .contract import CODE, RAW, ROOT
from .csv_projection import project
from .patients import assign


def identities():
    os.umask(0o077)
    release = json.loads((ROOT / "docs/phase7/ZENODO_RELEASE.json").read_text())
    csv = next(e for e in release["files"] if e["name"] == "exams.csv")
    verify(RAW / "exams.csv", csv)
    rows = list(project(RAW / "exams.csv"))
    if len(rows) != 345779 or len({r["patient_id"] for r in rows}) != 233770:
        raise ValueError("CODE publisher identity counts differ")
    if any(set(row) != {"exam_id", "patient_id", "trace_file"} for row in rows):
        raise PermissionError("Unreviewed CSV field materialized")
    allocation = assign(rows)
    CODE.mkdir(mode=0o700, exist_ok=True)
    dest = CODE / "ASSIGNMENT.json"
    payload = dict(
        allocation,
        rows=rows,
        schema="phase7-patient-blind-code15-v1",
        identity_csv_md5=csv["checksum"],
        labels_decoded=False,
        reserved_columns_decoded=False,
        signal_payloads_read=False,
    )
    if dest.exists():
        if json.loads(dest.read_text()) != payload:
            raise PermissionError("Existing assignment differs; never redraw")
    else:
        new_json(dest, payload)
    summary = dict(
        status="CODE_PATIENT_ID_SPLIT_COMPLETE",
        partitions={
            role: dict(
                patients=len(allocation["patients"][role]),
                assigned_exams=len(allocation["exams"][role]),
                eligible_exams="NOT_YET_SIGNAL_AUDITED"
                if role != "test"
                else "LOCKED_NOT_ACCESSED",
            )
            for role in ("ssl", "pool", "test")
        },
        patient_overlap=0,
        exam_overlap=0,
        labels_decoded=False,
        reserved_columns_decoded=False,
        signal_payloads_read=False,
        trace_files=dict(Counter(r["trace_file"] for r in rows)),
        assignment_sha256=sha(dest),
        row_metadata_sha256=digest(rows),
    )
    if not (CODE / "IDENTITY_SPLIT_COMPLETE.json").exists():
        new_json(CODE / "IDENTITY_SPLIT_COMPLETE.json", summary)
    print(
        json.dumps(
            {
                k: v
                for k, v in summary.items()
                if k not in ("assignment_sha256", "row_metadata_sha256")
            },
            indent=2,
        ),
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("identities",))
    parser.parse_args()
    identities()


if __name__ == "__main__":
    main()
