"""One exploratory aggregate report; saved validation inputs/predictions only."""

import json
import subprocess
import time

import numpy as np

from dmvmat_ecg.phase4.safety import new_json, sha
from dmvmat_ecg.phase9.report import export

from .inputs import DOCS, ROOT, RUN, SEEDS, Scope, authenticate
from .quality import LEADS, horizon_groups, interpretation, record_features
from .statistics import adjusted_effect, concordance, interval, prevalence


def markdown(rows, columns):
    def text(v):
        if isinstance(v, (float, np.floating)):
            return f"{v:.6f}" if np.isfinite(v) else "N/A"
        return str(v)

    lines = ["| " + " | ".join(columns) + " |", "|" + "|".join("---" for _ in columns) + "|"]
    return "\n".join(
        lines + ["| " + " | ".join(text(r.get(k, "N/A")) for k in columns) + " |" for r in rows]
    )


def main():
    scope = Scope()
    scope.install()
    if (RUN / "STARTED.json").exists():
        raise RuntimeError("Previous operation preserved; no silent recomputation")
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if commit != "1f3101eabd6ab4246f16ba2af2790abd27d2265b":
        raise PermissionError("Unexpected base commit")
    pub = json.loads((DOCS / "SOURCE_AND_AGGREGATE_HASHES.json").read_text())
    for name, expected in pub["files"].items():
        if sha(ROOT / name) != expected:
            raise PermissionError("Earlier public evidence changed")
    start = time.monotonic()
    new_json(
        RUN / "STARTED.json",
        dict(
            plan_sha256=sha(DOCS / "PHASE9F_ANALYSIS_PLAN.md"),
            bootstrap_seed=99102,
            replicates=1000,
            base_commit=commit,
            code_sha256={
                str(p.relative_to(ROOT)): sha(p)
                for p in sorted((ROOT / "src/dmvmat_ecg/phase9f").glob("*.py"))
            },
        ),
    )
    rows, risk, wave, normal_case = authenticate(scope)
    collected = []
    for i, row in enumerate(rows):
        collected.append(record_features(np.array(wave[row["index"]], copy=True)))
        if (i + 1) % 1000 == 0:
            print("PHASE9F_FLAT_SCAN", i + 1, "/", len(rows), flush=True)
    features = {k: np.stack([r[k] for r in collected]) for k in collected[0]}
    path = RUN / "QUALITY_FEATURES.npz"
    with path.open("xb") as f:
        np.savez_compressed(f, **features)
    n = len(rows)
    event, duration, age, sex = [
        np.array([r[k] for r in rows]) for k in ("event", "time", "age", "sex")
    ]
    event = event.astype(bool)
    died, alive, unknown = horizon_groups(event, duration)
    weights = (
        np.random.default_rng(99102).multinomial(n, np.full(n, 1 / n), size=1000).astype(float)
    )
    flags = {
        "any_lead_flat": features["flagged"].any(1),
        "at_least_3_leads_flat": features["flagged"].sum(1) >= 3,
    }
    output = []
    for name, group in (
        ("all", np.ones(n, bool)),
        ("died_by_3y", died),
        ("alive_at_3y", alive),
        ("censored_before_3y", unknown),
    ):
        output.append(
            dict(
                section="sample_accounting",
                subset=name,
                N=int(group.sum()),
                events_n=int((event & group).sum()),
            )
        )
    output.append(
        dict(
            section="sample_accounting",
            subset="finite_age_sex",
            N=int((np.isfinite(age) & np.isfinite(sex)).sum()),
        )
    )
    for name, flag in flags.items():
        output.append(
            dict(
                section="quality_summary",
                flag=name,
                subset="all",
                N=n,
                flagged_n=int(flag.sum()),
                value=float(flag.mean()),
                unit="proportion",
            )
        )
    for label, value in (
        ("start_edge", features["start"].any(1)),
        ("end_edge", features["end"].any(1)),
        ("any_edge", (features["start"] | features["end"]).any(1)),
        ("any_internal", features["internal"].any(1)),
        (
            "edge_and_internal",
            (features["start"] | features["end"]).any(1) & features["internal"].any(1),
        ),
    ):
        output.append(
            dict(
                section="quality_summary",
                flag="any_lead_flat",
                subset=label,
                N=n,
                flagged_n=int(value.sum()),
                value=float(value.mean()),
                unit="proportion",
            )
        )
    longest = features["longest"].max(1) / 100
    for label, value in (
        ("mean", longest.mean()),
        ("median", np.median(longest)),
        ("maximum", longest.max()),
    ):
        output.append(
            dict(section="longest_flat_run", subset=label, N=n, value=float(value), unit="seconds")
        )
    prevalences, association = {}, []
    for name, flag in flags.items():
        detail = []
        boot = []
        for label, group in (("died_by_3y", died), ("alive_at_3y", alive)):
            values, b = prevalence(flag, group, weights)
            detail.append(values)
            boot.append(b)
            output.append(
                dict(section="prevalence", flag=name, subset=label, unit="proportion", **values)
            )
        prevalences[name] = detail
        output.append(
            dict(
                section="death_minus_alive_prevalence",
                flag=name,
                value=detail[0]["value"] - detail[1]["value"],
                unit="proportion_difference",
                detail=f"deaths_N={int(died.sum())};alive_N={int(alive.sum())}",
                **interval(boot[0] - boot[1]),
            )
        )
        point, b, complete_n = adjusted_effect(flag, age, sex, risk, weights)
        for j, seed in enumerate(SEEDS):
            values = dict(
                section="adjusted_logrisk_association",
                flag=name,
                seed=seed,
                N=complete_n,
                value=float(point[j]),
                unit="logrisk_difference",
                **interval(b[:, j]),
            )
            output.append(values)
            association.append(values)
        values = dict(
            section="adjusted_logrisk_association",
            flag=name,
            seed="mean over seeds",
            N=complete_n,
            value=float(point.mean()),
            unit="logrisk_difference",
            **interval(b.mean(1)),
        )
        output.append(values)
        association.append(values)
    print("PHASE9F_PREVALENCE_AND_OLS_COMPLETE", flush=True)
    keep = ~flags["any_lead_flat"]
    all_point, all_boot = concordance(event, duration, risk, weights)
    keep_point, keep_boot = concordance(
        event[keep], duration[keep], risk[:, keep], weights[:, keep]
    )
    summary = []
    for j, seed in enumerate((*SEEDS, "mean over seeds")):
        ap = float(all_point[j]) if j < 3 else float(all_point.mean())
        kp = float(keep_point[j]) if j < 3 else float(keep_point.mean())
        ab = all_boot[:, j] if j < 3 else all_boot.mean(1)
        kb = keep_boot[:, j] if j < 3 else keep_boot.mean(1)
        for subset, point, b, count, events in (
            ("all", ap, ab, n, int(event.sum())),
            ("excluding_any_lead_flag", kp, kb, int(keep.sum()), int(event[keep].sum())),
            ("excluding_minus_all", kp - ap, kb - ab, int(keep.sum()), int(event[keep].sum())),
        ):
            output.append(
                dict(
                    section="descriptive_concordance",
                    subset=subset,
                    seed=seed,
                    N=count,
                    events_n=events,
                    value=point,
                    unit="Harrell_C" if subset != "excluding_minus_all" else "C_difference",
                    **interval(b),
                )
            )
        summary.append(
            dict(seed=seed, all_C=ap, excluding_C=kp, difference=kp - ap, **interval(kb - ab))
        )
    case_leads = []
    for j, label in enumerate(LEADS):
        d = {k: features[k][normal_case, j].item() for k in features}
        output.append(
            dict(
                section="fixed_9e_normal_ECG_case",
                subset=label,
                N=1,
                flagged_n=int(d["flagged"]),
                value=d["longest"] / 100,
                unit="longest_seconds",
                detail=f"start_edge={d['start']};end_edge={d['end']};internal={d['internal']};qualifying_runs={d['runs']}",
            )
        )
        case_leads.append(
            dict(
                lead=label,
                flagged=d["flagged"],
                longest_seconds=d["longest"] / 100,
                start_edge=d["start"],
                end_edge=d["end"],
                internal=d["internal"],
            )
        )
    beta = next(
        r["value"]
        for r in association
        if r["flag"] == "any_lead_flat" and r["seed"] == "mean over seeds"
    )
    primary = prevalences["any_lead_flat"]
    verdict = interpretation(beta, primary[0]["value"], primary[1]["value"])
    output.append(dict(section="predeclared_interpretation", flag="any_lead_flat", detail=verdict))
    export("T12_recording_quality_shortcut", output)
    note = [
        "## Phase 9f — recording-quality shortcut check",
        "",
        "**Exploratory, specified after Phase 9/9b/9c/9e results; validation only.**",
        "",
        "[Detection and interpretation rules](PHASE9F_ANALYSIS_PLAN.md) were written before computing this check. The exact source-normalised float32 wave input was scanned for maximal runs of exactly equal samples, including zeros: at least50 samples at100Hz, no epsilon or signal manipulation. Each qualifying lead is counted once. Edge and internal run flags may coexist; constant nonzero padding after standardisation is detected too. Longest runs are measured by sample occupancy (50samples=0.5s;49 equal-value transitions). Flags do not establish a physical cause.",
        "",
        f"The fixed sample contains **{n:,}** unique validation patients: all1,326 deaths over follow-up plus4,000 sampled survivors. Known3-year comparisons include **{int(died.sum()):,} deaths by3years** and **{int(alive.sum()):,} alive at3years**; **{int(unknown.sum()):,} early-censored patients** are excluded only from these horizon comparisons. Later deaths belong to the alive-at3years group. Prevalences describe this death-enriched sample, not population prevalence. Regression and survival C retain the full eligible sample.",
        "",
        "CIs are pointwise percentile intervals from1,000 shared patient-bootstrap resamples, seed99102, conditional on the three saved E2 P-patient models (101/202/303). No source-seed resampling, model loading, inference, attribution, neural training or test access. OLS below is only the explicitly requested descriptive association, not a new prediction model.",
        "",
        "### Flat-run prevalence by known3-year outcome",
        "",
        markdown(
            [r for r in output if r["section"] == "prevalence"],
            ["flag", "subset", "N", "flagged_n", "value", "CI95_low", "CI95_high"],
        ),
        "",
        "Values and CIs are proportions. Death-minus-alive differences, edge/internal breakdowns and longest-run summaries are also in T12.",
        "",
        "### Age/sex-adjusted association with saved log-risk",
        "",
        "OLS includes an intercept, flag, centred age in decades and sex. The flag coefficient is an unstandardised log-risk difference. The mean coefficient equals the fit to mean-seed log-risk; bootstrap CIs refit only this fixed descriptive equation. No mortality model was refit.",
        "",
        markdown(association, ["flag", "seed", "N", "value", "CI95_low", "CI95_high"]),
        "",
        "### Apparent concordance, all versus excluding the primary flag",
        "",
        markdown(summary, ["seed", "all_C", "excluding_C", "difference", "CI95_low", "CI95_high"]),
        "",
        f"All-record N={n:,}; retained N={int(keep.sum()):,}, with{int(event[keep].sum()):,} observed deaths over follow-up. This changes the evaluation population. A change in C is not evidence that filtering improves a trained model, an independent comparison or clinical validation.",
        "",
        "### Existing9e normal-ECG illustrative case",
        "",
        markdown(
            case_leads, ["lead", "flagged", "longest_seconds", "start_edge", "end_edge", "internal"]
        ),
        "",
        "This is the same fixed case, without reselection or a published record/patient identifier. Longest durations include repeated-value/zero runs shorter than the flag threshold. Start/end/internal columns refer only to qualifying runs.",
        "",
        "### Predeclared interpretation",
        "",
        f"**{verdict}.** The primary any-lead flag has adjusted mean coefficient **{beta:.6f} log-risk**, versus the fixed >0.1 boundary; its prevalence is **{primary[0]['value']:.6f} among deaths** and **{primary[1]['value']:.6f} among those alive at3years**. The requested rule uses these point estimates; CIs quantify uncertainty but do not change the fixed rule. The three-lead flag is secondary and cannot substitute for the primary flag.",
        "",
        "A null or negative result does not prove the absence of shortcuts. Exact flats may reflect acquisition length/padding, clipping, quantisation or true constant signal segments. These observational, validation-only associations are not causal and do not separate those mechanisms. Existing method-bias and death-enriched sampling limitations remain.",
        "",
        "Full aggregate outputs: [T12 CSV](tables/T12_recording_quality_shortcut.csv) · [T12 LaTeX](tables_latex/T12_recording_quality_shortcut.tex). Per-record/per-lead arrays, outcome/covariate values, IDs and working files remain gitignored.",
        "",
    ]
    for i, line in enumerate(note):
        for a, b in (
            ("at least50", "at least 50"),
            ("at100Hz", "at 100 Hz"),
            ("50samples=0.5s;49", "50 samples = 0.5 s; 49"),
            ("all1,326", "all 1,326"),
            ("plus4,000", "plus 4,000"),
            ("Known3-year", "Known 3-year"),
            ("by3years", "by 3 years"),
            ("at3years", "at 3 years"),
            ("from1,000", "from 1,000"),
            ("seed99102", "seed 99102"),
            ("with", "with"),
            ("Existing9e", "Existing 9e"),
        ):
            line = line.replace(a, b)
        note[i] = line
    report = DOCS / "XAI_RESULTS.md"
    if "## Phase 9f — recording-quality shortcut check" in report.read_text():
        raise RuntimeError("Existing report preserved; no duplicate analysis")
    report.write_text(report.read_text().rstrip() + "\n\n" + "\n".join(note))
    new_json(
        RUN / "COMPLETE.json",
        dict(
            rows=len(output),
            verdict=verdict,
            N=n,
            primary_flagged=int(flags["any_lead_flat"].sum()),
            three_leads_flagged=int(flags["at_least_3_leads_flat"].sum()),
            known_deaths=int(died.sum()),
            known_alive=int(alive.sum()),
            early_censored=int(unknown.sum()),
            normal_case_flat_leads=[r["lead"] for r in case_leads if r["flagged"]],
            quality_features_sha256=sha(path),
            output_csv_sha256=sha(DOCS / "tables/T12_recording_quality_shortcut.csv"),
            no_test_access=True,
            no_model_forward=True,
            runtime_seconds=time.monotonic() - start,
            protected_input_opens=sorted(scope.access),
        ),
    )
    print(
        "PHASE9F_COMPLETE",
        verdict,
        "rows",
        len(output),
        "seconds",
        round(time.monotonic() - start, 2),
        flush=True,
    )


if __name__ == "__main__":
    main()
