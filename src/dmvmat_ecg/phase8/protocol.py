"""Write the mortality test protocol only after all fixed development results exist."""

import json

from dmvmat_ecg.phase4.safety import new_json, sha

from .models import CONDITIONS
from .safety import DOCS, RUN, SEEDS


def generate():
    complete = json.loads((RUN / "PART_A_REPORT_COMPLETE.json").read_text())
    decision = json.loads((RUN / "ENCODER_DECISION.json").read_text())
    if complete["fits"] != 18 or decision["status"] != "COMPLETE":
        raise PermissionError("Incomplete fixed development roster or unresolved gate")
    selected = decision["selected"]
    bench = json.loads((RUN / "COMPUTE_BENCHMARK.json").read_text())
    data = json.loads((RUN / "FEATURES_READY.json").read_text())
    roster = [
        dict(model=name, seed=seed)
        for name in (
            "B0",
            f"M4 E1 {selected}",
            "M4 E2 scratch",
            "M4 E2 P-patient",
            f"flat E2 {selected}",
        )
        for seed in SEEDS
    ]
    fits = [
        json.loads((RUN / "fits" / f"{a}_{m}_{i}_{s}.json").read_text())
        for a, m, i in CONDITIONS
        for s in SEEDS
    ]
    needed = [
        r
        for r in fits
        if any(
            v["model"]
            == f"{r['recipe']['architecture']} {r['recipe']['mode']} {r['recipe']['initialization']}"
            and v["seed"] == r["recipe"]["seed"]
            for v in roster
        )
    ]
    replay_seconds = sum(r["runtime_seconds"] for r in needed)
    text = f"""# Phase 8 — fixed mortality confirmatory protocol (author commit required)

## Scope and exposure

PartA used development patients only. PartB is blocked until the author commits
this protocol/code/hash set and replies exactly `CONTINUE <40-character hash>`.
No automatic continuation, commit, push or merge. CODE test patients were scored
in Phase7 for CD, a different outcome; mortality follow-up has never been read.
The cohort is previously exposed for diagnosis, not mortality-pristine research.
The P-patient SSL encoder saw some development-validation patients' unlabelled
ECGs; this is disclosed and is not independent external validation.

## Cohort, physical rules and first exam

Unchanged Phase7 seed97101 patient allocation. One exam per patient: the unique
publisher mortality-bearing first-exam row. Death is event, timey is years.
Missing either outcome, no identifiable first exam, missing age/sex, or physical
ineligibility excludes the patient with a reported reason; no later replacement.
Malformed nonmissing outcomes or multiple mortality-bearing rows fail closed.
Zero-time records are retained. Test mortality exclusions and N are unknown now.
Development split: label-blind seed98101,80/20 before exclusions. Same .512 mV,
100Hz, first10seconds and short/invalid/flat rules as Phase7. Source-only ECG
normalization, training-only age normalization. No change to locked partitions.

The CSV lacks exam dates. Before any test mortality read, generate predictions
for ALL physically eligible originally assigned test exams from signals and age/
sex only. Seal the complete exam/patient row-order manifest first. Only afterward
read test death/timey once, identify the first mortality-bearing row, apply the
identical fixed exclusions and retain that one prediction per eligible patient.
Later exams never replace excluded first exams. This coverage is necessary to
avoid outcome-availability access before the prediction seal; it does not expand
the scored cohort. No diagnosis or normal_ecg enters any primary model.

## Fixed models and initialization gate

B0: Cox age+sex, deterministic full-riskset Breslow likelihood. Three seed aliases
refer to one fit, not three independent baseline estimates.
E1: Five-view(M4)64-dimensional fusion representation + scalar bias-free Cox head.
E2: same, with standardized age and sex concatenated into the Cox head. Flat E2
uses the capacity-control encoder, same covariates and scalar Cox head.
Both scratch and raw Phase7 P-patient SSL encoders were fitted for validation.
No diagnostic labels/checkpoint initialization is substituted for raw SSL.
Each architecture reuses one fixed Phase7 P-patient SSL run; the three prognosis
seeds measure downstream fitting variability, not independent SSL-seed variance.

Chosen initialization: **{selected}**. Mean validation E2 Harrell C:
{json.dumps(decision["values"], sort_keys=True)}. Higher wins, exact ties scratch.
Both E2 initializations stay in the test roster regardless. E1 and Flat use the
chosen initialization, fixed now. Test roster: five models × three seed references
=15;12 neural fits plus the3 deterministic B0 aliases. Seed order101/202/303.

The publisher predicted-age minus age Cox comparator is separate descriptive
only: **externally trained; may overlap these patients**. Freeze its fitted
coefficient and validation threshold; no refitting or primary use at test.
It is an additional deterministic descriptive prediction reference, not one of
the five primary roster models. normal_ecg is read only after prediction sealing,
only for descriptive normal/abnormal subgroups (unknown status retained separately).
The separate age-gap prediction uses nn_predicted_age and age as descriptive
covariates before the seal, never as neural/B0 inputs or as outcome information.

## Frozen fitting recipe and authentication

AdamW lr3e-4, weight_decay.01, betas(.9,.99),eps1e-8, constant rate; batch512,
max30epochs, validation Harrell-C early stopping patience5, improvement>1e-12,
earliest ties. Breslow tied minibatch Cox partial likelihood is an approximation
to full-cohort risk sets; skip event-free batches before forward/BN/optimizer.
All encoder/fusion parameters trainable. No augmentation/MMD or method search.
Resource decision before fitting: common TRAIN cap{bench["training_cap"]},
label-blind seed98102; validation unchanged. See COMPUTE_PLAN.md.

Before any test prediction, replay EVERY neural roster fit deterministically from
its original initialization, same subset, epoch orders, seeds, early stopping and
CPU thread count. Require BITWISE validation log-hazard and3year-risk predictions,
selected epoch, selected parameter state and loss/C-index history values. Runtime
columns are excluded from history equality. Recompute B0 and the separate age-gap
coefficient and predictions bitwise. Any mismatch STOP; preserve all evidence.
No test data before authentication. Replay is not tuning or a new model choice.
Existing selected checkpoints can be loaded only after authentication; no new
hyperparameters, no source/SSL retraining, no changed fitting recipe.

Recorded replay compute: {replay_seconds / 3600:.3f} summed single-fit hours for the
12 selected neural fits; about {replay_seconds / 7200:.3f} wall hours with two workers,
plus baseline/inference/I/O. These estimates use measured development runtimes.

## Metrics and fixed thresholds

Primary Harrell C: larger log-hazard = greater risk, risk ties1e-8, tied risks.5;
event/event time ties not comparable; event/censor time ties comparable.
Uno C tau={data["horizons"]["tau"]}years (development-fixed positive training censor
support). IPCW cumulative/dynamic AUROC at1/3years, IBS on the fixed101-point
0..tau grid,3year IPCW logistic calibration slope with free intercept (ideal1).
Training-only reverse KM censor model. Unsupported metrics become N/A; do not
extend censoring support or change horizons after test outcomes. Cox Breslow
baseline estimated on fixed training outcomes; risk(t)=1-exp(-H0(t)*exp(eta)).
No recalibration using validation/test outcomes.

Three-year mortality: event<=3 positive; event>3 or censor>=3 negative; censor<3
excluded/count reported. Validation Youden per fit, ties highest finite threshold,
frozen for all test/subgroups. Report TP,TN,FP,FN,N,accuracy,precision,sensitivity,
specificity,F1,balanced accuracy,NPV,ordinary horizon AUROC/AP. Horizon AUROC/AP
are distinct from censor-aware time-dependent AUROC. Undefined denominators N/A.
Every count row sums to N. Fractional counts are means over fits, not one matrix.
KM risk tertiles use frozen validation cutpoints of mean-seed3year risk per model;
plots are descriptive, censoring-aware, with no survival-stratum hypothesis test.

## Four primary contrasts

P1 E2({selected})−B0, Harrell C: ECG value beyond age+sex.
P2 E1({selected})−B0, Harrell C: ECG alone versus age+sex.
P3 E2 P-patient−E2 scratch, Harrell C: pretraining.
P4 E2 Five-view−Flat E2, both {selected}, Harrell C: architecture.

Mean seed-wise C-index differences, not a pooled score vector. Paired patient
bootstrap10000replicates seed98211, same patient multiplicities for all arms and
seed references. Report pointwise95% and Bonferroni98.75% intervals for four
contrasts. Confirmatory success requires the adjusted lower bound>0;95% alone is
pointwise support only. Fewer than9500 valid replicates means unresolved. Do not
redraw invalid replicates. No best test threshold or subgroup selection.
Report descriptive95% patient-bootstrap intervals for mean C-index/3year AUROC.

## Output contract (validation and test kept distinct)

RESULTS1 Table1:3year TP/TN/FP/FN/N per model and seed, censoring exclusions.
Table2:all survival/horizon metrics, seed means,95% intervals for C-index/3year AUROC.
RESULTS2 Tables3/4:age+sex→ECG→ECG+age+sex; scratch→pretrained; Five-view→Flat.
Clearly label validation and test rows; no replacement of validation results.
RESULTS3 Tables5/6:descriptive normal_ecg normal versus abnormal, same fits and
whole-validation thresholds; unknown subgroup reported without imputation.
External age-gap comparator labelled separately. KM risk-tertile curves. CSV and
LaTeX booktabs for EVERY table, no participant IDs or per-patient data in docs.
Test report: docs/phase8/FINAL_RESULTS_TABLES.md; exports tables/,tables_latex/.

## Ordered single test operation

B1 verify author commit, clean numerical/protocol hashes and all input receipts.
B2 complete bitwise authentication described above. Any mismatch STOP.
B3 only test signals+age/sex, all required predictions; save gitignored arrays and
seal manifest with SHA256 per prediction, exam/patient order, model/checkpoint
binding and threshold references. Print manifest SHA256 BEFORE any test mortality
or normal_ecg read. Partial roster STOP. No fitted-state/test-outcome dependency.
B4 read test outcomes once, fixed eligibility, score exactly P1–P4 and secondary
metrics/tables/subgroups. No retuning, reruns, new thresholds or analysis changes.
B5 aggregate reports/CSV/LaTeX/KM; retain complete receipts. On failure STOP,
never rescore automatically. Data/checkpoints/arrays/private remain gitignored.
Author alone commits; PartA completion does not authorize PartB.
"""
    destination = DOCS / "PHASE8_PROTOCOL.md"
    if destination.exists():
        raise FileExistsError("Protocol already exists; never overwrite an adopted protocol")
    destination.write_text(text)
    new_json(
        RUN / "TEST_ROSTER.json",
        dict(
            roster=roster,
            neural_fits=len(needed),
            source_retraining_required=False,
            replay_seconds=replay_seconds,
            descriptive_external_age_gap=True,
            protocol_sha256=sha(destination),
        ),
    )
    return roster
