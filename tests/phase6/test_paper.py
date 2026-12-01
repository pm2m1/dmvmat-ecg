"""Invented paper-equation checks; no participant data or copyrighted artwork."""

import numpy as np
import torch

from dmvmat_ecg.phase6 import paper
from dmvmat_ecg.phase6.paper_training import source_name


def test_literal_l1_equations_and_class_balancing():
    z = np.array([[0.0, 0], [2, 0], [4, 0], [6, 0], [8, 0], [10, 0]])
    y = np.array([[0, 0], [0, 0], [1, 1], [1, 1], [1, 1], [1, 1]])
    # Centers1,7: inter=L1/2=3. Within=(1+2)/2=1.5.
    assert paper.l1_ratio(z, y) == 0.5
    assert paper.l1_ratio(z, np.zeros_like(y)) is None


def test_missing_geometry_and_identical_scores_abstain():
    z = {k: torch.ones(8, 4) for k in ("G1", "G2")}
    mask, r = paper.module_mask(z, z, np.zeros((8, 2)))
    assert mask == {"G1": False, "G2": False}
    assert r["status"] == "ABSTAIN_UNSUPPORTED_GEOMETRY"


def test_lower_raw_centroid_cluster_freezes(monkeypatch):
    monkeypatch.setattr(paper, "l1_ratio", lambda x, y: float(x.mean()))
    monkeypatch.setattr(paper, "mk_mmd", lambda a, b: a[0, 0])
    source = {k: torch.full((4, 2), v) for k, v in [("one", 0.1), ("two", 0.12), ("three", 4.0)]}
    target = {k: torch.full((4, 2), v) for k, v in [("one", 0.2), ("two", 0.22), ("three", 3.0)]}
    mask, r = paper.module_mask(source, target, np.array([[0, 0], [0, 1], [1, 0], [1, 1]]))
    assert mask == {"one": False, "two": False, "three": True}
    assert r["standardized"] is False
    assert np.argmin(np.mean(r["centroids"], axis=1)) == r["frozen_component"]


def test_source_loss_identity_is_visible_in_names():
    assert source_name("base", 5, 101, None) == "paper_base_5_101_classification"
    assert "aligned1_CPSC" in source_name("M4", 2, 15101, "CPSC")
    assert source_name("M4", 2, 15101, None, "placebo").endswith("placebo")
    assert paper.BASE_NAME == "DMV-MAT base (re-implemented from the paper)"
