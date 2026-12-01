# Phase 7 — author units amendment (2026-11-30)

**ACCEPTED: label-blind, pre-protocol author decision.** The author fixed the acceptance rule before the per-lead check and explicitly authorized the single correction below if every lead passed. All36 leads passed. This is a physical-unit decision, not a clinical validation or test-evaluation authorization.

## Derivation, hypothesis and previous failure

The documented factor2 alone failed the original gate on all three permitted publisher references. Whole-trace fitted HDF/reference gains were1.9530932746,1.9531217192 and1.9531121083 instead of2. Maximum errors under the original expectation were0.0696330850,0.0684150218 and0.0717425277. The original failed comparison JSON files, operation receipt, log and0.5-unit caches remain unchanged.

The author hypothesizes an extra amplitude factor4000/4096 in publisher preprocessing. Algebraically,2 ×4000/4096 =2 ×1000/1024 =1.953125. Adopt **mV = stored ×1024/2000 = stored/1.953125**, one common constant for all CODE roles. The traces support this effective amplitude factor, especially the independently recorded leads; they do not establish the historical software mechanism. Do not present the proposed publisher operation as a verified fact.

## Fixed acceptance rule and measurement

Every lead of every one of the same three references must have Pearson correlation≥0.99, absolute best-lag cross-correlation≤1 sample, and RMS residual≤5% of reference RMS after the FIXED conversion. No per-lead fitted gain, lag correction, alignment trimming, filtering, threshold changes or reference exclusion is allowed to improve acceptance.

Use the complete aligned4096-sample,12-lead traces at400Hz, preserving their existing padding. Gain is diagnostic OLS through the origin. Pearson and full discrete cross-correlation use demeaned traces; a positive reported lag means the corrected HDF lags the reference. RMS uses the original unshifted reference and corrected HDF. Flat/undefined reference leads fail. Descriptive Welch spectra use fs400,nperseg1024; high frequency here means≥40Hz and is not an acceptance threshold.

Only the three already permitted SSL/pool waveforms and sanitized physical reference files were used. No diagnosis, death/timey cell, locked signal or locked outcome informed this decision.

## Gain mean and spread across12 leads

| Reference | Role | Mean gain | Sample SD | Minimum | Maximum | Expected |
|---|---|---:|---:|---:|---:|---:|
| A | SSL | 1.9532364248 | 0.0007433605 | 1.9516464983 | 1.9547298972 |1.953125|
| B | SSL | 1.9543747398 | 0.0046115031 | 1.9473166227 | 1.9646478909 |1.953125|
| C | pool | 1.9530494913 | 0.0002796834 | 1.9521684222 | 1.9532294668 |1.953125|

## Per-lead evidence and decision

| Ref | Lead | Fitted gain (diagnostic only) | Pearson | Best lag (samples) | RMS residual (% reference RMS) | Residual power≥40Hz (%) | Residual median (Hz) | Decision |
|---|---|---:|---:|---:|---:|---:|---:|---|
|A|I|1.9531249997|1.0000000000|0|2.5266087e-06|85.828|118.359|PASS|
|A|II|1.9531250029|1.0000000000|0|2.6847067e-06|78.580|117.578|PASS|
|A|III|1.9531250069|1.0000000000|0|2.5906899e-06|78.975|95.312|PASS|
|A|AVR|1.9516464983|0.9998403819|0|2.496368|61.951|59.375|PASS|
|A|AVL|1.9543356846|0.9997330954|0|2.9010459|65.787|63.672|PASS|
|A|AVF|1.9547298972|0.9998061224|0|2.4776533|66.080|63.672|PASS|
|A|V1|1.9531249995|1.0000000000|0|2.5927252e-06|84.075|112.891|PASS|
|A|V2|1.9531250020|1.0000000000|0|2.4375188e-06|78.644|100.781|PASS|
|A|V3|1.9531249992|1.0000000000|0|2.44245e-06|83.089|99.609|PASS|
|A|V4|1.9531250062|1.0000000000|0|2.6644574e-06|84.510|103.125|PASS|
|A|V5|1.9531250000|1.0000000000|0|2.285741e-06|78.891|103.516|PASS|
|A|V6|1.9531250015|1.0000000000|0|2.6062376e-06|77.612|101.953|PASS|
|B|I|1.9531250590|1.0000000000|0|4.9977964e-06|47.135|34.375|PASS|
|B|II|1.9531250489|1.0000000000|0|4.8748949e-06|68.903|65.625|PASS|
|B|III|1.9531250526|1.0000000000|0|5.1020382e-06|62.527|60.938|PASS|
|B|AVR|1.9624068913|0.9999301322|0|0.74436501|69.887|68.750|PASS|
|B|AVL|1.9646478909|0.9997860752|0|0.85295657|71.020|70.312|PASS|
|B|AVF|1.9473166227|0.9998931436|0|0.42193656|70.684|71.484|PASS|
|B|V1|1.9531250479|1.0000000000|0|4.7858616e-06|59.068|58.203|PASS|
|B|V2|1.9531250532|1.0000000000|0|4.851735e-06|54.616|48.438|PASS|
|B|V3|1.9531250516|1.0000000000|0|4.8389432e-06|61.844|60.547|PASS|
|B|V4|1.9531250529|1.0000000000|0|5.0583177e-06|62.878|59.766|PASS|
|B|V5|1.9531250536|1.0000000000|0|4.9575851e-06|55.793|52.734|PASS|
|B|V6|1.9531250533|1.0000000000|0|5.1013159e-06|57.753|50.781|PASS|
|C|I|1.9531250000|1.0000000000|0|2.515963e-06|81.100|109.375|PASS|
|C|II|1.9531249943|1.0000000000|0|2.5981132e-06|77.539|94.531|PASS|
|C|III|1.9531250060|1.0000000000|0|2.6494024e-06|79.066|111.719|PASS|
|C|AVR|1.9530710071|0.9997095884|0|3.3562275|62.084|60.547|PASS|
|C|AVL|1.9532294668|0.9996740367|0|3.1938644|67.610|67.188|PASS|
|C|AVF|1.9521684222|0.9996834334|0|3.1438142|67.308|71.484|PASS|
|C|V1|1.9531250043|1.0000000000|0|2.6295838e-06|76.320|101.953|PASS|
|C|V2|1.9531250010|1.0000000000|0|2.5893824e-06|84.332|116.406|PASS|
|C|V3|1.9531249950|1.0000000000|0|2.4462691e-06|81.441|107.031|PASS|
|C|V4|1.9531250018|1.0000000000|0|2.39594e-06|83.184|101.172|PASS|
|C|V5|1.9531249964|1.0000000000|0|2.3856653e-06|82.803|99.219|PASS|
|C|V6|1.9531250007|1.0000000000|0|2.5084319e-06|74.729|85.156|PASS|

All36 best lags are0. Minimum correlation0.9996740367; maximum residual3.356227543%. Every lead meets the fixed rule.

## Residual interpretation

The meaningful residuals are concentrated in aVR/aVL/aVF. For these leads, roughly62–71% of residual spectral power is≥40Hz and spectral medians are about59–71Hz. The residual is predominantly higher-frequency rather than slow baseline drift. It is compatible with numerical lead-derivation/resampling/rounding differences, but does not identify a particular filter or prove its use. Other leads agree at floating-point precision (RMS residual around0.000002–0.000005%); their normalized noise spectra have negligible physical amplitude.

## Implementation and preservation

`phase7/units.py` is the single source for1024/2000, its reciprocal and the acceptance limits. Rebuild CODE physical arrays from permitted raw rows into a fresh gitignored `shards_v3_units/`; do not overwrite `shards_v2/` or the earlier failed cache. Assert identical eligibility, IDs, row order, exclusion reasons and flat-lead handling. The assignment, patient split, sampling rate, lead order,10-real-second rule, padding detector and endpoint are unchanged. PTB source-only normalization remains frozen; no CODE-based normalization is fitted.

Original false comparison receipts stay in place; new amendment comparisons use a separate filename and bind the old failed receipts by SHA-256. The adopted gate records the amendment and all36 physical criteria. A new operation receipt/log links the failed operation without resetting it.

The486 completed scratch fits and nine scratch decomposition analyses on CPSC/Georgia/Chapman do not depend on CODE units. Preserve their reports and arrays byte-for-byte and reuse them through an explicit hash-bound compatibility record; never rewrite their original code provenance or claim a replay occurred. Model/optimizer/RNG/fit implementations and native input data remain unchanged. CODE-dependent caches and later CODE statistics alone are rebuilt; new SSL/downstream jobs proceed according to the existing Part A roster.

## Label and test boundary

The author separately reaffirmed original A0: after assignment and physical eligibility, only target-pool diagnosis flags1dAVb/RBBB/LBBB may be decoded. The previously authorized non-label age/sex fields support descriptive case-mix analysis. SSL/test diagnoses, other diagnosis flags and death/timey remain unread. Locked CODE/PTB/CPSC/Georgia/Chapman signal/outcome evaluation is not authorized by this amendment.

No training setting, label budget, threshold, variant-selection rule, primary contrast or bootstrap rule changes. Part A stops at the author-commit gate. No commit or push is performed.
