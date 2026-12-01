"""Invented aggregate arithmetic and historical-binding checks; no data access."""

import hashlib
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_threshold_orientation_and_undefined():
    m = load("export_per_seed_results")
    r = m.threshold_metrics(dict(TP=2, TN=6, FP=1, FN=1, N=10))
    assert r["precision"] == pytest.approx(2 / 3)
    assert r["specificity"] == pytest.approx(6 / 7)
    assert r["F1"] == pytest.approx(2 / 3)
    assert r["NPV"] == pytest.approx(6 / 7)
    assert m.threshold_metrics(dict(TP=0, TN=7, FP=0, FN=3, N=10))["precision"] is None
    with pytest.raises(ValueError, match="count row"):
        m.threshold_metrics(dict(TP=2, TN=6, FP=1, FN=1, N=9))


def test_macro_is_mean_of_label_metrics_and_missing_is_not_zero():
    m = load("export_per_seed_results")
    rows = [
        dict(model="invented", seed=1, label="a", TP=2, TN=6, FP=1, FN=1, N=10),
        dict(model="invented", seed=1, label="b", TP=0, TN=7, FP=0, FN=3, N=10),
    ]
    result = m.threshold_rows(rows, ("model", "seed"))
    assert result[-1]["label"] == "macro"
    assert result[-1]["recall"] == pytest.approx(1 / 3)
    assert result[-1]["precision"] is None
    assert "TP" not in result[-1]


def test_check_means_rejects_missing_groups_and_discrepancies():
    m = load("export_per_seed_results")
    rows = [dict(model="x", AP=0.2), dict(model="x", AP=0.4)]
    assert m.check_means(rows, [dict(model="x", AP=".3")], ("model",), ("AP",)) == 1
    with pytest.raises(ValueError, match="mismatch"):
        m.check_means(rows, [dict(model="x", AP=".4")], ("model",), ("AP",))
    with pytest.raises(ValueError, match="Missing"):
        m.check_means(rows, [dict(model="y", AP=".4")], ("model",), ("AP",))


def test_historical_bindings_reject_mutation_and_missing(tmp_path):
    m = load("verify_frozen_protocols")
    p = tmp_path / "public.txt"
    p.write_text("frozen")
    files = {"public.txt": hashlib.sha256(p.read_bytes()).hexdigest()}
    (tmp_path / "later.txt").write_text("later aggregate export")
    assert m.verify_pinned(tmp_path, files) == 1
    p.write_text("changed")
    with pytest.raises(PermissionError, match="changed"):
        m.verify_pinned(tmp_path, files)
    p.unlink()
    with pytest.raises(PermissionError, match="changed"):
        m.verify_pinned(tmp_path, files)


def test_committed_exports_reconcile_without_private_inputs():
    assert load("export_per_seed_results").verify() == 2896
