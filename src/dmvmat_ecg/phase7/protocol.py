"""Finalize Part A only after its complete empirical roster and fixed gate."""

import argparse
import json
import math
import os
from numbers import Real

from dmvmat_ecg.phase4.safety import new_json, sha

from .contract import BUDGETS, CODE, DRAWS, ROOT, RUN, SOURCE_SEEDS, VARIANTS
from .jobs import DEV, runtime_scope
from .oracle_secondary import markdown as secondary_markdown
from .oracle_secondary import secondary_fits, selection_evidence
from .output_contract import BONFERRONI_LEVEL, PRIMARY_CONTRASTS
from .validation_report import oracle_analysis, target_rows, variant_decision


def require_complete(*, sources, targets, ssl, oracle, decision):
    if sources != 24 or targets != 3456 or ssl != 4:
        raise PermissionError("Part A empirical roster incomplete; no final protocol")
    if len(oracle) != 4 or any(r["status"] != "COMPLETE" for r in oracle):
        raise PermissionError("Incomplete 128-mask validation studies")
    if decision["status"] != "COMPLETE" or decision["selected"] not in VARIANTS:
        raise PermissionError("SSL-variant decision not established")


def replay_estimate(elapsed):
    """Missing historical timings stay unknown; never imply zero replay cost."""
    recorded = []
    for seconds in elapsed:
        if seconds is None:
            continue
        if (
            isinstance(seconds, bool)
            or not isinstance(seconds, Real)
            or not math.isfinite(seconds)
            or seconds <= 0
        ):
            raise ValueError("Invalid recorded target-fit duration")
        recorded.append(float(seconds))
    missing = len(elapsed) - len(recorded)
    subtotal = math.fsum(recorded)
    hours = subtotal * 1.5 / 2 / 3600
    return dict(
        source_checkpoint_validation_replays=22,
        target_fits=len(elapsed),
        target_fits_with_recorded_runtime=len(recorded),
        target_fits_without_recorded_runtime=missing,
        summed_recorded_target_seconds=subtotal,
        recorded_subset_replay_hours_two_workers_with_50pct_margin=hours,
        target_replay_hours_two_workers_with_50pct_margin=None if missing else hours,
        missing_runtimes_imputed=False,
        source_forward_hashing_and_test_prediction_time_additional=True,
    )


def preserve_or_create(path, data):
    """A failed rendering may have written a roster; preserve only exact matches."""
    if path.exists():
        if json.loads(path.read_text()) != data:
            raise PermissionError("Existing protocol receipt differs; preserve and stop")
        return
    new_json(path, data)


def finalize(*, amend_oracle_secondaries=False):
    scope = runtime_scope()
    dest = ROOT / "docs/phase7/PHASE7_PROTOCOL.md"
    if dest.exists() and not amend_oracle_secondaries:
        raise FileExistsError("Never overwrite an adopted or partial final protocol")
    previous_text = None
    if amend_oracle_secondaries:
        previous_text = dest.read_text()
        prior = json.loads((RUN / "PART_B_ROSTER.json").read_text())
        if (
            prior.get("part_b_authorized") is not False
            or prior.get("test_artifacts_opened") is not False
            or len(prior["sources"]) != 22
            or len(prior["targets"]) != 216
        ):
            raise PermissionError("Pre-amendment roster differs or is already authorized")
    _, reports = target_rows()
    decision = variant_decision(reports)
    oracle, _ = oracle_analysis(reports)
    sources = list((RUN / "sources").glob("*.json"))
    sources = [p for p in sources if not p.name.endswith(".started.json")]
    ssl = [p for p in (RUN / "ssl").glob("*.json") if not p.name.endswith(".started.json")]
    require_complete(
        sources=len(sources), targets=len(reports), ssl=len(ssl), oracle=oracle, decision=decision
    )
    evidence = selection_evidence(oracle)
    ready = json.loads((CODE / "ADAPTATION_AND_SSL_READY.json").read_text())
    selected = decision["selected"]
    for family in ("scratch", selected):
        for domain in ("CPSC", "Georgia", "Chapman-Ningbo", "CODE-15%"):
            for seed in SOURCE_SEEDS:
                r = RUN / "decomposition" / f"{family}_s{seed}_{domain}.json"
                if not r.exists():
                    raise PermissionError("Part A decomposition incomplete")
                row = json.loads(r.read_text())
                if sha(r.with_suffix(".npz")) != row["predictions_sha256"]:
                    raise PermissionError("Decomposition arrays changed")
    source_roster = []
    for family, arch, seeds in (
        ("scratch", "M4", (101, 202, 303)),
        ("scratch", "flat", (101, 202)),
        ("scratch", "xresnet", (101, 202)),
        (selected, "M4", (101, 202, 303)),
        (selected, "flat", (101, 202, 303)),
        ("scratch", "M4", SOURCE_SEEDS),
        (selected, "M4", SOURCE_SEEDS),
        (selected, "flat", SOURCE_SEEDS),
    ):
        for seed in seeds:
            outputs = 2 if seed in SOURCE_SEEDS else 5
            mode = (
                ("classification" if outputs == 5 else "original")
                if family == "scratch"
                else family
            )
            name = f"{arch}_{outputs}_{seed}_{mode}"
            p = (DEV if family == "scratch" else RUN) / "sources" / (name + ".json")
            r = json.loads(p.read_text())
            cp = ROOT / r["checkpoint"]
            if not cp.is_relative_to(ROOT / "private") or cp.suffix != ".pt":
                raise PermissionError("Unsafe source checkpoint reference")
            scope.extra_files.add(cp)
            if sha(cp) != r["checkpoint_sha256"]:
                raise PermissionError("Source checkpoint changed")
            source_roster.append(
                dict(
                    name=name,
                    architecture=arch,
                    family=family,
                    outputs=outputs,
                    seed=seed,
                    report=str(p.relative_to(ROOT)),
                    checkpoint=r["checkpoint"],
                    checkpoint_sha256=r["checkpoint_sha256"],
                    validation_sha256=r["predictions_sha256"],
                    thresholds=r["thresholds"],
                )
            )
    target_roster = []
    elapsed = []
    for domain in ("CODE-15%", "Chapman-Ningbo"):
        for family, arch, method in (
            ("scratch", "M4", "full"),
            (selected, "M4", "full"),
            (selected, "M4", "head"),
            (selected, "flat", "full"),
        ):
            for budget in BUDGETS:
                for seed in SOURCE_SEEDS:
                    for draw in DRAWS:
                        r = reports[family, arch, domain, seed, draw, budget, method]
                        target_roster.append(
                            dict(
                                recipe=r["recipe"],
                                predictions_sha256=r["predictions_sha256"],
                                state_hash=r.get("state_hash"),
                                history=r.get("history"),
                            )
                        )
                        seconds = r["runtime_seconds"]
                        if r.get("reused"):
                            old = json.loads((ROOT / r["historical_report"]).read_text())
                            seconds = old["runtime_seconds"]
                        elapsed.append(seconds)
    extra, secondary_contrasts = secondary_fits(reports, evidence, selected)
    for r in extra:
        target_roster.append(
            dict(
                recipe=r["recipe"],
                predictions_sha256=r["predictions_sha256"],
                state_hash=r.get("state_hash"),
                history=r.get("history"),
            )
        )
        seconds = r["runtime_seconds"]
        if r.get("reused"):
            seconds = json.loads((ROOT / r["historical_report"]).read_text())["runtime_seconds"]
        elapsed.append(seconds)
    if len(source_roster) != 22 or len(target_roster) != 222:
        raise ValueError("Future replay roster arithmetic differs")
    estimates = replay_estimate(elapsed)
    suffix = "_ORACLE_SECONDARIES" if amend_oracle_secondaries else ""
    roster_name = "PART_B_ROSTER" + suffix + ".json"
    preserve_or_create(
        RUN / roster_name,
        dict(
            sources=source_roster,
            targets=target_roster,
            decision=decision,
            secondary_contrasts=secondary_contrasts,
            oracle_selection_evidence=evidence,
            part_b_authorized=False,
            test_artifacts_opened=False,
        ),
    )
    new_json(
        RUN / ("PART_A_COMPLETE" + suffix + ".json"),
        dict(
            status="VALIDATION_COMPLETE_AWAITING_AUTHOR_COMMIT",
            decision=decision,
            estimates=estimates,
            active_roster=roster_name,
            validation_informed_pretest_amendment=True,
            supersedes="PART_A_COMPLETE.json" if amend_oracle_secondaries else None,
            test_data_accessed=False,
        ),
    )
    lines = [
        "# Phase 7 — fixed confirmatory protocol (awaiting author commit)",
        "",
        "No locked signal, label or prediction has been accessed in Part A. This file does not authorize execution.",
        "CODE physical units follow the author's label-blind [UNITS_AMENDMENT.md](UNITS_AMENDMENT.md): one1024/2000 conversion for SSL, pool and later test. All36 reference leads passed the fixed physical rule; the original factor2 failures and old caches are retained. This amendment did not alter splits, eligibility or endpoints.",
        "",
        f"Chosen SSL variant: **{selected}**, by the fixed mean validation AP gate across four targets, nine episodes and A/B.",
        f"Gate means: `{decision['means']}`. Ties use P-inst. The four SSL recipes each have one seed; SSL seed variance is not estimated.",
        "The pretraining recipe and data rules are fixed in [PHASE7_VALIDATION_PLAN.md](PHASE7_VALIDATION_PLAN.md); completed validation evidence is in [PHASE7_VALIDATION_RESULTS.md](PHASE7_VALIDATION_RESULTS.md).",
        "",
        "## Locked roster and exposures",
        "",
        "PTB-XL fold10: scratch Flat (101/202), XResNet101 (101/202), scratch Five-view (101/202/303), chosen-pretrained Flat and Five-view (101/202/303 each). Source fits are reused; the missing historical scratch Flat303 is not invented. Fold10 is previously exposed (original benchmark and Phase6); new pretrained scoring is additional evaluation. Reuse exact Phase6 scratch frozen predictions only after all checkpoint, membership, group-order, threshold and preprocessing bindings pass in Part B; never regenerate a different historical result and call it reused.",
        "CODE-15% and Chapman: scratch Five-view full FT; pretrained Five-view full FT; pretrained Five-view head-only; pretrained Flat full FT. Each uses three two-output sources15101–15103 and three draws16101–16103, budgets64/128/256;128 is primary. CODE loss/scoring projects CD only; no CODE STTC labels. Chapman scores CD/STTC.",
        f"CODE locked assignment: {ready['summary']['locked_test']['assigned_exams']} exams, {ready['summary']['locked_test']['assigned_patients']} patients. Physical eligibility and prevalence are not read in Part A. Uniform frozen label-blind physical eligibility determines N during signal-only preparation and is sealed before outcomes. CODE is 'unexposed, in-network pretraining (different patients)'.",
        "Chapman locked cohort: N18025, identical Phase6 amended physical cohort/known duplicate groups; label 'previously exposed once, out-of-pretraining-domain'. Do not access CPSC, Georgia or other locked cohorts in Phase7. No fold10 labels are used to choose a variant, checkpoint or threshold.",
        "",
        "## Thresholds, estimand and inference",
        "",
        "PTB per-fit thresholds are selected on fold9 by the exact Phase6 F1 grid0.05–0.95 step0.01, tie closest0.5 then lower. Transfer thresholds are0.5; no validation threshold optimization. Metrics are computed per fitted model/episode, then averaged, never from averaged probabilities. Unknown labels stay unknown; undefined ratios are N/A. CIs condition on the fitted sources, draws and one SSL seed.",
        "Seven fixed primaries (each point estimate, paired95% and Bonferroni interval, plain-language verdict):",
        "",
        "| ID | Cohort | Metric | Budget | Left − right |",
        "|---|---|---|---|---|",
    ]
    for c in PRIMARY_CONTRASTS:
        lines.append(
            f"| {c.name} | {c.domain} | {c.metric} | {c.budget or 'five classes'} | {c.left} − {c.right} |"
        )
    lines += [
        "",
        f"Bonferroni confidence level is exactly1−0.05/7={BONFERRONI_LEVEL:.12f} (~99.2857%). Family-wise positive support requires its lower Bonferroni bound>0; report nominal95% support separately. 10000 paired cluster-bootstrap replicates, seed97211, no redrawing. Same resample across arms, labels and fixed fitted episodes; resample patients for CODE/PTB, existing native-duplicate groups for Chapman. No seed/draw resampling. Fewer than9500 finite replicates yields an undefined interval and no supported claim. Use complete paired episodes and strict label-wise macro means.",
        "",
        secondary_markdown(evidence),
        "",
        f"Active private replay roster: `{roster_name}` (22 source checkpoints,216 original target fits plus6 A-selected oracle-mask fit references,222 total). The previous216-fit roster and completion receipt, where present, remain historical and are not the amended active roster.",
        "",
        "## Authentication, prediction seal, then one scoring operation",
        "",
        "Only the author's exact single-line `CONTINUE <40-character hash>` following their commit authorizes Part B. Verify committed HEAD, clean tree, public hash roster and private source/data/validation bindings first. No model, augmentation, threshold, split, fit seed, step count, metric or analysis change thereafter.",
        "Hash-verify the22 source checkpoints and replay their fold9 predictions bitwise using the recorded inference adapters (including historical XResNet crop behavior). Replay all222 target fits, including the6 A-selected oracle-mask fits, by deterministic200-update authentication; each A and B array must match stored shape, dtype and bytes. Compare state/history where available; otherwise label 'arrays replayed, traces unavailable'. Any mismatch stops before test access. This is authentication only, not model selection or new source/SSL training.",
        "Then load only the roster's test signals through separate signals-only interfaces with outcome/header-diagnosis reads disabled. Apply the already-fixed physical rule uniformly. Preserve all Phase6 frozen arrays; authenticated reuse must be explicit. Freeze every prediction array and aliases with row/group order, SHA-256 and timestamp in a complete manifest; print its SHA-256 BEFORE reading any test label. A partial roster stops. Then load outcomes once, score the registered analyses once, preserve failures; no retry/rescoring after outcomes, tuning, changed thresholds or altered analysis.",
        "",
        "## Tables and machine-readable exports",
        "",
        "Follow [OUTPUT_TABLE_CONTRACT.md](OUTPUT_TABLE_CONTRACT.md) exactly: Results1 Tables1/2 PTB test; Results2 Tables3a/4a and3b/4b explicitly validation, not test; Results3 Tables5/6 CODE/Chapman test; descriptive Table7 label-vs-signal associations; primary-contrast table containing the seven primaries and S1/S2 labelled 'secondary, descriptive' (Bonferroni fields N/A). Full metric set AUROC/AP/accuracy/precision/recall/specificity/F1/balanced accuracy/NPV;95% CIs for macro AUROC/AP. Every label count row sums exactly to N. Means can be fractional and declare fit count; macro metrics have no invented macro confusion matrix. Complete CSV and LaTeX booktabs pairs for every table and per-episode appendices, plus FINAL_RESULTS_TABLES.md, only after authorized scoring.",
        "The oracle uses three sources × one draw as A3 specified; regular adaptation rows use nine episodes. A chooses masks; B results are descriptive conditional on the variant gate that used both A and B. Strict-code/case-mix/signal associations are non-additive and non-causal; unsupported subtype equivalence is disclosed, never imputed.",
        "",
        "## Replay estimate and hard stop",
        "",
        f"22 source forward/hash verifications;222 target replay fits. Timings are recorded for {estimates['target_fits_with_recorded_runtime']}/222 fits; {estimates['target_fits_without_recorded_runtime']} historical per-fit runtimes are unavailable. The recorded subtotal is {estimates['summed_recorded_target_seconds']:.1f}s; its two-worker estimate with50% margin is {estimates['recorded_subset_replay_hours_two_workers_with_50pct_margin']:.2f}h. This subtotal excludes unknown durations, which are not zero or imputed. A complete target-replay wall-clock estimate is therefore {'not established' if estimates['target_fits_without_recorded_runtime'] else 'the recorded-subset estimate above'}, with source-forward/checksum/test-prediction/scoring time additional. This is not a completed test run.",
        "STOP for the author to review and commit. No commit, push, merge or test scoring is performed by Part A.",
    ]
    text = "\n\n".join(lines) + "\n"
    if amend_oracle_secondaries:
        backup = RUN / "protocol_revisions/before_oracle_secondaries/PHASE7_PROTOCOL.md"
        backup.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        if backup.exists():
            if backup.read_text() != previous_text:
                raise PermissionError("Pre-amendment protocol backup differs")
        else:
            with backup.open("x") as f:
                f.write(previous_text)
        if dest.read_text() != previous_text:
            raise PermissionError("Protocol changed during amendment rendering")
        staging = dest.with_suffix(".oracle-secondary-staging")
        with staging.open("x") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(staging, dest)
    else:
        with dest.open("x") as f:
            f.write(text)
    print("PHASE7_PROTOCOL_WRITTEN_AWAITING_AUTHOR_COMMIT", str(dest.relative_to(ROOT)), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--amend-oracle-secondaries", action="store_true")
    finalize(amend_oracle_secondaries=parser.parse_args().amend_oracle_secondaries)
