# CODE padding audit

**Exploratory; label-blind; no training or changes to data, pipelines, caches, predictions or Phase 7/8 results.**

[Fixed audit definitions](PADDING_AUDIT_PLAN.md). Dataset attribution and CC BY 4.0 terms: [CODE-15% data documentation](DATA_CODE15.md). SSL/pool roles only. Development train/validation are overlapping first-exam subsets, not additional independent records. Test signal rows read: **0**. Labels, outcomes and covariates decoded: **0**. Whole-file HDF checksums are opaque integrity checks; only role-guarded selected rows were numerically decoded.

## Audited denominators

| split | metric | count |
|---|---|---|
| ssl | assigned_raw_records | 242121 |
| ssl | historically_eligible | 233917 |
| ssl | historically_excluded | 8204 |
| pool | assigned_raw_records | 34552 |
| pool | historically_eligible | 33327 |
| pool | historically_excluded | 1225 |
| development_train | assigned_raw_records | 145299 |
| development_train | historically_eligible | 145299 |
| development_train | historically_excluded | 0 |
| development_validation | assigned_raw_records | 36294 |
| development_validation | historically_eligible | 36294 |
| development_validation | historically_excluded | 0 |

## Raw implied-native-length counterfactual

Counts below 4,000 native samples (10 seconds at 400 Hz) under each stated margin definition. `count` includes all finite assigned rows; `count_among_historical_eligible` is the additional subset of previously accepted rows. These are diagnostic counts, not revised physical eligibility or demonstrated true recording durations.

| split | criterion | N | count | historical_eligible_N | count_among_historical_eligible |
|---|---|---|---|---|---|
| ssl | zero | 242121 | 149621 | 233917 | 141417 |
| ssl | constant | 242121 | 149621 | 233917 | 141417 |
| ssl | ulp | 242121 | 149621 | 233917 | 141417 |
| ssl | nominal_low | 242121 | 149649 | 233917 | 141445 |
| ssl | nominal_high | 242121 | 149653 | 233917 | 141449 |
| pool | zero | 34552 | 21134 | 33327 | 19909 |
| pool | constant | 34552 | 21134 | 33327 | 19909 |
| pool | ulp | 34552 | 21134 | 33327 | 19909 |
| pool | nominal_low | 34552 | 21137 | 33327 | 19912 |
| pool | nominal_high | 34552 | 21137 | 33327 | 19912 |
| development_train | zero | 145299 | 89207 | 145299 | 89207 |
| development_train | constant | 145299 | 89207 | 145299 | 89207 |
| development_train | ulp | 145299 | 89207 | 145299 | 89207 |
| development_train | nominal_low | 145299 | 89220 | 145299 | 89220 |
| development_train | nominal_high | 145299 | 89222 | 145299 | 89222 |
| development_validation | zero | 36294 | 22277 | 36294 | 22277 |
| development_validation | constant | 36294 | 22277 | 36294 | 22277 |
| development_validation | ulp | 36294 | 22277 | 36294 | 22277 |
| development_validation | nominal_low | 36294 | 22280 | 36294 | 22280 |
| development_validation | nominal_high | 36294 | 22281 | 36294 | 22281 |

`zero`: joint exact-zero margins. `constant`: joint constant margins, including zero and per-lead nonzero constants. `ulp`: cumulative edge range<=one local float32 storage step, not an instrument ADC LSB. `nominal_low/high`: sensitivity only, using stored-amplitude steps derived from the three permitted reference headers. Gains differ (200 and 256.4102564102564 units/mV), giving nominal stored steps 0.0076171875 and 0.009765625; no per-record ADC gain is established for the complete HDF release. **A universal original-ADC-step exclusion count is not identifiable from these files alone.** Neither sensitivity bound is an adopted correction.

## Actual 100 Hz base inputs

| split | metric | N | count | fraction |
|---|---|---|---|---|
| ssl | joint_edge | 233917 | 141403 | 0.6045007417160788 |
| ssl | joint_internal | 233917 | 240 | 0.001026004950473886 |
| ssl | any_lead_internal | 233917 | 3877 | 0.016574254970780234 |
| pool | joint_edge | 33327 | 19907 | 0.597323491463378 |
| pool | joint_internal | 33327 | 31 | 0.0009301767335793801 |
| pool | any_lead_internal | 33327 | 570 | 0.01710324961742731 |
| development_train | joint_edge | 145299 | 89200 | 0.6139064962594374 |
| development_train | joint_internal | 145299 | 130 | 0.0008947067770597182 |
| development_train | any_lead_internal | 145299 | 2376 | 0.016352486940722236 |
| development_train | bitwise_difference_from_normalised_Phase7_cache | 145299 | 0 | N/A |
| development_validation | joint_edge | 36294 | 22275 | 0.6137378079021326 |
| development_validation | joint_internal | 36294 | 31 | 0.0008541356698076817 |
| development_validation | any_lead_internal | 36294 | 584 | 0.016090813908635038 |
| development_validation | bitwise_difference_from_normalised_Phase7_cache | 36294 | 0 | N/A |

Joint edges are constant across all 12 leads for at least 50 samples. Internal joint and any-lead runs use the same 0.5 s threshold. SSL/pool inputs are the saved physical cache after its original source normalisation, before stochastic SSL augmentation; development rows use the actual saved Phase 8 wave array. The bitwise comparison checks their correspondence. No inputs were rewritten.

## Why the historical detector can miss these margins

**Measured root cause: premature acceptance by the centred 4,000 shortcut, even with exact-zero padding.** [unpad, lines 49–54](../../src/dmvmat_ecg/phase7/code_signals.py#L49) tries the centred 2,800 window (648 samples outside each edge) first, then the centred 4,000 window (48 samples outside each edge), returning immediately when the outside margins are zero. It does not check whether the selected inner window still contains padding. In all five examples, exact-zero margins are 581 samples at each end, leaving 2,934 samples (7.335 s at 400 Hz). The 648-margin test fails because it includes active samples, while the 48-margin test passes; the function returns 4,000 instead of reaching the maximal zero trim. [Lines 55–61](../../src/dmvmat_ecg/phase7/code_signals.py#L55) are therefore bypassed. [convert, lines 67–70](../../src/dmvmat_ecg/phase7/code_signals.py#L67) accepts that returned length before resampling. This failure does not depend on a tolerance, a nonzero-offset hypothesis or an unknown ADC step.

| split | metric | N | count |
|---|---|---|---|
| ssl | centered_4000_return_before_maximal_zero_trim | 233917 | 141417 |
| ssl | other_legacy_branch_with_short_exact_zero_interval | 233917 | 0 |
| pool | centered_4000_return_before_maximal_zero_trim | 33327 | 19909 |
| pool | other_legacy_branch_with_short_exact_zero_interval | 33327 | 0 |
| development_train | centered_4000_return_before_maximal_zero_trim | 145299 | 89207 |
| development_train | other_legacy_branch_with_short_exact_zero_interval | 145299 | 0 |
| development_validation | centered_4000_return_before_maximal_zero_trim | 36294 | 22277 |
| development_validation | other_legacy_branch_with_short_exact_zero_interval | 36294 | 0 |

The fallback additionally treats any nonzero residual as active and has no constant-edge/tolerance criterion, but that general limitation must not replace the measured exact-zero shortcut diagnosis above. Broader tolerance trims may also remove genuine constant endpoint signal; the sensitivity counts are not a validated replacement rule. The audit does not establish the publisher's historical processing mechanism or test-set prevalence.

## Five anonymised numeric examples

Five examples are the first qualifying records in fixed part/HDF-row order; labels/outcomes were not used.

[Raw first/last 20 samples, all 12 leads](PADDING_AUDIT_RAW_EXAMPLES.csv), in stored HDF amplitude units, at float32 round-trip precision. [Example margin lengths/context](PADDING_AUDIT_EXAMPLE_CONTEXT.csv). `edge_sample` is 0..19 within the first/last 20 positions, not an identity or a date. No exam/patient IDs or source fingerprints are included. All 2,400 listed first/last-20 lead values are exactly zero. The context table supplies the longer measured margins. These examples demonstrate the exact-zero shortcut failure; no clinical interpretation is made.

| example | role | legacy_native | zero_left | zero_right | nonzero_left | nonzero_right | native_constant | native_ulp | native_nominal_low | native_nominal_high |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | ssl | 4000 | 581 | 581 | 0 | 0 | 2934 | 2934 | 2934 | 2934 |
| E2 | ssl | 4000 | 581 | 581 | 0 | 0 | 2934 | 2934 | 2934 | 2934 |
| E3 | ssl | 4000 | 581 | 581 | 0 | 0 | 2934 | 2934 | 2934 | 2934 |
| E4 | ssl | 4000 | 581 | 581 | 0 | 0 | 2934 | 2934 | 2934 | 2934 |
| E5 | ssl | 4000 | 581 | 581 | 0 | 0 | 2934 | 2934 | 2934 | 2934 |

## Complete numeric outputs

- [Summary counts](PADDING_AUDIT_SUMMARY.csv)
- [Exact sample-length histograms](PADDING_AUDIT_LENGTH_HISTOGRAM.csv): raw edges/implied intervals in native 400 Hz samples; model edges in 100 Hz samples.
- [Raw numeric examples](PADDING_AUDIT_RAW_EXAMPLES.csv)
- [Example context](PADDING_AUDIT_EXAMPLE_CONTEXT.csv)
- [Draft data amendment](DATA_AMENDMENT_PADDING_DRAFT.md)

The Phase 9f directional verdict is retained, with the author's interpretation amendment in T12/XAI_RESULTS.md. No analysis or predictive result was recomputed. No conclusion about test-set prevalence is made.
