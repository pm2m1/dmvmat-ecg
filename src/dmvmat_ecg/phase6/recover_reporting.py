"""Reconstruct missing validation summaries, never fits, from unchanged arrays.

Original failed-operation metadata and every prediction file remain untouched.
Missing state hashes/loss traces are explicitly unavailable, never reconstructed.
"""

import ast
import json
import time

import numpy as np

from dmvmat_ecg.phase3b.protocol import seed
from dmvmat_ecg.phase4.safety import digest, new_json, sha

from .data import Target
from .metrics import measure
from .paper_pipeline import target_specs
from .reuse import validate_arrays
from .safety import ROOT, RUN, Scope
from .serialization import validated_metadata


def numeric_compatibility(before, after):
    old, new = ast.parse(before), ast.parse(after)
    old_functions = {n.name: n for n in old.body if isinstance(n, ast.FunctionDef)}
    new_functions = {n.name: n for n in new.body if isinstance(n, ast.FunctionDef)}
    if set(old_functions) != set(new_functions):
        raise PermissionError("Function roster changed during reporting repair")
    for name in old_functions:
        a, b = old_functions[name], new_functions[name]
        if name == "target_job":
            a, b = a.body[:-3], b.body[:-3]
            if len(a) != len(b) or any(
                ast.dump(x) != ast.dump(y) for x, y in zip(a, b, strict=True)
            ):
                raise PermissionError("Target numerical path changed")
        elif ast.dump(a) != ast.dump(b):
            raise PermissionError("Source/numerical implementation changed: " + name)
    return dict(
        source_functions_unchanged=True,
        target_through_prediction_hash_check_unchanged=True,
        changed_region="final report serialization only; identical duplicated keys allowed",
    )


def reconstruct(name, descriptor, sources, targets, evidence_sha):
    folder = RUN / "targets"
    start, pp = folder / (name + ".started.json"), folder / (name + ".npz")
    if sha(start) != descriptor["started_sha256"] or sha(pp) != descriptor["predictions_sha256"]:
        raise PermissionError("Original validation evidence changed")
    recipe = json.loads(start.read_text())["recipe"]
    source = sources[recipe["source_name"]]
    q = source["recipe"]
    if recipe["source_sha256"] != source["checkpoint_sha256"]:
        raise PermissionError("Target source binding differs")
    if recipe["selection"] != "full" or q["variant"] not in ("M4", "M5"):
        raise PermissionError("Missing report is not explained by the diagnosed serializer failure")
    target = targets[recipe["domain"]]
    if recipe["target_bundle"] != target.identity:
        raise PermissionError("Validation bundle changed")
    with np.load(pp, allow_pickle=False) as a:
        if set(a.files) != {"A", "B"}:
            raise PermissionError("Unexpected fields in validation arrays")
        arrays = {k: a[k] for k in ("A", "B")}
    validate_arrays(arrays)
    metrics = {
        role: measure(target.labels(role), p, [0.5, 0.5], ("CD", "STTC"))
        for role, p in arrays.items()
    }
    return validated_metadata(
        dict(
            source_seed=recipe["s"],
            draw_seed=recipe["d"],
            budget=recipe["budget"],
            updates=200,
            mask_index=127,
            fit_seed=seed([78501, recipe["s"], recipe["d"], recipe["budget"]]),
            head_always_trainable=True,
            state_hash=None,
            history=None,
            runtime_seconds=None,
        ),
        dict(
            recipe=recipe,
            status="COMPLETE",
            source_seed=recipe["s"],
            draw_seed=recipe["d"],
            budget=recipe["budget"],
            predictions_sha256=sha(pp),
            normalization=source["normalization"],
            evidence=None,
            metrics=metrics,
            metadata_recovery=dict(
                operation="reporting_recovery_v1",
                evidence_sha256=evidence_sha,
                original_started_sha256=sha(start),
                training_rerun=False,
                prediction_file_changed=False,
                predictions_recomputed=False,
                unavailable=["final_target_state_hash", "200_update_loss_trace", "per_fit_runtime"],
                provenance_limitation="prediction file hashes first recorded during reporting recovery; original final report was not persisted",
            ),
        ),
    )


def main():
    scope = Scope()
    scope.install()
    folder = RUN / "reporting_recovery_v1"
    evidence_path = folder / "EVIDENCE_BEFORE_REPORT_FIX.json"
    evidence = json.loads(evidence_path.read_text())
    snapshot = folder / "paper_training.before_reporting_fix.py"
    current = ROOT / "src/dmvmat_ecg/phase6/paper_training.py"
    if sha(snapshot) != evidence["paper_training_snapshot_sha256"]:
        raise PermissionError("Original numerical source snapshot changed")
    compatibility = numeric_compatibility(snapshot.read_text(), current.read_text())
    for path, expected in evidence["before_fix_code"].items():
        p = snapshot if path == str(current.relative_to(ROOT)) else ROOT / path
        if sha(p) != expected:
            raise PermissionError("Frozen numerical dependency changed: " + path)
    original_failure = RUN / "VALIDATION_ORCHESTRATION_FAILED.json"
    if sha(original_failure) != evidence["original_pipeline_failure_sha256"]:
        raise PermissionError("Original failed-operation evidence changed")
    sources = {
        p.stem: json.loads(p.read_text())
        for p in (RUN / "sources").glob("*.json")
        if not p.name.endswith(".started.json")
    }
    for name, r in sources.items():
        cp = ROOT / r["checkpoint"]
        scope.extra_files.add(cp)
        if (
            r["status"] != "COMPLETE"
            or sha(cp) != r["checkpoint_sha256"]
            or sha(RUN / "sources" / (name + "_fold9.npz")) != r["predictions_sha256"]
        ):
            raise PermissionError("Completed source evidence differs")
    decision = json.loads((RUN / "M5_DECISION.json").read_text())
    expected = {f"{n}__{h}_d{d}_b{b}_{p}" for n, h, s, d, b, p in target_specs(sources, decision)}
    records = {v["name"]: v for v in evidence["targets"]}
    if set(records) != expected or len(records) != 576:
        raise PermissionError("Recovery is not the entire fixed validation roster")
    targets = {h: Target(h) for h in ("CPSC", "Georgia", "Chapman-Ningbo")}
    pending = {}
    for name, descriptor in records.items():
        rp = RUN / "targets" / (name + ".json")
        if descriptor["existing_report_sha256"] is not None:
            if sha(rp) != descriptor["existing_report_sha256"]:
                raise PermissionError("Existing successful validation report changed")
            if sha(rp.with_suffix(".npz")) != descriptor["predictions_sha256"]:
                raise PermissionError("Existing successful validation arrays changed")
        else:
            if rp.exists():
                raise FileExistsError("Recovery will not overwrite a result report")
            pending[name] = reconstruct(name, descriptor, sources, targets, sha(evidence_path))
    if len(pending) != 324:
        raise PermissionError("Unexpected missing-report family size")
    new_json(
        folder / "RECOVERY_STARTED.json",
        dict(
            created_unix=time.time(),
            missing_reports=len(pending),
            evidence_sha256=sha(evidence_path),
            compatibility=compatibility,
        ),
    )
    for name, report in pending.items():
        new_json(RUN / "targets" / (name + ".json"), report)
    final = []
    for name, descriptor in records.items():
        pred = RUN / "targets" / (name + ".npz")
        if sha(pred) != descriptor["predictions_sha256"]:
            raise PermissionError("An original validation prediction file changed")
        final.append(
            dict(
                name=name,
                predictions_sha256=sha(pred),
                report_sha256=sha(pred.with_suffix(".json")),
            )
        )
    new_json(
        folder / "RECOVERY_COMPLETE.json",
        dict(
            status="METADATA_ONLY_RECOVERY_COMPLETE",
            created_unix=time.time(),
            existing_reports_unchanged=252,
            reports_reconstructed=324,
            predictions_unchanged=576,
            training_reruns=0,
            inference_reruns=0,
            unavailable_training_traces=324,
            compatibility=compatibility,
            original_failure_unchanged=sha(original_failure)
            == evidence["original_pipeline_failure_sha256"],
            serializer_sha256=sha(ROOT / "src/dmvmat_ecg/phase6/serialization.py"),
            report_manifest_sha256=digest(final),
            targets=final,
            test_accesses=0,
        ),
    )
    print(
        "METADATA_ONLY_RECOVERY_COMPLETE",
        len(pending),
        "reports; 576 predictions unchanged",
        flush=True,
    )


if __name__ == "__main__":
    main()
