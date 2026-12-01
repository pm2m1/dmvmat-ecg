# Phase 6 — final comparison protocol, Amendments 1–2

**AMENDMENT 2 PROPOSED / AWAITING AUTHOR COMMIT / NO RESUMPTION OR SCORING.** The author authorized Part B of Amendment 1 at commit `cbb2ed0ec1d35288e5479f540effb8098db1dbba`. B1/B2 passed, but B3 stopped fail-closed during Chapman signal preparation, with 229 arrays preserved and no labels read. [PROTOCOL_AMENDMENT_2.md](PROTOCOL_AMENDMENT_2.md) records the label-blind physical diagnosis and proposed common Chapman cohort of 18,025 instead of 18,026. It supersedes only the stated physical-failure handling and continuation bookkeeping. [PROTOCOL_AMENDMENT_1.md](PROTOCOL_AMENDMENT_1.md) and all scientific choices remain intact. The author must commit the exact amended protocol, code and public hashes before a new explicit `CONTINUE <40-character commit hash>` can authorize continuation. No agent commit, push or merge is permitted.

## 1. Definitions and the recorded deviation

**TRANSFER PROPOSED = M4 (five-view) + target-free source–source MMD λ=0.1 (Phase 4C placebo recipe) + full fine-tuning.** Reuse the existing three M4/placebo source checkpoints and all their stored target-validation fits. Do not select sources or draws, retrain sources, change hyperparameters, or substitute M5 for this transfer method.

**PTB-XL IN-DOMAIN VARIANT = Five-view + M5.** Its three-seed fold-9 gate was INCLUDE. It is not called the transfer Proposed. The original M6 gate returned DO_NOT_INCLUDE because CPSC/A was −0.005446; the original Proposed was M5 + coefficient-1 aligned pretraining + full FT. Those historical decisions and all original validation values stay unchanged. The amendment overrides the transfer choice; it does not relabel the original gate as successful. The validation evidence and diagnostic flags do not exclude any fit.

The baseline name is **DMV-MAT base (re-implemented from the paper)**, not unchanged released code. [BASE_FIDELITY_REVIEW.md](BASE_FIDELITY_REVIEW.md) records Fig. 2/MAT/Algorithm 1, missing details, multilabel/ECG assumptions and released-code differences. [PHASE6_VALIDATION_PLAN.md](PHASE6_VALIDATION_PLAN.md) and [PHASE6_VALIDATION_RESULTS.md](PHASE6_VALIDATION_RESULTS.md) preserve the original rules and results; this amendment supersedes only the stated model choice, test roster and contrasts.

## 2. Models, existing states and settings

| Role/model | Five-class parameters | Two-output parameters | Existing source seeds |
|---|---:|---:|---|
| Base | 335150 | 308507 | 101/202/303; transfer 15101/15102/15103 per target |
| Flat CNN | 206117 | 205922 | classification 101/202; transfer 15101/15102/15103 |
| XResNet101 | 1872261 | not used | classification 101/202 |
| Five-view M4 | 212261 | 212066 | classification 101/202/303; transfer 15101/15102/15103 |
| Five-view + M5 | 214771 | 214576 | classification 101/202/303 only in the test roster |

Existing hash-verified source checkpoints only; **zero source-training fits**. Source architecture, preprocessing and normalization are fixed. All transfer methods use the same nine source×draw episodes at each 64/128/256 label budget: source seeds 15101/15102/15103, draw seeds 16101/16102/16103, original nested F/G memberships, 200 target updates, replacement batch32, AdamW lr3e-4 constant, weight decay.01, betas(.9,.99), eps1e-8. Head always trainable. Frozen Base/MAT modules keep both parameters and BatchNorm running statistics. No new tuning, source selection or changes to any seed, optimizer, schedule, class mapping, mask or threshold.

The transfer methods are Base/MAT with target-specific coefficient-1 source–target MK-MMD and the recorded paper MAT/GMM selection; Flat CNN with full FT; Five-view with original Experiment4 sources/full FT; and Transfer Proposed with existing target-free M4/placebo/full FT. Any source-pipeline differences remain part of the method comparison; a positive contrast is not isolated causal evidence about one loss term.

## 3. Data, exposure and thresholds

PTB-XL folds1–8 are training, fold9 validation, fold10 test. Classification labels are the five broad diagnostic superclasses NORM/MI/STTC/CD/HYP. Transfer uses the frozen narrower verified V2 CD/STTC proxy definitions, not slices of the five-class label array. Source-only normalization and original physical eligibility/lead order/mV conversion/100Hz/first10s handling remain fixed.

CPSC and Georgia retain their historical pool/test assignments, validation A/B and nested label draws. Chapman–Ningbo retains the label-blind seed79101 pool/test assignment, entire Experiment3 survey subset in the pool, canonical duplicate groups together, seed79102 A/B and fixed nested draws. Only pool labels were used in Phase6 development. No test prevalence is computed or read in Part A or Amendment 2. The sole proposed physical exception is the one unresolved canonical-file/path record documented in Amendment 2: every Chapman arm must use the identical original-order 18,025 retained records, with no replacement, redraw or model-specific exclusion. The original assignment remains unchanged; the amended row/group binding must be recorded separately before predictions and labels.

**Exposure:** the placebo recipe was chosen after the Phase4C CPSC and Phase5 Georgia test results. CPSC and Georgia are **previously exposed test cohorts**. PTB-XL fold10 was scored once, CPSC twice and Georgia once before Phase6. **Chapman–Ningbo is the only unexposed external test for predictive scoring, and the main external-generalization claim rests on Chapman.** Historical Chapman survey/header/cohort audits are acknowledged; never-historically-decoded labels are not claimed. No Phase6 test data were accessed before Amendment 1. Authorized B3 subsequently accessed test signals and generated 229 arrays before stopping; Amendment 2 inspected only physical signal/header fields, IDs and preservation hashes. No Phase6 test labels, outcome metrics or prevalence were read or computed, and none informed either amendment. Multiplicity correction cannot erase earlier exposure.

Five-class probability thresholds remain the already stored per-label fold9 F1 selections (grid.05–.95/.01; ties nearest.5 then smaller). Transfer uses fixed.5. No additional target validation labels, test-selected thresholds, calibration refits or post-outcome threshold changes. Undefined precision/NPV/other denominators are N/A; unknown outcomes are masked, never recoded negative. All nine requested metrics are fixed: AUROC, AP, accuracy, precision, recall/sensitivity, specificity, F1, balanced accuracy, NPV.

## 4. Finite TEST ROSTER — Tables 1/2/5/6 only

[TEST_ROSTER.json](TEST_ROSTER.json) freezes fit-level identities; it contains no participant data. **31 source states:** 13 classification (Flat2, XResNet2, Base3, M4three, M5three) plus 18 transfer (Base9 target-specific, Flat3, M4original3, M4placebo3). **324 target replays:** four methods × three datasets × three budgets × nine episodes, 64,800 target updates total. Runtimes and limitations are in the amendment. No source pretraining replay. Classification checkpoint authentication is fold9 prediction replay, not training.

Ablations are excluded from the test roster. In particular, M1/M2/M3, M4-aligned and M5-aligned/placebo transfer variants are not added to test evaluation. No zero-shot/source-only extra test arm is introduced. All existing states and all requested target episodes remain included; source-collapse flags never filter participants, checkpoints or episodes.

| Table | Data role | Rows | Fixed contents |
|---|---|---|---|
| 1 | PTB-XL fold10 TEST | Flat CNN, XResNet101, Base, Five-view M4, Five-view + M5; per class/model/seed | TP,TN,FP,FN,N and fixed per-label threshold |
| 2 | PTB-XL fold10 TEST | same five models, each class and macro; declared seed means | AUROC,AP,accuracy,precision,recall,specificity,F1,balanced accuracy,NPV; descriptive95% macro AUROC/AP CIs |
| 3a / 4a | PTB-XL fold9 VALIDATION, NOT TEST | Base,+M1,+M1–M2,+M1–M3,+M1–M4,+M1–M5; existing three-seed results | counts and full Table2 metric set, with validation threshold-selection caveat |
| 3b / 4b | CPSC A/B VALIDATION, NOT TEST;128 labels | Base/MAT → M1–M4/MAT → +M7 → +M5 → M6; existing nine-episode results | counts/full metric set; A/B shown separately, means and per episode |
| 5 | CPSC,Georgia,Chapman TEST | Base,Flat CNN,Five-view original/full,Transfer Proposed; CD/STTC,128 primary;64/256 descriptive | TP,TN,FP,FN,N,per episode and fit means |
| 6 | same TEST tasks and four methods | per label and macro, each dataset/budget | full nine-metric set, clearly marked mean-over-fit summaries |

The paper-faithful validation-only transfer chain is unchanged: Base/MAT → M1–M4/MAT → +M7(fullFT) → +M5 → M6(**replace source–target MMD with target-free MMD regulariser**,λ.1, M5 architecture). It is not rewritten to make its M6 row the newly selected M4 Transfer Proposed. Original validation results are reused; no validation fitting, re-inference or outcome-dependent ablation changes.

Every class count row must satisfy TP+TN+FP+FN=N for observed labels. Means over overlapping fits may be fractional and must be labeled **means over fits**, not pooled independent cohorts or fractional people. Do not average probabilities before metric computation or replace undefined metrics by zero. If a required denominator/metric cannot be supported, report N/A and the reason without favorable redraws.

## 5. Exactly eight primary contrasts

| ID | Cohort | Metric/budget | Contrast |
|---|---|---|---|
| P1 | PTB-XL fold10 | macro AUROC | Five-view+M5 − Five-view |
| P2 | PTB-XL fold10 | macro AUROC | Five-view+M5 − Base |
| P3 | CPSC, previously exposed | macro AP,128 | Transfer Proposed − Five-view |
| P4 | CPSC, previously exposed | macro AP,128 | Transfer Proposed − Base |
| P5 | Georgia, previously exposed | macro AP,128 | Transfer Proposed − Five-view |
| P6 | Georgia, previously exposed | macro AP,128 | Transfer Proposed − Base |
| P7 | Chapman, unexposed external test | macro AP,128 | Transfer Proposed − Five-view |
| P8 | Chapman, unexposed external test | macro AP,128 | Transfer Proposed − Base |

Bootstrap unchanged: **10,000 replicates, seed80211**, paired patient/known-duplicate-group resamples, same resample for every arm/label/seed/draw within a dataset. Fixed fitted seeds/episodes are not independent test cohorts; equally average per-fit metric estimates. PTB uses patient groups; targets preserve the frozen canonical known-duplicate groups, with no invented patient linkage. No source-seed resampling is added. Report paired percentile **95%** intervals (quantiles.025,.975) and Bonferroni **99.375%** intervals (quantiles.003125,.996875) for all eight primaries. Minimum9,500 finite replicates; report unsupported counts without replacement/redraw or imputation. Report macro/per-label AP/AUROC and fixed-threshold metrics exactly as above.

For each primary, give a plain-language verdict: adjusted lower bound>0 supports a positive difference within the eight-primary family; a positive95% lower bound without positive adjusted lower bound is not familywise confirmation; intervals crossing zero do not establish benefit. Negative intervals indicate worse performance under that contrast. CPSC/Georgia findings remain previously exposed-cohort results whatever their p-value/interval. The main external claim is evaluated on Chapman, not rescued by a favorable exposed cohort.

**Secondary descriptive contrast, outside the primary family:** Transfer Proposed − Flat CNN macro AP at128 for each target dataset, paired95% CI only. Other budgets64/256, AUROC, per-label CD/STTC, all fixed.5 classification metrics and individual-method macro CIs are descriptive; no extra confirmatory families or favorable subgroup claims.

## 6. Authentication and strict author gate

Part A permits documentation, existing validation-array summaries, metadata timing estimates, public hash generation and synthetic tests only. It performs no training, forward inference, authentication replay or test access.

Only an author reply **exactly `CONTINUE <40-character commit hash>`** may enter Part B. A pasted hash alone, “yes”, “continue”, or any other reply is not authorization. Never commit, push or merge. At B1 verify the actual committed protocol, amendment, public code/tests/dependency and roster hashes in [PROTOCOL_HASHES.json](PROTOCOL_HASHES.json) against that exact commit. Require empty `git diff` for the frozen inputs, and reject untracked substitutions to the frozen code. The manifest excludes only its own circular self-hash; its exact bytes must still match the author's commit. Any mismatch means STOP. Private bindings remain local and must match the frozen public roster. No previous attempt/authorization is reused or reset.

At B2 authenticate all31 source checkpoints and fold9 prediction bindings. Regenerate all324 target states using their original seeds/settings and existing sources, under the adaptation-only bundle and runtime test-ID exclusion guards. **Every roster fit must reproduce split A AND B bitwise**, including dtype/shape/order. Compare state/history hashes wherever available. The reporting-recovery limitation remains: 81 roster fits lost both target state/loss metadata, and27 older reused fits lack loss traces. After a successful array replay, label these108 fits exactly **“arrays replayed, traces unavailable”**; do not claim unavailable traces matched. Record replay-state hashes for every fit before test access. Retain the authenticated states for prediction; no second target replay or training after test outcomes. Any replay mismatch means STOP before test access; no tolerance, seed changes or hyperparameter adjustment.

At B3 a separate signal-only capability may load the test SIGNALS and necessary row/group identifiers, but not labels, annotation payloads, old test predictions or metrics. Mixed files must be projected safely to signal/identity fields or refused. Generate all finite-roster test predictions using authenticated states and fixed source preprocessing. Save all arrays privately and write/print a complete SHA-256 manifest, timestamp, source/replay-state/code/threshold identity and row/group order **before any test label is read**. Verify unchanged model/BN states. Missing/corrupt/partial predictions mean STOP and cannot unlock labels. No model, budget, episode or cohort can be removed to finish the roster.

**Amendment 2 continuation exception, only after author commitment and authorization:** do not reset the failed B3 operation or regenerate its 229 arrays. A fresh linked operation must verify their exact hashes and the authenticated states, apply the frozen physical cohort to every Chapman arm, and generate only the 108 missing Chapman arrays. Before any labels, seal all 337 arrays together, binding both operation histories, the amended code/commit and retained Chapman row/group order. Failure or a partial roster still stops. No extra replay/training, fit selection, pool modification or label-dependent exclusion is permitted.

Only at B4, after the complete immutable prediction manifest, load test labels once with the frozen decoding/observation semantics. Compute exactly the eight primary contrasts, their95%/99.375% CIs, the descriptive Proposed−Flat contrast and all registered table metrics. **Single Phase6 evaluation.** No reruns, re-fitting, thresholds, new masks, tuning, source substitutions, analysis changes or additional test comparisons after outcomes. Keep every failure and original consumed marker unchanged. Private data, identifiers, predictions, replay states, checkpoints and source fingerprints remain gitignored.

## 7. Outputs after the gate only

Write `docs/phase6/FINAL_RESULTS_TABLES.md` with RESULTS1(TEST,Tables1/2), RESULTS2(**validation, not test**,Tables3a/4a/3b/4b), and RESULTS3(TEST,Tables5/6). Include each primary and its two CIs/verdict, the descriptive Proposed−Flat contrasts, exposure labels, exact author commit hash, manifest hash and replay summary. Export every table as aggregate CSV in `docs/phase6/tables/` and LaTeX booktabs code in `docs/phase6/tables_latex/`. No participant rows in exports; no synthetic numbers presented as clinical results. Keep N/A and mean-count labels. No Results1/3 test values or test exports are produced in Part A.

**STOP AFTER AMENDMENT 2. Await author commitment and the author's exact `CONTINUE <40-character commit hash>`. No prediction continuation or scoring is authorized by this document alone. Do not redo Part A or reset the failed B3 operation.**
