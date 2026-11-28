"""Paper Eqs. (5)–(9), with the documented multilabel/numerical choices."""

import numpy as np
from sklearn.mixture import GaussianMixture

from dmvmat_ecg.phase4b.alignment import mk_mmd

BASE_NAME = "DMV-MAT base (re-implemented from the paper)"


def l1_ratio(features, labels):
    features, labels = np.asarray(features), np.asarray(labels)
    if features.ndim != 2 or labels.ndim != 2 or len(features) != len(labels):
        raise ValueError("Aligned feature rows and binary task labels required")
    ratios = []
    for j in range(labels.shape[1]):
        y = labels[:, j]
        if not np.isin(y, [0, 1]).all() or len(np.unique(y)) != 2:
            return None
        a, b = features[y == 0], features[y == 1]
        ca, cb = a.mean(0), b.mean(0)
        inter = float(np.abs(ca - cb).sum()) / 2  # literal C(C-1) denominator, Eq6
        if inter <= 1e-12:
            return None
        within = (float(np.abs(a - ca).sum(1).mean()) + float(np.abs(b - cb).sum(1).mean())) / 2
        ratios.append(within / inter)
    return float(np.mean(ratios))


def module_mask(source, target, labels):
    names = list(source)
    if names != list(target) or len(names) < 2:
        raise ValueError("At least two consistent modules")
    rows = []
    for name in names:
        ratio = l1_ratio(target[name].detach().numpy(), labels)
        if ratio is None:
            return {n: False for n in names}, dict(
                status="ABSTAIN_UNSUPPORTED_GEOMETRY", scores=None
            )
        rows.append([ratio, float(mk_mmd(source[name], target[name]))])
    scores = np.asarray(rows, float)
    if not np.isfinite(scores).all():
        raise ValueError("Invalid transfer score")
    if np.max(np.ptp(scores, axis=0)) <= 1e-12:
        return {n: False for n in names}, dict(
            status="ABSTAIN_IDENTICAL_SCORES", scores=scores.tolist()
        )
    gmm = GaussianMixture(
        n_components=2,
        covariance_type="full",
        reg_covar=1e-6,
        n_init=10,
        max_iter=200,
        random_state=80202,
    ).fit(scores)
    if not gmm.converged_:
        raise RuntimeError("GMM nonconvergence; no setting changes")
    frozen = int(np.argmin(gmm.means_.mean(1)))
    assigned = gmm.predict(scores)
    return {n: bool(c != frozen) for n, c in zip(names, assigned, strict=True)}, dict(
        status="PAPER_MAT_REIMPLEMENTATION",
        scores=scores.tolist(),
        score_order=["discriminability_ratio_Eq8", "domain_mmd_Eq5"],
        standardized=False,
        centroids=gmm.means_.tolist(),
        assignments=assigned.tolist(),
        frozen_component=frozen,
        geometry="L1; equal binary class weights; literal Eq6 denominator; mean of two ratios",
    )


def module_loss(source, target):
    if list(source) != list(target):
        raise ValueError("MMD module identity mismatch")
    return sum(mk_mmd(source[n], target[n]) for n in source)
