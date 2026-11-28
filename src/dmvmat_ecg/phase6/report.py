"""Evidence-completeness-aware validation and protocol-draft reporting."""

import json
from collections import defaultdict
from fractions import Fraction

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha

from .data import Source
from .metrics import METRICS, decide_m5, decide_m6, paired_source_validation
from .models import parameter_counts
from .safety import CHAPMAN, ROOT, RUN, Scope


def fmt(v):
    return "N/A" if v is None else f"{v:.6f}"


def avg(rows):
    if not rows:
        return None
    result = {
        k: (float(np.mean([r[k] for r in rows])) if all(r[k] is not None for r in rows) else None)
        for k in METRICS
    }
    result.update(
        {
            k: sum(Fraction(r[k]) for r in rows) / len(rows)
            for k in ("TP", "TN", "FP", "FN")
            if k in rows[0]
        }
    )
    if "N" in rows[0]:
        result["N"] = rows[0]["N"]
        assert all(r["N"] == result["N"] for r in rows)
        assert sum(result[k] for k in ("TP", "TN", "FP", "FN")) == result["N"]
    return result


def write():
    folder = ROOT / "docs/phase6"
    if (folder / "PROTOCOL_AMENDMENT_1.md").exists():
        raise PermissionError(
            "Author Amendment 1 is present: the original writer cannot overwrite the amended protocol"
        )
    folder.mkdir(parents=True, exist_ok=True)
    sources = {}
    for p in sorted((RUN / "sources").glob("*.json")):
        if p.name.endswith(".started.json"):
            continue
        r = json.loads(p.read_text())
        if r["status"] != "COMPLETE":
            raise PermissionError("Incomplete source report")
        if sha(p.with_name(p.stem + "_fold9.npz")) != r["predictions_sha256"]:
            raise PermissionError("Source validation array changed")
        sources[p.stem] = r
    byvariant = defaultdict(list)
    for name, r in sources.items():
        if r["recipe"]["outputs"] == 5:
            byvariant[r["recipe"]["variant"]].append((name, r))
    selection_path = RUN / "M5_DECISION.json"
    decision = decide_m5(None, None, None)
    if all(len(byvariant[v]) == 3 for v in ("M4", "M5")):
        if selection_path.exists():
            decision = json.loads(selection_path.read_text())
        else:
            scope = Scope()
            scope.install()
            data = Source(5)
            p = {v: [] for v in ("M4", "M5")}
            for v in p:
                for name, r in sorted(byvariant[v], key=lambda item: item[1]["recipe"]["seed"]):
                    with np.load(RUN / "sources" / (name + "_fold9.npz"), allow_pickle=False) as a:
                        p[v].append(a["p"])
            comparisons = paired_source_validation(
                data.y["source_stop"], p["M5"], p["M4"], data.groups["source_stop"]
            )
            decision = decide_m5(
                avg([r["metrics"]["macro"] for _, r in byvariant["M4"]]),
                avg([r["metrics"]["macro"] for _, r in byvariant["M5"]]),
                comparisons,
            )
            decision["comparisons"] = comparisons
            decision["validation_prediction_hashes"] = {
                name: r["predictions_sha256"] for v in ("M4", "M5") for name, r in byvariant[v]
            }
            new_json(selection_path, decision)
    lines = [
        "# Phase 6 — validation development results",
        "",
        "**DEVELOPMENT ONLY. No Phase 6 test data accessed; no test results claimed.**",
        "",
        "The supplied published paper resolves the primary-source specification gate. The paper-based Base is explicitly a re-implementation, with numerical assumptions in [BASE_FIDELITY_REVIEW.md](BASE_FIDELITY_REVIEW.md). All required validation fits and three-target Proposed gates must finish before the final test protocol can be adopted.",
        "",
        "## Parameter counts",
        "",
        "| Variant | Five-class | Two-output |",
        "|---|---:|---:|",
    ]
    for v, c in parameter_counts().items():
        lines.append(f"| {v} | {c['5']} | {c['2']} |")
    lines += [
        "",
        "M5 capacity was fixed by parameter arithmetic, not validation tuning. Base is DMV-MAT base (re-implemented from the paper), not unchanged released code. ECG input dimensions and the explicit assumptions in the fidelity review determine its parameter counts.",
        "",
        "## Completed PTB-XL fold-9 validation fits",
        "",
        "| Variant | Seed | Reused existing fit | Epoch | AUROC | AP | Runtime seconds |",
        "|---|---:|---|---:|---:|---:|---:|",
    ]
    for v in ("base", "flat", "xresnet", "M1", "M2", "M3", "M4", "M5"):
        for name, r in sorted(byvariant[v], key=lambda a: a[1]["recipe"]["seed"]):
            m = r["metrics"]["macro"]
            lines.append(
                f"| {v} | {r['recipe']['seed']} | {r['reused']} | {r['selected_epoch']} | {fmt(m['AUROC'])} | {fmt(m['AP'])} | {r['runtime_seconds']:.2f} |"
            )
        if not byvariant[v]:
            lines.append(f"| {v} | — | NOT_COMPLETED | — | — | — | — |")
    lines += [
        "",
        "### Five-class validation metrics and counts",
        "",
        "Each row is a mean of completed seed-specific metrics/counts, with the number of completed seeds explicit. Thresholds are fitted on fold 9 and these threshold-dependent validation metrics are in-sample threshold-selection descriptions. Fractions are means over fits, not pooled participants. Missing variants have no invented metrics.",
        "",
        "| Variant | Completed seeds | Class | N | TP | TN | FP | FN | "
        + " | ".join(METRICS)
        + " |",
        "|---|---:|---|---:|---:|---:|---:|---:|" + "|".join("---:" for _ in METRICS) + "|",
    ]
    for v in ("base", "flat", "xresnet", "M1", "M2", "M3", "M4", "M5"):
        if not byvariant[v]:
            continue
        for j, label in enumerate(("NORM", "MI", "STTC", "CD", "HYP")):
            r = avg([r["metrics"]["per_label"][j] for _, r in byvariant[v]])
            lines.append(
                "| "
                + " | ".join(
                    [
                        v,
                        str(len(byvariant[v])),
                        label,
                        str(r["N"]),
                        *[str(r[k]) for k in ("TP", "TN", "FP", "FN")],
                        *[fmt(r[k]) for k in METRICS],
                    ]
                )
                + " |"
            )
        r = avg([r["metrics"]["macro"] for _, r in byvariant[v]])
        lines.append(
            "| "
            + " | ".join(
                [
                    v,
                    str(len(byvariant[v])),
                    "macro",
                    "—",
                    "—",
                    "—",
                    "—",
                    "—",
                    *[fmt(r[k]) for k in METRICS],
                ]
            )
            + " |"
        )
    architecture = "M5" if decision.get("included") else "M4"
    lines += [
        "",
        "## Two-output source fold-9 diagnostics",
        "",
        "These use the restricted CD/STTC proxy endpoint, not the broad five-class task. Reused fits have zero new optimization runtime; authentication overhead is separate. The aligned paper loss has coefficient 1; M6 replaces it with target-free coefficient .1.",
        "",
        "| Architecture | Source seed | Recipe | Target domain | Reused | Epoch | CD AUROC | STTC AUROC | Macro AUROC | Macro AP | New-fit seconds |",
        "|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, r in sorted(sources.items()):
        q = r["recipe"]
        if q["outputs"] != 2:
            continue
        m = r["metrics"]
        lines.append(
            f"| {q['variant']} | {q['seed']} | {q['mode']} | {q['domain'] or 'none'} | {r['reused']} | {r['selected_epoch']} | {fmt(m['per_label'][0]['AUROC'])} | {fmt(m['per_label'][1]['AUROC'])} | {fmt(m['macro']['AUROC'])} | {fmt(m['macro']['AP'])} | {r['runtime_seconds']:.2f} |"
        )
    lines += [
        "",
        "## Pre-specified Proposed decisions",
        "",
        f"M5: **{decision['status']}**. Exactly three completed M4 and three M5 classification fits are required; two historical seeds do not substitute for three.",
    ]
    if "comparisons" in decision:
        lines += ["", "| Fold9 M5 − M4 | Paired 95% CI | Supported / 10000 |", "|---|---|---:|"]
        for k, v in decision["comparisons"].items():
            lines.append(f"| {k} | {v['interval']} | {v['valid']} |")
    targets = defaultdict(list)
    target_names = set()
    for p in sorted((RUN / "targets").glob("*.json")):
        if p.name.endswith(".started.json"):
            continue
        r = json.loads(p.read_text())
        if r["status"] != "COMPLETE":
            raise PermissionError("Target validation is incomplete")
        target_names.add(p.stem)
        q = r["recipe"]
        if sha(p.with_suffix(".npz")) != r["predictions_sha256"]:
            raise PermissionError("Target validation array differs")
        src = sources[q["source_name"]]["recipe"]
        key = (q["domain"], src["variant"], src["mode"], q["selection"], q["budget"])
        targets[key].append(r)
    lines += [
        "",
        "## Target validation (A and B only)",
        "",
        "Mean metrics over the completed seed×draw episodes; the full comparison needs nine. M6 is a replacement of source–target MMD by target-free source–source MMD, not an additive loss.",
        "",
        "| Dataset | Architecture | Pretraining | Transfer | Budget | Episodes | Split | Class | N | TP | TN | FP | FN | "
        + " | ".join(METRICS)
        + " |",
        "|---|---|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|"
        + "|".join("---:" for _ in METRICS)
        + "|",
    ]
    for key, values in sorted(targets.items()):
        for role in ("A", "B"):
            for j, label in enumerate(("CD", "STTC")):
                r = avg([v["metrics"][role]["per_label"][j] for v in values])
                lines.append(
                    "| "
                    + " | ".join(
                        [
                            *map(str, key),
                            str(len(values)),
                            role,
                            label,
                            str(r["N"]),
                            *[str(r[k]) for k in ("TP", "TN", "FP", "FN")],
                            *[fmt(r[k]) for k in METRICS],
                        ]
                    )
                    + " |"
                )
            m = avg([v["metrics"][role]["macro"] for v in values])
            lines.append(
                "| "
                + " | ".join(
                    [
                        *map(str, key),
                        str(len(values)),
                        role,
                        "macro",
                        "—",
                        "—",
                        "—",
                        "—",
                        "—",
                        *[fmt(m[k]) for k in METRICS],
                    ]
                )
                + " |"
            )
    evidence = {}
    if decision["status"] != "UNRESOLVED":
        for domain in ("CPSC", "Georgia", "Chapman-Ningbo"):
            a = targets.get((domain, architecture, "aligned", "full", 128), [])
            b = targets.get((domain, architecture, "placebo", "full", 128), [])
            if len(a) == len(b) == 9:
                for role in ("A", "B"):
                    evidence[domain, role] = (
                        avg([r["metrics"][role]["macro"] for r in b])["AP"]
                        - avg([r["metrics"][role]["macro"] for r in a])["AP"]
                    )
    m6 = decide_m6(evidence)
    lines += [
        "",
        f"**M6: replace source–target MMD with target-free MMD regulariser — {m6['status']}**.",
        "",
        "| Dataset / split | M6 − aligned-source macro AP |",
        "|---|---:|",
    ]
    for key, v in sorted(evidence.items()):
        lines.append(f"| {key[0]} / {key[1]} | {fmt(v)} |")
    proposed = (
        "UNRESOLVED until all architecture and three-target gates are complete"
        if decision["status"] == "UNRESOLVED" or m6["status"] == "UNRESOLVED"
        else architecture
        + " + full FT; "
        + (
            "target-free placebo MMD lambda 0.1"
            if m6["included"]
            else "source–target MMD coefficient 1 (paper Eq. 4)"
        )
    )
    recovered = [v for rows in targets.values() for v in rows if "metadata_recovery" in v]
    if recovered:
        recovery_path = RUN / "reporting_recovery_v1/RECOVERY_COMPLETE.json"
        if not recovery_path.exists():
            raise PermissionError("Metadata recovery has no completed evidence manifest")
        recovery = json.loads(recovery_path.read_text())
        if (
            recovery["reports_reconstructed"] != len(recovered)
            or not recovery["original_failure_unchanged"]
        ):
            raise PermissionError("Reporting recovery evidence differs")
        lines += [
            "",
            "## Reporting failure and metadata-only recovery",
            "",
            f"The original target grid stopped at report serialization: identical `source_seed` / `draw_seed` / `budget` fields were passed twice to `dict()`. All 576 A/B prediction files had been written before shutdown; 252 reports existed and {len(recovered)} were missing. The original failure and source snapshot remain unchanged. A separately recorded recovery added only the missing reports and recomputed fixed validation summaries from the same stored arrays. Every original prediction hash and existing report hash was checked unchanged; no fit or inference was rerun.",
            "",
            "For the 324 affected fits, final state hashes, loss traces and per-fit runtimes were not persisted. They remain explicitly unavailable; file timestamps or inferred values do not replace them. Prediction hashes for this subset were first sealed during reporting recovery, not at the original failed report write. This provenance limitation requires author review. Source training and target fitting/prediction code were checked AST-equivalent through the prediction/hash check; the patch changes report-field serialization only. Before any future test access, every fit still must reproduce its original A AND B arrays bitwise. Available state/history hashes are additionally compared; missing target traces cannot be claimed to have been reproduced.",
            "",
            "Recovery implementation and regression coverage are in `recover_reporting.py`, `serialization.py` and `tests/phase6/test_reporting_recovery.py`. The private evidence manifest and old failed-operation artifacts stay gitignored. No test data was accessed during recovery.",
        ]
    complete = False
    if decision["status"] != "UNRESOLVED" and m6["status"] != "UNRESOLVED":
        from .paper_pipeline import jobs, target_specs
        from .paper_training import source_name
        from .pipeline import source_jobs

        expected_sources = {
            f"{v}_{n}_{s}_{mode}" + ("_domain_" + domain if domain else "")
            for v, n, s, mode, domain in source_jobs("classification")
        }
        expected_sources |= {source_name(*args) for _, args in jobs("classification")}
        for kind, args in jobs("transfer-sources"):
            if kind == "paper":
                expected_sources.add(source_name(*args))
            else:
                v, n, s, mode, domain = args
                expected_sources.add(
                    f"{v}_{n}_{s}_{mode}" + ("_domain_" + domain if domain else "")
                )
        if set(sources) == expected_sources:
            specs = target_specs(sources, decision)
            expected_targets = {
                f"{name}__{domain}_d{d}_b{budget}_{policy}"
                for name, domain, s, d, budget, policy in specs
            }
            complete = target_names == expected_targets and manifest_complete()
    lines += [
        "",
        f"Completed source reports: **{len(sources)}**; completed validation target fits: **{len(target_names)}**. Full finite roster complete: **{complete}**.",
        "",
        f"Recorded new-source optimization seconds (sum across workers, not elapsed wall time): **{sum(r['runtime_seconds'] for r in sources.values()):.2f}**. Reused historical fits are not new training experiments.",
    ]
    lines += [
        "",
        "**Final Proposed definition: " + proposed + ".**",
        "",
        "## Chapman–Ningbo isolation",
    ]
    manifest = CHAPMAN / "MANIFEST.json"
    if manifest.exists():
        r = json.loads(manifest.read_text())["summary"]
        lines += [
            "",
            f"Pool **{r['pool']['records']}**, survey **{r['survey_records']}**, A **{r['A']['records']}**, B **{r['B']['records']}**, locked test **{r['test_records']}**. Test prevalence: **NOT_ACCESSED**. A/B, validation/draw, pool/test, survey/test and known-group overlaps: **0**. Builder runtime: {r['runtime_seconds']:.2f}s.",
            "",
            f"Pool CD/STTC positives: {r['pool']['positive']}; A: {r['A']['positive']}; B: {r['B']['positive']}. Only pool labels were decoded after label-blind assignment.",
        ]
    else:
        lines += ["", "Bundle build incomplete; no invented split counts."]
    lines += [
        "",
        "## Remaining blockers and preservation",
        "",
        "- The paper specification has been reviewed. Missing upstream implementations are re-implemented from Fig. 2, Eqs. (1)–(9) and Algorithm 1; every necessary ECG/multilabel/numerical choice is explicit. Re-implementation is not a claim of unchanged released code or exact EEG numerical reproduction.",
        "- An absent/computing fit is NOT_COMPLETED, not a zero result. Do not commit a final test protocol with an unresolved Proposed definition.",
        "- No test data or previous test metrics, predictions or labels were loaded. No earlier scientific source/result file was changed. No commit, push or merge was performed. Individual data, checkpoints and validation arrays remain gitignored.",
    ]
    (folder / "PHASE6_VALIDATION_RESULTS.md").write_text("\n".join(lines) + "\n")
    counts = parameter_counts()
    protocol = [
        "# Phase 6 — final comparison protocol (NOT READY FOR ADOPTION)",
        "",
        "**DRAFT / NO TEST EXECUTION.** This document must not be treated as a finalized preregistration until validation is complete, the final Proposed definition is fixed, and the author commits the exact completed protocol and explicitly authorizes continuation. The supplied paper was inspected; implementation assumptions are recorded in BASE_FIDELITY_REVIEW.md.",
        "",
        "## Proposed and validation binding",
        "",
        "Current Proposed: **"
        + proposed
        + "**. Evidence: [validation report](PHASE6_VALIDATION_RESULTS.md); fixed choices: [validation plan](PHASE6_VALIDATION_PLAN.md).",
        "",
        "M6 exact label: **M6: replace source–target MMD with target-free MMD regulariser** (lambda 0.1, Phase 4C recipe). The inherited paper-based aligned loss uses coefficient 1; M6 removes it and uses source–source coefficient .1. No additive target-alignment term remains in that row. The baseline is named **DMV-MAT base (re-implemented from the paper)**, not unchanged released code. See [BASE_FIDELITY_REVIEW.md](BASE_FIDELITY_REVIEW.md) for equations, scope and unspecified details.",
        "",
        "## Model dimensions",
        "",
        "| Variant | Five-class parameters | Two-output parameters |",
        "|---|---:|---:|",
    ]
    protocol += [f"| {v} | {r['5']} | {r['2']} |" for v, r in counts.items()]
    protocol += [
        "",
        "Flat CNN five-class: 206,117; XResNet101: 1,872,261. Existing matching fits are reused, not retrained. Five-class ablations use 101/202/303; transfer uses 15101/15102/15103 × 16101/16102/16103. All specified budgets and source-only normalization are retained. Detailed optimization settings and necessary ECG/multilabel assumptions are in the validation plan and implementation; source–target and target-free losses must never be conflated.",
        "",
        "## Datasets and thresholds",
        "",
        "PTB-XL folds 1–8 train, 9 validation, 10 locked test. Five diagnostic superclasses: NORM, MI, STTC, CD, HYP; independent fold-9 F1 thresholds (.05–.95/.01; ties nearest .5 then smaller). Transfer endpoints are the narrower frozen V2 CD/STTC annotation proxies; fixed threshold .5. CPSC and Georgia retain their existing bundles, draws and A/B. Chapman uses label-blind seed79101 allocation, the entire original survey to the pool, canonical known duplicate groups together, seed79102 A/B allocation and nested draws; no test prevalence before scoring. Exact counts are in the validation report.",
        "",
        "## Historical test exposure",
        "",
        "PTB-XL fold 10 has been scored once; CPSC twice (Experiment4 and Phase4C); Georgia once (Phase5). These reused test cohorts are not pristine external validation. Chapman’s locked test half is new for predictive scoring; historical data/duplicate/header audits had seen annotations, so “never historically decoded” is not claimed. No Phase6 test data is opened during development. The author must acknowledge that prior results may have influenced this research direction.",
        "",
        "## Fixed table layouts and evaluation roles",
        "",
        "| Table | Dataset/task | Rows | Columns |",
        "|---|---|---|---|",
        "| 1 | PTB-XL fold10, five classes | Flat CNN; XResNet101; verified Base; report Five-view; final Proposed, each class and fitted seed | model, seed, class, threshold, TP, TN, FP, FN, N |",
        "| 2 | PTB-XL fold10 | same models; per class and macro, means over declared seeds | AUROC, AP, accuracy, precision, recall, specificity, F1, balanced accuracy, NPV |",
        "| 3a | PTB-XL fold9 VALIDATION | Base, +M1, +M1–M2, +M1–M3, +M1–M4, +M1–M5; classes | TP, TN, FP, FN, N; clearly marked means |",
        "| 3b | CPSC 128 labels A/B VALIDATION | Base/MAT; M1–M4/MAT; +M7; +M5; M6 replacement; CD/STTC | TP, TN, FP, FN, N; nine-episode means and per episode |",
        "| 4a/4b | matching 3a/3b tasks | same ablations, per label and macro | complete Table2 metric set |",
        "| 5 | CPSC, Georgia, Chapman at128 | verified Base, Flat CNN, report Five-view, final Proposed; CD/STTC | TP, TN, FP, FN, N; nine-episode means and per episode |",
        "| 6 | matching Table5 | same models, each dataset, per label and macro | complete Table2 metric set; 64/256 descriptive |",
        "",
        "Tables 3a/4a use fold9 and Tables 3b/4b use CPSC A/B, as requested in Part B; they do not authorize an additional all-ablation test evaluation. Tables 1/2 and 5/6 remain locked until commitment and explicit continuation. Counts sum to each observed N per class; unknown labels are never negatives. Fractional counts are means over fits, never fractional people or summed overlapping cohorts. Undefined denominators remain N/A.",
        "",
        "## Primary contrasts and bootstrap",
        "",
        "Eight prespecified comparisons: Proposed minus Five-view and minus verified Base, macro AP at128 labels on each of CPSC/Georgia/Chapman, and macro AUROC on PTB-XL. Report paired percentile95% CIs, 10000 replicates, shared patient/known-duplicate-group resamples within dataset across all models, labels, seeds and draws. Equally average per-fit metrics, never average probabilities or pool duplicated participants. Fixed seed80211. At least9500 finite replicates; unsupported counts reported, no redrawing/imputation. Also report Bonferroni99.375% intervals for the eight-primary family; familywise benefit requires the adjusted lower bound >0. Conditional fitted-seed analysis, not an estimate of unlimited-source training randomness. Patient linkage is unknown for target cohorts; preserve historical canonical record groups. AP/AUROC CIs are computed without threshold tuning. Other metrics, 64/256 and nonprimary ablations are descriptive.",
        "",
        "## Authentication and single evaluation",
        "",
        "Before test signals, verify committed protocol/code/source/data/threshold/draw hashes, including the reviewed serialization-only compatibility evidence. Reconstruct every target fit with the recorded unchanged numerical recipe and require BITWISE validation A and B predictions and source bindings; compare original state/history hashes additionally wherever they exist. The reporting failure lost target state/loss traces for 324 fits; their validation arrays remain available, but missing traces must never be claimed as authenticated. Record replay-state hashes before test access and stop on any A/B mismatch. Source classification states likewise reproduce their frozen fold9 scores. Load only test signals, generate all finite-roster predictions, save/hash the complete manifest including all aliases and row/group order before test labels are read. Only then consume one scoring operation, validate frozen label mapping/observation gates and execute exactly these tables/contrasts. No reruns, tuning, source substitutions, threshold selection or analysis changes after outcomes. Preserve every failure. A partial prediction roster cannot unlock labels. Private arrays, source states, checkpoints and operational bindings stay gitignored. This development package provides no test-execution entry point.",
        "",
        "**STOP: NOT READY FOR PROTOCOL COMMITMENT OR TEST ACCESS until all remaining evidence gates above are completed.**",
    ]
    if complete:
        protocol[0] = "# Phase 6 — final comparison protocol (READY FOR AUTHOR COMMITMENT)"
        protocol[2] = (
            "**VALIDATION COMPLETE / NO TEST EXECUTION.** All finite-roster validation jobs and Proposed gates are complete. The author must review and commit this exact protocol, then explicitly authorize continuation. This document does not itself authorize test access."
        )
        protocol[-1] = (
            "**STOP: ready for author review and commitment. No test access until explicit continuation after commitment.**"
        )
    (folder / "PHASE6_PROTOCOL.md").write_text("\n".join(protocol) + "\n")
    print(
        "PHASE6_VALIDATION_REPORT_UPDATED",
        len(sources),
        "sources",
        sum(map(len, targets.values())),
        "targets",
        flush=True,
    )
    return complete


def manifest_complete():
    path = CHAPMAN / "MANIFEST.json"
    return path.exists() and json.loads(path.read_text())["summary"]["test_records"] == 18026
