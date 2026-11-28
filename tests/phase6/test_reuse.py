"""Synthetic checks of existing-validation reuse; no clinical inputs."""

import json
from types import SimpleNamespace

import numpy as np
import pytest

from dmvmat_ecg.phase3b.protocol import seed
from dmvmat_ecg.phase4.safety import digest, sha
from dmvmat_ecg.phase6 import reuse


def test_validation_reference_integrity_and_originals_unchanged(tmp_path, monkeypatch):
    monkeypatch.setattr(reuse, "ROOT", tmp_path)
    root = tmp_path / "private/phase5_replication_run"
    name = "placebo_s15101_d16101_b128"
    report = root / "CPSC/fits" / (name + ".json")
    pred = root / "CPSC/predictions" / (name + ".npz")
    pred.parent.mkdir(parents=True)
    report.parent.mkdir(parents=True)
    p = np.full((500, 2), 0.25, dtype=np.float32)
    np.savez_compressed(pred, A=p, B=p)
    target = SimpleNamespace(identity="invented-bundle", split={"A": ["invented-A"]})
    r = dict(
        status="COMPLETE",
        source_seed=15101,
        draw_seed=16101,
        budget=128,
        updates=200,
        mask_index=127,
        fit_seed=seed([78501, 15101, 16101, 128]),
        source_sha256="invented-source",
        state_hash="invented-state",
        history=[1.0] * 200,
        bundle_sha256=target.identity,
        split_sha256=digest(target.split),
        predictions_sha256=sha(pred),
    )
    report.write_text(json.dumps(r))
    frozen = dict(
        report=str(report.relative_to(root)),
        sha256=sha(report),
        state_hash=r["state_hash"],
        predictions_sha256=sha(pred),
    )
    binding = root / "VALIDATION_RELEASE_BINDING.json"
    binding.write_text(json.dumps(dict(reference_fits=dict(CPSC=[frozen]))))
    before = [sha(p) for p in (report, pred, binding)]
    source = dict(recipe=dict(variant="M4", mode="placebo"), checkpoint_sha256="invented-source")
    scope = SimpleNamespace(extra_files=set())
    arrays, info = reuse.historical_target(source, target, "CPSC", 15101, 16101, 128, scope, "full")
    assert np.array_equal(arrays["A"], p)
    assert info["reused_historical_validation"]
    assert before == [sha(p) for p in (report, pred, binding)]
    report.write_text(json.dumps(dict(r, updates=199)))
    with pytest.raises(PermissionError):
        reuse.historical_target(source, target, "CPSC", 15101, 16101, 128, scope, "full")


@pytest.mark.parametrize(
    "shape,dtype,value",
    [((501, 2), "float32", 0.5), ((500, 2), "float64", 0.5), ((500, 2), "float32", 1.1)],
)
def test_reuse_rejects_wrong_array_contract(shape, dtype, value):
    p = np.full(shape, value, dtype=dtype)
    with pytest.raises(PermissionError):
        reuse.validate_arrays(dict(A=p, B=p))
