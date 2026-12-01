"""Invented serialization regression fixtures; no clinical records."""

import json
from types import SimpleNamespace

import numpy as np
import pytest

from dmvmat_ecg.phase4.safety import sha
from dmvmat_ecg.phase6 import recover_reporting
from dmvmat_ecg.phase6.serialization import validated_metadata


def test_target_job_writes_report_with_full_fit_duplicate_fields(tmp_path, monkeypatch):
    import torch

    from dmvmat_ecg.phase4c_placebo import target as engine
    from dmvmat_ecg.phase6 import paper_training

    monkeypatch.setattr(paper_training, "ROOT", tmp_path)
    monkeypatch.setattr(paper_training, "RUN", tmp_path)
    monkeypatch.setattr(
        paper_training, "Scope", lambda: SimpleNamespace(install=lambda: None, extra_files=set())
    )
    monkeypatch.setattr(paper_training, "paper_binding", lambda: {"invented": "code"})
    monkeypatch.setattr(paper_training, "build", lambda *args: torch.nn.Linear(1, 2))
    cp = tmp_path / "invented_source.pt"
    torch.save(dict(state=torch.nn.Linear(1, 2).state_dict()), cp)
    (tmp_path / "sources").mkdir()
    norm = dict(mean=0.0, std=1.0, training_identity="invented", origin="invented")
    source = dict(
        recipe=dict(outputs=2, seed=15101, variant="M4"),
        checkpoint=cp.name,
        checkpoint_sha256=sha(cp),
        normalization=norm,
    )
    (tmp_path / "sources/invented.json").write_text(json.dumps(source))
    y = np.zeros((500, 2), np.float32)
    y[:50] = 1
    target = SimpleNamespace(identity="invented-target", labels=lambda role: y)
    monkeypatch.setattr(paper_training, "Target", lambda domain: target)
    monkeypatch.setattr(paper_training, "historical_target", lambda *args: None)
    p = {role: np.full((500, 2), 0.25, np.float32) for role in ("A", "B")}
    info = dict(
        source_seed=15101,
        draw_seed=16101,
        budget=128,
        normalization=norm,
        updates=200,
        history=[1.0] * 200,
        state_hash="invented",
    )
    monkeypatch.setattr(engine, "full_fit", lambda *args: (None, p, info))
    name = paper_training.target_job("invented", "CPSC", 15101, 16101, 128)
    report = json.loads((tmp_path / "targets" / (name + ".json")).read_text())
    assert report["source_seed"] == 15101 and report["status"] == "COMPLETE"
    assert report["predictions_sha256"] == sha(tmp_path / "targets" / (name + ".npz"))
    assert paper_training.target_job("invented", "CPSC", 15101, 16101, 128) == name


def test_exact_duplicate_keyword_failure_and_repair():
    info = dict(source_seed=15101, draw_seed=16101, budget=128, state_hash="invented")
    with pytest.raises(TypeError):
        dict(source_seed=15101, **info)
    merged = validated_metadata(info, dict(source_seed=15101, draw_seed=16101, budget=128))
    assert merged == info


@pytest.mark.parametrize("key", ["source_seed", "draw_seed", "budget", "normalization"])
def test_conflicting_metadata_stops(key):
    with pytest.raises(PermissionError):
        validated_metadata({key: "wrong"}, {key: "expected"})


def test_compatibility_allows_report_change_but_not_numerical_change():
    old = "def source_job():\n return 1\ndef target_job():\n a=1\n save(a)\n print(a)\n return a\n"
    new = old.replace("save(a)", "save(fixed(a))")
    assert recover_reporting.numeric_compatibility(old, new)["source_functions_unchanged"]
    with pytest.raises(PermissionError):
        recover_reporting.numeric_compatibility(old, new.replace("a=1", "a=2"))
    with pytest.raises(PermissionError):
        recover_reporting.numeric_compatibility(old, new.replace("return 1", "return 2"))


def test_reconstruct_is_read_only_and_does_not_invent_missing_trace(tmp_path, monkeypatch):
    monkeypatch.setattr(recover_reporting, "RUN", tmp_path)
    folder = tmp_path / "targets"
    folder.mkdir()
    name = "invented_validation"
    pp = folder / (name + ".npz")
    np.savez_compressed(
        pp, A=np.full((500, 2), 0.25, np.float32), B=np.full((500, 2), 0.75, np.float32)
    )
    recipe = dict(
        source_name="invented_source",
        source_sha256="invented-hash",
        selection="full",
        domain="CPSC",
        target_bundle="invented-bundle",
        s=15101,
        d=16101,
        budget=128,
    )
    start = folder / (name + ".started.json")
    start.write_text(json.dumps(dict(recipe=recipe)))
    descriptor = dict(started_sha256=sha(start), predictions_sha256=sha(pp))
    y = np.zeros((500, 2), np.float32)
    y[:50] = 1
    target = SimpleNamespace(identity="invented-bundle", labels=lambda role: y)
    source = dict(
        recipe=dict(variant="M4"),
        checkpoint_sha256="invented-hash",
        normalization=dict(mean=0, std=1),
    )
    r = recover_reporting.reconstruct(
        name, descriptor, {"invented_source": source}, {"CPSC": target}, "invented-evidence"
    )
    assert r["history"] is None and r["state_hash"] is None and r["runtime_seconds"] is None
    assert not r["metadata_recovery"]["training_rerun"]
    assert (
        sha(pp) == descriptor["predictions_sha256"] and sha(start) == descriptor["started_sha256"]
    )
    assert all(
        sum(row[k] for k in ("TP", "TN", "FP", "FN")) == 500
        for m in r["metrics"].values()
        for row in m["per_label"]
    )
