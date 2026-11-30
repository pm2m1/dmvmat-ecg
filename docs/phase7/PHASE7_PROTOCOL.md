# Phase 7 — fixed confirmatory protocol (awaiting author commit)



No locked signal, label or prediction has been accessed in Part A. This file does not authorize execution.

CODE physical units follow the author's label-blind [UNITS_AMENDMENT.md](UNITS_AMENDMENT.md): one1024/2000 conversion for SSL, pool and later test. All36 reference leads passed the fixed physical rule; the original factor2 failures and old caches are retained. This amendment did not alter splits, eligibility or endpoints.



Chosen SSL variant: **P-patient**, by the fixed mean validation AP gate across four targets, nine episodes and A/B.

Gate means: `{'P-inst': 0.5833807541439749, 'P-patient': 0.5848239105593661}`. Ties use P-inst. The four SSL recipes each have one seed; SSL seed variance is not estimated.

The pretraining recipe and data rules are fixed in [PHASE7_VALIDATION_PLAN.md](PHASE7_VALIDATION_PLAN.md); completed validation evidence is in [PHASE7_VALIDATION_RESULTS.md](PHASE7_VALIDATION_RESULTS.md).



## Locked roster and exposures



PTB-XL fold10: scratch Flat (101/202), XResNet101 (101/202), scratch Five-view (101/202/303), chosen-pretrained Flat and Five-view (101/202/303 each). Source fits are reused; the missing historical scratch Flat303 is not invented. Fold10 is previously exposed (original benchmark and Phase6); new pretrained scoring is additional evaluation. Reuse exact Phase6 scratch frozen predictions only after all checkpoint, membership, group-order, threshold and preprocessing bindings pass in Part B; never regenerate a different historical result and call it reused.

CODE-15% and Chapman: scratch Five-view full FT; pretrained Five-view full FT; pretrained Five-view head-only; pretrained Flat full FT. Each uses three two-output sources15101–15103 and three draws16101–16103, budgets64/128/256;128 is primary. CODE loss/scoring projects CD only; no CODE STTC labels. Chapman scores CD/STTC.

CODE locked assignment: 69106 exams, 46754 patients. Physical eligibility and prevalence are not read in Part A. Uniform frozen label-blind physical eligibility determines N during signal-only preparation and is sealed before outcomes. CODE is 'unexposed, in-network pretraining (different patients)'.

Chapman locked cohort: N18025, identical Phase6 amended physical cohort/known duplicate groups; label 'previously exposed once, out-of-pretraining-domain'. Do not access CPSC, Georgia or other locked cohorts in Phase7. No fold10 labels are used to choose a variant, checkpoint or threshold.



## Thresholds, estimand and inference



PTB per-fit thresholds are selected on fold9 by the exact Phase6 F1 grid0.05–0.95 step0.01, tie closest0.5 then lower. Transfer thresholds are0.5; no validation threshold optimization. Metrics are computed per fitted model/episode, then averaged, never from averaged probabilities. Unknown labels stay unknown; undefined ratios are N/A. CIs condition on the fitted sources, draws and one SSL seed.

Seven fixed primaries (each point estimate, paired95% and Bonferroni interval, plain-language verdict):



| ID | Cohort | Metric | Budget | Left − right |

|---|---|---|---|---|

| P1 | CODE-15% | AP | 128 | pretrained_M4_full − scratch_M4_full |

| P2 | CODE-15% | AP | 128 | pretrained_M4_head − pretrained_M4_full |

| P3 | CODE-15% | AP | 128 | pretrained_M4_full − pretrained_flat_full |

| P4 | Chapman-Ningbo | AP | 128 | pretrained_M4_full − scratch_M4_full |

| P5 | Chapman-Ningbo | AP | 128 | pretrained_M4_head − pretrained_M4_full |

| P6 | Chapman-Ningbo | AP | 128 | pretrained_M4_full − pretrained_flat_full |

| P7 | PTB-XL | AUROC | five classes | pretrained_M4 − scratch_M4 |



Bonferroni confidence level is exactly1−0.05/7=0.992857142857 (~99.2857%). Family-wise positive support requires its lower Bonferroni bound>0; report nominal95% support separately. 10000 paired cluster-bootstrap replicates, seed97211, no redrawing. Same resample across arms, labels and fixed fitted episodes; resample patients for CODE/PTB, existing native-duplicate groups for Chapman. No seed/draw resampling. Fewer than9500 finite replicates yields an undefined interval and no supported claim. Use complete paired episodes and strict label-wise macro means.



## Validation-informed pre-test amendment: descriptive oracle contrasts

S1/S2 were added at the author's request after seeing the validation oracle ranks and AP results, before any Phase7 test access. The seven primary contrasts, their Bonferroni family and all fitting settings remain unchanged.
All values below average the same three source seeds15101–15103 and draw16101 at128 labels. The B-best mask is a retrospective validation description only; it is not used to select a test mask. Every prediction head remains trainable.

| Variant | Target | Full A/B AP | A-selected mask | A-selected A/B AP | B-best mask | B-best A/B AP | Selected − full A/B | Frozen modules of A-selected mask |
|---|---|---|---:|---|---:|---|---|---|
| P-inst | CODE-15% | 0.447478513 / 0.348678325 | 66 | 0.541301335 / 0.287828965 | 79 | 0.456450170 / 0.360736882 | +0.093822822 / -0.060849360 | view_2, view_3, view_4, view_5, fusion_2 |
| P-inst | Chapman-Ningbo | 0.570976552 / 0.566929123 | 125 | 0.571824136 / 0.565302919 | 122 | 0.571130229 / 0.573535328 | +0.000847584 / -0.001626204 | fusion_1 |
| P-patient | CODE-15% | 0.442120038 / 0.417733244 | 30 | 0.511278940 / 0.380584737 | 124 | 0.424763565 / 0.428229463 | +0.069158901 / -0.037148507 | view_1, view_2, fusion_2 |
| P-patient | Chapman-Ningbo | 0.565564804 / 0.564406877 | 122 | 0.573042070 / 0.566856046 | 126 | 0.568453729 / 0.567397195 | +0.007477266 / +0.002449170 | view_5, fusion_2 |

S1 (CODE) and S2 (Chapman): chosen P-patient Five-view A-selected oracle mask minus P-patient Five-view full FT, macro AP at128 labels. Both arms use exactly the same three source × draw16101 episodes, not the nine-episode primary mean. Select one global mask per target by mean split-A AP across these three sources; ties favor the lower mask index as in the completed oracle. Do not choose per-source masks or the split-B optimum.
Paired grouped-bootstrap95% CI,10000 replicates, seed97211; patients for CODE and known duplicate groups for Chapman, identical resamples across both arms and the same finite-replicate rule. S1/S2 are secondary, descriptive; no Bonferroni interval or confirmatory success claim is assigned. Add both rows to the primary-contrast output table with analysis_role='secondary, descriptive', Bonferroni fields N/A, and a descriptive interpretation.
The six selected-mask fit references must pass the same bitwise A/B replay and prediction-before-label sealing requirements. The paired full-FT references are the draw16101 subset of the existing primary roster. No new fitting, test signals, test labels or test predictions were used to make this amendment.



Active private replay roster: `PART_B_ROSTER_ORACLE_SECONDARIES.json` (22 source checkpoints,216 original target fits plus6 A-selected oracle-mask fit references,222 total). The previous216-fit roster and completion receipt, where present, remain historical and are not the amended active roster.



## Authentication, prediction seal, then one scoring operation



Only the author's exact single-line `CONTINUE <40-character hash>` following their commit authorizes Part B. Verify committed HEAD, clean tree, public hash roster and private source/data/validation bindings first. No model, augmentation, threshold, split, fit seed, step count, metric or analysis change thereafter.

Hash-verify the22 source checkpoints and replay their fold9 predictions bitwise using the recorded inference adapters (including historical XResNet crop behavior). Replay all222 target fits, including the6 A-selected oracle-mask fits, by deterministic200-update authentication; each A and B array must match stored shape, dtype and bytes. Compare state/history where available; otherwise label 'arrays replayed, traces unavailable'. Any mismatch stops before test access. This is authentication only, not model selection or new source/SSL training.

Then load only the roster's test signals through separate signals-only interfaces with outcome/header-diagnosis reads disabled. Apply the already-fixed physical rule uniformly. Preserve all Phase6 frozen arrays; authenticated reuse must be explicit. Freeze every prediction array and aliases with row/group order, SHA-256 and timestamp in a complete manifest; print its SHA-256 BEFORE reading any test label. A partial roster stops. Then load outcomes once, score the registered analyses once, preserve failures; no retry/rescoring after outcomes, tuning, changed thresholds or altered analysis.



## Tables and machine-readable exports



Follow [OUTPUT_TABLE_CONTRACT.md](OUTPUT_TABLE_CONTRACT.md) exactly: Results1 Tables1/2 PTB test; Results2 Tables3a/4a and3b/4b explicitly validation, not test; Results3 Tables5/6 CODE/Chapman test; descriptive Table7 label-vs-signal associations; primary-contrast table containing the seven primaries and S1/S2 labelled 'secondary, descriptive' (Bonferroni fields N/A). Full metric set AUROC/AP/accuracy/precision/recall/specificity/F1/balanced accuracy/NPV;95% CIs for macro AUROC/AP. Every label count row sums exactly to N. Means can be fractional and declare fit count; macro metrics have no invented macro confusion matrix. Complete CSV and LaTeX booktabs pairs for every table and per-episode appendices, plus FINAL_RESULTS_TABLES.md, only after authorized scoring.

The oracle uses three sources × one draw as A3 specified; regular adaptation rows use nine episodes. A chooses masks; B results are descriptive conditional on the variant gate that used both A and B. Strict-code/case-mix/signal associations are non-additive and non-causal; unsupported subtype equivalence is disclosed, never imputed.



## Replay estimate and hard stop



22 source forward/hash verifications;222 target replay fits. Timings are recorded for 195/222 fits; 27 historical per-fit runtimes are unavailable. The recorded subtotal is 2418.7s; its two-worker estimate with50% margin is 0.50h. This subtotal excludes unknown durations, which are not zero or imputed. A complete target-replay wall-clock estimate is therefore not established, with source-forward/checksum/test-prediction/scoring time additional. This is not a completed test run.

STOP for the author to review and commit. No commit, push, merge or test scoring is performed by Part A.
