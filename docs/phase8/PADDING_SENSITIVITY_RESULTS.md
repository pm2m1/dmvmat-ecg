# Phase 8-S — padding sensitivity results

**Post-hoc secondary analysis, specified after the padding audit and after the Phase 8 primary results were known.** The CODE cohort is previously exposed for diagnosis and mortality. This is one new secondary scoring operation, not a pristine confirmatory evaluation.

Protocol commit: `3d65756dac9685df6e482df15113d7e170fe89e6`. Original prediction-manifest SHA-256: `7aaf1af07cd5640ea4a76ed44d78591fcb5d2f4fde73b9e63f266ac353ab7af3`. Signal-only flag-manifest SHA-256: `66ae11ce53c7c05f8a67f7dffb2ca911571db4dddeab7490e4847f040d06cfe6`. The manifest was printed before any outcome-bearing file was opened or hashed. All 14 frozen prediction hashes, original exam/patient order, 18 raw-HDF input hashes and the padding-audit bindings were verified. No training, forward pass, new prediction, changed threshold, recalibration, cohort replacement or input correction.

## Fixed decision

**not shown in unpadded ECGs**: this uses P1's unpadded **98.75% adjusted** lower bound, fixed before subgroup computation. P1 difference = 0.012831699; 95% CI [-0.00278997098532682, 0.028559520612376793]; 98.75% CI [-0.00793039674642645, 0.032817639372514855]. This decision does not establish a causal role for padding or global multiplicity control over all subgroup rows.

## Methods and integrity

Padded means maximal joint all-12-lead exact-zero raw edge trimming leaves fewer than 4,000 samples at 400 Hz; unpadded otherwise. Flags were generated for every original sealed exam before opening the unchanged first-exam cohort. Raw signals were used only for flags; no diagnosis or outcome informed grouping. Saved audit metrics supplied identically defined validation flags. One exam per patient, original exclusions retained.

10,000 full-cohort paired patient-bootstrap replicates, seed 98211; identical patient multiplicities across arms, seeds, both subgroups and interactions. Means are seed-wise metrics, not metrics of averaged risks; no seed resampling. Fewer than 9,500 valid replicates means unresolved, with no redrawing. B0's three seed references alias one deterministic fit. The external age-gap model is descriptive, externally trained and may overlap patients; its original availability mask is retained.

Three-year AUROC/AP use sealed probabilities and ordinary known status: event by 3 years positive, event after 3 years or censoring at/after 3 years negative; earlier censoring excluded and counted. They are not IPCW dynamic AUROC. Undefined metrics and interval cells are N/A. Per-seed interval cells are N/A because the registered intervals target seed means.

## Fixed Phase 8 first-exam cohort partition and 3-year censoring denominators.

| group | survival_N | observed_deaths | known_3y_N | deaths_by_3y | negative_3y | censored_before_3y |
|---|---|---|---|---|---|---|
| padded | 28024 | 1000 | 18171 | 703 | 17468 | 9853 |
| unpadded | 17318 | 609 | 9771 | 476 | 9295 | 7547 |

## Sealed-score subgroup metrics per seed and seed means; descriptive 95% patient-bootstrap intervals.

| group | model | seed | survival_N | known_3y_N | Harrell_C | AUROC_3y | AP_3y | C_lower95 | C_upper95 | C_valid | AUROC3_lower95 | AUROC3_upper95 | AUROC3_valid | AP3_lower95 | AP3_upper95 | AP3_valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| padded | M4 E1 P-patient | 101 | 28024 | 18171 | 0.798194934 | 0.800034837 | 0.145493469 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E1 P-patient | 202 | 28024 | 18171 | 0.798838197 | 0.801904014 | 0.148565794 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E1 P-patient | 303 | 28024 | 18171 | 0.802667994 | 0.806607311 | 0.152474487 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E1 P-patient | mean over seeds | 28024 | 18171 | 0.799900375 | 0.802848721 | 0.148844583 | 0.786353604 | 0.812870252 | 10000 | 0.787633079 | 0.817765798 | 10000 | 0.131622498 | 0.169798582 | 10000 |
| padded | M4 E2 scratch | 101 | 28024 | 18171 | 0.802180129 | 0.804721277 | 0.159623369 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E2 scratch | 202 | 28024 | 18171 | 0.813779416 | 0.816034262 | 0.172831387 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E2 scratch | 303 | 28024 | 18171 | 0.799493589 | 0.803912605 | 0.1612586 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E2 scratch | mean over seeds | 28024 | 18171 | 0.805151045 | 0.808222714 | 0.164571119 | 0.791914155 | 0.817785244 | 10000 | 0.793225552 | 0.822741251 | 10000 | 0.145362799 | 0.189082477 | 10000 |
| padded | M4 E2 P-patient | 101 | 28024 | 18171 | 0.812954242 | 0.817598024 | 0.162607712 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E2 P-patient | 202 | 28024 | 18171 | 0.81373039 | 0.818869033 | 0.168600864 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E2 P-patient | 303 | 28024 | 18171 | 0.813051287 | 0.816392894 | 0.168930439 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | M4 E2 P-patient | mean over seeds | 28024 | 18171 | 0.813245306 | 0.817619983 | 0.166713005 | 0.800121444 | 0.825638846 | 10000 | 0.802903568 | 0.831909209 | 10000 | 0.147582869 | 0.190783294 | 10000 |
| padded | flat E2 P-patient | 101 | 28024 | 18171 | 0.803738851 | 0.806323719 | 0.163664117 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | flat E2 P-patient | 202 | 28024 | 18171 | 0.809066188 | 0.814784629 | 0.163100813 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | flat E2 P-patient | 303 | 28024 | 18171 | 0.814059213 | 0.818053927 | 0.170142199 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | flat E2 P-patient | mean over seeds | 28024 | 18171 | 0.808954751 | 0.813054092 | 0.16563571 | 0.79551617 | 0.82163452 | 10000 | 0.798121426 | 0.827472666 | 10000 | 0.146660761 | 0.189373783 | 10000 |
| padded | B0 | 101 | 28024 | 18171 | 0.790945842 | 0.79523944 | 0.126707874 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | B0 | 202 | 28024 | 18171 | 0.790945842 | 0.79523944 | 0.126707874 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | B0 | 303 | 28024 | 18171 | 0.790945842 | 0.79523944 | 0.126707874 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | B0 | deterministic summary | 28024 | 18171 | 0.790945842 | 0.79523944 | 0.126707874 | 0.77753283 | 0.803937646 | 10000 | 0.780000588 | 0.810012778 | 10000 | 0.112765622 | 0.143510026 | 10000 |
| padded | external_age_gap | deterministic | 28024 | 18171 | 0.530430909 | 0.529863386 | 0.0442565612 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| padded | external_age_gap | deterministic summary | 28024 | 18171 | 0.530430909 | 0.529863386 | 0.0442565612 | 0.511196391 | 0.549711214 | 10000 | 0.50762049 | 0.552248706 | 10000 | 0.0397242486 | 0.0507463761 | 10000 |
| unpadded | M4 E1 P-patient | 101 | 17318 | 9771 | 0.807207955 | 0.80910933 | 0.203609041 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E1 P-patient | 202 | 17318 | 9771 | 0.80787996 | 0.809435474 | 0.208636011 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E1 P-patient | 303 | 17318 | 9771 | 0.810112061 | 0.81326106 | 0.220497113 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E1 P-patient | mean over seeds | 17318 | 9771 | 0.808399992 | 0.810601955 | 0.210914055 | 0.79052356 | 0.8255615 | 10000 | 0.790943886 | 0.829692948 | 10000 | 0.182660013 | 0.2463442 | 10000 |
| unpadded | M4 E2 scratch | 101 | 17318 | 9771 | 0.804092371 | 0.807256318 | 0.182605351 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E2 scratch | 202 | 17318 | 9771 | 0.813874454 | 0.818693185 | 0.204624131 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E2 scratch | 303 | 17318 | 9771 | 0.8029133 | 0.808574457 | 0.204251352 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E2 scratch | mean over seeds | 17318 | 9771 | 0.806960042 | 0.811507987 | 0.197160278 | 0.789800547 | 0.823611671 | 10000 | 0.792626369 | 0.829991623 | 10000 | 0.172409493 | 0.228612952 | 10000 |
| unpadded | M4 E2 P-patient | 101 | 17318 | 9771 | 0.816474636 | 0.816724226 | 0.204663848 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E2 P-patient | 202 | 17318 | 9771 | 0.810077899 | 0.812928248 | 0.209109165 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E2 P-patient | 303 | 17318 | 9771 | 0.821365962 | 0.823564219 | 0.222169975 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | M4 E2 P-patient | mean over seeds | 17318 | 9771 | 0.815972832 | 0.817738898 | 0.211980996 | 0.798941181 | 0.832616152 | 10000 | 0.799200738 | 0.836383757 | 10000 | 0.185117509 | 0.247169655 | 10000 |
| unpadded | flat E2 P-patient | 101 | 17318 | 9771 | 0.817131486 | 0.820173492 | 0.208509853 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | flat E2 P-patient | 202 | 17318 | 9771 | 0.81790061 | 0.821415914 | 0.201425683 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | flat E2 P-patient | 303 | 17318 | 9771 | 0.817594855 | 0.821898238 | 0.2092506 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | flat E2 P-patient | mean over seeds | 17318 | 9771 | 0.817542317 | 0.821162548 | 0.206395379 | 0.801704636 | 0.832981325 | 10000 | 0.80367301 | 0.838413579 | 10000 | 0.179833992 | 0.239492962 | 10000 |
| unpadded | B0 | 101 | 17318 | 9771 | 0.803141133 | 0.805416303 | 0.16212576 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | B0 | 202 | 17318 | 9771 | 0.803141133 | 0.805416303 | 0.16212576 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | B0 | 303 | 17318 | 9771 | 0.803141133 | 0.805416303 | 0.16212576 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | B0 | deterministic summary | 17318 | 9771 | 0.803141133 | 0.805416303 | 0.16212576 | 0.786127849 | 0.819805688 | 10000 | 0.786676698 | 0.823302114 | 10000 | 0.140478727 | 0.187401307 | 10000 |
| unpadded | external_age_gap | deterministic | 17318 | 9771 | 0.580568707 | 0.580123044 | 0.0683907709 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| unpadded | external_age_gap | deterministic summary | 17318 | 9771 | 0.580568707 | 0.580123044 | 0.0683907709 | 0.555771575 | 0.605215121 | 10000 | 0.553677336 | 0.607085416 | 10000 | 0.0592214906 | 0.0809643508 | 10000 |

## Original P1-P4 within subgroups and padded-minus-unpadded interactions; 95% and 98.75% intervals.

| group | contrast | left | right | difference | lower95 | upper95 | lower9875 | upper9875 | valid | requested | interpretation |
|---|---|---|---|---|---|---|---|---|---|---|---|
| padded | P1 | M4 E2 P-patient | B0 | 0.0222994644 | 0.0104864111 | 0.0341252112 | 0.00745184763 | 0.0376408221 | 10000 | 10000 | post-hoc secondary; no new confirmatory claim |
| padded | P2 | M4 E1 P-patient | B0 | 0.00895453322 | -0.00449442837 | 0.0224917925 | -0.007801245 | 0.0262871969 | 10000 | 10000 | post-hoc secondary; no new confirmatory claim |
| padded | P3 | M4 E2 P-patient | M4 E2 scratch | 0.00809426129 | 0.00279495325 | 0.0133517153 | 0.00144071638 | 0.0146977676 | 10000 | 10000 | post-hoc secondary; no new confirmatory claim |
| padded | P4 | M4 E2 P-patient | flat E2 P-patient | 0.00429055551 | -0.00144905085 | 0.00998374764 | -0.00316335913 | 0.0114315449 | 10000 | 10000 | post-hoc secondary; no new confirmatory claim |
| unpadded | P1 | M4 E2 P-patient | B0 | 0.0128316995 | -0.00278997099 | 0.0285595206 | -0.00793039675 | 0.0328176394 | 10000 | 10000 | not shown in unpadded ECGs |
| unpadded | P2 | M4 E1 P-patient | B0 | 0.00525885906 | -0.0119972408 | 0.0227061244 | -0.0168888193 | 0.0276833126 | 10000 | 10000 | post-hoc secondary; no new confirmatory claim |
| unpadded | P3 | M4 E2 P-patient | M4 E2 scratch | 0.0090127904 | 0.00222259775 | 0.015987493 | 0.000334442272 | 0.0178344664 | 10000 | 10000 | post-hoc secondary; no new confirmatory claim |
| unpadded | P4 | M4 E2 P-patient | flat E2 P-patient | -0.00156948446 | -0.011007468 | 0.00783911268 | -0.0139169405 | 0.0103411269 | 10000 | 10000 | post-hoc secondary; no new confirmatory claim |
| padded_minus_unpadded | P1 | M4 E2 P-patient | B0 | 0.00946776493 | -0.0106228324 | 0.0289177527 | -0.015182834 | 0.034374016 | 10000 | 10000 | descriptive interaction |
| padded_minus_unpadded | P2 | M4 E1 P-patient | B0 | 0.00369567416 | -0.0186801439 | 0.0257541827 | -0.0243395256 | 0.0316915391 | 10000 | 10000 | descriptive interaction |
| padded_minus_unpadded | P3 | M4 E2 P-patient | M4 E2 scratch | -0.000918529109 | -0.00966958011 | 0.00771874037 | -0.0120633475 | 0.0101618023 | 10000 | 10000 | descriptive interaction |
| padded_minus_unpadded | P4 | M4 E2 P-patient | flat E2 P-patient | 0.00586003997 | -0.00513477888 | 0.0170479156 | -0.00833693082 | 0.0204273293 | 10000 | 10000 | descriptive interaction |

## VALIDATION ONLY: original death-enriched sample, saved E2 frequency-embedding ablation; 95% paired intervals.

| group | seed | N | deaths | baseline_C | frequency_ablated_C | delta_C | lower95 | upper95 | valid |
|---|---|---|---|---|---|---|---|---|---|
| padded | 101 | 3258 | 826 | 0.774049176 | 0.759275871 | 0.0147733045 | N/A | N/A | N/A |
| padded | 202 | 3258 | 826 | 0.77332829 | 0.761611456 | 0.0117168333 | N/A | N/A | N/A |
| padded | 303 | 3258 | 826 | 0.778541475 | 0.759703323 | 0.0188381519 | N/A | N/A | N/A |
| padded | mean over seeds | 3258 | 826 | 0.775306314 | 0.760196884 | 0.0151094299 | 0.00706874125 | 0.023175814 | 10000 |
| unpadded | 101 | 2068 | 500 | 0.766153709 | 0.716013805 | 0.0501399037 | N/A | N/A | N/A |
| unpadded | 202 | 2068 | 500 | 0.773651681 | 0.726174873 | 0.0474768076 | N/A | N/A | N/A |
| unpadded | 303 | 2068 | 500 | 0.765936396 | 0.716650897 | 0.0492854993 | N/A | N/A | N/A |
| unpadded | mean over seeds | 2068 | 500 | 0.768580595 | 0.719613192 | 0.0489674035 | 0.0373359698 | 0.0608291547 | 10000 |

## Validation XAI interpretation

The 5,326-patient sample comprises all 1,326 validation deaths plus 4,000 survivors; it is not representative of mortality prevalence. Frequency ablation replaces the 64-dimensional encoder embedding with its original training mean. Positive delta_C means the saved ablation reduced C. Only existing authenticated baseline and ablation log-risk arrays were read; no new ablation or attribution runs. These are apparent validation associations, conditional on the existing fits and enriched sample.

## Limitations

Groups can differ in case mix, follow-up, censoring and recording conditions. The interaction is descriptive and a null interval does not prove equivalence. The 98.75% interval level retains the original four-contrast adjustment within each displayed family, without claiming simultaneous control across all groups, interactions or prior analyses. All original models used identical original inputs; this analysis does not estimate corrected-input or retrained performance. A robust ECG-versus-covariates contrast does not by itself rule out recording-quality associations. Original Phase 8 primary results remain unchanged.
