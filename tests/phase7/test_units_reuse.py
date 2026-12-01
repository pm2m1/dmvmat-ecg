"""Invented preserved validation artifacts: narrow amendment reuse, no fitting."""

import json

import numpy as np
import pytest

from dmvmat_ecg.phase4.safety import sha
from dmvmat_ecg.phase7 import units_reuse as reuse
from dmvmat_ecg.phase7.units import STORED_PER_MV, accepts, evaluate


def waves():
    return np.random.default_rng(71).normal(size=(4096, 12))


def setup(tmp_path, monkeypatch):
    root = tmp_path
    run = root / "private/phase7_run"
    (run / "targets").mkdir(parents=True)
    (run / "decomposition").mkdir()
    docs = root / "docs/phase7"
    docs.mkdir(parents=True)
    (docs / "UNITS_AMENDMENT.md").write_text("Invented author decision; synthetic fixture")
    original = {
        "src/dmvmat_ecg/phase7/code_signals.py": "oldunits",
        "src/dmvmat_ecg/phase7/targets.py": "fixedoptimizer",
    }
    current = dict(original, **{"src/dmvmat_ecg/phase7/code_signals.py": "amendedunits"})
    (run / "PART_A_OPERATION_STARTED.json").write_text(json.dumps(dict(compute=original)))
    (run / "PART_A_OPERATION_FAILED.json").write_text('{"preserved": true}')
    p = run / "targets/invented.json"
    p.with_suffix(".npz").write_bytes(b"opaque invented predictor fixture")
    r = dict(
        recipe=dict(family="scratch", domain="CPSC", code=original, budget=128),
        predictions_sha256=sha(p.with_suffix(".npz")),
    )
    p.write_text(json.dumps(r))
    monkeypatch.setattr(reuse, "ROOT", root)
    monkeypatch.setattr(reuse, "RUN", run)
    monkeypatch.setattr(reuse, "MANIFEST", run / "UNITS_AMENDMENT_UNAFFECTED_REUSE.json")
    return p, r, current


def test_reuses_exact_original_bytes_without_rebinding_or_mutation(tmp_path, monkeypatch):
    p, r, current = setup(tmp_path, monkeypatch)
    before = p.read_bytes()
    reuse.register(current)
    assert reuse.allowed(p, r, current) and p.read_bytes() == before
    p.with_suffix(".npz").write_bytes(b"changed predictor")
    assert not reuse.allowed(p, r, current)


def test_unrelated_optimizer_change_cannot_claim_unit_only_reuse(tmp_path, monkeypatch):
    _, _, current = setup(tmp_path, monkeypatch)
    current["src/dmvmat_ecg/phase7/targets.py"] = "changedoptimizer"
    with pytest.raises(PermissionError):
        reuse.register(current)


def test_approval_boolean_cannot_override_failed_or_missing_lead():
    x = waves()
    result = evaluate(x * STORED_PER_MV, x)
    assert accepts(result)
    result["leads"][0]["pearson"] = 0.8
    assert not accepts(result)
    result["leads"][0]["pearson"] = 1.0
    result["leads"][1]["lead"] = "I"
    assert not accepts(result)
