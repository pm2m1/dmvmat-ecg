"""Amendment-1 validation evidence, fixed fit roster and public hash checks.

No training, inference, replay or test-data reader is provided here.
"""

import argparse
import json
import re
from collections import defaultdict

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, project_json, sha

from .data import Target
from .metrics import measure
from .reuse import validate_arrays
from .safety import ROOT, RUN, Scope

DOMAINS = ("CPSC", "Georgia", "Chapman-Ningbo")
SEEDS = (15101, 15102, 15103)
DRAWS = (16101, 16102, 16103)
BUDGETS = (64, 128, 256)
METHODS = (
    ("Base/MAT", "base", "aligned", "mat"),
    ("M4 original full", "M4", "original", "full"),
    ("M4 aligned full", "M4", "aligned", "full"),
    ("M5 aligned full", "M5", "aligned", "full"),
    ("M5 placebo full", "M5", "placebo", "full"),
    ("M4 placebo full", "M4", "placebo", "full"),
    ("Flat", "flat", "original", "full"),
)
TEST_METHODS = {
    ("base", "aligned", "mat"): "Base",
    ("flat", "original", "full"): "Flat CNN",
    ("M4", "original", "full"): "Five-view",
    ("M4", "placebo", "full"): "Transfer Proposed",
}


def continuation_hash(message):
    """Parse only the exact author gate; this does not execute Part B."""
    if not isinstance(message, str) or not re.fullmatch(r"CONTINUE [0-9a-fA-F]{40}", message):
        raise PermissionError("Part B requires exactly CONTINUE <40-character commit hash>")
    return message[9:].lower()


def collapse_rows(sources):
    rows = []
    for name, r in sorted(sources.items()):
        q, m = r["recipe"], r["metrics"]
        if q["outputs"] != 2 or q["mode"] != "aligned":
            continue
        epoch, auc = r["selected_epoch"], m["macro"]["AUROC"]
        if epoch <= 3 or auc < 0.85:
            rows.append(
                dict(
                    architecture=q["variant"],
                    seed=q["seed"],
                    target=q["domain"],
                    best_epoch=epoch,
                    CD_AUROC=m["per_label"][0]["AUROC"],
                    STTC_AUROC=m["per_label"][1]["AUROC"],
                    macro_AUROC=auc,
                    early_epoch_flag=epoch <= 3,
                    low_AUROC_flag=auc < 0.85,
                )
            )
    return rows


def test_roster(sources, fits):
    classification = []
    class_names = dict(
        flat="Flat CNN", xresnet="XResNet101", base="Base", M4="Five-view", M5="Five-view + M5"
    )
    for name, r in sorted(sources.items()):
        q = r["recipe"]
        if q["outputs"] == 5 and q["variant"] in class_names:
            classification.append(
                dict(
                    source_id=name,
                    model=class_names[q["variant"]],
                    seed=q["seed"],
                    outputs=5,
                    authentication="bitwise fold-9 replay; no source training",
                )
            )
    if len(classification) != 13:
        raise PermissionError("Expected 13 existing five-class states")
    targets, transfer = [], set()
    for name, r in sorted(fits.items()):
        q = r["recipe"]
        src = sources[q["source_name"]]["recipe"]
        key = src["variant"], src["mode"], q["selection"]
        if key not in TEST_METHODS:
            continue
        if src["mode"] == "aligned" and src["domain"] != q["domain"]:
            raise PermissionError("Wrong target-specific source")
        transfer.add(q["source_name"])
        history = r.get("history")
        traces = bool(r.get("state_hash")) and isinstance(history, list) and len(history) == 200
        targets.append(
            dict(
                validation_fit_id=name,
                model=TEST_METHODS[key],
                source_id=q["source_name"],
                domain=q["domain"],
                source_seed=q["s"],
                draw_seed=q["d"],
                budget=q["budget"],
                selection=q["selection"],
                state_hash_available=bool(r.get("state_hash")),
                loss_trace_available=isinstance(history, list) and len(history) == 200,
                replay_status="NOT_RUN",
                replay_success_label="arrays replayed, traces unavailable"
                if not traces
                else "arrays, state and traces replayed",
            )
        )
    keys = {
        (v["model"], v["domain"], v["source_seed"], v["draw_seed"], v["budget"]) for v in targets
    }
    expected = {
        (m, h, s, d, b)
        for m in TEST_METHODS.values()
        for h in DOMAINS
        for s in SEEDS
        for d in DRAWS
        for b in BUDGETS
    }
    if keys != expected or len(targets) != 324 or len(transfer) != 18:
        raise PermissionError(
            "Test roster must contain exactly 324 fixed target fits and 18 transfer sources"
        )
    transfer_sources = [
        dict(
            source_id=n,
            outputs=2,
            seed=sources[n]["recipe"]["seed"],
            architecture=sources[n]["recipe"]["variant"],
            pretraining=sources[n]["recipe"]["mode"],
            domain=sources[n]["recipe"]["domain"],
        )
        for n in sorted(transfer)
    ]
    return dict(
        schema="phase6-amendment1-fit-roster-v1",
        participant_records=False,
        classification_sources=classification,
        transfer_sources=transfer_sources,
        target_fits=targets,
        counts=dict(
            source_checkpoints=31,
            classification_checkpoints=13,
            transfer_checkpoints=18,
            source_training_fits=0,
            target_replays=324,
            target_updates=64800,
            trace_less_target_replays=sum(
                v["replay_success_label"] == "arrays replayed, traces unavailable" for v in targets
            ),
        ),
    )


def recorded_runtime(report, scope, seen=None):
    """Follow authenticated validation-report links only; never test directories."""
    seen = set() if seen is None else seen
    value = report.get("runtime_seconds")
    if value is not None and value > 0:
        return float(value)
    p = report.get("historical_report") or report.get("historical", {}).get("report")
    expected = report.get("historical_report_sha256") or report.get("historical", {}).get(
        "report_sha256"
    )
    if not p:
        return None
    path = ROOT / p
    allowed = [
        ROOT / ("private/" + r)
        for r in (
            "phase4b_run/fits",
            "phase4c_placebo_run/fits",
            "phase5_replication_run/CPSC/fits",
            "phase5_replication_run/Georgia/fits",
        )
    ]
    if (
        path.parent not in allowed
        or path.suffix != ".json"
        or path.resolve() != path
        or p in seen
        or len(seen) >= 3
        or not expected
    ):
        raise PermissionError("Out-of-scope historical timing reference")
    scope.extra_files.add(path)
    if sha(path) != expected:
        raise PermissionError("Historical timing descriptor changed")
    seconds = project_json(path, [("runtime_seconds",)])["runtime_seconds",]
    if seconds is not None and seconds > 0:
        return float(seconds)
    fields = project_json(path, [("historical",)])
    return recorded_runtime({key[0]: val for key, val in fields.items()}, scope, seen | {p})


def replay_estimate(roster, sources, fits, scope):
    rows, donors = [], defaultdict(list)
    for v in roster["target_fits"]:
        r = fits[v["validation_fit_id"]]
        seconds = recorded_runtime(r, scope)
        origin = "current fit" if r.get("runtime_seconds", 0) else "authenticated historical fit"
        row = dict(
            model=v["model"],
            architecture=sources[v["source_id"]]["recipe"]["variant"],
            budget=v["budget"],
            seconds=seconds,
            timing_source=origin if seconds else "unavailable",
        )
        rows.append(row)
        if seconds:
            donors[row["architecture"], row["budget"]].append(seconds)
    grouped = {}
    for model in TEST_METHODS.values():
        values = [r for r in rows if r["model"] == model]
        recorded = [r["seconds"] for r in values if r["seconds"] is not None]
        estimated, low, high = sum(recorded), sum(recorded), sum(recorded)
        for r in values:
            if r["seconds"] is None:
                sample = donors[r["architecture"], r["budget"]]
                if not sample:
                    raise PermissionError("No recorded runtime donor; no invented estimate")
                estimated += float(np.median(sample))
                low += min(sample)
                high += max(sample)
        grouped[model] = dict(
            fits=len(values),
            recorded_timing_fits=len(recorded),
            unrecorded_timing_fits=len(values) - len(recorded),
            recorded_worker_hours=sum(recorded) / 3600,
            estimated_worker_hours=estimated / 3600,
            donor_low_worker_hours=low / 3600,
            donor_high_worker_hours=high / 3600,
        )
    return dict(
        methods=grouped,
        source_training_fits=0,
        source_checkpoints_to_authenticate=31,
        target_replay_fits=324,
        workers=3,
        threads_per_worker=4,
        estimated_target_wall_hours=sum(r["estimated_worker_hours"] for r in grouped.values()) / 3,
        donor_range_target_wall_hours=[
            sum(r[k] for r in grouped.values()) / 3
            for k in ("donor_low_worker_hours", "donor_high_worker_hours")
        ],
        overhead="Hashing, source fold-9 prediction authentication, bundle I/O and bootstrap/reporting overhead not separately timed; add overhead. Not a guaranteed ETA or confidence interval.",
        imputation="Missing runtimes estimated using median recorded same-architecture/same-budget validation fit; donor minimum/maximum give a sensitivity range. Reused fits are not zero-cost replays.",
    )


def build_evidence():
    scope = Scope()
    scope.install()
    folder = ROOT / "docs/phase6"
    outputs = [folder / "AMENDMENT_1_VALIDATION_EVIDENCE.json", folder / "TEST_ROSTER.json"]
    private = RUN / "amendment_1"
    if private.exists() or any(p.exists() for p in outputs):
        raise FileExistsError("Amendment evidence already exists; no overwrite")
    sources = {
        p.stem: json.loads(p.read_text())
        for p in (RUN / "sources").glob("*.json")
        if not p.name.endswith(".started.json")
    }
    fits = {
        p.stem: json.loads(p.read_text())
        for p in (RUN / "targets").glob("*.json")
        if not p.name.endswith(".started.json")
    }
    if (
        len(sources) != 61
        or len(fits) != 576
        or any(r["status"] != "COMPLETE" for r in (*sources.values(), *fits.values()))
    ):
        raise PermissionError("Full completed validation evidence required")
    for name, r in sources.items():
        if sha(RUN / "sources" / (name + "_fold9.npz")) != r["predictions_sha256"]:
            raise PermissionError("Source validation evidence changed")
    for name, r in fits.items():
        if sha(RUN / "targets" / (name + ".npz")) != r["predictions_sha256"]:
            raise PermissionError("Target validation evidence changed")
    roster = test_roster(sources, fits)
    targets = {h: Target(h) for h in DOMAINS}
    table = []
    for h, target in targets.items():
        for label, v, mode, policy in METHODS:
            selected = [
                (n, r)
                for n, r in fits.items()
                if r["recipe"]["domain"] == h
                and r["recipe"]["budget"] == 128
                and r["recipe"]["selection"] == policy
                and (
                    sources[r["recipe"]["source_name"]]["recipe"]["variant"],
                    sources[r["recipe"]["source_name"]]["recipe"]["mode"],
                )
                == (v, mode)
            ]
            if len(selected) != 9 or {
                (r["recipe"]["s"], r["recipe"]["d"]) for _, r in selected
            } != {(s, d) for s in SEEDS for d in DRAWS}:
                raise PermissionError("128-label validation comparison is not nine paired episodes")
            metrics = []
            for n, r in sorted(selected):
                with np.load(RUN / "targets" / (n + ".npz"), allow_pickle=False) as a:
                    if set(a.files) != {"A", "B"}:
                        raise PermissionError("Unexpected prediction fields")
                    arrays = {k: a[k] for k in ("A", "B")}
                validate_arrays(arrays)
                for role, p in arrays.items():
                    m = measure(target.labels(role), p, [0.5, 0.5], ("CD", "STTC"))["macro"]
                    if any(
                        m[k] is None or abs(m[k] - r["metrics"][role]["macro"][k]) > 1e-12
                        for k in ("AP", "AUROC")
                    ):
                        raise PermissionError("Validation array metrics do not reconcile")
                    metrics.append(m)
            table.append(
                dict(
                    dataset=h,
                    method=label,
                    budget=128,
                    episodes=9,
                    splits=["A", "B"],
                    macro_AP=float(np.mean([m["AP"] for m in metrics])),
                    macro_AUROC=float(np.mean([m["AUROC"] for m in metrics])),
                )
            )
    timing = replay_estimate(roster, sources, fits, scope)
    source_ids = {
        r["source_id"] for r in (*roster["classification_sources"], *roster["transfer_sources"])
    }
    checkpoints = []
    for name in sorted(source_ids):
        r = sources[name]
        cp = ROOT / r["checkpoint"]
        scope.extra_files.add(cp)
        if sha(cp) != r["checkpoint_sha256"]:
            raise PermissionError("Roster source checkpoint changed")
        checkpoints.append(
            dict(
                source_id=name,
                checkpoint=r["checkpoint"],
                checkpoint_sha256=r["checkpoint_sha256"],
                source_report_sha256=sha(RUN / "sources" / (name + ".json")),
                validation_sha256=r["predictions_sha256"],
            )
        )
    private.mkdir(mode=0o700)
    old_protocol = folder / "PHASE6_PROTOCOL.md"
    with (private / "protocol.before_amendment_1.md").open("xb") as out:
        out.write(old_protocol.read_bytes())
    evidence = dict(
        schema="phase6-amendment1-aggregate-evidence-v1",
        validation_only=True,
        original_M6_decision="DO_NOT_INCLUDE",
        original_CPSC_A_delta=-0.005446,
        collapse_diagnostic=collapse_rows(sources),
        validation_128_mean_AB=table,
        replay_estimate=timing,
        collapse_diagnostic_does_not_exclude_fits=True,
    )
    new_json(outputs[0], evidence)
    new_json(outputs[1], roster)
    new_json(
        private / "VALIDATION_BINDING.json",
        dict(
            status="PART_A_EVIDENCE_ONLY_NO_TEST_ACCESS",
            old_protocol_sha256=sha(old_protocol),
            validation_report_sha256=sha(folder / "PHASE6_VALIDATION_RESULTS.md"),
            public_evidence_sha256=sha(outputs[0]),
            public_roster_sha256=sha(outputs[1]),
            sources=checkpoints,
            targets=[
                dict(
                    validation_fit_id=v["validation_fit_id"],
                    report_sha256=sha(RUN / "targets" / (v["validation_fit_id"] + ".json")),
                    predictions_sha256=fits[v["validation_fit_id"]]["predictions_sha256"],
                    recipe=fits[v["validation_fit_id"]]["recipe"],
                )
                for v in roster["target_fits"]
            ],
            test_accesses=0,
            training_or_inference_runs=0,
        ),
    )
    print(
        "PART_A_VALIDATION_EVIDENCE_COMPLETE",
        len(evidence["collapse_diagnostic"]),
        "flags; 31 checkpoints; 324 target fits",
    )


def public_files():
    files = [
        p
        for base in ("src/dmvmat_ecg/phase6", "tests/phase6", "docs/phase6")
        for p in (ROOT / base).rglob("*")
        if p.is_file()
        and p.suffix in (".py", ".md", ".json")
        and "__pycache__" not in p.parts
        and p.name != "PROTOCOL_HASHES.json"
    ]
    for base in ("src/dmvmat_ecg", "tests"):
        files.extend(p for p in (ROOT / base).rglob("*.py") if "__pycache__" not in p.parts)
    files.extend(
        p
        for p in (ROOT / "configs").rglob("*")
        if p.is_file() and p.suffix in (".json", ".toml", ".yaml", ".yml")
    )
    files.extend(ROOT / n for n in (".gitignore", "pyproject.toml", "uv.lock"))
    return sorted(set(files))


def write_hashes():
    path = ROOT / "docs/phase6/PROTOCOL_HASHES.json"
    new_json(
        path,
        dict(
            schema="phase6-amendment1-public-hashes-v1",
            self_hash_excluded=True,
            part_b_authorized=False,
            exact_continuation="CONTINUE <40-character commit hash>",
            files={str(p.relative_to(ROOT)): sha(p) for p in public_files()},
        ),
    )
    verify_hashes()


def verify_hashes():
    manifest = json.loads((ROOT / "docs/phase6/PROTOCOL_HASHES.json").read_text())
    current = {str(p.relative_to(ROOT)) for p in public_files()}
    if current != set(manifest["files"]):
        raise PermissionError("Public hash roster changed")
    if any(sha(ROOT / p) != v for p, v in manifest["files"].items()):
        raise PermissionError("Public protocol/code hash changed")
    print("PART_A_PUBLIC_HASHES_VERIFIED", len(current))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("build-evidence", "hashes", "verify"))
    a = p.parse_args()
    {"build-evidence": build_evidence, "hashes": write_hashes, "verify": verify_hashes}[a.stage]()


if __name__ == "__main__":
    main()
