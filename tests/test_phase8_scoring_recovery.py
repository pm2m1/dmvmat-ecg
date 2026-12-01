"""Recovery regressions use invented survival data and temporary artifacts only."""

import json
from types import SimpleNamespace

import numpy as np
import pytest

from dmvmat_ecg.phase8 import recovery, recovery_inputs, sealed_evaluation
from dmvmat_ecg.phase8.survival import (
    baseline,
    evaluate,
    fixed_horizons,
    structured,
    survival_probability,
)


def invented():
    rng = np.random.default_rng(98)
    times = rng.uniform(0.1, 8, 300)
    events = np.arange(300) % 3 == 0
    eta = rng.normal(size=300).astype(np.float32)
    base = baseline(events, times, eta)
    p = 1 - survival_probability(base, eta, [3])[:, 0]
    return events, times, eta, base, p


def test_float32_generation_is_exact_but_promoted_recomputation_is_not():
    _, _, eta, base, p = invented()
    promoted = 1 - survival_probability(base, eta.astype(float), [3])[:, 0]
    assert p.dtype == promoted.dtype == np.float64
    assert not np.array_equal(p, promoted)
    assert sealed_evaluation.validate_generating_probabilities(eta, p, base)["bitwise"]
    with pytest.raises(ArithmeticError, match="bitwise"):
        sealed_evaluation.validate_generating_probabilities(eta.astype(float), p, base)
    corrupt = p.copy()
    corrupt[0] = np.nextafter(corrupt[0], np.inf)
    with pytest.raises(ArithmeticError, match="bitwise"):
        sealed_evaluation.validate_generating_probabilities(eta, corrupt, base)


def test_sealed_three_year_values_are_authoritative_and_concordance_unchanged(monkeypatch):
    event, t, eta, base, p = invented()
    train = structured(event, t)
    horizons = fixed_horizons(train)
    calls = {}
    old_classify = sealed_evaluation.classification
    old_calibrate = sealed_evaluation.calibration

    def classify(e, time, risk, threshold):
        calls["classify"] = risk.copy()
        return old_classify(e, time, risk, threshold)

    def calibrate(y, risk, w):
        calls["calibrate"] = risk.copy()
        return old_calibrate(y, risk, w)

    monkeypatch.setattr(sealed_evaluation, "classification", classify)
    monkeypatch.setattr(sealed_evaluation, "calibration", calibrate)
    result, returned = sealed_evaluation.evaluate_sealed(
        train, event, t, eta, base, horizons, 0.03, p
    )
    assert np.array_equal(returned, p) and np.array_equal(calls["classify"], p)
    from dmvmat_ecg.phase8.survival import censor_model, ipcw_weights

    case, control, _ = ipcw_weights(censor_model(train), event, t, 3)
    assert np.array_equal(calls["calibrate"], p[case | control])
    original, _ = evaluate(train, event, t, eta, base, horizons, 0.03)
    for key in ("Harrell_C", "Uno_C", "time_AUROC_1y", "time_AUROC_3y"):
        assert result[key] == original[key]
    assert np.array_equal(eta, eta.astype(float).astype(np.float32))


def test_float64_baseline_path_and_frozen_threshold():
    event, t, eta, base, _ = invented()
    eta = eta.astype(float)
    p = 1 - survival_probability(base, eta, [3])[:, 0]
    assert sealed_evaluation.validate_generating_probabilities(eta, p, base)["bitwise"]
    train = structured(event, t)
    h = fixed_horizons(train)
    recovered, _ = sealed_evaluation.evaluate_sealed(train, event, t, eta, base, h, 0.05, p)
    old, _ = evaluate(train, event, t, eta, base, h, 0.05)
    assert recovered == old
    with pytest.raises(ValueError, match="threshold"):
        sealed_evaluation.evaluate_sealed(train, event, t, eta, base, h, None, p)


def test_outcome_cache_never_opened_without_complete_validation(tmp_path, monkeypatch):
    def forbidden(*args):
        raise AssertionError("Outcome file was opened before validation")

    monkeypatch.setattr(recovery_inputs, "sha", forbidden)
    with pytest.raises(PermissionError, match="pre-outcome"):
        recovery_inputs.load_existing_cohort(tmp_path / "never_open.json", "unused", None)


def test_old_commit_cannot_authorize_recovery():
    with pytest.raises(PermissionError, match="NEW"):
        recovery.require_author_commit(recovery_inputs.ORIGINAL_COMMIT)


def test_author_gate_precedes_any_operation_or_outcome_access(monkeypatch):
    events = []

    def no_commit(_):
        events.append("commit_gate")
        raise PermissionError("No author commit")

    monkeypatch.setattr(recovery, "require_author_commit", no_commit)
    with pytest.raises(PermissionError):
        recovery.execute("a" * 40)
    assert events == ["commit_gate"]


def test_cached_cohort_hash_and_id_order_are_preserved(tmp_path):
    from dmvmat_ecg.phase4.safety import sha

    p = tmp_path / "cohort.json"
    p.write_text(
        json.dumps(dict(rows=[dict(exam_id="invented1", patient_id="inventedP")], exclusions={}))
    )
    proof = recovery_inputs.ValidatedPredictions(
        {},
        [dict(exam_id="invented1", patient_id="inventedP")],
        {},
        {},
        tuple(dict(bitwise=True) for _ in range(14)),
    )
    assert (
        recovery_inputs.load_existing_cohort(p, sha(p), proof)["rows"][0]["exam_id"] == "invented1"
    )
    with pytest.raises(PermissionError, match="bytes changed"):
        recovery_inputs.load_existing_cohort(p, "not-the-hash", proof)


def test_primary_and_secondary_probability_rows_require_aligned_finite_values():
    _, _, eta, base, p = invented()
    eta = eta.copy()
    p = p.copy()
    eta[0] = np.nan
    p[0] = np.nan
    with pytest.raises(ArithmeticError, match="Missing primary"):
        sealed_evaluation.validate_generating_probabilities(eta, p, base)
    assert (
        sealed_evaluation.validate_generating_probabilities(eta, p, base, allow_missing=True)[
            "valid"
        ]
        == 299
    )
    eta[0] = np.inf
    p[0] = np.inf
    with pytest.raises(ArithmeticError, match="Infinite"):
        sealed_evaluation.validate_generating_probabilities(eta, p, base, allow_missing=True)


def test_recovery_workflow_validates_all_probabilities_before_cache_access(tmp_path, monkeypatch):
    import json

    from dmvmat_ecg.phase8 import recovery_scoring

    root = tmp_path
    old = root / "private/original"
    out = root / "private/recovery"
    prep = root / "private/preparation"
    prep.mkdir(parents=True)
    old.mkdir()
    proof = SimpleNamespace(checks=tuple(dict(bitwise=True) for _ in range(14)))
    cohort_key = str((old / "MORTALITY_COHORT.json").relative_to(root))
    (prep / "INPUT_BINDING.json").write_text(
        json.dumps(
            dict(
                original_manifest_sha256=recovery_inputs.MANIFEST_SHA256,
                transient_test_metrics_not_persisted=True,
                files={cohort_key: "invented-hash"},
            )
        )
    )
    monkeypatch.setattr(recovery, "ROOT", root)
    monkeypatch.setattr(recovery, "DOCS", root / "docs")
    monkeypatch.setattr(recovery, "PREPARATION", prep)
    monkeypatch.setattr(recovery, "ORIGINAL_OPERATION", old)
    monkeypatch.setattr(recovery, "RECOVERY_OUTPUT", out)
    order = []
    monkeypatch.setattr(recovery, "require_author_commit", lambda _: order.append("author_commit"))
    monkeypatch.setattr(recovery, "verify_original_evidence", lambda _: dict(invented=True))
    scope = SimpleNamespace(test_outcomes_allowed=False)
    monkeypatch.setattr(recovery, "RecoveryScope", lambda: scope)

    def validate(*args):
        assert not scope.test_outcomes_allowed
        order.append("all14_probabilities_bitwise")
        return proof

    monkeypatch.setattr(recovery_inputs, "validate_predictions", validate)

    def load(*args):
        assert scope.test_outcomes_allowed
        assert (out / "PRE_OUTCOME_VALIDATION_COMPLETE.json").exists()
        order.append("read_same_cached_cohort")
        return dict(invented=True)

    monkeypatch.setattr(recovery_inputs, "load_existing_cohort", load)
    monkeypatch.setattr(recovery_scoring, "run", lambda *args: order.append("one_scoring_recovery"))
    recovery.execute("a" * 40)
    assert order == [
        "author_commit",
        "all14_probabilities_bitwise",
        "read_same_cached_cohort",
        "one_scoring_recovery",
    ]
    with pytest.raises(FileExistsError):
        recovery.execute("a" * 40)
    assert order.count("one_scoring_recovery") == 1


def test_invented_committed_renderer_labels_recovery_and_exports_every_table(tmp_path, monkeypatch):
    import csv

    from dmvmat_ecg.phase8 import recovery_scoring as module
    from dmvmat_ecg.phase8.report import METRIC_COLS

    dev, output, docs = tmp_path / "dev", tmp_path / "recovery", tmp_path / "docs"
    for p in (dev, output, docs / "tables"):
        p.mkdir(parents=True)
    monkeypatch.setattr(module, "DOCS", docs)
    rng = np.random.default_rng(19)
    n = 180
    nt = 60
    t = rng.uniform(0.1, 8, n)
    e = np.arange(n) % 3 == 0
    eta = (-t + rng.normal(0, 0.05, n)).astype(np.float32)
    base = baseline(e[:nt], t[:nt], eta[:nt])
    risk = 1 - survival_probability(base, eta, [3])[:, 0]
    train = structured(e[:nt], t[:nt])
    h = fixed_horizons(train)
    data = SimpleNamespace(event=e, time=t, horizons=h)
    monkeypatch.setattr(module, "Development", lambda: data)
    monkeypatch.setattr(module, "train_indices", lambda *_: np.arange(nt))
    (dev / "COMPUTE_BENCHMARK.json").write_text(json.dumps(dict(training_cap=nt)))
    records = [
        dict(
            exam_id=str(i),
            patient_id=f"invented{i}",
            event=bool(e[i]),
            time=float(t[i]),
            normal=int(i % 2),
            age_gap=1.0,
        )
        for i in range(n)
    ]
    entries = []
    vectors = {}
    baselines = {}
    for model in [
        "M4 E1 P-patient",
        "M4 E2 scratch",
        "M4 E2 P-patient",
        "flat E2 P-patient",
        "B0",
        "external_age_gap",
    ]:
        seeds = [101, 202, 303] if model not in ["B0", "external_age_gap"] else ["deterministic"]
        for seed in seeds:
            key = (model, seed)
            entries.append(dict(model=model, seed=seed, threshold=0.03))
            vectors[key] = (eta.copy(), risk.copy())
            baselines[key] = base
    validated = recovery_inputs.ValidatedPredictions(
        dict(entries=entries),
        records,
        vectors,
        baselines,
        tuple(dict(bitwise=True) for _ in entries),
    )
    count = dict(
        scope="VALIDATION, not test",
        model="invented",
        seed=101,
        threshold=0.03,
        TP=1,
        TN=2,
        FP=3,
        FN=4,
        N=10,
        censored_before_3y=2,
    )
    with (docs / "tables/table3_validation_ablation_counts.csv").open("w") as f:
        w = csv.DictWriter(f, module.COUNT_COLUMNS)
        w.writeheader()
        w.writerow(count)
    with (docs / "tables/table4_validation_ablation_metrics.csv").open("w") as f:
        w = csv.DictWriter(f, METRIC_COLS)
        w.writeheader()
        w.writerow(dict(model="invented", seed=101, survival_N=12))
    ci = dict(CI95=[-0.01, 0.01], CI9875=[-0.02, 0.02], valid=10000, requested=10000)
    margins = {
        item["model"]: {k: ci.copy() for k in ["Harrell_C", "AUROC_3y", "time_AUROC_3y"]}
        for item in entries
    }
    monkeypatch.setattr(
        module, "bootstrap_primary", lambda *args: (margins, {p: ci.copy() for p in module.PRIMARY})
    )
    monkeypatch.setattr(module, "km_figure", lambda *_: None)
    module.run(
        validated,
        dict(rows=records, exclusions={}),
        dev,
        output,
        "a" * 40,
        recovery_inputs.MANIFEST_SHA256,
        dict(neural_matches=12),
    )
    text = (docs / "FINAL_RESULTS_TABLES.md").read_text()
    assert "scoring recovery 1 (disclosed)" in text
    assert "single authorized mortality test-scoring operation" not in text
    assert len(list((docs / "tables").glob("final_*.csv"))) == 7
    assert len(list((docs / "tables_latex").glob("final_*.tex"))) == 7
    for name in [
        "final_table1_test_counts.csv",
        "final_table3_ablation_counts.csv",
        "final_table5_subgroup_counts.csv",
    ]:
        with (docs / "tables" / name).open() as f:
            from fractions import Fraction

            assert all(
                sum(Fraction(r[k]) for k in ["TP", "TN", "FP", "FN"]) == int(r["N"])
                for r in csv.DictReader(f)
            )
    assert (
        json.loads((output / "SCORING_COMPLETE.json").read_text())["label"]
        == "scoring recovery 1 (disclosed)"
    )
