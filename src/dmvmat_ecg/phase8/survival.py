"""Censoring-aware survival and horizon metrics; no file or cohort access."""

import numpy as np
import torch
from scipy.optimize import minimize
from scipy.special import expit, logit
from sklearn.metrics import roc_auc_score, roc_curve

from dmvmat_ecg.phase6.metrics import measure

from .safety import dependencies


def structured(event, time):
    event, time = np.asarray(event, bool), np.asarray(time, float)
    if event.shape != time.shape or not np.isfinite(time).all() or (time < 0).any():
        raise ValueError("Aligned finite nonnegative survival times required")
    y = np.empty(len(time), dtype=[("event", bool), ("time", float)])
    y["event"], y["time"] = event, time
    return y


def cindex(event, time, risk):
    dependencies()
    from sksurv.metrics import concordance_index_censored

    try:
        return float(
            concordance_index_censored(
                np.asarray(event, bool),
                np.asarray(time, float),
                np.asarray(risk, float),
                tied_tol=1e-8,
            )[0]
        )
    except ValueError:
        if not np.asarray(event).any():
            return None
        raise


def cox_loss(eta, event, time):
    """Breslow tied partial likelihood over this batch's risk sets."""
    event, time = event.bool(), time.double()
    if not event.any():
        raise ValueError("Event-free batches must be skipped before forward")
    order = torch.argsort(time, descending=True, stable=True)
    t, z, e = time[order], eta[order].double(), event[order]
    _, counts = torch.unique_consecutive(t, return_counts=True)
    ends = torch.cumsum(counts, dim=0) - 1
    tied_end = torch.repeat_interleave(ends, counts)
    log_risk = torch.logcumsumexp(z, dim=0)[tied_end]
    return (log_risk[e] - z[e]).mean()


def fit_cox(x, event, time):
    """Full-cohort unpenalized Cox with analytic Breslow gradient."""
    x = np.asarray(x, float)
    event, time = np.asarray(event, bool), np.asarray(time, float)
    order = np.argsort(-time, kind="stable")
    x, event, time = x[order], event[order], time[order]
    ends = np.r_[np.flatnonzero(np.diff(time) != 0), len(time) - 1]
    group_end = np.repeat(ends, np.diff(np.r_[-1, ends]))

    def objective(beta):
        eta = x @ beta
        offset = eta.max()
        w = np.exp(eta - offset)
        denom = np.cumsum(w)
        moments = np.cumsum(w[:, None] * x, axis=0)
        loss = np.mean(np.log(denom[group_end[event]]) + offset - eta[event])
        gradient = np.mean(
            moments[group_end[event]] / denom[group_end[event], None] - x[event], axis=0
        )
        return loss, gradient

    fit = minimize(
        objective,
        np.zeros(x.shape[1]),
        jac=True,
        method="BFGS",
        options={"gtol": 1e-8, "maxiter": 1000},
    )
    if not fit.success and np.max(np.abs(fit.jac)) > 1e-6:
        raise RuntimeError(f"Cox optimization failed: {fit.message}")
    return fit.x, dict(
        converged=bool(fit.success),
        message=str(fit.message),
        iterations=int(fit.nit),
        max_gradient=float(np.max(np.abs(fit.jac))),
    )


def baseline(event, time, eta):
    event, time, eta = np.asarray(event, bool), np.asarray(time), np.asarray(eta, float)
    order = np.argsort(-time, kind="stable")
    t, e, z = time[order], event[order], eta[order]
    offset = float(z.max())
    denom = np.cumsum(np.exp(z - offset))
    ends = np.r_[np.flatnonzero(np.diff(t) != 0), len(t) - 1]
    starts = np.r_[0, ends[:-1] + 1]
    deaths = np.add.reduceat(e.astype(int), starts)
    use = deaths > 0
    return dict(
        time=t[ends][use][::-1],
        cumulative=np.cumsum((deaths[use] / denom[ends][use])[::-1]),
        offset=offset,
    )


def survival_probability(base, eta, horizon):
    horizon = np.atleast_1d(np.asarray(horizon, float))
    ix = np.searchsorted(base["time"], horizon, side="right") - 1
    h = np.where(ix >= 0, np.asarray(base["cumulative"])[np.maximum(ix, 0)], 0)
    return np.exp(
        -np.exp(np.clip(np.asarray(eta) - base["offset"], -700, 700))[:, None] * h[None, :]
    )


def censor_model(train):
    dependencies()
    from sksurv.nonparametric import CensoringDistributionEstimator

    return CensoringDistributionEstimator().fit(train)


def fixed_horizons(train):
    censor = censor_model(train)
    support = float(train["time"].max())
    positive = censor.unique_time_[censor.prob_ > 0]
    if not len(positive):
        raise ValueError("No censoring support")
    zero = censor.unique_time_[censor.prob_ == 0]
    if len(zero):
        support = min(support, float(zero[0]))
    candidates = train["time"][train["event"] & (train["time"] < support)]
    if not len(candidates):
        raise ValueError("No supported development event horizon")
    tau = 5.0 if support > 5 else float(candidates.max())
    return dict(
        tau=tau,
        censor_support_exclusive=support,
        time_units="years",
        ibs_grid=np.linspace(0, tau, 101).tolist(),
        supported_1y=bool(support > 1),
        supported_3y=bool(support > 3),
    )


def horizon_status(event, time, horizon=3):
    event, time = np.asarray(event, bool), np.asarray(time, float)
    known = event | (time >= horizon)
    return known, (event[known] & (time[known] <= horizon)).astype(int)


def youden(event, time, risk3):
    known, y = horizon_status(event, time)
    if len(np.unique(y)) != 2:
        raise ValueError("Validation horizon requires events and controls")
    fpr, tpr, thresholds = roc_curve(y, np.asarray(risk3)[known], drop_intermediate=False)
    use = np.isfinite(thresholds)
    value = tpr[use] - fpr[use]
    return float(max(thresholds[use][value == value.max()]))


def classification(event, time, risk3, threshold):
    known, y = horizon_status(event, time)
    r = measure(y[:, None], np.asarray(risk3)[known, None], [threshold], ["mortality_3y"])
    row = r["per_label"][0]
    row["censored_before_3y"] = int((~known).sum())
    row["sensitivity"] = row["recall"]
    return row


def ipcw_weights(censor, event, time, horizon):
    """Cumulative/dynamic cases <=h and controls >h; censoring ties use reverse KM."""
    event, time = np.asarray(event, bool), np.asarray(time, float)
    cases, controls = event & (time <= horizon), time > horizon
    weights = np.zeros(len(time))
    if cases.any():
        g = censor.predict_proba(time[cases])
        if (g <= 0).any():
            raise ValueError("Censoring probability zero")
        weights[cases] = 1 / g
    g_h = float(censor.predict_proba(np.array([horizon]))[0])
    if g_h <= 0:
        raise ValueError("Horizon unsupported by training censoring")
    weights[controls] = 1 / g_h
    return cases, controls, weights


def calibration(y, p, weights):
    x = logit(np.clip(p, 1e-12, 1 - 1e-12))
    xx = np.column_stack([np.ones(len(x)), x])
    if len(np.unique(y)) != 2 or np.std(x) < 1e-12:
        return None

    def loss(beta):
        z = xx @ beta
        objective = np.sum(weights * (np.logaddexp(0, z) - y * z)) / weights.sum()
        gradient = xx.T @ (weights * (expit(z) - y)) / weights.sum()
        return objective, gradient

    fit = minimize(loss, np.array([0.0, 1.0]), jac=True, method="BFGS")
    return float(fit.x[1]) if fit.success or np.max(np.abs(fit.jac)) < 1e-6 else None


def evaluate(train, event, time, eta, base, horizons, threshold=None):
    dependencies()
    from sksurv.metrics import concordance_index_ipcw

    event, time, eta = np.asarray(event, bool), np.asarray(time), np.asarray(eta, float)
    risk3 = 1 - survival_probability(base, eta, [3])[:, 0]
    if threshold is None:
        threshold = youden(event, time, risk3)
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
    brier = []
    for j, h in enumerate(grid):
        cases, controls, w = ipcw_weights(censor, event, time, h)
        error = np.where(cases, surv[:, j] ** 2, np.where(controls, (1 - surv[:, j]) ** 2, 0))
        brier.append(float(np.mean(error * w)))
    result["IBS"] = float(np.trapezoid(brier, grid) / (grid[-1] - grid[0]))
    return result, risk3
