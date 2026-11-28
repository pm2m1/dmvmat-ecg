"""Finite synthetic fit rosters; no dataset access."""

import json

import pytest

from dmvmat_ecg.phase6 import paper_pipeline
from dmvmat_ecg.phase6.paper_training import source_name


@pytest.mark.parametrize("included,source_count,target_count", [(False, 33, 432), (True, 39, 576)])
def test_paper_roster_is_complete_and_unique(
    tmp_path, monkeypatch, included, source_count, target_count
):
    monkeypatch.setattr(paper_pipeline, "RUN", tmp_path)
    decision = dict(status="INCLUDE" if included else "DO_NOT_INCLUDE", included=included)
    (tmp_path / "M5_DECISION.json").write_text(json.dumps(decision))
    jobs = paper_pipeline.jobs("transfer-sources")
    assert len(jobs) == source_count
    records = {}
    for kind, args in jobs:
        if kind == "paper":
            v, n, s, domain, *mode = args
            mode = mode[0] if mode else "aligned"
            name = source_name(v, n, s, domain, mode)
        else:
            v, n, s, mode, domain = args
            name = f"{v}_{n}_{s}_{mode}"
        assert name not in records
        records[name] = dict(recipe=dict(variant=v, outputs=n, seed=s, mode=mode, domain=domain))
    roster = paper_pipeline.target_specs(records, decision)
    assert len(roster) == len(set(roster)) == target_count
    assert {r[1] for r in roster} == {"CPSC", "Georgia", "Chapman-Ningbo"}
    if not included:
        assert all(r[1] == "CPSC" and r[4] == 128 for r in roster if "M5_" in r[0])
    assert sum(r[-1] == "mat" for r in roster) == 90


def test_unresolved_architecture_cannot_start_targets():
    with pytest.raises(PermissionError):
        paper_pipeline.target_specs({}, dict(status="UNRESOLVED", included=None))
