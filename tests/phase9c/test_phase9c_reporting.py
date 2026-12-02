import json
from types import SimpleNamespace

import numpy as np


def test_saved_map_summary_and_contrast_shapes_with_invented_arrays(tmp_path, monkeypatch):
    from dmvmat_ecg.phase4.safety import sha
    from dmvmat_ecg.phase9c import diagnosis, figures
    from dmvmat_ecg.phase9c.statistics import SharedPatients

    old, run, docs = tmp_path / "old", tmp_path / "new", tmp_path / "docs"
    (old / "M5_101").mkdir(parents=True)
    (old / "clinical_diagnosis").mkdir()
    (run / "M5_101").mkdir(parents=True)
    (docs / "figures").mkdir(parents=True)
    n = 64
    rng = np.random.default_rng(9)
    ig = rng.normal(size=(n, 5, 12, 1000)).astype(np.float32)
    cam = rng.random((n, 5, 4, 1000), dtype=np.float32)
    logits = np.zeros((n, 5), np.float32)
    masks = np.zeros((n, 5, 1000), bool)
    for i in range(5):
        masks[:, i, 100 * i : 100 * (i + 1)] = True
    np.savez(old / "clinical_diagnosis/segments.npz", masks=np.zeros((2146, 5, 1), bool))
    np.savez(
        old / "M5_101/batch_000000.npz",
        salient=np.zeros((2, 3, 2, n, 5)),
        control=np.zeros((3, 2, n, 5)),
        zero=logits,
    )
    p = run / "M5_101/batch_000000.npz"
    np.savez(p, gradient=np.abs(ig), smoothgrad=np.abs(ig), salient=np.zeros((2, 3, 2, n, 5)))
    (p.parent / "COMPLETE.json").write_text(json.dumps(dict(files={p.name: sha(p)})))
    monkeypatch.setattr(diagnosis, "OLD", old)
    monkeypatch.setattr(diagnosis, "RUN", run)
    monkeypatch.setattr(
        diagnosis, "saved_batches", lambda seed, receipt: [(0, dict(logits=logits, ig=ig, cam=cam))]
    )
    peaks = np.full((2, n, 100), -1, int)
    peaks[:, :, :2] = [300, 700]
    geometry = dict(peaks=peaks, waves=rng.normal(size=(2, n, 71)))
    s = diagnosis.summary(101, {}, masks, geometry)
    assert s["lead_abs"].shape == (n, 5, 12)
    assert s["enrichment"].shape == (4, n, 5, 5)
    assert s["signed_mass"].shape == (n, 5, 5, 2)
    assert s["beats"].shape == (2, n, 5, 2, 71)
    assert s["salient"].shape == (4, 3, 2, n, 5)
    data = SimpleNamespace(
        groups=np.arange(n), inferior=np.arange(n) % 3 == 0, anterior=np.arange(n) % 3 == 1
    )
    tp = np.ones((3, n, 5), bool)
    gates = {(label, method): True for label in diagnosis.LABELS for method in diagnosis.METHODS}
    gates["MI", "CAM"] = False
    lead_gates = {label: label != "MI" for label in diagnosis.LABELS}
    boot = SharedPatients(data.groups)
    t9, matrices = diagnosis.lead_table(data, tp, [s, s, s], boot, lead_gates)
    assert len(t9) == 168
    np.testing.assert_allclose(np.array(matrices["lead_abs"])[0], 0)
    coverage = []
    for label, lead in [(label, "II") for label in diagnosis.LABELS] + [("CD", "V1")]:
        coverage.append(
            dict(
                label=label,
                lead=lead,
                **{
                    f"boundary_{k}_ms": str(v)
                    for k, v in zip(
                        ("P_on", "P_off", "QRS_on", "QRS_off", "T_on", "T_off"),
                        (-200, -130, -50, 80, 120, 300),
                        strict=True,
                    )
                },
            )
        )
    rows, panels = diagnosis.beat_table(data, tp, [s, s, s], boot, gates, geometry, coverage)
    assert len(rows) == 852  # identical TP/NORM cohort: no positive runs
    assert all(r["difference"] == 0 for r in rows)
    t10 = diagnosis.segment_tables(data, tp, [s, s, s], boot, gates)
    assert len(t10) == 175
    monkeypatch.setattr(figures, "DOCS", docs)
    monkeypatch.setattr(figures, "RUN", run)
    figures.lead_heatmap(matrices, lead_gates)
    figures.beats(panels, gates)
    figures.method_comparison(t10)
    assert len(list((docs / "figures").glob("*.svg"))) == 3
    assert "Lead II also feeds" in (docs / "figures/lead_importance_heatmap.svg").read_text()
    assert "failed sanity" in (docs / "figures/beat_averaged_saliency.svg").read_text()
