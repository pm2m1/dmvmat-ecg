"""Read-only reuse of authenticated adaptation-validation arrays; no test paths."""

import json

import numpy as np

from dmvmat_ecg.phase3b.protocol import seed
from dmvmat_ecg.phase4.safety import digest, project_json, sha

from .safety import ROOT


def validate_arrays(arrays):
    if set(arrays) != {"A", "B"} or any(
        x.shape != (500, 2)
        or x.dtype != np.float32
        or not np.isfinite(x).all()
        or ((x < 0) | (x > 1)).any()
        for x in arrays.values()
    ):
        raise PermissionError("Invalid historical validation-only arrays")


def historical_target(source, target, domain, s, d, budget, scope, selection):
    q = source["recipe"]
    if q["variant"] != "M4" or selection != "full":
        return None
    if q["mode"] == "placebo" and domain in ("CPSC", "Georgia"):
        root = ROOT / "private/phase5_replication_run"
        binding = root / "VALIDATION_RELEASE_BINDING.json"
        scope.extra_files.add(binding)
        references = project_json(binding, [("reference_fits", domain)])["reference_fits", domain]
        name = f"placebo_s{s}_d{d}_b{budget}"
        report = root / domain / "fits" / (name + ".json")
        pred = root / domain / "predictions" / (name + ".npz")
        match = [v for v in references if v["report"] == str(report.relative_to(root))]
        if len(match) != 1:
            raise PermissionError("Historical validation reference is not unique")
        scope.extra_files.update((report, pred))
        if sha(report) != match[0]["sha256"]:
            raise PermissionError("Historical validation report changed")
        r = json.loads(report.read_text())
        if (
            r["bundle_sha256"] != target.identity
            or r["split_sha256"] != digest(target.split)
            or r["state_hash"] != match[0]["state_hash"]
            or r["predictions_sha256"] != match[0]["predictions_sha256"]
        ):
            raise PermissionError("Historical validation binding differs")
    elif q["mode"] == "original" and domain == "CPSC":
        root = ROOT / "private/phase4b_run"
        method = "oracle" if budget == 64 else "full"
        name = f"{method}_s{s}_d{d}_b{budget}_m127_a0_alignedNone"
        report = root / "fits" / (name + ".json")
        pred = root / "predictions" / (name + ".npz")
        scope.extra_files.update((report, pred))
        r = json.loads(report.read_text())
        expected = digest(
            dict(
                bundle=target.identity,
                split=target.split,
                s=s,
                d=d,
                budget=budget,
                method=method,
                mask=127,
                alpha=0.0,
                aligned=None,
            )
        )
        if r["identity"] != expected:
            raise PermissionError("Historical original-source validation identity differs")
    else:
        return None
    required = dict(
        status="COMPLETE",
        source_seed=s,
        draw_seed=d,
        budget=budget,
        updates=200,
        mask_index=127,
        fit_seed=seed([78501, s, d, budget]),
        source_sha256=source["checkpoint_sha256"],
    )
    if any(r[k] != value for k, value in required.items()):
        raise PermissionError("Historical validation fit recipe differs")
    if sha(pred) != r["predictions_sha256"]:
        raise PermissionError("Historical validation predictions changed")
    with np.load(pred, allow_pickle=False) as a:
        if set(a.files) != {"A", "B"}:
            raise PermissionError("Historical artifact contains unapproved fields")
        arrays = {role: a[role] for role in ("A", "B")}
    validate_arrays(arrays)
    info = {
        k: r[k]
        for k in (
            "updates",
            "mask_index",
            "fit_seed",
            "state_hash",
            "history",
            "final_training_loss",
            "drift",
            "head_always_trainable",
        )
        if k in r
    }
    info.update(
        runtime_seconds=0,
        reused_historical_validation=True,
        historical_report=str(report.relative_to(ROOT)),
        historical_report_sha256=sha(report),
        historical_predictions_sha256=sha(pred),
    )
    return arrays, info
