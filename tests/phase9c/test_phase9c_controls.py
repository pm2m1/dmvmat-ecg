import csv

import numpy as np
import pytest
import torch
from torch import nn

from dmvmat_ecg.phase9c.gradients import saliency
from dmvmat_ecg.phase9c.inputs import PHENOTYPES, Scope, selected_code_labels


class SumModel(nn.Module):
    def forward(self, wave, **kwargs):
        z = wave.sum((1, 2))
        return torch.stack((z, 2 * z), 1)


def test_gradient_and_smoothgrad_linear_model_agree_with_exact_derivative():
    wave = torch.ones(2, 12, 1000)
    gradient, smooth = saliency(SumModel(), dict(wave=wave), [10, 11])
    assert gradient.shape == (2, 2, 12, 1000)
    np.testing.assert_allclose(gradient[:, 0], 1)
    np.testing.assert_allclose(gradient[:, 1], 2)
    np.testing.assert_allclose(smooth, gradient, atol=1e-6)


class SquareModel(nn.Module):
    def forward(self, wave, **kwargs):
        return wave.square().sum((1, 2))[:, None]


def test_noise_is_keyed_to_records_not_batch_partition_or_model_seed():
    wave = torch.linspace(-1, 1, 24000).reshape(2, 12, 1000)
    a = saliency(SquareModel(), dict(wave=wave), [7, 8])[1]
    b = np.concatenate(
        [saliency(SquareModel(), dict(wave=wave[i : i + 1]), [7 + i])[1] for i in range(2)]
    )
    np.testing.assert_array_equal(a, b)


def test_selected_code_projection_never_decodes_reserved_or_unselected_labels(tmp_path):
    p = tmp_path / "code.csv"
    with p.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["exam_id", "patient_id", *PHENOTYPES, "death", "timey"])
        w.writerow(
            ["locked", "locked_patient", *["INVALID_DO_NOT_DECODE"] * 6, "INVALID", "INVALID"]
        )
        w.writerow(["v1", "p1", 1, 0, 1, 0, 0, 1, "INVALID", "INVALID"])
    rows = [dict(exam_id="v1", patient_id="p1", role="ssl")]
    assignment = dict(exams=dict(ssl={"v1"}, pool=set()), patients=dict(ssl={"p1"}, pool=set()))
    np.testing.assert_array_equal(selected_code_labels(p, rows, assignment), [[1, 0, 1, 0, 0, 1]])
    with pytest.raises(PermissionError):
        selected_code_labels(
            p, [dict(exam_id="locked", patient_id="locked_patient", role="test")], assignment
        )


def test_phase9c_guard_rejects_locked_input_and_original_output_writes():
    import os

    from dmvmat_ecg.phase9c.inputs import OLD, ROOT

    scope = Scope()
    with pytest.raises(PermissionError):
        scope.check("open", (str(ROOT / "private/cache/test_meta.npz"), "r", os.O_RDONLY))
    p = OLD / "M5_101/batch_000000.npz"
    scope.exact.add(p)
    with pytest.raises(PermissionError):
        scope.check("open", (str(p), "w", os.O_WRONLY))


def test_saved_selection_projection_decodes_no_other_outcomes(tmp_path, monkeypatch):
    import json

    from dmvmat_ecg.phase9c import selection

    p = tmp_path / "development.json"
    wanted = dict(
        split="validation",
        role="ssl",
        exam_id="v",
        patient_id="p",
        event=True,
        time=2.0,
        age=60,
        sex=1,
        normal=0,
    )
    p.write_text(
        json.dumps(
            dict(
                rows=[
                    dict(split="train", event="UNREAD"),
                    dict(split="validation", role="test", event="UNREAD"),
                    wanted,
                ]
            )
        )
    )
    original = json.loads

    def guarded(value, *args, **kwargs):
        assert "UNREAD" not in (value.decode() if isinstance(value, bytes) else value)
        return original(value, *args, **kwargs)

    monkeypatch.setattr(selection.json, "loads", guarded)
    rows = selection.sampled_development_rows(p, [dict(index=2, exam_id="v", patient_id="p")])
    assert len(rows) == 1 and rows[0]["event"] is True
    with pytest.raises(PermissionError):
        selection.sampled_development_rows(p, [dict(index=1, exam_id="x", patient_id="x")])
