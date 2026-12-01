"""End-to-end aggregate export checks with invented survival evidence only."""

import json
from types import SimpleNamespace

import numpy as np
import torch

from dmvmat_ecg.phase8 import protocol, report
from dmvmat_ecg.phase8.models import CONDITIONS
from dmvmat_ecg.phase8.survival import baseline, evaluate, fixed_horizons, structured


def test_invented_complete_report_and_protocol(tmp_path, monkeypatch):
    run, docs = tmp_path / "private" / "invented", tmp_path / "docs"
    run.mkdir(parents=True)
    docs.mkdir()
    (run / "fits").mkdir()
    rng = np.random.default_rng(54)
    n = 160
    t = rng.uniform(0.1, 8, n)
    e = np.arange(n) % 3 == 0
    training, validation = np.arange(60), np.arange(60, n)
    y = structured(e[training], t[training])
    horizons = fixed_horizons(y)
    data = SimpleNamespace(
        event=e,
        time=t,
        rows=[{"normal": int(i % 2), "age_gap": 0.0} for i in range(n)],
        horizons=horizons,
    )
    (run / "DEVELOPMENT_COHORT.json").write_text("{}")
    (run / "COMPUTE_BENCHMARK.json").write_text(json.dumps({"training_cap": 60}))
    (run / "FEATURES_READY.json").write_text(json.dumps({"horizons": horizons}))
    fits = {}
    for arch, mode, init in CONDITIONS:
        for seed in (101, 202, 303):
            name = f"{arch}_{mode}_{init}_{seed}"
            eta = -t + rng.normal(0, 0.05, n)
            b = baseline(e[training], t[training], eta[training])
            metrics, risk3 = evaluate(y, e[validation], t[validation], eta[validation], b, horizons)
            base = {
                k: np.asarray(v).tolist() if isinstance(v, np.ndarray) else v for k, v in b.items()
            }
            torch.save({"baseline": base}, run / "fits" / f"{name}.pt")
            r = dict(
                recipe=dict(architecture=arch, mode=mode, initialization=init, seed=seed),
                metrics=metrics,
                runtime_seconds=1.0,
                selected_epoch=1,
            )
            (run / "fits" / f"{name}.json").write_text(json.dumps(r))
            fits[name] = (r, dict(validation_indices=validation, eta=eta[validation], risk3=risk3))
    bases = {}
    for name in ("B0", "external_age_gap"):
        eta = -t
        b = baseline(e[training], t[training], eta[training])
        metrics, p = evaluate(y, e[validation], t[validation], eta[validation], b, horizons)
        np.savez(
            run / f"{name}_validation.npz",
            eta=eta[validation],
            risk3=p,
            validation_indices=validation,
        )
        bases[name] = dict(
            metrics=metrics,
            baseline={
                k: np.asarray(v).tolist() if isinstance(v, np.ndarray) else v for k, v in b.items()
            },
        )
    (run / "BASELINES.json").write_text(json.dumps(bases))
    monkeypatch.setattr(report, "RUN", run)
    monkeypatch.setattr(report, "DOCS", docs)
    monkeypatch.setattr(report, "read_fits", lambda: fits)
    monkeypatch.setattr(report, "Development", lambda: data)
    monkeypatch.setattr(report, "train_indices", lambda *_: training)
    monkeypatch.setattr(report, "data_report", lambda *_: None)
    ci = dict(CI95=[0.5, 0.9], CI9875=[0.4, 0.99], valid=10000, requested=10000)
    monkeypatch.setattr(
        report, "patient_intervals", lambda *_: {"Harrell_C": ci.copy(), "AUROC_3y": ci.copy()}
    )
    monkeypatch.setattr(report, "dynamic_auc_interval", lambda *_: ci.copy())
    decision = report.generate()
    assert decision["selected"] in ("scratch", "P-patient")
    assert len(list((docs / "tables").glob("*.csv"))) == 9
    assert len(list((docs / "tables_latex").glob("*.tex"))) == 9
    assert (docs / "figures/validation_risk_tertiles.svg").exists()
    text = (docs / "PHASE8_VALIDATION_RESULTS.md").read_text()
    assert "horizon_AUROC3_CI95" in text and "time_AUROC3_CI95" in text
    monkeypatch.setattr(protocol, "RUN", run)
    monkeypatch.setattr(protocol, "DOCS", docs)
    roster = protocol.generate()
    assert len(roster) == 15
    fixed = (docs / "PHASE8_PROTOCOL.md").read_text()
    assert "P1 E2" in fixed and "P4 E2" in fixed
    assert "BEFORE any test mortality" in fixed
    assert "98.75%" in fixed
