# DATA AMENDMENT — PADDING (DRAFT; NOT AN ADOPTED CORRECTION)

Label-blind, post-results audit. No pipeline, dataset cache, model, prediction or previously reported result has been changed. This document does not authorise new training, test access or re-scoring.

## Issue and scope

The measured failure is premature acceptance by the centred 4,000-sample shortcut before maximal exact-zero trimming. A record with 581 zero samples at each end has 2,934 remaining samples (7.335 s at 400 Hz): it fails the 2,800-window outside-zero test but passes the 4,000-window outside-zero test, so 4,000 is returned and accepted even though padding remains inside. All five fixed numeric examples have this pattern. This issue is established using exact zeros, independently of the uncertain ADC-step sensitivity. The earlier ten-real-second description is therefore not established for all retained CODE inputs.

| split | N | count |
|---|---|---|
| ssl | 233917 | 141417 |
| pool | 33327 | 19909 |
| development_train | 145299 | 89207 |
| development_validation | 36294 | 22277 |

The signal-only [audit](PADDING_AUDIT.md) also quantifies constant nonzero and storage-step margins and separately reports reference-ADC-step sensitivities. These counterfactual intervals are not a validated replacement duration rule. Per-record original ADC steps remain unestablished; sensitivity bounds must not be presented as verified ground truth.

SSL/pool roles and the frozen Phase 8 development train/validation IDs were audited; the latter overlap those roles. No test signals or outcomes were accessed, and no new diagnosis, mortality or covariate values were decoded. Test-set scope/prevalence is deliberately unmeasured. No outcome-informed filtering is permitted.

## Comparisons already reported

Phase 7–8 comparisons used the same frozen physical preprocessing/base ECG inputs across models within the registered comparisons. All 181,593 saved development wave inputs are bitwise identical to the corresponding Phase 7 cache after its source normalisation (zero mismatches). Existing recipe differences (SSL augmentations, architecture, covariates and initialisation) remain disclosed. Shared preprocessing preserves this aspect of comparison consistency; it does not repair the eligibility error, establish clinical validity or exclude recording-quality associations. No Phase 7/8 performance result, confidence interval, selector decision or threshold is recomputed or replaced here.

## Decisions still required

A scientifically justified padding rule needs independent validation of edge definitions, gain/resolution metadata and genuine constant endpoint segments. The author must decide any future corrected-data experiment and its exposure-aware protocol before it runs. Preserve existing splits, caches, fitted models, frozen predictions and results as historical records. This draft adopts no new exclusions and makes no corrected predictive claim.
