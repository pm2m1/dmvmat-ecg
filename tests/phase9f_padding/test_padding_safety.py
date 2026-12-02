"""Identity projection and selected-row guard tests with invented records."""

import json

import numpy as np
import pytest

from dmvmat_ecg.phase7.patients import RowGuard
from dmvmat_ecg.phase9f_padding.inputs import development_metadata
from dmvmat_ecg.phase9f_padding.run import guarded_row


def test_development_projection_never_decodes_outcomes(tmp_path, monkeypatch):
    rows = [
        dict(
            exam_id=str(i),
            patient_id=str(i),
            role="ssl",
            split="train" if i == 0 else "validation",
            event="UNREAD",
            time="UNREAD",
            age="UNREAD",
            normal="UNREAD",
        )
        for i in range(2)
    ]
    p = tmp_path / "cohort.json"
    p.write_text(json.dumps(dict(rows=rows)))
    original = json.loads

    def guarded(value, *args, **kwargs):
        if value in (b'"UNREAD"', '"UNREAD"'):
            raise AssertionError("Outcome/covariate value was decoded")
        return original(value, *args, **kwargs)

    monkeypatch.setattr(json, "loads", guarded)
    result = development_metadata(p)
    assert len(result) == 2
    assert all(set(r) == {"exam_id", "patient_id", "role", "split", "index"} for r in result)
    rows[1]["role"] = "test"
    p.write_text(json.dumps(dict(rows=rows)))
    with pytest.raises(PermissionError):
        development_metadata(p)


def test_forbidden_signal_row_never_selected():
    guard = RowGuard(dict(exams=dict(ssl=["a"], pool=["c"], test=["b"])))

    class Dataset:
        def __init__(self):
            self.reads = []

        def __getitem__(self, index):
            self.reads.append(index)
            return np.ones((4096, 12), np.float32)

    data = Dataset()
    positions = dict(a=0, b=1, c=2)
    guarded_row(data, positions, "a", "ssl", guard)
    with pytest.raises(PermissionError):
        guarded_row(data, positions, "b", "ssl", guard)
    assert data.reads == [0]
