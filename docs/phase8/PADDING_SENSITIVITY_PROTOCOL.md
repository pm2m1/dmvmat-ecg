# Phase 8-S — padding sensitivity protocol

**Post-hoc secondary analysis, specified after the padding audit
([PADDING_AUDIT.md](../phase7/PADDING_AUDIT.md)) and after the Phase 8 primary
results were known.** This protocol fixes a new sensitivity analysis; it does
not prospectively register the original mortality study or restore an untouched
test cohort. All findings, including null and adverse findings, will be reported.

## Scope, exposure and author gate

Use the existing Phase 8 fitted models, first-exam mortality cohort, endpoints
and sealed predictions. No training, fine-tuning, model selection, re-thresholding,
recalibration, new predictions or changes to the signal pipeline are permitted.
The CODE test patients have already been evaluated for diagnosis in Phase 7 and
for mortality in Phase 8, including the disclosed scoring recovery 1. This is an
additional post-hoc secondary analysis of those previously exposed outcomes.

Part A writes this protocol and performs integrity and software checks only.
No test signals or outcomes are opened, no padding flags are computed, and no
subgroup or validation XAI results are calculated in Part A. Part B requires the
author to commit this file and reply with the exact single line
`CONTINUE PADDING SENSITIVITY <40-character commit hash>`. The author alone
commits; no automatic commits, pushes or merges.

The original [PHASE8_PROTOCOL.md](PHASE8_PROTOCOL.md),
[SCORING_RECOVERY_AMENDMENT.md](SCORING_RECOVERY_AMENDMENT.md) and
[FINAL_RESULTS_TABLES.md](FINAL_RESULTS_TABLES.md) remain unchanged.

## Frozen inputs and integrity

The original protocol commit is `99af645b8719c25c199451585c6ea8ab5bca573f`;
the scoring-recovery amendment commit is
`5cc4d649631a9574156982fa8e5f4636cbee9b0d`.
The authoritative Phase 8 prediction manifest SHA-256 is
`7aaf1af07cd5640ea4a76ed44d78591fcb5d2f4fde73b9e63f266ac353ab7af3`.

Before writing this protocol, this manifest, all 14 unique prediction-file
hashes and its signal-index hash were verified by opaque byte hashing only;
prediction arrays, signals and outcomes were not decoded. The 15 bindings in
[PADDING_AUDIT_HASHES.json](../phase7/PADDING_AUDIT_HASHES.json) and the 144
bindings in [SOURCE_AND_AGGREGATE_HASHES.json](../phase9/SOURCE_AND_AGGREGATE_HASHES.json)
also matched. Historical hash manifests are not regenerated for this addition.

Before Part B, re-verify the author commit and protocol bytes, the original
prediction manifest and every referenced prediction hash, the padding-audit
bindings, and the signal/exam/patient ordering. Record the as-run analysis code
hashes before signal-flag generation and before outcome access. All source
inputs are read-only. Missing files, identity ambiguity or hash mismatches stop
the operation; never regenerate or modify the original predictions.

## Signal-only subgroup definition and seal order

For each raw CODE trace, find the maximal leading and trailing margins for
which **every one of the 12 leads is exactly zero** at each sample. Remove both
margins conceptually, without modifying the trace. Let the remaining native
length be `L` (zero for an entirely zero trace). Define:

- **Padded:** `L < 4,000` raw samples at 400 Hz.
- **Unpadded:** `L >= 4,000` raw samples.

This is exactly the audit's maximal joint exact-zero trim rule. It is not the
legacy centred-2,800/4,000 shortcut, a constant-nonzero or quantisation-step
test, a single-lead flat-run flag, or a test on normalised 100-Hz model inputs.
No labels, outcomes, risk scores or covariates inform the flag or its cutoff.
Do not correct padding, exclude padded patients, or regenerate their predictions.

After authorization, compute the flag for **all exam rows in the original
sealed test signal index**, using raw signals and identity metadata only. This
avoids opening mortality availability to identify a first exam before sealing.
Use the original exam/patient order; do not access diagnosis, normal_ecg,
death/timey or an outcome-bearing cohort cache during flag generation.

Save the complete boolean flag vector and its row/group binding in gitignored
storage. Seal a manifest containing its SHA-256, ordering hashes, original
prediction-manifest hash, raw-input integrity references, protocol commit and
as-run code hashes. Print the flag-manifest SHA-256 **before opening or hashing
any outcome-bearing file in this operation**. Partial coverage or ambiguous
signal identity stops before outcome access.

Only after that seal may the operation open the existing authenticated Phase 8
first-exam cohort cache and join flags to the original scored first exams.
Reuse that cohort unchanged, including its fixed exclusions; do not re-decode
the publisher outcome CSV or select a different exam. Every scored patient must
have exactly one flag; padded plus unpadded must equal the original cohort N.
Report subgroup patient/event counts only after the seal. Other locked test
sets are outside scope.

## Models, endpoints and estimands

Keep seeds 101/202/303 and the original five arms:

| Arm | Existing prediction reference |
| --- | --- |
| B0 | Age + sex Cox; one deterministic fit with three seed aliases |
| E1 | Five-view ECG-only, P-patient initialization |
| E2 scratch | Five-view ECG + age + sex, scratch initialization |
| E2 P-patient | Five-view ECG + age + sex, chosen initialization |
| Flat E2 | Flat ECG + age + sex, P-patient initialization |

Also report the original external predicted-age-gap comparator descriptively,
with its existing eligibility rules and warning: externally trained; may overlap
these patients. Do not create test predictions for validation-only arms.

Within each subgroup report Harrell's C per seed and the mean over seeds for
every arm. Use sealed log-risk `eta`, the original follow-up/event definitions,
and the Phase 8 comparability and tie rules (risk tolerance `1e-8`, tied risks
receive half credit). Do not average risk vectors before computing C. B0's
aliases are not independent fits. Preserve missing-prediction handling; report
the comparator's available N, without imputation.

The four contrasts are the original mean seed-wise C differences:

| Contrast | Definition |
| --- | --- |
| P1 | E2 P-patient minus B0: ECG value beyond age + sex |
| P2 | E1 P-patient minus B0: ECG alone versus age + sex |
| P3 | E2 P-patient minus E2 scratch: pretraining |
| P4 | E2 P-patient minus Flat E2 P-patient: architecture |

Estimate each in padded and unpadded patients. For each P1–P4, the subgroup
interaction is `contrast_padded - contrast_unpadded`; it is descriptive.

Report ordinary known-status 3-year AUROC and AP per arm/seed and their seed
means, by subgroup, from the authoritative sealed 3-year probabilities. Use the
original definition: event by 3 years is positive; event after 3 years or censoring
at/after 3 years is negative; censoring before 3 years is excluded and counted.
These horizon metrics are distinct from IPCW time-dependent AUROC. Do not treat
early censoring as survival, recalibrate, or choose subgroup thresholds. Original
whole-validation thresholds remain frozen; no new confusion-table threshold
search is part of this analysis.

## Bootstrap, multiplicity and fixed decision

Use **10,000 paired patient-grouped bootstrap replicates, seed 98211**, as in
Phase 8. Draw patient multiplicities from the full fixed mortality cohort and
restrict the same replicate to each subgroup. Apply identical multiplicities to
every arm and seed; calculate the interaction from those same two subgroup
contrasts. Do not independently resample arms or seed aliases, or resample
source-training seeds. One exam per patient remains the unit of analysis.

For P1–P4 in each subgroup, and their descriptive interactions, report percentile
95% and **Bonferroni 98.75%** intervals (the original four-contrast level).
This retains the Phase 8 interval level; it does not assert simultaneous family
error control over all subgroup and interaction rows combined, or over earlier
analyses. Report descriptive 95% bootstrap intervals for subgroup arm C and
3-year AUROC/AP, using the same patient replicates and the appropriate
known-status restriction. Report valid-replicate counts. Undefined metrics
(no comparable survival pairs, only one horizon class, or empty group) are N/A.
Fewer than 9,500 valid replicates for a contrast means unresolved; do not redraw
invalid replicates or alter the subgroup definition.

**Decision fixed before subgroup computation:** call P1 **“robust”** only if its
unpadded subgroup **98.75% adjusted lower confidence bound is greater than 0**.
Otherwise report **“not shown in unpadded ECGs”**, including an unresolved or
undefined interval. A positive pointwise 95% bound alone is insufficient. This
is a post-hoc sensitivity decision, not a new confirmatory claim. The interaction
is descriptive; a null interaction does not prove subgroup equivalence.

## Validation-only frequency-view XAI sensitivity

Use the fixed Phase 9/9f Phase 8 validation sample of 5,326 patients (all 1,326
observed validation deaths plus 4,000 sampled survivors), E2 P-patient seeds
101/202/303. Keep this death-enriched validation sample separate from test.
Verify the saved explanation-array hashes and row/patient bindings first.

Reuse only saved baseline log-risk and saved frequency-view-ablation log-risk
predictions. The existing Phase 9 ablation replaced the frequency encoder's
64-dimensional embedding with its training-set mean (view index 4); it did
not zero the input. Within each padding subgroup report
`delta_C = C_baseline - C_frequency_ablated`, per seed and mean over seeds,
with descriptive 95% paired patient-bootstrap intervals (10,000 replicates,
seed 98211). Use the same raw exact-zero flag rule and verified audit identity
mapping; any needed validation-only flag construction remains label-blind.
No model forward passes, new predictions, training means or ablations may be
generated. If authentic saved ablation predictions or their identity binding
are unavailable, stop that component and report it unavailable; do not substitute
a new attribution run. These estimates are apparent, validation-only and
conditional on the existing fits and enriched sampling.

## Single secondary operation and outputs

After authorization and the flag seal, score this secondary analysis once.
Preserve all logs, receipts, flags, sealed arrays and historical reports. On
failure stop, report what exists, and do not retry scoring without separate
author authorization. No tuning or changes after subgroup outcomes are seen.

Write `docs/phase8/PADDING_SENSITIVITY_RESULTS.md`, with matching CSV and LaTeX
booktabs exports under `docs/phase8/tables/` and `docs/phase8/tables_latex/`:
subgroup denominators/censoring; arm C and horizon AUROC/AP; P1–P4 and interactions;
and validation frequency-ablation delta_C. Include the original prediction
manifest hash, flag-manifest hash, author protocol commit, verification receipts,
valid bootstrap counts, and the fixed verdict. No per-patient rows or identifiers
in public outputs. Finalise `docs/phase7/DATA_AMENDMENT_PADDING.md` with the
results and limitations, preserving its historical draft and audit.

Limitations: grouping is post-hoc and signal-derived; case mix, censoring and
recording conditions can differ between groups. Existing models all saw the
original inputs; this does not estimate what retraining on corrected ECGs would
do. Saliency/ablation is associational, not causal. Never infer that no detected
interaction establishes absence of a recording-quality association.
