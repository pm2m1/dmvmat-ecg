"""Exercise main's parsed flags past the stage loop using invented receipts."""

import json
import os
import sys

import pytest

from dmvmat_ecg.phase7 import pipeline, validation_report


@pytest.mark.parametrize("resume_units", [True, False])
def test_main_preserves_namespace_after_iterating_stage_arguments(
    tmp_path, monkeypatch, resume_units
):
    run = tmp_path / "private/invented_run"
    calls, checks = [], []
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    monkeypatch.setattr(pipeline, "RUN", run)
    monkeypatch.setattr(pipeline, "sha", lambda p: "synthetic-sha:" + str(p))
    monkeypatch.setattr(pipeline, "code_binding", lambda: {"invented.py": "unchanged"})
    monkeypatch.setattr(pipeline, "register", lambda _: {"files": {"invented": {}}})
    monkeypatch.setattr(pipeline, "prepare_available", lambda **_: 18)
    monkeypatch.setattr(pipeline, "call", lambda module, *args: calls.append((module, args)))
    monkeypatch.setattr(pipeline, "update_data_evidence", lambda: None)
    monkeypatch.setattr(pipeline.subprocess, "run", lambda command, **_: checks.append(command))
    monkeypatch.setattr(validation_report, "target_rows", lambda: ([], {}))
    monkeypatch.setattr(
        validation_report,
        "variant_decision",
        lambda _: dict(status="COMPLETE", selected="P-patient"),
    )
    monkeypatch.setattr(sys, "argv", ["pipeline", *(["--resume-units"] if resume_units else [])])
    prior = os.umask(0o077)
    try:
        pipeline.main()
    finally:
        os.umask(prior)
    assert [args for module, args in calls if module == "dmvmat_ecg.phase7.run"] == [
        ("finalize-data",),
        ("ssl",),
        ("sources",),
        ("targets",),
        ("oracle",),
    ]
    scratch = (
        ("--family", "scratch", "--domains", "CODE-15%")
        if resume_units
        else ("--family", "scratch")
    )
    assert [args for module, args in calls if module == "dmvmat_ecg.phase7.label_signal"] == [
        scratch,
        ("--family", "P-patient"),
    ]
    prefix = "PART_A_UNITS_OPERATION" if resume_units else "PART_A_OPERATION"
    assert not (run / (prefix + "_FAILED.json")).exists()
    complete = json.loads((run / (prefix + "_COMPLETE.json")).read_text())
    assert complete["test_access"] is False and complete["committed"] is False
    assert complete["status"] == "STOP_AWAIT_AUTHOR_COMMIT_AND_EXACT_CONTINUATION"
    assert len(checks) == 3 and all("git" not in command for command in checks)
