"""End-to-end aggregate report contract on invented arrays only."""

import json

import numpy as np

from dmvmat_ecg.phase9 import report, statistics
from dmvmat_ecg.phase9.data import SEEDS


def test_six_tables_and_public_figures_from_invented_results(tmp_path, monkeypatch):
    n, rng = 64, np.random.default_rng(15)
    run, docs = tmp_path / "local", tmp_path / "public"
    run.mkdir()
    docs.mkdir()
    monkeypatch.setattr(report, "RUN", run)
    monkeypatch.setattr(report, "DOCS", docs)
    monkeypatch.setattr(report, "FIGURES", docs / "figures")
    monkeypatch.setattr(statistics, "RUN", run)
    statistics.native.cache_clear()
    y = rng.integers(0, 2, size=(n, 5))

    class FakeDiagnosis:
        labels = ("NORM", "MI", "STTC", "CD", "HYP")

        def __init__(self):
            self.n, self.y, self.groups = n, y, np.arange(n)
            self.val_records = dict(ids=[f"fake_ECG_{i}" for i in range(n)])
            self.codes = {
                f"fake_ECG_{i}": {"codes": {"IMI" if i < 32 else "AMI": 100}} for i in range(n)
            }

    class FakePrognosis:
        labels = ("risk",)

        def __init__(self):
            self.n, self.groups = n, np.arange(n)
            self.event = np.tile([False, True], 32)
            self.time = np.linspace(1, 7, n)
            self.normal = np.arange(n) < 32
            self.rows = [dict(age=30 + i % 40, sex=i % 2) for i in range(n)]
            self.sampling = dict(selected=n, seed=99101, synthetic_fixture=True)

    class NoScope:
        def install(self):
            pass

    monkeypatch.setattr(report, "Diagnosis", FakeDiagnosis)
    monkeypatch.setattr(report, "Prognosis", FakePrognosis)
    monkeypatch.setattr(report, "Scope", NoScope)
    monkeypatch.setattr(report, "seal", lambda scope: [])
    monkeypatch.setattr(report, "frequency_sanity", lambda *args: [])
    monkeypatch.setattr(report, "project_json", lambda *args: {("thresholds",): [0.5] * 5})
    monkeypatch.setattr(
        report,
        "case_figures",
        lambda *args: [dict(asset="invented_case.svg", location="temporary fixture", model="M5")],
    )
    mask = np.zeros((n, 5, 1000), bool)
    for i in range(4):
        mask[:, i, i * 150 : (i + 1) * 150] = True
    mask[:, 4] = mask[:, 2] | mask[:, 3]
    for task in ("diagnosis", "prognosis"):
        folder = run / ("clinical_" + task)
        folder.mkdir()
        np.savez(
            folder / "segments.npz",
            masks=mask,
            measures=rng.normal(size=(n, 4)),
            status=np.array(["COMPLETE"] * n),
        )
        from dmvmat_ecg.phase4.safety import sha

        (folder / "COMPLETE.json").write_text(
            json.dumps(dict(N=n, file_sha256=sha(folder / "segments.npz")))
        )
    for kind in ("M5", "M4", "E2", "E1"):
        c = 5 if kind in ("M5", "M4") else 1
        for seed in SEEDS:
            folder = run / f"{kind}_{seed}"
            folder.mkdir()
            (folder / "COMPLETE.json").write_text(json.dumps(dict(files={})))
            logits = y * 2 - 1 if c == 5 else np.linspace(-1, 1, n)[:, None]
            logits = logits.astype(np.float32) + rng.normal(0, 0.05, (n, c)).astype(np.float32)
            maps = rng.random((n, c, 1000), dtype=np.float32)
            np.savez(
                folder / "SUMMARY.npz",
                logits=logits,
                CAM=np.zeros_like(maps) if kind == "M5" else maps,
                IG=maps[..., ::-1],
                frequency=rng.random((n, c, 396), dtype=np.float32),
                gradact=rng.random((n, c, 5), dtype=np.float32),
                ablation=np.repeat(logits[None], 5, axis=0),
                salient=np.broadcast_to(logits, (2, 3, 2, n, c)).copy(),
                control=np.broadcast_to(logits, (3, 2, n, c)).copy(),
                zero=np.zeros_like(logits),
                ig_delta=np.zeros_like(logits),
                output_difference=np.ones_like(logits),
                permutation=np.repeat(logits[None], 2, axis=0),
                agreement=np.full((n, c), -0.5),
            )
            np.savez(folder / "sanity.npz", correlations=rng.uniform(-0.2, 0.2, (8, 2, 64, c)))
    report.main()
    assert (docs / "XAI_RESULTS.md").exists()
    for name in (
        "T1_view_importance",
        "T2_segment_enrichment",
        "T3_MI_territory",
        "T4_sanity_and_faithfulness",
        "T5_prognosis_importance",
        "T6_prognosis_associations",
    ):
        assert (docs / f"tables/{name}.csv").stat().st_size > 100
        assert (docs / f"tables_latex/{name}.tex").exists()
    assert len(list((docs / "figures").glob("*.svg"))) == 8
    for p in (docs / "tables").glob("*.csv"):
        assert "fake_ECG_" not in p.read_text()
        assert b"\r" not in p.read_bytes(), "CSV hashes must survive Git LF normalization"
    assert (run / "REPORT_COMPLETE.json").exists()
    statistics.native.cache_clear()
