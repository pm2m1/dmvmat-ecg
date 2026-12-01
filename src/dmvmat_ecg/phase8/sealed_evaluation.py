"""Disclosed recovery: validate generating precision; score frozen probabilities."""

import numpy as np
from sklearn.metrics import roc_auc_score

from .safety import dependencies
from .survival import (
    calibration,
    censor_model,
    cindex,
    classification,
    ipcw_weights,
    structured,
    survival_probability,
)


def validate_generating_probabilities(eta, sealed_risk3, baseline, *, allow_missing=False):
    """No outcomes accepted. Preserve the generating eta dtype; require exact bits."""
    eta, sealed_risk3 = np.asarray(eta), np.asarray(sealed_risk3)
    if (
        eta.ndim != 1
        or eta.shape != sealed_risk3.shape
        or eta.dtype not in (np.dtype("float32"), np.dtype("float64"))
    ):
        raise ValueError("Aligned float32/float64 frozen vectors required")
    if np.isinf(eta).any() or np.isinf(sealed_risk3).any():
        raise ArithmeticError("Infinite frozen prediction")
    valid = np.isfinite(eta) & np.isfinite(sealed_risk3)
    if not np.array_equal(np.isfinite(eta), np.isfinite(sealed_risk3)):
        raise ArithmeticError("Frozen score/probability missingness differs")
    if not allow_missing and not valid.all():
        raise ArithmeticError("Missing primary prediction")
    if ((sealed_risk3[valid] < 0) | (sealed_risk3[valid] > 1)).any():
        raise ArithmeticError("Probability outside [0,1]")
    # Deliberately no astype(float): prediction generation used the stored dtype.
    generated = 1 - survival_probability(baseline, eta[valid], [3])[:, 0]
    if generated.dtype != sealed_risk3.dtype or not np.array_equal(generated, sealed_risk3[valid]):
        raise ArithmeticError("Sealed probabilities fail generating-dtype bitwise validation")
    return dict(N=len(eta), valid=int(valid.sum()), eta_dtype=str(eta.dtype), bitwise=True)


def evaluate_sealed(train, event, time, eta, base, horizons, threshold, sealed_risk3):
    """Same estimators/settings; frozen risk3 supplies every three-year input.

    Call only after all-roster, outcome-free preflight. No threshold selection,
    calibration of predictions, or inference is performed here. The calibration
    slope remains an evaluation statistic. Existing development evaluate() stays
    unchanged, so historical fits and replay evidence are preserved.
    """
    dependencies()
    from sksurv.metrics import concordance_index_ipcw

    event, time = np.asarray(event, bool), np.asarray(time)
    eta = np.asarray(eta, float)  # Lossless float32 -> float64 for the original estimators.
    risk3 = np.asarray(sealed_risk3)
    if threshold is None or eta.ndim != 1 or risk3.shape != eta.shape:
        raise ValueError("A frozen validation threshold and aligned sealed vectors are required")
    if not np.isfinite(eta).all() or not np.isfinite(risk3).all():
        raise ValueError("Finite scored vectors required")
    result = dict(
        Harrell_C=cindex(event, time, eta),
        Uno_C=float(
            concordance_index_ipcw(train, structured(event, time), eta, tau=horizons["tau"])[0]
        ),
        threshold=threshold,
        counts=classification(event, time, risk3, threshold),
    )
    censor = censor_model(train)
    for h in (1, 3):
        if not horizons[f"supported_{h}y"]:
            result[f"time_AUROC_{h}y"] = None
            continue
        cases, controls, w = ipcw_weights(censor, event, time, h)
        use = cases | controls
        result[f"time_AUROC_{h}y"] = (
            float(roc_auc_score(cases[use], eta[use], sample_weight=w[use]))
            if cases.any() and controls.any()
            else None
        )
    if horizons["supported_3y"]:
        cases, controls, w = ipcw_weights(censor, event, time, 3)
        use = cases | controls
        result["calibration_slope_3y"] = calibration(cases[use], risk3[use], w[use])
    else:
        result["calibration_slope_3y"] = None
    grid = np.array(horizons["ibs_grid"])
    surv = survival_probability(base, eta, grid)
    # The grid/formula do not change; its t=3 input must agree with the sealed risk.
    surv[:, grid == 3] = (1 - risk3)[:, None]
    brier = []
    for j, h in enumerate(grid):
        cases, controls, w = ipcw_weights(censor, event, time, h)
        error = np.where(cases, surv[:, j] ** 2, np.where(controls, (1 - surv[:, j]) ** 2, 0))
        brier.append(float(np.mean(error * w)))
    result["IBS"] = float(np.trapezoid(brier, grid) / (grid[-1] - grid[0]))
    return result, risk3
