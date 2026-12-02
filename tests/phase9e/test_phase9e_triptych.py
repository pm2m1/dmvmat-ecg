"""Invented-array artwork and validation-scope regression checks."""

import xml.etree.ElementTree as ET

import numpy as np
import pytest

from dmvmat_ecg.phase9e.figures import footnotes, render, scale_map, title
from dmvmat_ecg.phase9e.inputs import GROUPS, Scope, fixed_cases, outcome_label
from dmvmat_ecg.phase9e.relabel import observed_rate, tertile_context


def test_fixed_selection_replays_preceding_diagnosis_rng():
    y, p = np.ones((2146, 5)), np.full((2146, 5), 0.9)
    risk = np.arange(5326, dtype=float)
    event = np.arange(5326) % 2 == 0
    normal = np.arange(5326) % 3 == 0
    selected = fixed_cases(y, p, [0.5] * 5, risk, event, normal)
    rng = np.random.default_rng(99103)
    for _ in range(5):
        rng.choice(np.arange(3, 2146), 3, replace=False)
    low, high = np.quantile(risk, [1 / 3, 2 / 3])
    for group, mask in zip(
        GROUPS,
        ((risk >= high) & event, (risk <= low) & ~event, (risk >= high) & normal),
        strict=True,
    ):
        assert selected[group] == rng.choice(np.flatnonzero(mask), 3, replace=False)[0]


def test_outcome_labels_preserve_censoring_and_horizon():
    assert outcome_label(True, 2) == "died within 3 y"
    assert outcome_label(True, 4) == "alive at 3 y"
    assert outcome_label(False, 4) == "alive at 3 y"
    assert "unknown" in outcome_label(False, 2)
    with pytest.raises(ValueError):
        outcome_label(False, np.nan)


def test_map_scaling_and_scope_rejects_test_and_prior_writes():
    assert np.array_equal(scale_map(np.zeros(396), 396), np.zeros(396))
    with pytest.raises(ValueError):
        scale_map(np.zeros(395), 396)
    scope = Scope()
    from dmvmat_ecg.phase9e.inputs import ROOT

    with pytest.raises(PermissionError):
        scope.check("open", (str(ROOT / "private/locked_test.npy"), "r", 0))
    with pytest.raises(PermissionError):
        scope.check("socket.connect", ())


def test_invented_time_frequency_triptychs(tmp_path):
    from PIL import Image

    cases = [
        dict(
            group=group,
            risk3=0.25,
            outcome="alive at 3 y",
            wave=np.sin(np.arange(400) / 12),
            time_cam=np.linspace(0, 1, 400),
            spectrum=np.exp(-np.arange(396) / 70),
            frequency_cam=np.linspace(1, 0, 396),
            hr_frequency=1.2,
            lower_cutoff=0.1,
            upper_cutoff=0.2,
            development_rate=4.33,
            risk_ratio=1.5,
        )
        for group in GROUPS
    ]
    assert "0.2500" in title(cases[0])
    files = render(cases, tmp_path)
    assert len(files) == 8
    for p in files:
        if p.suffix == ".svg":
            ET.parse(p)
            text = p.read_text()
            for value in (
                "Original ECG",
                "Original spectrum",
                "Grad-CAM",
                "Overlay",
                "HR/60",
                "not causal",
                "death-enriched",
                "Observed 3-year mortality",
            ):
                assert value in text
            assert "High-risk" not in text and "Low-risk" not in text
        else:
            with Image.open(p) as im:
                assert im.width == 4320
                assert abs(im.info["dpi"][0] - 300) < 0.1


def test_tertile_probability_labels_preserve_original_membership():
    eta = np.arange(6, dtype=float)
    probability = np.array([0.05, 0.1, 0.2, 0.4, 0.7, 0.9])
    result = tertile_context(eta, probability)
    assert result["membership_unchanged"]
    assert result["lower_cutoff"] == pytest.approx(1 / 6)
    with pytest.raises(PermissionError):
        tertile_context(eta, probability[::-1])


def test_observed_rate_uses_known_status_and_footer_distinguishes_prediction_ratio():
    rows = [
        dict(split="train", N=50, known_3y=30, events_by_3y=3, censored_before_3y=20),
        dict(split="validation", N=70, known_3y=50, events_by_3y=5, censored_before_3y=20),
    ]
    r = observed_rate(rows)
    assert r["percent"] == 10 and r["known"] == 80 and r["censored"] == 40
    lines = footnotes(dict(group="high_risk_death", development_rate=10, risk_ratio=2))
    assert any("10.00%" in line and "2.00×" in line for line in lines)
    assert any("not an observed relative-risk estimate" in line for line in lines)
    assert "Time-domain Grad-CAM is zero" in lines[-1]
