import xml.etree.ElementTree as ET

import numpy as np
import pytest

from dmvmat_ecg.phase9d.triptych import CASES, confident_first, render, scale_map


def test_display_scale_constant_and_nonfinite():
    x = np.linspace(4, 8, 400)
    assert np.allclose(scale_map(x), np.linspace(0, 1, 400))
    assert np.array_equal(scale_map(np.full(400, 4)), np.zeros(400))
    with pytest.raises(ValueError):
        scale_map(np.full(400, np.nan))


def test_original_confident_rule_and_lead_view_mapping():
    y, probabilities = np.ones((2146, 5)), np.full((2146, 5), 0.6)
    probabilities[8:10] = 0.9
    assert set(confident_first(y, probabilities, [0.5] * 5).values()) == {8}
    assert CASES == {
        "NORM": (1, 0, "II", "limb"),
        "STTC": (10, 2, "V5", "V4–V6"),
        "CD": (6, 1, "V1", "V1–V3"),
        "HYP": (10, 2, "V5", "V4–V6"),
    }
    assert "MI" not in CASES


def test_invented_triptych_artwork_and_png_resolution(tmp_path):
    from PIL import Image

    cases = [
        dict(
            label=label,
            lead=lead,
            view=view,
            probability=0.85,
            wave=np.sin(np.arange(400) / 12),
            cam=np.arange(400),
        )
        for label, (_, _, lead, view) in CASES.items()
    ]
    files = render(cases, tmp_path)
    assert len(files) == 10
    for p in files:
        if p.suffix == ".svg":
            ET.parse(p)
            text = p.read_text()
            assert "Original ECG" in text and "Grad-CAM heatmap" in text and "Overlay" in text
            assert "method-dependent" in text
            if "four_class" in p.name:
                assert all(f"True: {label}" in text for label in CASES)
        else:
            with Image.open(p) as im:
                assert im.width >= 4000
                assert abs(im.info["dpi"][0] - 300) < 0.1
