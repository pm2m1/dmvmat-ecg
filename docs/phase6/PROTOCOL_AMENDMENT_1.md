# Phase 6 — Protocol Amendment 1

**AUTHOR DECISION: post-validation, pre-test deviation. Recorded on 28 November 2026; pending author commitment. Part A only: no test data, test labels or test prevalence accessed; no training, inference or replay performed.**

## Original rule and outcome

The prospective rule first retained M5 only if the three-seed PTB-XL fold-9 mean macro AUROC and AP both improved over M4 and a paired 10,000-replicate patient-bootstrap lower bound exceeded zero for at least one. That gate returned **M5 INCLUDE**. It then included M6 only if target-free placebo pretraining improved macro AP over the same architecture's coefficient-1 source–target MMD pretraining on **both A and B in all three target datasets**. The CPSC/A difference was **−0.005446**, so the original rule returned **M6 DO_NOT_INCLUDE**. The original Proposed was **M5 + aligned coefficient 1 + full FT**. Those outcomes and the original validation report remain unchanged.

The author now overrides the transfer-model choice using validation evidence only. The stated rationale is that coefficient-1 source–target MMD (paper Eq. 4) produces unstable source training in some fits. This is an explicit post-validation change, not a successful application of the original gate. The override also returns the transfer architecture to M4; it is not merely relabeling M6 as accepted. The PTB-XL in-domain M5 decision is retained.

## Source-collapse diagnostic (all aligned sources examined)

Flag **every aligned two-output source** with best epoch ≤3 **or** fold-9 macro AUROC <0.85. Source values below come from the existing validation-only source records. Early checkpoint selection or low AUROC is a diagnostic flag, not by itself proof of optimization divergence or a causal effect of the MMD coefficient. No source or target fit is dropped, filtered or replaced because of this diagnostic.

| Architecture | Seed | Target | Best epoch | CD AUROC | STTC AUROC | Macro AUROC |
|---|---:|---|---:|---:|---:|---:|
| M4 | 15101 | CPSC | 2 | 0.878795 | 0.605428 | 0.742112 |
| M4 | 15101 | Chapman-Ningbo | 2 | 0.879704 | 0.609524 | 0.744614 |
| M4 | 15101 | Georgia | 2 | 0.881581 | 0.594592 | 0.738087 |
| M4 | 15102 | Chapman-Ningbo | 2 | 0.892698 | 0.605248 | 0.748973 |
| M4 | 15103 | CPSC | 10 | 0.884838 | 0.602232 | 0.743535 |
| M4 | 15103 | Chapman-Ningbo | 2 | 0.883241 | 0.624600 | 0.753921 |
| M4 | 15103 | Georgia | 2 | 0.871539 | 0.618205 | 0.744872 |
| M5 | 15102 | Georgia | 35 | 0.857748 | 0.813340 | 0.835544 |
| M5 | 15103 | CPSC | 2 | 0.868474 | 0.645418 | 0.756946 |
| M5 | 15103 | Chapman-Ningbo | 2 | 0.871688 | 0.631229 | 0.751459 |

**10 of 27 aligned source fits flagged**. All 27 remain in the recorded validation evidence. Base has no fit meeting this diagnostic; M4 has seven and M5 has three.

## Existing 128-label validation evidence

Each cell is **macro AP / macro AUROC**, averaged equally over split A and split B and the nine paired source×draw episodes (18 fit/split metric values; equal CD/STTC macro weights). Metrics were independently recomputed from the existing A/B arrays and pool labels, with SHA-256 and metadata reconciliation. Scores were not pooled, retrained or re-inferred. These are model-selection validation results, not new test results or unbiased confirmation of the selected model.

| Method | CPSC AP / AUROC | Georgia AP / AUROC | Chapman–Ningbo AP / AUROC |
|---|---:|---:|---:|
| Base/MAT | 0.559906 / 0.788062 | 0.662276 / 0.818074 | 0.514273 / 0.821354 |
| M4 original full | 0.642215 / 0.835921 | 0.667424 / 0.840247 | 0.562695 / 0.862956 |
| M4 aligned full | 0.575531 / 0.754212 | 0.600038 / 0.754219 | 0.449536 / 0.735850 |
| M5 aligned full | 0.622896 / 0.795833 | 0.663054 / 0.823973 | 0.515405 / 0.806949 |
| M5 placebo full | 0.631450 / 0.828703 | 0.680787 / 0.840555 | 0.551378 / 0.852255 |
| M4 placebo full | 0.660513 / 0.843768 | 0.685377 / 0.843974 | 0.575329 / 0.870455 |
| Flat | 0.647504 / 0.833714 | 0.703126 / 0.841771 | 0.589135 / 0.863646 |

The Flat comparator remains in the report even where its validation AP exceeds the selected transfer method. This amendment does not claim that the new Proposed is the best validation method. Full-precision aggregate evidence is in [AMENDMENT_1_VALIDATION_EVIDENCE.json](AMENDMENT_1_VALIDATION_EVIDENCE.json).

## Adopted definitions for the next author-committed protocol

- **TRANSFER PROPOSED:** M4 (five-view) + target-free source–source MMD λ=0.1, using the Phase 4C placebo recipe, + full fine-tuning. Reuse the existing M4/placebo/full sources and target-validation fits. No new model fitting in this amendment.
- **PTB-XL IN-DOMAIN VARIANT:** **Five-view + M5** (fold-9 gate INCLUDE), with the existing three classification checkpoints. It is not called the transfer Proposed.
- **Unchanged paper-faithful transfer ablation:** Base/MAT → M1–M4/MAT → +M7 → +M5 → M6. Its last row remains M5 with source–target MMD replaced by target-free MMD λ=0.1. Tables 3b/4b use the already completed CPSC A/B validation results; they do not become a test roster.
- The M4 original-versus-placebo comparison includes historical source-pipeline differences (including forward-pass/BatchNorm/dropout behavior). It is a comparison of the fixed methods, not an isolated causal proof that one regularization term explains the entire difference.

## Exposure disclosure and scope of claims

The placebo recipe was selected after the Phase 4C CPSC and Phase 5 Georgia test results were known to the project. **CPSC and Georgia are previously exposed test cohorts.** PTB-XL fold 10 was also evaluated previously. This amendment accesses none of those test records, predictions, labels, metrics or prevalence. The source-collapse diagnostic and the new table use validation evidence only; they do not erase earlier research exposure.

**Chapman–Ningbo is the only unexposed external test for predictive scoring in this phase, and the main external-generalization claim rests on Chapman.** Its historical cohort/survey/header audits and its adaptation-pool validation work are acknowledged; “never historically decoded” is not claimed. Multiplicity correction does not turn CPSC/Georgia into pristine confirmation cohorts. No test prevalence is computed in Part A.

## Fixed test roster and replay estimate

Only the states required for Tables 1/2/5/6 will be authenticated and predicted. The machine-readable fit-level roster is [TEST_ROSTER.json](TEST_ROSTER.json); it contains no participant records or source-file fingerprints.

- **31 existing source checkpoints:** 13 five-class states (Flat 2, XResNet101 2, Base 3, M4 3, M5 3) and 18 two-output transfer states (Base 9 target-specific, Flat 3, M4 original 3, M4 placebo 3). Authenticate hashes and source fold-9 predictions; **zero source-training fits**.
- **324 target replays:** 4 methods × 3 datasets × 3 budgets × 3 sources × 3 label draws. Each uses the original 200 updates, for **64,800 target updates**. These are authentication replays only, not new experiments or tuning.

| Method | Target replays | Fits with recorded runtime | Missing runtime | Recorded worker-hours | Estimated total worker-hours |
|---|---:|---:|---:|---:|---:|
| Base | 81 | 81 | 0 | 2.272 | 2.272 |
| Flat CNN | 81 | 81 | 0 | 0.223 | 0.223 |
| Five-view | 81 | 27 | 54 | 0.242 | 0.576 |
| Transfer Proposed | 81 | 54 | 27 | 0.316 | 0.483 |

Recorded timings cover **243/324 fits**. The 81 lost per-fit runtimes are estimated using median recorded same-architecture/same-budget validation timings, not presented as measured values. Zero runtime in a reused report is not treated as a free replay: authenticated earlier validation timing records were followed. Estimated summed worker time is **3.554 hours**, hence nominal **1.18 wall-clock hours with 3 workers × 4 threads**. Donor min/max sensitivity gives **1.12–1.31 hours**, not a confidence interval or guaranteed completion window. Bundle hashing/loading, source validation inference, scheduling, final prediction, 10,000 bootstrap replicates and exports add unmeasured overhead. No replay was run to produce this estimate.

The restricted test roster has **108 trace-less fits**, including 81 with both state/loss metadata lost in reporting recovery and 27 older reused fits without stored loss traces. Every fit requires bitwise A/B replay regardless of trace availability. Where available, compare original state and history hashes too. After a successful array replay, trace-less fits must be labeled exactly **“arrays replayed, traces unavailable”**. This is not an assertion that replay has already occurred.

## Protocol changes and hard gate

The eight-primary family and bootstrap remain fixed as specified in the amended protocol. Proposed − Flat macro AP at 128 labels is descriptive and outside that family. Tables 3a/4a and 3b/4b remain validation-only. All prior source/target arrays, checkpoints, operation markers, failure and recovery records are unchanged; the pre-amendment protocol is archived privately. Public code/protocol hashes are regenerated in [PROTOCOL_HASHES.json](PROTOCOL_HASHES.json); private numerical/source bindings remain gitignored.

**STOP after Part A.** No test signals, labels, predictions or prevalence; no training, inference or replay; no commits, pushes or merges. Only an author reply exactly matching `CONTINUE <40-character commit hash>` authorizes consideration of Part B. Any other reply is not authorization. All committed files/hashes and all required validation replays must pass before test signals; all test predictions must be frozen and hashed before any test labels.
