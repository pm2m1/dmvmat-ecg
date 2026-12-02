import numpy as np


def test_exploratory_aggregate_figures_with_invented_data(tmp_path, monkeypatch):
    from dmvmat_ecg.phase9b import figures

    docs, run = tmp_path / "docs", tmp_path / "local"
    (docs / "figures").mkdir(parents=True)
    run.mkdir()
    monkeypatch.setattr(figures, "DOCS", docs)
    monkeypatch.setattr(figures, "RUN", run)
    summaries = {}
    for group in ("NORM", "MI", "STTC", "CD", "HYP", "IMI_only", "AMI_ASMI_only"):
        for adjustment in ("raw", "amplitude_adjusted"):
            summaries[group, adjustment] = dict(
                territories=np.array([3, 2, 2, 2, 2, 1]) / 12,
                patient_values=np.ones((8, 12)) / 12,
                faithful=group != "MI",
            )
    beats = {}
    for i, label in enumerate(("NORM", "MI", "STTC", "CD", "HYP", "CD")):
        beats[i] = dict(
            label=label,
            lead="V1" if i == 5 else "II",
            wave=np.sin(np.linspace(0, 6, 71)),
            IG=np.ones(71) / 1000,
            CAM=np.ones(71) / 1000,
            bounds=np.array([-200, -150, -40, 50, 100, 300]),
        )
    figures.make_figures(summaries, beats)
    for name in ("heart_territory_maps", "beat_averaged_saliency"):
        p = docs / "figures" / f"{name}.svg"
        assert "Exploratory" in p.read_text()
        assert p.stat().st_size > 1000
    assert "not anatomical localisation" in (docs / "figures/heart_territory_maps.svg").read_text()
    assert "failed sanity" in (docs / "figures/beat_averaged_saliency.svg").read_text()
