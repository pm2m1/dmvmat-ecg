"""Descriptive validation-only phenotype associations and classical Cox refits."""

import json

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase8.survival import fit_cox
from dmvmat_ecg.phase9.statistics import partial_spearman

from .inputs import (
    CODECSV,
    OLD,
    PHENOTYPES,
    RUN,
    SEEDS,
    allowed_assignment,
    selected_code_labels,
)
from .selection import sampled_development_rows
from .statistics import WeightedC


def run(scope):
    from dmvmat_ecg.phase9.data import PROG

    selection_path = OLD / "SAMPLING.json"
    scope.exact.add(selection_path)
    cache = RUN / "PROGNOSIS_AGGREGATES.json"
    fits_path = RUN / "PROGNOSIS_DESCRIPTIVE_FITS.json"
    if cache.exists():
        receipt = json.loads(cache.with_suffix(".sha.json").read_text())
        if sha(cache) != receipt["sha256"]:
            raise PermissionError("Completed prognosis aggregates changed")
        saved = json.loads(cache.read_text())
        if (
            sha(fits_path) != saved["fits_sha256"]
            or sha(CODECSV) != saved["CSV_sha256"]
            or sha(selection_path) != saved["selection_sha256"]
        ):
            raise PermissionError("Descriptive prognosis binding changed")
        original_selection = json.loads(selection_path.read_text())
        if sha(PROG / "DEVELOPMENT_COHORT.json") != original_selection["cohort_sha256"]:
            raise PermissionError("Original selected outcome cache changed")
        print("PHASE9C_PROGNOSIS_CACHE_VERIFIED", flush=True)
        return saved["rows"]
    if fits_path.exists():
        raise RuntimeError("Partial prognosis operation preserved; no silent refitting")
    selection = json.loads(selection_path.read_text())
    ready = json.loads((PROG / "FEATURES_READY.json").read_text())
    if (
        sha(PROG / "DEVELOPMENT_COHORT.json") != ready["cohort_sha256"]
        or selection["cohort_sha256"] != ready["cohort_sha256"]
    ):
        raise PermissionError("Original selected development cohort hash changed")
    rows = sampled_development_rows(PROG / "DEVELOPMENT_COHORT.json", selection["selected"])
    if len(rows) != 5326 or sum(r["event"] for r in rows) != 1326:
        raise PermissionError("Original selected Phase9 sample changed")
    labels = selected_code_labels(CODECSV, rows, allowed_assignment())
    risk = []
    for seed in SEEDS:
        receipt = json.loads((OLD / f"E2_{seed}/COMPLETE.json").read_text())
        parts = []
        for name in sorted(n for n in receipt["files"] if n.startswith("batch_")):
            with np.load(OLD / f"E2_{seed}" / name, allow_pickle=False) as a:
                parts.append(a["logits"][:, 0])
        risk.append(np.concatenate(parts))
    risk = np.stack(risk)
    if risk.shape != (3, 5326):
        raise PermissionError("Saved E2 validation order/size changed")
    with np.load(OLD / "clinical_prognosis/segments.npz", allow_pickle=False) as a:
        hr = a["measures"][:, 0]
    if hr.shape != (5326,):
        raise PermissionError("Validation heart-rate alignment failed")
    age = np.array([r["age"] for r in rows])
    sex = np.array([r["sex"] for r in rows])
    event = np.array([r["event"] for r in rows], bool)
    duration = np.array([r["time"] for r in rows])
    output = []
    for j, label in enumerate(PHENOTYPES):
        detail = []
        for seed, values in zip(SEEDS, risk, strict=True):
            r = partial_spearman(labels[:, j], values, age, sex, return_bootstrap=True)
            detail.append(r)
            output.append(
                dict(
                    analysis="exploratory, specified after Phase 9/9b results",
                    kind="age_sex_adjusted_phenotype_association",
                    phenotype=label,
                    seed=seed,
                    N_positive=int(np.nansum(labels[:, j])),
                    N_missing=int(np.isnan(labels[:, j]).sum()),
                    **{k: v for k, v in r.items() if k != "_bootstrap"},
                )
            )
        if all("_bootstrap" in r for r in detail):
            boot = np.mean([r["_bootstrap"] for r in detail], 0)
            low, high = np.quantile(boot, [0.025, 0.975])
            value = np.mean([r["value"] for r in detail])
        else:
            value = low = high = None
        output.append(
            dict(
                analysis="exploratory, specified after Phase 9/9b results",
                kind="age_sex_adjusted_phenotype_association",
                phenotype=label,
                seed="mean over seeds",
                N=detail[0]["N"],
                N_positive=int(np.nansum(labels[:, j])),
                N_missing=int(np.isnan(labels[:, j]).sum()),
                value=value,
                CI95_low=low,
                CI95_high=high,
            )
        )
    use = (
        np.isfinite(hr)
        & np.isfinite(age)
        & np.isfinite(sex)
        & np.isfinite(duration)
        & np.isfinite(risk).all(0)
    )
    n = int(use.sum())
    weights = np.vstack(
        (np.ones(n), np.random.default_rng(99102).multinomial(n, np.full(n, 1 / n), size=1000))
    )
    coefs = []
    curves = {}

    def fit(name, x, seed):
        means, std = x.mean(0), x.std(0)
        if np.any(std == 0):
            raise ValueError("Constant Cox covariate; do not change formula")
        scaled = (x - means) / std
        beta, diagnostic = fit_cox(scaled, event[use], duration[use])
        eta = scaled @ beta
        f = WeightedC(event[use], duration[use], eta)
        values = np.array([f(w) for w in weights])
        lo, hi = np.quantile(values[1:], [0.025, 0.975])
        output.append(
            dict(
                analysis="exploratory, specified after Phase 9/9b results",
                kind="apparent_validation_refit_C",
                model=name,
                seed=seed,
                N=n,
                N_deaths=int(event[use].sum()),
                value=values[0],
                CI95_low=lo,
                CI95_high=hi,
                optimism_corrected=False,
            )
        )
        coefs.append(
            dict(
                model=name,
                seed=seed,
                beta=beta.tolist(),
                means=means.tolist(),
                std=std.tolist(),
                solver=diagnostic,
            )
        )
        return values

    age_sex = np.column_stack((age[use], sex[use]))
    with_hr = np.column_stack((age_sex, hr[use]))
    curves["age+sex"] = fit("age+sex", age_sex, "shared deterministic fit")
    curves["age+sex+HR"] = fit("age+sex+HR", with_hr, "shared deterministic fit")
    risk_curves = []
    for seed, values in zip(SEEDS, risk, strict=True):
        risk_curves.append(
            fit("age+sex+HR+E2_logrisk", np.column_stack((with_hr, values[use])), seed)
        )
    curves["age+sex+HR+E2_logrisk"] = np.mean(risk_curves, 0)
    values = curves["age+sex+HR+E2_logrisk"]
    lo, hi = np.quantile(values[1:], [0.025, 0.975])
    output.append(
        dict(
            analysis="exploratory, specified after Phase 9/9b results",
            kind="apparent_validation_refit_C",
            model="age+sex+HR+E2_logrisk",
            seed="mean over seeds",
            N=n,
            value=values[0],
            CI95_low=lo,
            CI95_high=hi,
            optimism_corrected=False,
        )
    )
    for left, right in (
        ("age+sex+HR", "age+sex"),
        ("age+sex+HR+E2_logrisk", "age+sex+HR"),
        ("age+sex+HR+E2_logrisk", "age+sex"),
    ):
        values = curves[left] - curves[right]
        lo, hi = np.quantile(values[1:], [0.025, 0.975])
        output.append(
            dict(
                analysis="exploratory, specified after Phase 9/9b results",
                kind="paired_apparent_C_difference",
                model=f"{left} minus {right}",
                seed="mean over seeds",
                N=n,
                value=values[0],
                CI95_low=lo,
                CI95_high=hi,
                optimism_corrected=False,
            )
        )
    new_json(
        RUN / "PROGNOSIS_DESCRIPTIVE_FITS.json",
        dict(
            cox=coefs,
            validation_N=len(rows),
            complete_case_N=n,
            missing_HR=int((~np.isfinite(hr)).sum()),
            selected_label_CSV_sha256=sha(CODECSV),
            saved_selection_sha256=sha(selection_path),
            no_test_access=True,
            neural_training=False,
        ),
    )
    new_json(
        cache,
        dict(
            rows=output,
            fits_sha256=sha(fits_path),
            CSV_sha256=sha(CODECSV),
            selection_sha256=sha(selection_path),
        ),
    )
    new_json(cache.with_suffix(".sha.json"), dict(sha256=sha(cache)))
    return output


if __name__ == "__main__":
    from .inputs import Scope, master_authentication

    scope = Scope()
    scope.install()
    master_authentication(scope)
    result = run(scope)
    print("PHASE9C_PROGNOSIS_COMPLETE", len(result), "aggregate rows", flush=True)
