# Phase 6 — final results tables

**Single pre-registered Phase6 test evaluation; Amendments1–2.** No tuning, source training, threshold changes or post-outcome reruns. Target optimization was replay authentication only. Earlier test exposure is explicitly acknowledged.

Protocol commit: `33e5f96df2cd5da720566d9446642750bf33169a`. Prediction manifest SHA256: `da2f51f0f57df85680682e142d9f2eee9c1f6516a032a2db5d9c96b4dfeda0b1`. Source authentication31/31; target A/B replay324/324 each. Trace-less fits108 are labeled “arrays replayed, traces unavailable”; replay-state hashes were recorded before test signals. All337 prediction arrays and frozen row/group order were hashed before labels.

Base denotes **DMV-MAT base (re-implemented from the paper)**, not unchanged released code. The transfer Proposed is **M4 + target-free placebo MMD lambda.1 + full FT**. **Five-view + M5** is the separate PTB-XL in-domain variant. CPSC/Georgia are previously exposed test cohorts; **Chapman is the unexposed external test (N = 18,025) and carries the main external-generalization claim**. PTB fold10 was also previously used. A positive contrast is not isolated causal proof of one MMD term. PTB-XL five-class diagnostics and the two restricted target CD/STTC proxies are different tasks, not directly interchangeable endpoints.

Counts are aggregate-only. Exact rational fractions denote means over fits, not fractional participants or pooled independent cohorts. Every per-label count row satisfies TP+TN+FP+FN=N. Unknowns remain excluded from observed-label denominators, never negatives. Undefined metrics are N/A. Probabilities were not averaged before computing per-fit metrics. CIs are conditional on fixed fitted states and shared patient/known-group resamples (10000,seed80211), without redraw.

## RESULTS1 — PTB-XL fold10 TEST

### Table1 — class counts per model and seed

| model | seed | label | threshold | N | TP | TN | FP | FN |
|---|---|---|---|---|---|---|---|---|
| Flat CNN | 101 | NORM | 0.530000 | 2158 | 867 | 998 | 197 | 96 |
| Flat CNN | 101 | MI | 0.280000 | 2158 | 447 | 1417 | 191 | 103 |
| Flat CNN | 101 | STTC | 0.240000 | 2158 | 424 | 1466 | 171 | 97 |
| Flat CNN | 101 | CD | 0.340000 | 2158 | 363 | 1536 | 126 | 133 |
| Flat CNN | 101 | HYP | 0.200000 | 2158 | 153 | 1768 | 128 | 109 |
| Flat CNN | 202 | NORM | 0.530000 | 2158 | 877 | 983 | 212 | 86 |
| Flat CNN | 202 | MI | 0.340000 | 2158 | 443 | 1393 | 215 | 107 |
| Flat CNN | 202 | STTC | 0.260000 | 2158 | 435 | 1461 | 176 | 86 |
| Flat CNN | 202 | CD | 0.220000 | 2158 | 342 | 1567 | 95 | 154 |
| Flat CNN | 202 | HYP | 0.230000 | 2158 | 163 | 1764 | 132 | 99 |
| XResNet101 | 101 | NORM | 0.580000 | 2158 | 887 | 988 | 207 | 76 |
| XResNet101 | 101 | MI | 0.460000 | 2158 | 463 | 1415 | 193 | 87 |
| XResNet101 | 101 | STTC | 0.370000 | 2158 | 458 | 1381 | 256 | 63 |
| XResNet101 | 101 | CD | 0.610000 | 2158 | 374 | 1545 | 117 | 122 |
| XResNet101 | 101 | HYP | 0.290000 | 2158 | 176 | 1733 | 163 | 86 |
| XResNet101 | 202 | NORM | 0.620000 | 2158 | 902 | 980 | 215 | 61 |
| XResNet101 | 202 | MI | 0.480000 | 2158 | 461 | 1403 | 205 | 89 |
| XResNet101 | 202 | STTC | 0.460000 | 2158 | 421 | 1468 | 169 | 100 |
| XResNet101 | 202 | CD | 0.670000 | 2158 | 336 | 1603 | 59 | 160 |
| XResNet101 | 202 | HYP | 0.250000 | 2158 | 172 | 1756 | 140 | 90 |
| Base | 101 | NORM | 0.670000 | 2158 | 871 | 965 | 230 | 92 |
| Base | 101 | MI | 0.130000 | 2158 | 393 | 1427 | 181 | 157 |
| Base | 101 | STTC | 0.510000 | 2158 | 420 | 1478 | 159 | 101 |
| Base | 101 | CD | 0.420000 | 2158 | 352 | 1538 | 124 | 144 |
| Base | 101 | HYP | 0.400000 | 2158 | 152 | 1780 | 116 | 110 |
| Base | 202 | NORM | 0.280000 | 2158 | 904 | 932 | 263 | 59 |
| Base | 202 | MI | 0.560000 | 2158 | 416 | 1393 | 215 | 134 |
| Base | 202 | STTC | 0.380000 | 2158 | 404 | 1487 | 150 | 117 |
| Base | 202 | CD | 0.330000 | 2158 | 359 | 1530 | 132 | 137 |
| Base | 202 | HYP | 0.340000 | 2158 | 172 | 1719 | 177 | 90 |
| Base | 303 | NORM | 0.610000 | 2158 | 863 | 964 | 231 | 100 |
| Base | 303 | MI | 0.290000 | 2158 | 396 | 1458 | 150 | 154 |
| Base | 303 | STTC | 0.460000 | 2158 | 402 | 1473 | 164 | 119 |
| Base | 303 | CD | 0.490000 | 2158 | 352 | 1532 | 130 | 144 |
| Base | 303 | HYP | 0.460000 | 2158 | 142 | 1789 | 107 | 120 |
| Five-view | 101 | NORM | 0.410000 | 2158 | 857 | 1019 | 176 | 106 |
| Five-view | 101 | MI | 0.410000 | 2158 | 406 | 1449 | 159 | 144 |
| Five-view | 101 | STTC | 0.250000 | 2158 | 412 | 1493 | 144 | 109 |
| Five-view | 101 | CD | 0.610000 | 2158 | 372 | 1517 | 145 | 124 |
| Five-view | 101 | HYP | 0.320000 | 2158 | 155 | 1798 | 98 | 107 |
| Five-view | 202 | NORM | 0.490000 | 2158 | 880 | 992 | 203 | 83 |
| Five-view | 202 | MI | 0.390000 | 2158 | 396 | 1492 | 116 | 154 |
| Five-view | 202 | STTC | 0.390000 | 2158 | 431 | 1474 | 163 | 90 |
| Five-view | 202 | CD | 0.180000 | 2158 | 350 | 1576 | 86 | 146 |
| Five-view | 202 | HYP | 0.340000 | 2158 | 162 | 1790 | 106 | 100 |
| Five-view | 303 | NORM | 0.470000 | 2158 | 873 | 986 | 209 | 90 |
| Five-view | 303 | MI | 0.360000 | 2158 | 408 | 1447 | 161 | 142 |
| Five-view | 303 | STTC | 0.300000 | 2158 | 425 | 1460 | 177 | 96 |
| Five-view | 303 | CD | 0.410000 | 2158 | 371 | 1509 | 153 | 125 |
| Five-view | 303 | HYP | 0.280000 | 2158 | 161 | 1779 | 117 | 101 |
| Five-view + M5 | 101 | NORM | 0.400000 | 2158 | 874 | 984 | 211 | 89 |
| Five-view + M5 | 101 | MI | 0.380000 | 2158 | 416 | 1464 | 144 | 134 |
| Five-view + M5 | 101 | STTC | 0.410000 | 2158 | 408 | 1502 | 135 | 113 |
| Five-view + M5 | 101 | CD | 0.340000 | 2158 | 371 | 1534 | 128 | 125 |
| Five-view + M5 | 101 | HYP | 0.450000 | 2158 | 142 | 1826 | 70 | 120 |
| Five-view + M5 | 202 | NORM | 0.400000 | 2158 | 874 | 1001 | 194 | 89 |
| Five-view + M5 | 202 | MI | 0.240000 | 2158 | 439 | 1430 | 178 | 111 |
| Five-view + M5 | 202 | STTC | 0.560000 | 2158 | 392 | 1525 | 112 | 129 |
| Five-view + M5 | 202 | CD | 0.520000 | 2158 | 345 | 1587 | 75 | 151 |
| Five-view + M5 | 202 | HYP | 0.340000 | 2158 | 171 | 1795 | 101 | 91 |
| Five-view + M5 | 303 | NORM | 0.470000 | 2158 | 894 | 970 | 225 | 69 |
| Five-view + M5 | 303 | MI | 0.210000 | 2158 | 434 | 1452 | 156 | 116 |
| Five-view + M5 | 303 | STTC | 0.350000 | 2158 | 443 | 1437 | 200 | 78 |
| Five-view + M5 | 303 | CD | 0.310000 | 2158 | 369 | 1549 | 113 | 127 |
| Five-view + M5 | 303 | HYP | 0.310000 | 2158 | 166 | 1770 | 126 | 96 |

### Table2 — per-class and macro metrics

| model | aggregation | label | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV | AUROC_CI95 | AP_CI95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flat CNN | mean over 2 fits | NORM | 0.942677 | 0.921475 | 0.863068 | 0.810088 | 0.905504 | 0.828870 | 0.855114 | 0.867187 | 0.915900 | N/A | N/A |
| Flat CNN | mean over 2 fits | MI | 0.923262 | 0.834934 | 0.857275 | 0.686940 | 0.809091 | 0.873756 | 0.742984 | 0.841424 | 0.930452 | N/A | N/A |
| Flat CNN | mean over 2 fits | STTC | 0.929947 | 0.819160 | 0.877201 | 0.712276 | 0.824376 | 0.894013 | 0.764204 | 0.859195 | 0.941174 | N/A | N/A |
| Flat CNN | mean over 2 fits | CD | 0.904862 | 0.826710 | 0.882298 | 0.762470 | 0.710685 | 0.933514 | 0.735087 | 0.822100 | 0.915414 | N/A | N/A |
| Flat CNN | mean over 2 fits | HYP | 0.885925 | 0.630555 | 0.891566 | 0.548513 | 0.603053 | 0.931435 | 0.574407 | 0.767244 | 0.944394 | N/A | N/A |
| Flat CNN | mean over 2 fits | macro | 0.917334 | 0.806567 | 0.874282 | 0.704057 | 0.770542 | 0.892318 | 0.734359 | 0.831430 | 0.929467 | [0.909562579471774, 0.9246950707792595] | [0.7893987967781675, 0.8234948672177521] |
| XResNet101 | mean over 2 fits | NORM | 0.949076 | 0.928002 | 0.870482 | 0.809153 | 0.928868 | 0.823431 | 0.864864 | 0.876150 | 0.934987 | N/A | N/A |
| XResNet101 | mean over 2 fits | MI | 0.937916 | 0.854399 | 0.867006 | 0.698992 | 0.840000 | 0.876244 | 0.763026 | 0.858122 | 0.941213 | N/A | N/A |
| XResNet101 | mean over 2 fits | STTC | 0.935548 | 0.834458 | 0.863763 | 0.677508 | 0.843570 | 0.870189 | 0.749788 | 0.856880 | 0.946298 | N/A | N/A |
| XResNet101 | mean over 2 fits | CD | 0.926196 | 0.858765 | 0.893883 | 0.806172 | 0.715726 | 0.947052 | 0.756030 | 0.831389 | 0.918030 | N/A | N/A |
| XResNet101 | mean over 2 fits | HYP | 0.900538 | 0.662328 | 0.889018 | 0.535228 | 0.664122 | 0.920095 | 0.592497 | 0.792109 | 0.951984 | N/A | N/A |
| XResNet101 | mean over 2 fits | macro | 0.929855 | 0.827591 | 0.876830 | 0.705411 | 0.798457 | 0.887402 | 0.745241 | 0.842930 | 0.938502 | [0.9228501014178714, 0.9364541282194712] | [0.8114128445833907, 0.8430043074963494] |
| Base | mean over 3 fits | NORM | 0.931666 | 0.902365 | 0.849398 | 0.784861 | 0.913119 | 0.798047 | 0.843968 | 0.855583 | 0.919813 | N/A | N/A |
| Base | mean over 3 fits | MI | 0.902121 | 0.779772 | 0.846926 | 0.689738 | 0.730303 | 0.886816 | 0.708801 | 0.808559 | 0.905866 | N/A | N/A |
| Base | mean over 3 fits | STTC | 0.923735 | 0.799090 | 0.874884 | 0.721626 | 0.784389 | 0.903686 | 0.751638 | 0.844037 | 0.929448 | N/A | N/A |
| Base | mean over 3 fits | CD | 0.908682 | 0.814397 | 0.874730 | 0.733649 | 0.714382 | 0.922583 | 0.723858 | 0.818482 | 0.915428 | N/A | N/A |
| Base | mean over 3 fits | HYP | 0.876849 | 0.604640 | 0.888786 | 0.543427 | 0.592875 | 0.929677 | 0.564123 | 0.761276 | 0.943063 | N/A | N/A |
| Base | mean over 3 fits | macro | 0.908611 | 0.780053 | 0.866945 | 0.694660 | 0.747014 | 0.888162 | 0.718478 | 0.817588 | 0.922724 | [0.9006248460370717, 0.9161453403444615] | [0.7626976553844302, 0.7974107028745019] |
| Five-view | mean over 3 fits | NORM | 0.943302 | 0.923496 | 0.866080 | 0.816340 | 0.903427 | 0.835983 | 0.857574 | 0.869705 | 0.914975 | N/A | N/A |
| Five-view | mean over 3 fits | MI | 0.920831 | 0.822186 | 0.864690 | 0.736356 | 0.733333 | 0.909619 | 0.734412 | 0.821476 | 0.908893 | N/A | N/A |
| Five-view | mean over 3 fits | STTC | 0.930221 | 0.817034 | 0.879673 | 0.724192 | 0.811260 | 0.901446 | 0.765028 | 0.856353 | 0.937573 | N/A | N/A |
| Five-view | mean over 3 fits | CD | 0.911961 | 0.835628 | 0.879673 | 0.743434 | 0.734543 | 0.922984 | 0.737659 | 0.828764 | 0.921051 | N/A | N/A |
| Five-view | mean over 3 fits | HYP | 0.895482 | 0.657134 | 0.902842 | 0.598754 | 0.608142 | 0.943565 | 0.603186 | 0.775854 | 0.945733 | N/A | N/A |
| Five-view | mean over 3 fits | macro | 0.920359 | 0.811096 | 0.878591 | 0.723815 | 0.758141 | 0.902719 | 0.739572 | 0.830430 | 0.925645 | [0.9128352221238066, 0.9273173059779545] | [0.7941405537258652, 0.8271633268311693] |
| Five-view + M5 | mean over 3 fits | NORM | 0.944721 | 0.922867 | 0.864535 | 0.807603 | 0.914503 | 0.824268 | 0.857655 | 0.869386 | 0.922998 | N/A | N/A |
| Five-view + M5 | mean over 3 fits | MI | 0.925710 | 0.842743 | 0.870405 | 0.729986 | 0.781212 | 0.900912 | 0.754437 | 0.841062 | 0.923378 | N/A | N/A |
| Five-view + M5 | mean over 3 fits | STTC | 0.930913 | 0.825875 | 0.881526 | 0.739372 | 0.795266 | 0.908980 | 0.764321 | 0.852123 | 0.933518 | N/A | N/A |
| Five-view + M5 | mean over 3 fits | CD | 0.918868 | 0.845061 | 0.888940 | 0.776825 | 0.729167 | 0.936623 | 0.751202 | 0.832895 | 0.920665 | N/A | N/A |
| Five-view + M5 | mean over 3 fits | HYP | 0.900643 | 0.667351 | 0.906704 | 0.622327 | 0.609415 | 0.947785 | 0.612961 | 0.778600 | 0.946213 | N/A | N/A |
| Five-view + M5 | mean over 3 fits | macro | 0.924171 | 0.820779 | 0.882422 | 0.735223 | 0.765912 | 0.903713 | 0.748115 | 0.834813 | 0.929354 | [0.9168851244173722, 0.9310335358476858] | [0.8046361621969431, 0.8363356136771405] |

## RESULTS2 — validation, not test

The following tables reuse existing validation reports. They were not evaluated on test data. PTB threshold metrics describe thresholds selected on those same fold9 data. The original paper-faithful transfer chain is unchanged; its M6 row remains M5-placebo, not the author-selected M4 Transfer Proposed.

### Table3a — PTB fold9 ablation counts

| variant | label | aggregation | N | TP | TN | FP | FN |
|---|---|---|---|---|---|---|---|
| Base | NORM | mean over 3 fits | 2146 | 868 | 2932/3 | 641/3 | 87 |
| Base | MI | mean over 3 fits | 2146 | 1223/3 | 4294/3 | 524/3 | 397/3 |
| Base | STTC | mean over 3 fits | 2146 | 421 | 4312/3 | 542/3 | 107 |
| Base | CD | mean over 3 fits | 2146 | 1132/3 | 4589/3 | 364/3 | 353/3 |
| Base | HYP | mean over 3 fits | 2146 | 488/3 | 5251/3 | 383/3 | 316/3 |
| +M1 | NORM | mean over 3 fits | 2146 | 883 | 2954/3 | 619/3 | 72 |
| +M1 | MI | mean over 3 fits | 2146 | 449 | 1386 | 220 | 91 |
| +M1 | STTC | mean over 3 fits | 2146 | 421 | 1442 | 176 | 107 |
| +M1 | CD | mean over 3 fits | 2146 | 366 | 4663/3 | 290/3 | 129 |
| +M1 | HYP | mean over 3 fits | 2146 | 174 | 5321/3 | 313/3 | 94 |
| +M1-M2 | NORM | mean over 3 fits | 2146 | 2563/3 | 1024 | 167 | 302/3 |
| +M1-M2 | MI | mean over 3 fits | 2146 | 1282/3 | 4316/3 | 502/3 | 338/3 |
| +M1-M2 | STTC | mean over 3 fits | 2146 | 1247/3 | 4372/3 | 482/3 | 337/3 |
| +M1-M2 | CD | mean over 3 fits | 2146 | 376 | 4645/3 | 308/3 | 119 |
| +M1-M2 | HYP | mean over 3 fits | 2146 | 170 | 5299/3 | 335/3 | 98 |
| +M1-M3 | NORM | mean over 3 fits | 2146 | 863 | 3062/3 | 511/3 | 92 |
| +M1-M3 | MI | mean over 3 fits | 2146 | 420 | 4369/3 | 449/3 | 120 |
| +M1-M3 | STTC | mean over 3 fits | 2146 | 1249/3 | 1451 | 167 | 335/3 |
| +M1-M3 | CD | mean over 3 fits | 2146 | 1153/3 | 4613/3 | 340/3 | 332/3 |
| +M1-M3 | HYP | mean over 3 fits | 2146 | 161 | 1778 | 100 | 107 |
| +M1-M4 | NORM | mean over 3 fits | 2146 | 2585/3 | 3070/3 | 503/3 | 280/3 |
| +M1-M4 | MI | mean over 3 fits | 2146 | 1234/3 | 4381/3 | 437/3 | 386/3 |
| +M1-M4 | STTC | mean over 3 fits | 2146 | 1255/3 | 4328/3 | 526/3 | 329/3 |
| +M1-M4 | CD | mean over 3 fits | 2146 | 1147/3 | 1535 | 116 | 338/3 |
| +M1-M4 | HYP | mean over 3 fits | 2146 | 163 | 1772 | 106 | 105 |
| +M1-M5 | NORM | mean over 3 fits | 2146 | 864 | 3052/3 | 521/3 | 91 |
| +M1-M5 | MI | mean over 3 fits | 2146 | 1258/3 | 1454 | 152 | 362/3 |
| +M1-M5 | STTC | mean over 3 fits | 2146 | 1246/3 | 4363/3 | 491/3 | 338/3 |
| +M1-M5 | CD | mean over 3 fits | 2146 | 1133/3 | 4634/3 | 319/3 | 352/3 |
| +M1-M5 | HYP | mean over 3 fits | 2146 | 167 | 5339/3 | 295/3 | 101 |

### Table4a — PTB fold9 ablation metrics

| variant | label | aggregation | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Base | NORM | mean over 3 fits | 0.934560 | 0.909496 | 0.859894 | 0.802712 | 0.908901 | 0.820599 | 0.852391 | 0.864750 | 0.918433 |
| Base | MI | mean over 3 fits | 0.913507 | 0.803070 | 0.856943 | 0.701191 | 0.754938 | 0.891241 | 0.726621 | 0.823090 | 0.915427 |
| Base | STTC | mean over 3 fits | 0.922018 | 0.768361 | 0.865952 | 0.700208 | 0.797348 | 0.888340 | 0.745420 | 0.842844 | 0.930748 |
| Base | CD | mean over 3 fits | 0.921892 | 0.839470 | 0.888630 | 0.756970 | 0.762290 | 0.926509 | 0.759524 | 0.844399 | 0.928577 |
| Base | HYP | mean over 3 fits | 0.884762 | 0.596565 | 0.891426 | 0.567220 | 0.606965 | 0.932020 | 0.582418 | 0.769493 | 0.943423 |
| Base | macro | mean over 3 fits | 0.915348 | 0.783392 | 0.872569 | 0.705660 | 0.766088 | 0.891742 | 0.733275 | 0.828915 | 0.927321 |
| +M1 | NORM | mean over 3 fits | 0.946657 | 0.929637 | 0.870301 | 0.810584 | 0.924607 | 0.826756 | 0.863848 | 0.875682 | 0.931870 |
| +M1 | MI | mean over 3 fits | 0.926512 | 0.830240 | 0.855079 | 0.672736 | 0.831481 | 0.863014 | 0.742925 | 0.847248 | 0.938630 |
| +M1 | STTC | mean over 3 fits | 0.927497 | 0.784992 | 0.868127 | 0.705814 | 0.797348 | 0.891224 | 0.748267 | 0.844286 | 0.931091 |
| +M1 | CD | mean over 3 fits | 0.929045 | 0.849067 | 0.894843 | 0.791612 | 0.739394 | 0.941450 | 0.764396 | 0.840422 | 0.923386 |
| +M1 | HYP | mean over 3 fits | 0.902717 | 0.663994 | 0.907580 | 0.625756 | 0.649254 | 0.944444 | 0.636885 | 0.796849 | 0.949688 |
| +M1 | macro | mean over 3 fits | 0.926486 | 0.811586 | 0.879186 | 0.721301 | 0.788417 | 0.893378 | 0.751264 | 0.840897 | 0.934933 |
| +M1-M2 | NORM | mean over 3 fits | 0.946968 | 0.929807 | 0.875272 | 0.836682 | 0.894590 | 0.859782 | 0.864588 | 0.877186 | 0.910560 |
| +M1-M2 | MI | mean over 3 fits | 0.928069 | 0.838239 | 0.869525 | 0.718678 | 0.791358 | 0.895807 | 0.753233 | 0.843583 | 0.927382 |
| +M1-M2 | STTC | mean over 3 fits | 0.927410 | 0.781290 | 0.872787 | 0.721733 | 0.787247 | 0.900700 | 0.752576 | 0.843974 | 0.928593 |
| +M1-M2 | CD | mean over 3 fits | 0.929430 | 0.855089 | 0.896707 | 0.787844 | 0.759596 | 0.937815 | 0.772478 | 0.848706 | 0.928743 |
| +M1-M2 | HYP | mean over 3 fits | 0.905734 | 0.665007 | 0.902299 | 0.605475 | 0.634328 | 0.940540 | 0.618574 | 0.787434 | 0.947473 |
| +M1-M2 | macro | mean over 3 fits | 0.927522 | 0.813886 | 0.883318 | 0.734082 | 0.773424 | 0.906929 | 0.752290 | 0.840176 | 0.928550 |
| +M1-M3 | NORM | mean over 3 fits | 0.947456 | 0.932154 | 0.877757 | 0.835396 | 0.903665 | 0.856983 | 0.868088 | 0.880324 | 0.917423 |
| +M1-M3 | MI | mean over 3 fits | 0.933088 | 0.846298 | 0.874340 | 0.737405 | 0.777778 | 0.906808 | 0.756997 | 0.842293 | 0.923882 |
| +M1-M3 | STTC | mean over 3 fits | 0.925881 | 0.784801 | 0.870146 | 0.715813 | 0.788510 | 0.896786 | 0.749070 | 0.842648 | 0.928903 |
| +M1-M3 | CD | mean over 3 fits | 0.932185 | 0.856908 | 0.895620 | 0.773716 | 0.776431 | 0.931355 | 0.774264 | 0.853893 | 0.933001 |
| +M1-M3 | HYP | mean over 3 fits | 0.895307 | 0.649288 | 0.903541 | 0.616984 | 0.600746 | 0.946752 | 0.608645 | 0.773749 | 0.943242 |
| +M1-M3 | macro | mean over 3 fits | 0.926783 | 0.813890 | 0.884281 | 0.735863 | 0.769426 | 0.907737 | 0.751413 | 0.838581 | 0.929290 |
| +M1-M4 | NORM | mean over 3 fits | 0.946826 | 0.931750 | 0.878378 | 0.837411 | 0.902269 | 0.859222 | 0.868485 | 0.880745 | 0.916587 |
| +M1-M4 | MI | mean over 3 fits | 0.926148 | 0.834981 | 0.872165 | 0.739249 | 0.761728 | 0.909298 | 0.749992 | 0.835513 | 0.919073 |
| +M1-M4 | STTC | mean over 3 fits | 0.925434 | 0.785158 | 0.867195 | 0.704685 | 0.792298 | 0.891636 | 0.745885 | 0.841967 | 0.929371 |
| +M1-M4 | CD | mean over 3 fits | 0.927037 | 0.851927 | 0.893445 | 0.770313 | 0.772391 | 0.929740 | 0.769983 | 0.851065 | 0.931785 |
| +M1-M4 | HYP | mean over 3 fits | 0.893976 | 0.632625 | 0.901678 | 0.606303 | 0.608209 | 0.943557 | 0.606917 | 0.775883 | 0.944078 |
| +M1-M4 | macro | mean over 3 fits | 0.923884 | 0.807288 | 0.882572 | 0.731592 | 0.767379 | 0.906691 | 0.748252 | 0.837035 | 0.928179 |
| +M1-M5 | NORM | mean over 3 fits | 0.947637 | 0.930983 | 0.876670 | 0.832761 | 0.904712 | 0.854184 | 0.867153 | 0.879448 | 0.918067 |
| +M1-M5 | MI | mean over 3 fits | 0.922790 | 0.828863 | 0.872942 | 0.734409 | 0.776543 | 0.905355 | 0.754623 | 0.840949 | 0.923434 |
| +M1-M5 | STTC | mean over 3 fits | 0.928545 | 0.791470 | 0.871233 | 0.721819 | 0.786616 | 0.898846 | 0.750778 | 0.842731 | 0.928491 |
| +M1-M5 | CD | mean over 3 fits | 0.935602 | 0.866569 | 0.895775 | 0.781973 | 0.762963 | 0.935595 | 0.771633 | 0.849279 | 0.929480 |
| +M1-M5 | HYP | mean over 3 fits | 0.903947 | 0.654457 | 0.907114 | 0.633433 | 0.623134 | 0.947639 | 0.625369 | 0.785387 | 0.946415 |
| +M1-M5 | macro | mean over 3 fits | 0.927704 | 0.814469 | 0.884747 | 0.740879 | 0.770794 | 0.908324 | 0.753911 | 0.839559 | 0.929177 |

### Table3b — CPSC A/B128 paper-faithful ablation counts

| dataset | variant | label | aggregation | N | TP | TN | FP | FN |
|---|---|---|---|---|---|---|---|---|
| CPSC A | Base/MAT | CD | mean over 9 fits | 500 | 88 | 983/3 | 139/3 | 38 |
| CPSC A | Base/MAT | STTC | mean over 9 fits | 500 | 253/9 | 323 | 42 | 962/9 |
| CPSC B | Base/MAT | CD | mean over 9 fits | 500 | 232/3 | 3028/9 | 329/9 | 149/3 |
| CPSC B | Base/MAT | STTC | mean over 9 fits | 500 | 389/9 | 2783/9 | 502/9 | 826/9 |
| CPSC A | M1-M4/MAT | CD | mean over 9 fits | 500 | 613/9 | 338 | 36 | 521/9 |
| CPSC A | M1-M4/MAT | STTC | mean over 9 fits | 500 | 155/9 | 3052/9 | 233/9 | 1060/9 |
| CPSC B | M1-M4/MAT | CD | mean over 9 fits | 500 | 505/9 | 3092/9 | 265/9 | 638/9 |
| CPSC B | M1-M4/MAT | STTC | mean over 9 fits | 500 | 59/3 | 3035/9 | 250/9 | 346/3 |
| CPSC A | +M7 | CD | mean over 9 fits | 500 | 238/3 | 3107/9 | 259/9 | 140/3 |
| CPSC A | +M7 | STTC | mean over 9 fits | 500 | 224/9 | 3058/9 | 227/9 | 991/9 |
| CPSC B | +M7 | CD | mean over 9 fits | 500 | 69 | 3074/9 | 283/9 | 58 |
| CPSC B | +M7 | STTC | mean over 9 fits | 500 | 29 | 3028/9 | 257/9 | 106 |
| CPSC A | +M5 | CD | mean over 9 fits | 500 | 803/9 | 3061/9 | 305/9 | 331/9 |
| CPSC A | +M5 | STTC | mean over 9 fits | 500 | 377/9 | 2930/9 | 355/9 | 838/9 |
| CPSC B | +M5 | CD | mean over 9 fits | 500 | 709/9 | 3056/9 | 301/9 | 434/9 |
| CPSC B | +M5 | STTC | mean over 9 fits | 500 | 440/9 | 962/3 | 133/3 | 775/9 |
| CPSC A | M6 replacement | CD | mean over 9 fits | 500 | 904/9 | 2996/9 | 370/9 | 230/9 |
| CPSC A | M6 replacement | STTC | mean over 9 fits | 500 | 337/9 | 980/3 | 115/3 | 878/9 |
| CPSC B | M6 replacement | CD | mean over 9 fits | 500 | 814/9 | 1016/3 | 103/3 | 329/9 |
| CPSC B | M6 replacement | STTC | mean over 9 fits | 500 | 425/9 | 2843/9 | 442/9 | 790/9 |

### Table4b — CPSC A/B128 paper-faithful ablation metrics

| dataset | variant | label | aggregation | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CPSC A | Base/MAT | CD | mean over 9 fits | 0.887311 | 0.749730 | 0.831333 | 0.660832 | 0.698413 | 0.876114 | 0.676222 | 0.787263 | 0.896624 |
| CPSC A | Base/MAT | STTC | mean over 9 fits | 0.697965 | 0.388695 | 0.702222 | 0.394274 | 0.208230 | 0.884932 | 0.265392 | 0.546581 | 0.751907 |
| CPSC A | Base/MAT | macro | mean over 9 fits | 0.792638 | 0.569213 | 0.766778 | 0.527553 | 0.453322 | 0.880523 | 0.470807 | 0.666922 | 0.824266 |
| CPSC B | Base/MAT | CD | mean over 9 fits | 0.870096 | 0.705713 | 0.827556 | 0.686333 | 0.608924 | 0.901996 | 0.641708 | 0.755460 | 0.871852 |
| CPSC B | Base/MAT | STTC | mean over 9 fits | 0.696874 | 0.395486 | 0.704889 | 0.432816 | 0.320165 | 0.847184 | 0.359682 | 0.583674 | 0.772355 |
| CPSC B | Base/MAT | macro | mean over 9 fits | 0.783485 | 0.550600 | 0.766222 | 0.559575 | 0.464544 | 0.874590 | 0.500695 | 0.669567 | 0.822104 |
| CPSC A | M1-M4/MAT | CD | mean over 9 fits | 0.821820 | 0.628903 | 0.812222 | 0.658707 | 0.540564 | 0.903743 | 0.587575 | 0.722154 | 0.854959 |
| CPSC A | M1-M4/MAT | STTC | mean over 9 fits | 0.625863 | 0.345892 | 0.712667 | N/A | 0.127572 | 0.929072 | 0.130176 | 0.528322 | 0.745088 |
| CPSC A | M1-M4/MAT | macro | mean over 9 fits | 0.723841 | 0.487398 | 0.762444 | N/A | 0.334068 | 0.916407 | 0.358875 | 0.625238 | 0.800024 |
| CPSC B | M1-M4/MAT | CD | mean over 9 fits | 0.791866 | 0.588537 | 0.799333 | 0.661543 | 0.441820 | 0.921060 | 0.522496 | 0.681440 | 0.829849 |
| CPSC B | M1-M4/MAT | STTC | mean over 9 fits | 0.629586 | 0.359254 | 0.713778 | N/A | 0.145679 | 0.923896 | 0.141663 | 0.534788 | 0.749220 |
| CPSC B | M1-M4/MAT | macro | mean over 9 fits | 0.710726 | 0.473896 | 0.756556 | N/A | 0.293749 | 0.922478 | 0.332080 | 0.608114 | 0.789535 |
| CPSC A | +M7 | CD | mean over 9 fits | 0.851508 | 0.761953 | 0.849111 | 0.757497 | 0.629630 | 0.923054 | 0.679092 | 0.776342 | 0.881892 |
| CPSC A | +M7 | STTC | mean over 9 fits | 0.666937 | 0.402330 | 0.729333 | N/A | 0.184362 | 0.930898 | 0.214770 | 0.557630 | 0.758731 |
| CPSC A | +M7 | macro | mean over 9 fits | 0.759222 | 0.582141 | 0.789222 | N/A | 0.406996 | 0.926976 | 0.446931 | 0.666986 | 0.820312 |
| CPSC B | +M7 | CD | mean over 9 fits | 0.822970 | 0.720070 | 0.821111 | 0.713759 | 0.543307 | 0.915699 | 0.604909 | 0.729503 | 0.856181 |
| CPSC B | +M7 | STTC | mean over 9 fits | 0.675434 | 0.417773 | 0.730889 | N/A | 0.214815 | 0.921766 | 0.236278 | 0.568290 | 0.765263 |
| CPSC B | +M7 | macro | mean over 9 fits | 0.749202 | 0.568922 | 0.776000 | N/A | 0.379061 | 0.918732 | 0.420594 | 0.648897 | 0.810722 |
| CPSC A | +M5 | CD | mean over 9 fits | 0.878599 | 0.784679 | 0.858667 | 0.732986 | 0.708113 | 0.909388 | 0.715580 | 0.808750 | 0.903287 |
| CPSC A | +M5 | STTC | mean over 9 fits | 0.729153 | 0.473416 | 0.734889 | 0.518044 | 0.310288 | 0.891933 | 0.373755 | 0.601111 | 0.778885 |
| CPSC A | +M5 | macro | mean over 9 fits | 0.803876 | 0.629047 | 0.796778 | 0.625515 | 0.509200 | 0.900661 | 0.544667 | 0.704930 | 0.841086 |
| CPSC B | +M5 | CD | mean over 9 fits | 0.843199 | 0.743863 | 0.836667 | 0.716136 | 0.620297 | 0.910337 | 0.659359 | 0.765317 | 0.876051 |
| CPSC B | +M5 | STTC | mean over 9 fits | 0.732382 | 0.489625 | 0.739111 | 0.525368 | 0.362140 | 0.878539 | 0.409786 | 0.620339 | 0.790579 |
| CPSC B | +M5 | macro | mean over 9 fits | 0.787790 | 0.616744 | 0.787889 | 0.620752 | 0.491219 | 0.894438 | 0.534572 | 0.692828 | 0.833315 |
| CPSC A | M6 replacement | CD | mean over 9 fits | 0.924031 | 0.780382 | 0.866667 | 0.712679 | 0.797178 | 0.890077 | 0.750923 | 0.843628 | 0.929108 |
| CPSC A | M6 replacement | STTC | mean over 9 fits | 0.736060 | 0.466821 | 0.728222 | 0.476854 | 0.277366 | 0.894977 | 0.332553 | 0.586172 | 0.772004 |
| CPSC A | M6 replacement | macro | mean over 9 fits | 0.830045 | 0.623601 | 0.797444 | 0.594766 | 0.537272 | 0.892527 | 0.541738 | 0.714900 | 0.850556 |
| CPSC B | M6 replacement | CD | mean over 9 fits | 0.920441 | 0.811820 | 0.858222 | 0.727900 | 0.712161 | 0.907954 | 0.717941 | 0.810057 | 0.903049 |
| CPSC B | M6 replacement | STTC | mean over 9 fits | 0.734280 | 0.466777 | 0.726222 | 0.499271 | 0.349794 | 0.865449 | 0.385136 | 0.607622 | 0.785354 |
| CPSC B | M6 replacement | macro | mean over 9 fits | 0.827361 | 0.639298 | 0.792222 | 0.613585 | 0.530978 | 0.886701 | 0.551539 | 0.708839 | 0.844201 |

## RESULTS3 — transfer TEST

**128 labels are primary;64/256 descriptive. CPSC/Georgia: previously exposed test cohort. Chapman-Ningbo: unexposed external test (N = 18,025).**

### Table5 — counts, means over nine episodes

| dataset | exposure | model | budget | aggregation | label | N | TP | TN | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|
| CPSC | previously exposed test cohort | Base | 128 | mean over 9 fits | CD | 3860 | 6146/9 | 23113/9 | 2375/9 | 3106/9 |
| CPSC | previously exposed test cohort | Base | 128 | mean over 9 fits | STTC | 3860 | 2569/9 | 22517/9 | 3745/9 | 5909/9 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | CD | 3860 | 2237/3 | 23411/9 | 2077/9 | 847/3 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | STTC | 3860 | 3451/9 | 7648/3 | 1106/3 | 5027/9 |
| CPSC | previously exposed test cohort | Five-view | 128 | mean over 9 fits | CD | 3860 | 6701/9 | 23419/9 | 2069/9 | 2551/9 |
| CPSC | previously exposed test cohort | Five-view | 128 | mean over 9 fits | STTC | 3860 | 3613/9 | 7603/3 | 1151/3 | 4865/9 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | CD | 3860 | 6724/9 | 7802/3 | 694/3 | 2528/9 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | STTC | 3860 | 3617/9 | 23360/9 | 2902/9 | 4861/9 |
| CPSC | previously exposed test cohort | Base | 64 | mean over 9 fits | CD | 3860 | 1976/3 | 7783/3 | 713/3 | 1108/3 |
| CPSC | previously exposed test cohort | Base | 64 | mean over 9 fits | STTC | 3860 | 3176/9 | 2414 | 504 | 5302/9 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | CD | 3860 | 6910/9 | 22426/9 | 3062/9 | 2342/9 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | STTC | 3860 | 1216/3 | 2465 | 453 | 1610/3 |
| CPSC | previously exposed test cohort | Five-view | 64 | mean over 9 fits | CD | 3860 | 738 | 23086/9 | 2402/9 | 290 |
| CPSC | previously exposed test cohort | Five-view | 64 | mean over 9 fits | STTC | 3860 | 4022/9 | 21685/9 | 4577/9 | 4456/9 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | CD | 3860 | 6677/9 | 23159/9 | 2329/9 | 2575/9 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | STTC | 3860 | 1394/3 | 22111/9 | 4151/9 | 1432/3 |
| CPSC | previously exposed test cohort | Base | 256 | mean over 9 fits | CD | 3860 | 2027/3 | 23224/9 | 2264/9 | 1057/3 |
| CPSC | previously exposed test cohort | Base | 256 | mean over 9 fits | STTC | 3860 | 2878/9 | 22142/9 | 4120/9 | 5600/9 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | CD | 3860 | 6758/9 | 23788/9 | 1700/9 | 2494/9 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | STTC | 3860 | 443 | 22669/9 | 3593/9 | 499 |
| CPSC | previously exposed test cohort | Five-view | 256 | mean over 9 fits | CD | 3860 | 6691/9 | 23773/9 | 1715/9 | 2561/9 |
| CPSC | previously exposed test cohort | Five-view | 256 | mean over 9 fits | STTC | 3860 | 4036/9 | 22832/9 | 3430/9 | 4442/9 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | CD | 3860 | 6926/9 | 7864/3 | 632/3 | 2326/9 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | STTC | 3860 | 4277/9 | 23056/9 | 3206/9 | 4201/9 |
| Georgia | previously exposed test cohort | Base | 128 | mean over 9 fits | CD | 4081 | 1195/3 | 8944/3 | 1139/3 | 965/3 |
| Georgia | previously exposed test cohort | Base | 128 | mean over 9 fits | STTC | 4081 | 3562/3 | 5137/3 | 1778/3 | 1766/3 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | CD | 4081 | 3973/9 | 8953/3 | 1130/3 | 2507/9 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | STTC | 4081 | 11141/9 | 1718 | 587 | 4843/9 |
| Georgia | previously exposed test cohort | Five-view | 128 | mean over 9 fits | CD | 4081 | 1370/3 | 8951/3 | 1132/3 | 790/3 |
| Georgia | previously exposed test cohort | Five-view | 128 | mean over 9 fits | STTC | 4081 | 11167/9 | 15091/9 | 5654/9 | 4817/9 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | CD | 4081 | 4345/9 | 8944/3 | 1139/3 | 2135/9 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | STTC | 4081 | 3773/3 | 15019/9 | 5726/9 | 1555/3 |
| Georgia | previously exposed test cohort | Base | 64 | mean over 9 fits | CD | 4081 | 3892/9 | 8837/3 | 1246/3 | 2588/9 |
| Georgia | previously exposed test cohort | Base | 64 | mean over 9 fits | STTC | 4081 | 10507/9 | 15865/9 | 4880/9 | 5477/9 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | CD | 4081 | 4075/9 | 8777/3 | 1306/3 | 2405/9 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | STTC | 4081 | 11560/9 | 14683/9 | 6062/9 | 4424/9 |
| Georgia | previously exposed test cohort | Five-view | 64 | mean over 9 fits | CD | 4081 | 4315/9 | 26341/9 | 3908/9 | 2165/9 |
| Georgia | previously exposed test cohort | Five-view | 64 | mean over 9 fits | STTC | 4081 | 11579/9 | 1629 | 676 | 4405/9 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | CD | 4081 | 4496/9 | 8765/3 | 1318/3 | 1984/9 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | STTC | 4081 | 11588/9 | 14521/9 | 6224/9 | 4396/9 |
| Georgia | previously exposed test cohort | Base | 256 | mean over 9 fits | CD | 4081 | 3326/9 | 9080/3 | 1003/3 | 3154/9 |
| Georgia | previously exposed test cohort | Base | 256 | mean over 9 fits | STTC | 4081 | 11012/9 | 15302/9 | 5443/9 | 4972/9 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | CD | 4081 | 3512/9 | 9284/3 | 799/3 | 2968/9 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | STTC | 4081 | 1281 | 15643/9 | 5102/9 | 495 |
| Georgia | previously exposed test cohort | Five-view | 256 | mean over 9 fits | CD | 4081 | 3596/9 | 27716/9 | 2533/9 | 2884/9 |
| Georgia | previously exposed test cohort | Five-view | 256 | mean over 9 fits | STTC | 4081 | 1278 | 15347/9 | 5398/9 | 498 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | CD | 4081 | 3776/9 | 27659/9 | 2590/9 | 2704/9 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | STTC | 4081 | 11357/9 | 15790/9 | 4955/9 | 4627/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | mean over 9 fits | CD | 18025 | 8720/9 | 46361/3 | 2620/3 | 6562/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | mean over 9 fits | STTC | 18025 | 16901/9 | 110012/9 | 16204/9 | 19108/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | mean over 9 fits | CD | 18025 | 8671/9 | 46811/3 | 2170/3 | 6611/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | mean over 9 fits | STTC | 18025 | 19288/9 | 110185/9 | 16031/9 | 16721/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | mean over 9 fits | CD | 18025 | 8299/9 | 140686/9 | 6257/9 | 6983/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | mean over 9 fits | STTC | 18025 | 6607/3 | 110390/9 | 15826/9 | 5396/3 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | mean over 9 fits | CD | 18025 | 957 | 140053/9 | 6890/9 | 741 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | mean over 9 fits | STTC | 18025 | 21842/9 | 109822/9 | 16394/9 | 14167/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | mean over 9 fits | CD | 18025 | 8737/9 | 138608/9 | 8335/9 | 6545/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | mean over 9 fits | STTC | 18025 | 5539/3 | 110276/9 | 15940/9 | 6464/3 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | mean over 9 fits | CD | 18025 | 9055/9 | 138761/9 | 8182/9 | 6227/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | mean over 9 fits | STTC | 18025 | 19033/9 | 109307/9 | 16909/9 | 16976/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | mean over 9 fits | CD | 18025 | 9149/9 | 138011/9 | 8932/9 | 6133/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | mean over 9 fits | STTC | 18025 | 20348/9 | 107749/9 | 18467/9 | 15661/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | mean over 9 fits | CD | 18025 | 3226/3 | 136043/9 | 10900/9 | 1868/3 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | mean over 9 fits | STTC | 18025 | 7073/3 | 108332/9 | 17884/9 | 4930/3 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | mean over 9 fits | CD | 18025 | 8168/9 | 140657/9 | 6286/9 | 7114/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | mean over 9 fits | STTC | 18025 | 15626/9 | 110608/9 | 15608/9 | 20383/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | mean over 9 fits | CD | 18025 | 2612/3 | 15889 | 438 | 2482/3 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | mean over 9 fits | STTC | 18025 | 17837/9 | 113258/9 | 12958/9 | 18172/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | mean over 9 fits | CD | 18025 | 7717/9 | 47492/3 | 1489/3 | 7565/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | mean over 9 fits | STTC | 18025 | 18980/9 | 112241/9 | 13975/9 | 17029/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | mean over 9 fits | CD | 18025 | 7946/9 | 142343/9 | 4600/9 | 7336/9 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | mean over 9 fits | STTC | 18025 | 7099/3 | 37234/3 | 4838/3 | 4904/3 |

### Table6 — per-label and macro metrics

| dataset | exposure | model | budget | aggregation | label | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV | AUROC_CI95 | AP_CI95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CPSC | previously exposed test cohort | Base | 128 | mean over 9 fits | CD | 0.885006 | 0.766058 | 0.842228 | 0.726859 | 0.664289 | 0.906819 | 0.691402 | 0.785554 | 0.882006 | N/A | N/A |
| CPSC | previously exposed test cohort | Base | 128 | mean over 9 fits | STTC | 0.710231 | 0.375112 | 0.722107 | 0.407391 | 0.303020 | 0.857399 | 0.338234 | 0.580209 | 0.793036 | N/A | N/A |
| CPSC | previously exposed test cohort | Base | 128 | mean over 9 fits | macro | 0.797619 | 0.570585 | 0.782168 | 0.567125 | 0.483654 | 0.882109 | 0.514818 | 0.682881 | 0.837521 | [0.7869912511753218, 0.8078154818801115] | [0.5528427243504662, 0.5898459918425366] |
| CPSC | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | CD | 0.921168 | 0.847489 | 0.867070 | 0.772777 | 0.725357 | 0.918511 | 0.743306 | 0.821934 | 0.903110 | N/A | N/A |
| CPSC | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | STTC | 0.759218 | 0.477173 | 0.759787 | 0.514664 | 0.407054 | 0.873658 | 0.448990 | 0.640356 | 0.820911 | N/A | N/A |
| CPSC | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | macro | 0.840193 | 0.662331 | 0.813428 | 0.643721 | 0.566205 | 0.896084 | 0.596148 | 0.731145 | 0.862011 | [0.8306599091971233, 0.849349345313334] | [0.6454693415554282, 0.6804490438339634] |
| CPSC | previously exposed test cohort | Five-view | 128 | mean over 9 fits | CD | 0.916491 | 0.825275 | 0.867012 | 0.768124 | 0.724276 | 0.918825 | 0.742658 | 0.821550 | 0.902522 | N/A | N/A |
| CPSC | previously exposed test cohort | Five-view | 128 | mean over 9 fits | STTC | 0.771857 | 0.476739 | 0.760564 | 0.517415 | 0.426162 | 0.868517 | 0.450149 | 0.647340 | 0.826514 | N/A | N/A |
| CPSC | previously exposed test cohort | Five-view | 128 | mean over 9 fits | macro | 0.844174 | 0.651007 | 0.813788 | 0.642770 | 0.575219 | 0.893671 | 0.596404 | 0.734445 | 0.864518 | [0.8345455654881372, 0.8533377641060025] | [0.6334242803012573, 0.6701350313525699] |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | CD | 0.922352 | 0.836161 | 0.867300 | 0.768389 | 0.726762 | 0.918315 | 0.743075 | 0.822538 | 0.903611 | N/A | N/A |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | STTC | 0.784637 | 0.529840 | 0.776540 | 0.573506 | 0.426634 | 0.889498 | 0.470763 | 0.658066 | 0.829733 | N/A | N/A |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | macro | 0.853495 | 0.683000 | 0.821920 | 0.670947 | 0.576698 | 0.903906 | 0.606919 | 0.740302 | 0.866672 | [0.8440014988096578, 0.8626154515423523] | [0.6644282479213817, 0.7022532762620416] |
| CPSC | previously exposed test cohort | Base | 64 | mean over 9 fits | CD | 0.885439 | 0.766229 | 0.842746 | 0.743470 | 0.640726 | 0.916078 | 0.684245 | 0.778402 | 0.875973 | N/A | N/A |
| CPSC | previously exposed test cohort | Base | 64 | mean over 9 fits | STTC | 0.714379 | 0.379277 | 0.716811 | 0.410603 | 0.374617 | 0.827279 | 0.387850 | 0.600948 | 0.804691 | N/A | N/A |
| CPSC | previously exposed test cohort | Base | 64 | mean over 9 fits | macro | 0.799909 | 0.572753 | 0.779778 | 0.577036 | 0.507671 | 0.871679 | 0.536047 | 0.689675 | 0.840332 | [0.7894328561735374, 0.8100769285816923] | [0.5550412491028943, 0.5921504219009048] |
| CPSC | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | CD | 0.894077 | 0.801325 | 0.844444 | 0.702671 | 0.746866 | 0.879865 | 0.719336 | 0.813365 | 0.906525 | N/A | N/A |
| CPSC | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | STTC | 0.728856 | 0.439387 | 0.743610 | 0.474233 | 0.430290 | 0.844757 | 0.439402 | 0.637523 | 0.823584 | N/A | N/A |
| CPSC | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | macro | 0.811467 | 0.620356 | 0.794027 | 0.588452 | 0.588578 | 0.862311 | 0.579369 | 0.725444 | 0.865054 | [0.8015371991954167, 0.8211027141017809] | [0.6033113554742724, 0.6388964701444406] |
| CPSC | previously exposed test cohort | Five-view | 64 | mean over 9 fits | CD | 0.891218 | 0.776584 | 0.855728 | 0.740022 | 0.717899 | 0.905760 | 0.725235 | 0.811829 | 0.899294 | N/A | N/A |
| CPSC | previously exposed test cohort | Five-view | 64 | mean over 9 fits | STTC | 0.753029 | 0.444470 | 0.739983 | 0.470366 | 0.474404 | 0.825718 | 0.463193 | 0.650061 | 0.831868 | N/A | N/A |
| CPSC | previously exposed test cohort | Five-view | 64 | mean over 9 fits | macro | 0.822123 | 0.610527 | 0.797855 | 0.605194 | 0.596152 | 0.865739 | 0.594214 | 0.730945 | 0.865581 | [0.812191731044674, 0.8316184593044401] | [0.5928422113809805, 0.6301013044428478] |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | CD | 0.897345 | 0.781304 | 0.858837 | 0.750514 | 0.721682 | 0.908624 | 0.730528 | 0.815153 | 0.901241 | N/A | N/A |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | STTC | 0.768869 | 0.490909 | 0.756851 | 0.504731 | 0.493277 | 0.841939 | 0.492447 | 0.667608 | 0.838974 | N/A | N/A |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | macro | 0.833107 | 0.636107 | 0.807844 | 0.627622 | 0.607479 | 0.875281 | 0.611487 | 0.741380 | 0.870107 | [0.8234360142338881, 0.8425222453865903] | [0.6174745200416817, 0.6561995036883663] |
| CPSC | previously exposed test cohort | Base | 256 | mean over 9 fits | CD | 0.884634 | 0.764259 | 0.843552 | 0.729039 | 0.657263 | 0.911174 | 0.691080 | 0.784219 | 0.879903 | N/A | N/A |
| CPSC | previously exposed test cohort | Base | 256 | mean over 9 fits | STTC | 0.711508 | 0.376335 | 0.720207 | 0.411716 | 0.339467 | 0.843119 | 0.371637 | 0.591293 | 0.798181 | N/A | N/A |
| CPSC | previously exposed test cohort | Base | 256 | mean over 9 fits | macro | 0.798071 | 0.570297 | 0.781880 | 0.570377 | 0.498365 | 0.877147 | 0.531359 | 0.687756 | 0.839042 | [0.7875032242645101, 0.808329178596882] | [0.5524680328002264, 0.5897325790310172] |
| CPSC | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | CD | 0.931825 | 0.868460 | 0.879275 | 0.801357 | 0.730437 | 0.933302 | 0.762789 | 0.831869 | 0.905400 | N/A | N/A |
| CPSC | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | STTC | 0.773107 | 0.509175 | 0.767300 | 0.528138 | 0.470276 | 0.863186 | 0.495278 | 0.666731 | 0.834998 | N/A | N/A |
| CPSC | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | macro | 0.852466 | 0.688818 | 0.823287 | 0.664747 | 0.600356 | 0.898244 | 0.629033 | 0.749300 | 0.870199 | [0.8431295246269168, 0.8613321708401412] | [0.6720218390576047, 0.7065466505909087] |
| CPSC | previously exposed test cohort | Five-view | 256 | mean over 9 fits | CD | 0.927950 | 0.853418 | 0.876914 | 0.796147 | 0.723195 | 0.932713 | 0.757711 | 0.827954 | 0.902812 | N/A | N/A |
| CPSC | previously exposed test cohort | Five-view | 256 | mean over 9 fits | STTC | 0.781583 | 0.503376 | 0.773402 | 0.541140 | 0.476056 | 0.869393 | 0.504340 | 0.672724 | 0.837574 | N/A | N/A |
| CPSC | previously exposed test cohort | Five-view | 256 | mean over 9 fits | macro | 0.854766 | 0.678397 | 0.825158 | 0.668644 | 0.599625 | 0.901053 | 0.631026 | 0.750339 | 0.870193 | [0.8453480068080972, 0.8637249094902221] | [0.6608244187164889, 0.6972198540316243] |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | CD | 0.932631 | 0.858899 | 0.878469 | 0.785382 | 0.748595 | 0.925612 | 0.766121 | 0.837103 | 0.910400 | N/A | N/A |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | STTC | 0.790909 | 0.544329 | 0.786788 | 0.574234 | 0.504482 | 0.877922 | 0.535566 | 0.691202 | 0.846014 | N/A | N/A |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | macro | 0.861770 | 0.701614 | 0.832628 | 0.679808 | 0.626539 | 0.901767 | 0.650843 | 0.764153 | 0.878207 | [0.8524844114752145, 0.8706398555689071] | [0.6834609341200353, 0.7203284544941047] |
| Georgia | previously exposed test cohort | Base | 128 | mean over 9 fits | CD | 0.850526 | 0.528600 | 0.828147 | 0.515064 | 0.553241 | 0.887038 | 0.530672 | 0.720139 | 0.902925 | N/A | N/A |
| Georgia | previously exposed test cohort | Base | 128 | mean over 9 fits | STTC | 0.769405 | 0.703498 | 0.710528 | 0.669368 | 0.668544 | 0.742878 | 0.666669 | 0.705711 | 0.745981 | N/A | N/A |
| Georgia | previously exposed test cohort | Base | 128 | mean over 9 fits | macro | 0.809966 | 0.616049 | 0.769338 | 0.592216 | 0.610892 | 0.814958 | 0.598671 | 0.712925 | 0.824453 | [0.8000921597072275, 0.8197085284520245] | [0.5952579052466739, 0.6376710917613402] |
| Georgia | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | CD | 0.871742 | 0.590014 | 0.839446 | 0.542332 | 0.613117 | 0.887930 | 0.573953 | 0.750524 | 0.914792 | N/A | N/A |
| Georgia | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | STTC | 0.791144 | 0.713335 | 0.724305 | 0.679937 | 0.697010 | 0.745336 | 0.687242 | 0.721173 | 0.762304 | N/A | N/A |
| Georgia | previously exposed test cohort | Flat CNN | 128 | mean over 9 fits | macro | 0.831443 | 0.651675 | 0.781875 | 0.611134 | 0.655063 | 0.816633 | 0.630598 | 0.735848 | 0.838548 | [0.8225259396845837, 0.8401283006487713] | [0.6319909431003319, 0.6727999707679421] |
| Georgia | previously exposed test cohort | Five-view | 128 | mean over 9 fits | CD | 0.884399 | 0.578786 | 0.843012 | 0.550023 | 0.634259 | 0.887732 | 0.586468 | 0.760996 | 0.919288 | N/A | N/A |
| Georgia | previously exposed test cohort | Five-view | 128 | mean over 9 fits | STTC | 0.775099 | 0.694872 | 0.714912 | 0.665906 | 0.698636 | 0.727452 | 0.680171 | 0.713044 | 0.759728 | N/A | N/A |
| Georgia | previously exposed test cohort | Five-view | 128 | mean over 9 fits | macro | 0.829749 | 0.636829 | 0.778962 | 0.607965 | 0.666448 | 0.807592 | 0.633319 | 0.737020 | 0.839508 | [0.8210429555220468, 0.8382325307171681] | [0.616500526163673, 0.6581468502681013] |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | CD | 0.891304 | 0.595739 | 0.848839 | 0.561444 | 0.670525 | 0.887038 | 0.609600 | 0.778781 | 0.926532 | N/A | N/A |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | STTC | 0.778548 | 0.704051 | 0.717090 | 0.666982 | 0.708146 | 0.723982 | 0.684748 | 0.716064 | 0.765036 | N/A | N/A |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | mean over 9 fits | macro | 0.834926 | 0.649895 | 0.782964 | 0.614213 | 0.689335 | 0.805510 | 0.647174 | 0.747422 | 0.845784 | [0.8265201911803479, 0.8431853244028596] | [0.6297881986046693, 0.6709404855571555] |
| Georgia | previously exposed test cohort | Base | 64 | mean over 9 fits | CD | 0.856564 | 0.543050 | 0.827766 | 0.514803 | 0.600617 | 0.876426 | 0.550656 | 0.738521 | 0.911533 | N/A | N/A |
| Georgia | previously exposed test cohort | Base | 64 | mean over 9 fits | STTC | 0.776543 | 0.706732 | 0.718016 | 0.684255 | 0.657345 | 0.764763 | 0.668153 | 0.711054 | 0.745952 | N/A | N/A |
| Georgia | previously exposed test cohort | Base | 64 | mean over 9 fits | macro | 0.816553 | 0.624891 | 0.772891 | 0.599529 | 0.628981 | 0.820594 | 0.609405 | 0.724788 | 0.828742 | [0.807300004314521, 0.8258389809407499] | [0.6045654703410535, 0.646212786835013] |
| Georgia | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | CD | 0.859958 | 0.567263 | 0.827847 | 0.521777 | 0.628858 | 0.870475 | 0.561495 | 0.749667 | 0.917548 | N/A | N/A |
| Georgia | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | STTC | 0.778417 | 0.693544 | 0.714504 | 0.657593 | 0.723223 | 0.707785 | 0.687447 | 0.715504 | 0.770239 | N/A | N/A |
| Georgia | previously exposed test cohort | Flat CNN | 64 | mean over 9 fits | macro | 0.819187 | 0.630404 | 0.771175 | 0.589685 | 0.676041 | 0.789130 | 0.624471 | 0.732585 | 0.843894 | [0.8102294137144088, 0.8279991840168602] | [0.6115313335369149, 0.6509747646440942] |
| Georgia | previously exposed test cohort | Five-view | 64 | mean over 9 fits | CD | 0.875779 | 0.573565 | 0.834654 | 0.532407 | 0.665895 | 0.870806 | 0.585323 | 0.768350 | 0.925171 | N/A | N/A |
| Georgia | previously exposed test cohort | Five-view | 64 | mean over 9 fits | STTC | 0.773698 | 0.693178 | 0.714422 | 0.655767 | 0.724412 | 0.706725 | 0.688232 | 0.715568 | 0.769091 | N/A | N/A |
| Georgia | previously exposed test cohort | Five-view | 64 | mean over 9 fits | macro | 0.824738 | 0.633372 | 0.774538 | 0.594087 | 0.695153 | 0.788765 | 0.636778 | 0.741959 | 0.847131 | [0.8159423079394269, 0.833331934769249] | [0.6133900373127694, 0.6545698812270052] |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | CD | 0.881291 | 0.583700 | 0.838329 | 0.538265 | 0.693827 | 0.869285 | 0.601184 | 0.781556 | 0.930803 | N/A | N/A |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | STTC | 0.769045 | 0.692159 | 0.710855 | 0.651082 | 0.724975 | 0.699976 | 0.685660 | 0.712475 | 0.767978 | N/A | N/A |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | mean over 9 fits | macro | 0.825168 | 0.637930 | 0.774592 | 0.594674 | 0.709401 | 0.784630 | 0.643422 | 0.747016 | 0.849391 | [0.8166391686262038, 0.8336139087412101] | [0.6181894905472249, 0.6585159424058802] |
| Georgia | previously exposed test cohort | Base | 256 | mean over 9 fits | CD | 0.850433 | 0.529598 | 0.832203 | 0.526001 | 0.513272 | 0.900526 | 0.518792 | 0.706899 | 0.896297 | N/A | N/A |
| Georgia | previously exposed test cohort | Base | 256 | mean over 9 fits | STTC | 0.772961 | 0.707119 | 0.716437 | 0.669537 | 0.688939 | 0.737624 | 0.678721 | 0.713281 | 0.755178 | N/A | N/A |
| Georgia | previously exposed test cohort | Base | 256 | mean over 9 fits | macro | 0.811697 | 0.618358 | 0.774320 | 0.597769 | 0.601105 | 0.819075 | 0.598757 | 0.710090 | 0.825737 | [0.8018614337468268, 0.8214296855465267] | [0.5975135030731449, 0.6400319604683032] |
| Georgia | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | CD | 0.881333 | 0.628578 | 0.853930 | 0.596713 | 0.541975 | 0.920758 | 0.566852 | 0.731367 | 0.903765 | N/A | N/A |
| Georgia | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | STTC | 0.804929 | 0.735568 | 0.739797 | 0.694866 | 0.721284 | 0.754061 | 0.706975 | 0.737673 | 0.778756 | N/A | N/A |
| Georgia | previously exposed test cohort | Flat CNN | 256 | mean over 9 fits | macro | 0.843131 | 0.682073 | 0.796864 | 0.645789 | 0.631630 | 0.837409 | 0.636913 | 0.734520 | 0.841261 | [0.8341925347953824, 0.8515981819354006] | [0.6625671298416049, 0.702547480963314] |
| Georgia | previously exposed test cohort | Five-view | 256 | mean over 9 fits | CD | 0.893353 | 0.629175 | 0.852514 | 0.588586 | 0.554938 | 0.916262 | 0.569926 | 0.735600 | 0.905864 | N/A | N/A |
| Georgia | previously exposed test cohort | Five-view | 256 | mean over 9 fits | STTC | 0.791941 | 0.716655 | 0.731003 | 0.681562 | 0.719595 | 0.739793 | 0.699456 | 0.729694 | 0.774362 | N/A | N/A |
| Georgia | previously exposed test cohort | Five-view | 256 | mean over 9 fits | macro | 0.842647 | 0.672915 | 0.791759 | 0.635074 | 0.637266 | 0.828027 | 0.634691 | 0.732647 | 0.840113 | [0.8340756557751224, 0.8510629531743972] | [0.652825976560984, 0.6929458701799941] |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | CD | 0.898514 | 0.655048 | 0.855863 | 0.593549 | 0.582716 | 0.914377 | 0.587638 | 0.748547 | 0.910992 | N/A | N/A |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | STTC | 0.800847 | 0.737496 | 0.739116 | 0.698560 | 0.710523 | 0.761147 | 0.702764 | 0.735835 | 0.774726 | N/A | N/A |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | mean over 9 fits | macro | 0.849681 | 0.696272 | 0.797490 | 0.646054 | 0.646620 | 0.837762 | 0.645201 | 0.742191 | 0.842859 | [0.8412307816092505, 0.8579946836883624] | [0.6764208467141192, 0.7162622080033775] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | mean over 9 fits | CD | 0.884172 | 0.550422 | 0.911099 | 0.528629 | 0.570606 | 0.946510 | 0.547479 | 0.758558 | 0.954973 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | mean over 9 fits | STTC | 0.779794 | 0.446585 | 0.782327 | 0.510075 | 0.469355 | 0.871617 | 0.487790 | 0.670486 | 0.852259 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | mean over 9 fits | macro | 0.831983 | 0.498503 | 0.846713 | 0.519352 | 0.519980 | 0.909063 | 0.517634 | 0.714522 | 0.903616 | [0.8264027026002739, 0.8376255955951158] | [0.484907488036561, 0.5129841504954862] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | mean over 9 fits | CD | 0.896579 | 0.627006 | 0.919119 | 0.578359 | 0.567400 | 0.955697 | 0.569892 | 0.761548 | 0.955083 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | mean over 9 fits | STTC | 0.815362 | 0.523341 | 0.798108 | 0.547206 | 0.535644 | 0.872988 | 0.540196 | 0.704316 | 0.868417 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | mean over 9 fits | macro | 0.855970 | 0.575173 | 0.858613 | 0.562782 | 0.551522 | 0.914342 | 0.555044 | 0.732932 | 0.911750 | [0.8510379043715086, 0.8607355727734295] | [0.5625055361382616, 0.5882281038825534] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | mean over 9 fits | CD | 0.906490 | 0.609353 | 0.918385 | 0.577922 | 0.543057 | 0.957419 | 0.556390 | 0.750238 | 0.952760 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | mean over 9 fits | STTC | 0.824142 | 0.540221 | 0.802657 | 0.557850 | 0.550446 | 0.874612 | 0.552841 | 0.712529 | 0.872272 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | mean over 9 fits | macro | 0.865316 | 0.574787 | 0.860521 | 0.567886 | 0.546751 | 0.916015 | 0.554615 | 0.731383 | 0.912516 | [0.8606865330082427, 0.8698285023102186] | [0.5618055932438162, 0.5882825221250774] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | mean over 9 fits | CD | 0.906189 | 0.583955 | 0.916419 | 0.565197 | 0.563604 | 0.953111 | 0.560329 | 0.758358 | 0.954596 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | mean over 9 fits | STTC | 0.836563 | 0.569643 | 0.811613 | 0.573701 | 0.606571 | 0.870112 | 0.587815 | 0.738341 | 0.886049 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | mean over 9 fits | macro | 0.871376 | 0.576799 | 0.864016 | 0.569449 | 0.585087 | 0.911611 | 0.574072 | 0.748349 | 0.920322 | [0.8669212299657493, 0.8757915756979986] | [0.5637651197442501, 0.5906296372941992] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | mean over 9 fits | CD | 0.881641 | 0.542859 | 0.908276 | 0.516923 | 0.571718 | 0.943277 | 0.540529 | 0.757498 | 0.954951 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | mean over 9 fits | STTC | 0.778237 | 0.447257 | 0.782204 | 0.509877 | 0.461468 | 0.873709 | 0.483452 | 0.667588 | 0.850668 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | mean over 9 fits | macro | 0.829939 | 0.495058 | 0.845240 | 0.513400 | 0.516593 | 0.908493 | 0.511991 | 0.712543 | 0.902810 | [0.8244487512376638, 0.8354699832589029] | [0.48149314714047503, 0.509524575438877] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | mean over 9 fits | CD | 0.872073 | 0.595579 | 0.911179 | 0.530556 | 0.592527 | 0.944319 | 0.557672 | 0.768423 | 0.957086 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | mean over 9 fits | STTC | 0.797717 | 0.496450 | 0.791123 | 0.532456 | 0.528562 | 0.866031 | 0.528241 | 0.697297 | 0.865855 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | mean over 9 fits | macro | 0.834895 | 0.546015 | 0.851151 | 0.531506 | 0.560545 | 0.905175 | 0.542957 | 0.732860 | 0.911471 | [0.8292567955331971, 0.8402613702494943] | [0.5333407215357385, 0.5592411735460977] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | mean over 9 fits | CD | 0.893348 | 0.590409 | 0.907135 | 0.511631 | 0.598678 | 0.939215 | 0.549969 | 0.768946 | 0.957460 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | mean over 9 fits | STTC | 0.809091 | 0.512872 | 0.789626 | 0.524568 | 0.565081 | 0.853687 | 0.543645 | 0.709384 | 0.873190 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | mean over 9 fits | macro | 0.851220 | 0.551640 | 0.848380 | 0.518099 | 0.581880 | 0.896451 | 0.546807 | 0.739165 | 0.915325 | [0.8462355236304894, 0.8560642363139834] | [0.5388988208418499, 0.5650648951156965] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | mean over 9 fits | CD | 0.879842 | 0.547852 | 0.898265 | 0.479331 | 0.633294 | 0.925822 | 0.542775 | 0.779558 | 0.960454 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | mean over 9 fits | STTC | 0.821682 | 0.533172 | 0.798588 | 0.544371 | 0.589269 | 0.858306 | 0.564878 | 0.723788 | 0.880011 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | mean over 9 fits | macro | 0.850762 | 0.540512 | 0.848427 | 0.511851 | 0.611282 | 0.892064 | 0.553826 | 0.751673 | 0.920233 | [0.8456874273706734, 0.8557801946181297] | [0.5278324674108387, 0.5540382845084029] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | mean over 9 fits | CD | 0.885905 | 0.555130 | 0.917399 | 0.571952 | 0.534485 | 0.957222 | 0.549028 | 0.745853 | 0.951913 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | mean over 9 fits | STTC | 0.772185 | 0.434036 | 0.778141 | 0.499202 | 0.433947 | 0.876339 | 0.463026 | 0.655143 | 0.844663 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | mean over 9 fits | macro | 0.829045 | 0.494583 | 0.847770 | 0.535577 | 0.484216 | 0.916780 | 0.506027 | 0.700498 | 0.898288 | [0.8233708086590109, 0.8346968673743366] | [0.48074845102954034, 0.5091619373670643] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | mean over 9 fits | CD | 0.911243 | 0.648637 | 0.929801 | 0.685956 | 0.512760 | 0.973173 | 0.578437 | 0.742967 | 0.950601 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | mean over 9 fits | STTC | 0.824393 | 0.546585 | 0.808106 | 0.579464 | 0.495348 | 0.897335 | 0.533004 | 0.696342 | 0.861908 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | mean over 9 fits | macro | 0.867818 | 0.597611 | 0.868954 | 0.632710 | 0.504054 | 0.935254 | 0.555720 | 0.719654 | 0.906255 | [0.863139667737725, 0.8722873504517419] | [0.5849541574935471, 0.6106473526266076] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | mean over 9 fits | CD | 0.912521 | 0.621544 | 0.925831 | 0.649764 | 0.504973 | 0.969600 | 0.560455 | 0.737287 | 0.949691 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | mean over 9 fits | STTC | 0.829491 | 0.552601 | 0.808883 | 0.577847 | 0.527090 | 0.889277 | 0.549281 | 0.708184 | 0.868578 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | mean over 9 fits | macro | 0.871006 | 0.587073 | 0.867357 | 0.613805 | 0.516032 | 0.929439 | 0.554868 | 0.722735 | 0.909134 | [0.8665287955494922, 0.8754537699524229] | [0.5740875887261448, 0.6008039725996298] |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | mean over 9 fits | CD | 0.915382 | 0.621199 | 0.926423 | 0.656539 | 0.519958 | 0.968695 | 0.570715 | 0.744327 | 0.951103 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | mean over 9 fits | STTC | 0.840635 | 0.587335 | 0.819843 | 0.596559 | 0.591435 | 0.885007 | 0.592667 | 0.738221 | 0.883808 | N/A | N/A |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | mean over 9 fits | macro | 0.878009 | 0.604267 | 0.873133 | 0.626549 | 0.555697 | 0.926851 | 0.581691 | 0.741274 | 0.917455 | [0.8735567298362709, 0.8824135547602305] | [0.5909860144854017, 0.6181031016306745] |

## Registered primary contrasts

| contrast | dataset | metric | budget | difference | CI95 | CI99_375 | valid | verdict | exposure |
|---|---|---|---|---|---|---|---|---|---|
| P1 | PTB-XL | AUROC | N/A | 0.003811 | [0.0012795450712769138, 0.006464389635696976] | [0.0002833615145633871, 0.007441964150638555] | 10000 | Positive difference supported within the eight-primary family. | previously exposed test cohort |
| P2 | PTB-XL | AUROC | N/A | 0.015560 | [0.011257919491040887, 0.019866861013433896] | [0.009470942073283188, 0.021585256383141457] | 10000 | Positive difference supported within the eight-primary family. | previously exposed test cohort |
| P3 | CPSC | AP | 128 | 0.031993 | [0.024596291622165034, 0.03911574042290008] | [0.02172447439620547, 0.0418319552785151] | 10000 | Positive difference supported within the eight-primary family. | previously exposed test cohort |
| P4 | CPSC | AP | 128 | 0.112415 | [0.09846546831638416, 0.12604529596521954] | [0.0923258173363878, 0.1315082646286567] | 10000 | Positive difference supported within the eight-primary family. | previously exposed test cohort |
| P5 | Georgia | AP | 128 | 0.013066 | [0.0066304120130722234, 0.019829693976279393] | [0.003910731807966179, 0.022276983867986856] | 10000 | Positive difference supported within the eight-primary family. | previously exposed test cohort |
| P6 | Georgia | AP | 128 | 0.033846 | [0.018946898791953038, 0.04926029132208015] | [0.012723615926405729, 0.05508011658650906] | 10000 | Positive difference supported within the eight-primary family. | previously exposed test cohort |
| P7 | Chapman-Ningbo | AP | 128 | 0.002012 | [-0.0028307079348300805, 0.0069037804818241864] | [-0.004678590093689495, 0.008691254313968735] | 10000 | No superiority established; interval includes zero. | unexposed external test (N = 18,025) |
| P8 | Chapman-Ningbo | AP | 128 | 0.078296 | [0.06947745761034045, 0.08683899948540245] | [0.06639116319936922, 0.0901262422847689] | 10000 | Positive difference supported within the eight-primary family. | unexposed external test (N = 18,025) |

- **P1** PTB-XL, Five-view + M5 minus Five-view: 0.003811;95% [0.0012795450712769138, 0.006464389635696976];99.375% [0.0002833615145633871, 0.007441964150638555]. Positive difference supported within the eight-primary family.
- **P2** PTB-XL, Five-view + M5 minus Base: 0.015560;95% [0.011257919491040887, 0.019866861013433896];99.375% [0.009470942073283188, 0.021585256383141457]. Positive difference supported within the eight-primary family.
- **P3** CPSC, Transfer Proposed minus Five-view: 0.031993;95% [0.024596291622165034, 0.03911574042290008];99.375% [0.02172447439620547, 0.0418319552785151]. Positive difference supported within the eight-primary family.
- **P4** CPSC, Transfer Proposed minus Base: 0.112415;95% [0.09846546831638416, 0.12604529596521954];99.375% [0.0923258173363878, 0.1315082646286567]. Positive difference supported within the eight-primary family.
- **P5** Georgia, Transfer Proposed minus Five-view: 0.013066;95% [0.0066304120130722234, 0.019829693976279393];99.375% [0.003910731807966179, 0.022276983867986856]. Positive difference supported within the eight-primary family.
- **P6** Georgia, Transfer Proposed minus Base: 0.033846;95% [0.018946898791953038, 0.04926029132208015];99.375% [0.012723615926405729, 0.05508011658650906]. Positive difference supported within the eight-primary family.
- **P7** Chapman-Ningbo, Transfer Proposed minus Five-view: 0.002012;95% [-0.0028307079348300805, 0.0069037804818241864];99.375% [-0.004678590093689495, 0.008691254313968735]. No superiority established; interval includes zero.
- **P8** Chapman-Ningbo, Transfer Proposed minus Base: 0.078296;95% [0.06947745761034045, 0.08683899948540245];99.375% [0.06639116319936922, 0.0901262422847689]. Positive difference supported within the eight-primary family.

## Descriptive Proposed minus Flat CNN

| dataset | metric | budget | difference | CI95 | valid | verdict |
|---|---|---|---|---|---|---|
| CPSC | AP | 128 | 0.020669 | [0.01161971291014422, 0.029525634262237695] | 10000 | Descriptive only; positive95% interval. |
| Georgia | AP | 128 | -0.001780 | [-0.011407680918268399, 0.0077005078075101305] | 10000 | Descriptive only; interval includes zero. |
| Chapman-Ningbo | AP | 128 | 0.001626 | [-0.0050780580761664385, 0.008591434909465942] | 10000 | Descriptive only; interval includes zero. |

## Appendix — per-episode transfer count rows

| dataset | exposure | model | budget | seed | draw | label | threshold | N | TP | TN | FP | FN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CPSC | previously exposed test cohort | Base | 128 | 15101 | 16101 | CD | 0.500000 | 3860 | 646 | 2632 | 200 | 382 |
| CPSC | previously exposed test cohort | Base | 128 | 15101 | 16101 | STTC | 0.500000 | 3860 | 365 | 2408 | 510 | 577 |
| CPSC | previously exposed test cohort | Base | 128 | 15101 | 16102 | CD | 0.500000 | 3860 | 740 | 2492 | 340 | 288 |
| CPSC | previously exposed test cohort | Base | 128 | 15101 | 16102 | STTC | 0.500000 | 3860 | 193 | 2636 | 282 | 749 |
| CPSC | previously exposed test cohort | Base | 128 | 15101 | 16103 | CD | 0.500000 | 3860 | 680 | 2594 | 238 | 348 |
| CPSC | previously exposed test cohort | Base | 128 | 15101 | 16103 | STTC | 0.500000 | 3860 | 351 | 2348 | 570 | 591 |
| CPSC | previously exposed test cohort | Base | 128 | 15102 | 16101 | CD | 0.500000 | 3860 | 632 | 2617 | 215 | 396 |
| CPSC | previously exposed test cohort | Base | 128 | 15102 | 16101 | STTC | 0.500000 | 3860 | 378 | 2402 | 516 | 564 |
| CPSC | previously exposed test cohort | Base | 128 | 15102 | 16102 | CD | 0.500000 | 3860 | 755 | 2448 | 384 | 273 |
| CPSC | previously exposed test cohort | Base | 128 | 15102 | 16102 | STTC | 0.500000 | 3860 | 165 | 2677 | 241 | 777 |
| CPSC | previously exposed test cohort | Base | 128 | 15102 | 16103 | CD | 0.500000 | 3860 | 662 | 2596 | 236 | 366 |
| CPSC | previously exposed test cohort | Base | 128 | 15102 | 16103 | STTC | 0.500000 | 3860 | 293 | 2469 | 449 | 649 |
| CPSC | previously exposed test cohort | Base | 128 | 15103 | 16101 | CD | 0.500000 | 3860 | 644 | 2652 | 180 | 384 |
| CPSC | previously exposed test cohort | Base | 128 | 15103 | 16101 | STTC | 0.500000 | 3860 | 367 | 2410 | 508 | 575 |
| CPSC | previously exposed test cohort | Base | 128 | 15103 | 16102 | CD | 0.500000 | 3860 | 743 | 2447 | 385 | 285 |
| CPSC | previously exposed test cohort | Base | 128 | 15103 | 16102 | STTC | 0.500000 | 3860 | 139 | 2724 | 194 | 803 |
| CPSC | previously exposed test cohort | Base | 128 | 15103 | 16103 | CD | 0.500000 | 3860 | 644 | 2635 | 197 | 384 |
| CPSC | previously exposed test cohort | Base | 128 | 15103 | 16103 | STTC | 0.500000 | 3860 | 318 | 2443 | 475 | 624 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15101 | 16101 | CD | 0.500000 | 3860 | 634 | 2732 | 100 | 394 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15101 | 16101 | STTC | 0.500000 | 3860 | 487 | 2544 | 374 | 455 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15101 | 16102 | CD | 0.500000 | 3860 | 834 | 2530 | 302 | 194 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15101 | 16102 | STTC | 0.500000 | 3860 | 281 | 2711 | 207 | 661 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15101 | 16103 | CD | 0.500000 | 3860 | 686 | 2684 | 148 | 342 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15101 | 16103 | STTC | 0.500000 | 3860 | 379 | 2534 | 384 | 563 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15102 | 16101 | CD | 0.500000 | 3860 | 735 | 2617 | 215 | 293 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15102 | 16101 | STTC | 0.500000 | 3860 | 453 | 2476 | 442 | 489 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15102 | 16102 | CD | 0.500000 | 3860 | 831 | 2426 | 406 | 197 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15102 | 16102 | STTC | 0.500000 | 3860 | 305 | 2632 | 286 | 637 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15102 | 16103 | CD | 0.500000 | 3860 | 757 | 2581 | 251 | 271 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15102 | 16103 | STTC | 0.500000 | 3860 | 443 | 2384 | 534 | 499 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15103 | 16101 | CD | 0.500000 | 3860 | 697 | 2682 | 150 | 331 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15103 | 16101 | STTC | 0.500000 | 3860 | 447 | 2502 | 416 | 495 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15103 | 16102 | CD | 0.500000 | 3860 | 833 | 2509 | 323 | 195 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15103 | 16102 | STTC | 0.500000 | 3860 | 298 | 2666 | 252 | 644 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15103 | 16103 | CD | 0.500000 | 3860 | 704 | 2650 | 182 | 324 |
| CPSC | previously exposed test cohort | Flat CNN | 128 | 15103 | 16103 | STTC | 0.500000 | 3860 | 358 | 2495 | 423 | 584 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15101 | 16101 | CD | 0.500000 | 3860 | 665 | 2672 | 160 | 363 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15101 | 16101 | STTC | 0.500000 | 3860 | 526 | 2402 | 516 | 416 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15101 | 16102 | CD | 0.500000 | 3860 | 847 | 2518 | 314 | 181 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15101 | 16102 | STTC | 0.500000 | 3860 | 294 | 2711 | 207 | 648 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15101 | 16103 | CD | 0.500000 | 3860 | 735 | 2604 | 228 | 293 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15101 | 16103 | STTC | 0.500000 | 3860 | 494 | 2422 | 496 | 448 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15102 | 16101 | CD | 0.500000 | 3860 | 692 | 2685 | 147 | 336 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15102 | 16101 | STTC | 0.500000 | 3860 | 515 | 2471 | 447 | 427 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15102 | 16102 | CD | 0.500000 | 3860 | 826 | 2530 | 302 | 202 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15102 | 16102 | STTC | 0.500000 | 3860 | 270 | 2732 | 186 | 672 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15102 | 16103 | CD | 0.500000 | 3860 | 707 | 2649 | 183 | 321 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15102 | 16103 | STTC | 0.500000 | 3860 | 530 | 2402 | 516 | 412 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15103 | 16101 | CD | 0.500000 | 3860 | 685 | 2644 | 188 | 343 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15103 | 16101 | STTC | 0.500000 | 3860 | 478 | 2392 | 526 | 464 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15103 | 16102 | CD | 0.500000 | 3860 | 808 | 2530 | 302 | 220 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15103 | 16102 | STTC | 0.500000 | 3860 | 135 | 2774 | 144 | 807 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15103 | 16103 | CD | 0.500000 | 3860 | 736 | 2587 | 245 | 292 |
| CPSC | previously exposed test cohort | Five-view | 128 | 15103 | 16103 | STTC | 0.500000 | 3860 | 371 | 2503 | 415 | 571 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16101 | CD | 0.500000 | 3860 | 653 | 2692 | 140 | 375 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16101 | STTC | 0.500000 | 3860 | 462 | 2519 | 399 | 480 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16102 | CD | 0.500000 | 3860 | 854 | 2507 | 325 | 174 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16102 | STTC | 0.500000 | 3860 | 274 | 2748 | 170 | 668 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16103 | CD | 0.500000 | 3860 | 666 | 2648 | 184 | 362 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16103 | STTC | 0.500000 | 3860 | 459 | 2405 | 513 | 483 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16101 | CD | 0.500000 | 3860 | 693 | 2670 | 162 | 335 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16101 | STTC | 0.500000 | 3860 | 415 | 2632 | 286 | 527 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16102 | CD | 0.500000 | 3860 | 835 | 2515 | 317 | 193 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16102 | STTC | 0.500000 | 3860 | 190 | 2800 | 118 | 752 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16103 | CD | 0.500000 | 3860 | 772 | 2602 | 230 | 256 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16103 | STTC | 0.500000 | 3860 | 588 | 2307 | 611 | 354 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16101 | CD | 0.500000 | 3860 | 670 | 2650 | 182 | 358 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16101 | STTC | 0.500000 | 3860 | 511 | 2598 | 320 | 431 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16102 | CD | 0.500000 | 3860 | 842 | 2522 | 310 | 186 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16102 | STTC | 0.500000 | 3860 | 266 | 2777 | 141 | 676 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16103 | CD | 0.500000 | 3860 | 739 | 2600 | 232 | 289 |
| CPSC | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16103 | STTC | 0.500000 | 3860 | 452 | 2574 | 344 | 490 |
| CPSC | previously exposed test cohort | Base | 64 | 15101 | 16101 | CD | 0.500000 | 3860 | 643 | 2635 | 197 | 385 |
| CPSC | previously exposed test cohort | Base | 64 | 15101 | 16101 | STTC | 0.500000 | 3860 | 459 | 2268 | 650 | 483 |
| CPSC | previously exposed test cohort | Base | 64 | 15101 | 16102 | CD | 0.500000 | 3860 | 728 | 2497 | 335 | 300 |
| CPSC | previously exposed test cohort | Base | 64 | 15101 | 16102 | STTC | 0.500000 | 3860 | 318 | 2485 | 433 | 624 |
| CPSC | previously exposed test cohort | Base | 64 | 15101 | 16103 | CD | 0.500000 | 3860 | 625 | 2654 | 178 | 403 |
| CPSC | previously exposed test cohort | Base | 64 | 15101 | 16103 | STTC | 0.500000 | 3860 | 318 | 2399 | 519 | 624 |
| CPSC | previously exposed test cohort | Base | 64 | 15102 | 16101 | CD | 0.500000 | 3860 | 633 | 2633 | 199 | 395 |
| CPSC | previously exposed test cohort | Base | 64 | 15102 | 16101 | STTC | 0.500000 | 3860 | 468 | 2279 | 639 | 474 |
| CPSC | previously exposed test cohort | Base | 64 | 15102 | 16102 | CD | 0.500000 | 3860 | 724 | 2480 | 352 | 304 |
| CPSC | previously exposed test cohort | Base | 64 | 15102 | 16102 | STTC | 0.500000 | 3860 | 344 | 2467 | 451 | 598 |
| CPSC | previously exposed test cohort | Base | 64 | 15102 | 16103 | CD | 0.500000 | 3860 | 582 | 2682 | 150 | 446 |
| CPSC | previously exposed test cohort | Base | 64 | 15102 | 16103 | STTC | 0.500000 | 3860 | 287 | 2459 | 459 | 655 |
| CPSC | previously exposed test cohort | Base | 64 | 15103 | 16101 | CD | 0.500000 | 3860 | 627 | 2668 | 164 | 401 |
| CPSC | previously exposed test cohort | Base | 64 | 15103 | 16101 | STTC | 0.500000 | 3860 | 448 | 2313 | 605 | 494 |
| CPSC | previously exposed test cohort | Base | 64 | 15103 | 16102 | CD | 0.500000 | 3860 | 741 | 2433 | 399 | 287 |
| CPSC | previously exposed test cohort | Base | 64 | 15103 | 16102 | STTC | 0.500000 | 3860 | 282 | 2539 | 379 | 660 |
| CPSC | previously exposed test cohort | Base | 64 | 15103 | 16103 | CD | 0.500000 | 3860 | 625 | 2667 | 165 | 403 |
| CPSC | previously exposed test cohort | Base | 64 | 15103 | 16103 | STTC | 0.500000 | 3860 | 252 | 2517 | 401 | 690 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15101 | 16101 | CD | 0.500000 | 3860 | 674 | 2621 | 211 | 354 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15101 | 16101 | STTC | 0.500000 | 3860 | 541 | 2345 | 573 | 401 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15101 | 16102 | CD | 0.500000 | 3860 | 851 | 2251 | 581 | 177 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15101 | 16102 | STTC | 0.500000 | 3860 | 401 | 2544 | 374 | 541 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15101 | 16103 | CD | 0.500000 | 3860 | 717 | 2626 | 206 | 311 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15101 | 16103 | STTC | 0.500000 | 3860 | 253 | 2642 | 276 | 689 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15102 | 16101 | CD | 0.500000 | 3860 | 710 | 2573 | 259 | 318 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15102 | 16101 | STTC | 0.500000 | 3860 | 568 | 2177 | 741 | 374 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15102 | 16102 | CD | 0.500000 | 3860 | 831 | 2350 | 482 | 197 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15102 | 16102 | STTC | 0.500000 | 3860 | 377 | 2506 | 412 | 565 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15102 | 16103 | CD | 0.500000 | 3860 | 773 | 2519 | 313 | 255 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15102 | 16103 | STTC | 0.500000 | 3860 | 306 | 2532 | 386 | 636 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15103 | 16101 | CD | 0.500000 | 3860 | 716 | 2568 | 264 | 312 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15103 | 16101 | STTC | 0.500000 | 3860 | 575 | 2261 | 657 | 367 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15103 | 16102 | CD | 0.500000 | 3860 | 851 | 2368 | 464 | 177 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15103 | 16102 | STTC | 0.500000 | 3860 | 411 | 2508 | 410 | 531 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15103 | 16103 | CD | 0.500000 | 3860 | 787 | 2550 | 282 | 241 |
| CPSC | previously exposed test cohort | Flat CNN | 64 | 15103 | 16103 | STTC | 0.500000 | 3860 | 216 | 2670 | 248 | 726 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15101 | 16101 | CD | 0.500000 | 3860 | 669 | 2628 | 204 | 359 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15101 | 16101 | STTC | 0.500000 | 3860 | 584 | 2174 | 744 | 358 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15101 | 16102 | CD | 0.500000 | 3860 | 846 | 2460 | 372 | 182 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15101 | 16102 | STTC | 0.500000 | 3860 | 499 | 2467 | 451 | 443 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15101 | 16103 | CD | 0.500000 | 3860 | 743 | 2600 | 232 | 285 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15101 | 16103 | STTC | 0.500000 | 3860 | 385 | 2500 | 418 | 557 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15102 | 16101 | CD | 0.500000 | 3860 | 659 | 2683 | 149 | 369 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15102 | 16101 | STTC | 0.500000 | 3860 | 621 | 2178 | 740 | 321 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15102 | 16102 | CD | 0.500000 | 3860 | 809 | 2480 | 352 | 219 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15102 | 16102 | STTC | 0.500000 | 3860 | 406 | 2498 | 420 | 536 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15102 | 16103 | CD | 0.500000 | 3860 | 691 | 2621 | 211 | 337 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15102 | 16103 | STTC | 0.500000 | 3860 | 382 | 2529 | 389 | 560 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15103 | 16101 | CD | 0.500000 | 3860 | 676 | 2612 | 220 | 352 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15103 | 16101 | STTC | 0.500000 | 3860 | 568 | 2215 | 703 | 374 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15103 | 16102 | CD | 0.500000 | 3860 | 797 | 2453 | 379 | 231 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15103 | 16102 | STTC | 0.500000 | 3860 | 282 | 2603 | 315 | 660 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15103 | 16103 | CD | 0.500000 | 3860 | 752 | 2549 | 283 | 276 |
| CPSC | previously exposed test cohort | Five-view | 64 | 15103 | 16103 | STTC | 0.500000 | 3860 | 295 | 2521 | 397 | 647 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16101 | CD | 0.500000 | 3860 | 679 | 2619 | 213 | 349 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16101 | STTC | 0.500000 | 3860 | 578 | 2216 | 702 | 364 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16102 | CD | 0.500000 | 3860 | 856 | 2432 | 400 | 172 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16102 | STTC | 0.500000 | 3860 | 391 | 2583 | 335 | 551 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16103 | CD | 0.500000 | 3860 | 676 | 2688 | 144 | 352 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16103 | STTC | 0.500000 | 3860 | 399 | 2465 | 453 | 543 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16101 | CD | 0.500000 | 3860 | 677 | 2652 | 180 | 351 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16101 | STTC | 0.500000 | 3860 | 574 | 2319 | 599 | 368 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16102 | CD | 0.500000 | 3860 | 823 | 2495 | 337 | 205 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16102 | STTC | 0.500000 | 3860 | 381 | 2534 | 384 | 561 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16103 | CD | 0.500000 | 3860 | 685 | 2669 | 163 | 343 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16103 | STTC | 0.500000 | 3860 | 378 | 2544 | 374 | 564 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16101 | CD | 0.500000 | 3860 | 676 | 2609 | 223 | 352 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16101 | STTC | 0.500000 | 3860 | 654 | 2341 | 577 | 288 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16102 | CD | 0.500000 | 3860 | 856 | 2385 | 447 | 172 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16102 | STTC | 0.500000 | 3860 | 448 | 2543 | 375 | 494 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16103 | CD | 0.500000 | 3860 | 749 | 2610 | 222 | 279 |
| CPSC | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16103 | STTC | 0.500000 | 3860 | 379 | 2566 | 352 | 563 |
| CPSC | previously exposed test cohort | Base | 256 | 15101 | 16101 | CD | 0.500000 | 3860 | 691 | 2563 | 269 | 337 |
| CPSC | previously exposed test cohort | Base | 256 | 15101 | 16101 | STTC | 0.500000 | 3860 | 326 | 2473 | 445 | 616 |
| CPSC | previously exposed test cohort | Base | 256 | 15101 | 16102 | CD | 0.500000 | 3860 | 686 | 2589 | 243 | 342 |
| CPSC | previously exposed test cohort | Base | 256 | 15101 | 16102 | STTC | 0.500000 | 3860 | 322 | 2480 | 438 | 620 |
| CPSC | previously exposed test cohort | Base | 256 | 15101 | 16103 | CD | 0.500000 | 3860 | 685 | 2580 | 252 | 343 |
| CPSC | previously exposed test cohort | Base | 256 | 15101 | 16103 | STTC | 0.500000 | 3860 | 351 | 2353 | 565 | 591 |
| CPSC | previously exposed test cohort | Base | 256 | 15102 | 16101 | CD | 0.500000 | 3860 | 652 | 2583 | 249 | 376 |
| CPSC | previously exposed test cohort | Base | 256 | 15102 | 16101 | STTC | 0.500000 | 3860 | 361 | 2444 | 474 | 581 |
| CPSC | previously exposed test cohort | Base | 256 | 15102 | 16102 | CD | 0.500000 | 3860 | 681 | 2563 | 269 | 347 |
| CPSC | previously exposed test cohort | Base | 256 | 15102 | 16102 | STTC | 0.500000 | 3860 | 316 | 2475 | 443 | 626 |
| CPSC | previously exposed test cohort | Base | 256 | 15102 | 16103 | CD | 0.500000 | 3860 | 644 | 2619 | 213 | 384 |
| CPSC | previously exposed test cohort | Base | 256 | 15102 | 16103 | STTC | 0.500000 | 3860 | 278 | 2461 | 457 | 664 |
| CPSC | previously exposed test cohort | Base | 256 | 15103 | 16101 | CD | 0.500000 | 3860 | 679 | 2578 | 254 | 349 |
| CPSC | previously exposed test cohort | Base | 256 | 15103 | 16101 | STTC | 0.500000 | 3860 | 312 | 2502 | 416 | 630 |
| CPSC | previously exposed test cohort | Base | 256 | 15103 | 16102 | CD | 0.500000 | 3860 | 690 | 2554 | 278 | 338 |
| CPSC | previously exposed test cohort | Base | 256 | 15103 | 16102 | STTC | 0.500000 | 3860 | 306 | 2503 | 415 | 636 |
| CPSC | previously exposed test cohort | Base | 256 | 15103 | 16103 | CD | 0.500000 | 3860 | 673 | 2595 | 237 | 355 |
| CPSC | previously exposed test cohort | Base | 256 | 15103 | 16103 | STTC | 0.500000 | 3860 | 306 | 2451 | 467 | 636 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15101 | 16101 | CD | 0.500000 | 3860 | 710 | 2688 | 144 | 318 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15101 | 16101 | STTC | 0.500000 | 3860 | 495 | 2573 | 345 | 447 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15101 | 16102 | CD | 0.500000 | 3860 | 775 | 2644 | 188 | 253 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15101 | 16102 | STTC | 0.500000 | 3860 | 484 | 2546 | 372 | 458 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15101 | 16103 | CD | 0.500000 | 3860 | 664 | 2722 | 110 | 364 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15101 | 16103 | STTC | 0.500000 | 3860 | 547 | 2392 | 526 | 395 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15102 | 16101 | CD | 0.500000 | 3860 | 774 | 2640 | 192 | 254 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15102 | 16101 | STTC | 0.500000 | 3860 | 445 | 2510 | 408 | 497 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15102 | 16102 | CD | 0.500000 | 3860 | 795 | 2584 | 248 | 233 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15102 | 16102 | STTC | 0.500000 | 3860 | 434 | 2535 | 383 | 508 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15102 | 16103 | CD | 0.500000 | 3860 | 768 | 2596 | 236 | 260 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15102 | 16103 | STTC | 0.500000 | 3860 | 443 | 2411 | 507 | 499 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15103 | 16101 | CD | 0.500000 | 3860 | 745 | 2658 | 174 | 283 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15103 | 16101 | STTC | 0.500000 | 3860 | 412 | 2611 | 307 | 530 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15103 | 16102 | CD | 0.500000 | 3860 | 794 | 2610 | 222 | 234 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15103 | 16102 | STTC | 0.500000 | 3860 | 349 | 2616 | 302 | 593 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15103 | 16103 | CD | 0.500000 | 3860 | 733 | 2646 | 186 | 295 |
| CPSC | previously exposed test cohort | Flat CNN | 256 | 15103 | 16103 | STTC | 0.500000 | 3860 | 378 | 2475 | 443 | 564 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15101 | 16101 | CD | 0.500000 | 3860 | 723 | 2659 | 173 | 305 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15101 | 16101 | STTC | 0.500000 | 3860 | 527 | 2524 | 394 | 415 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15101 | 16102 | CD | 0.500000 | 3860 | 772 | 2632 | 200 | 256 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15101 | 16102 | STTC | 0.500000 | 3860 | 434 | 2624 | 294 | 508 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15101 | 16103 | CD | 0.500000 | 3860 | 745 | 2649 | 183 | 283 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15101 | 16103 | STTC | 0.500000 | 3860 | 520 | 2411 | 507 | 422 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15102 | 16101 | CD | 0.500000 | 3860 | 748 | 2663 | 169 | 280 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15102 | 16101 | STTC | 0.500000 | 3860 | 491 | 2532 | 386 | 451 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15102 | 16102 | CD | 0.500000 | 3860 | 790 | 2623 | 209 | 238 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15102 | 16102 | STTC | 0.500000 | 3860 | 429 | 2600 | 318 | 513 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15102 | 16103 | CD | 0.500000 | 3860 | 722 | 2656 | 176 | 306 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15102 | 16103 | STTC | 0.500000 | 3860 | 461 | 2525 | 393 | 481 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15103 | 16101 | CD | 0.500000 | 3860 | 731 | 2631 | 201 | 297 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15103 | 16101 | STTC | 0.500000 | 3860 | 474 | 2487 | 431 | 468 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15103 | 16102 | CD | 0.500000 | 3860 | 745 | 2645 | 187 | 283 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15103 | 16102 | STTC | 0.500000 | 3860 | 341 | 2603 | 315 | 601 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15103 | 16103 | CD | 0.500000 | 3860 | 715 | 2615 | 217 | 313 |
| CPSC | previously exposed test cohort | Five-view | 256 | 15103 | 16103 | STTC | 0.500000 | 3860 | 359 | 2526 | 392 | 583 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16101 | CD | 0.500000 | 3860 | 730 | 2632 | 200 | 298 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16101 | STTC | 0.500000 | 3860 | 462 | 2584 | 334 | 480 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16102 | CD | 0.500000 | 3860 | 798 | 2612 | 220 | 230 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16102 | STTC | 0.500000 | 3860 | 421 | 2645 | 273 | 521 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16103 | CD | 0.500000 | 3860 | 723 | 2600 | 232 | 305 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16103 | STTC | 0.500000 | 3860 | 472 | 2464 | 454 | 470 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16101 | CD | 0.500000 | 3860 | 771 | 2665 | 167 | 257 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16101 | STTC | 0.500000 | 3860 | 496 | 2588 | 330 | 446 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16102 | CD | 0.500000 | 3860 | 816 | 2615 | 217 | 212 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16102 | STTC | 0.500000 | 3860 | 401 | 2637 | 281 | 541 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16103 | CD | 0.500000 | 3860 | 785 | 2642 | 190 | 243 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16103 | STTC | 0.500000 | 3860 | 480 | 2450 | 468 | 462 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16101 | CD | 0.500000 | 3860 | 722 | 2641 | 191 | 306 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16101 | STTC | 0.500000 | 3860 | 542 | 2601 | 317 | 400 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16102 | CD | 0.500000 | 3860 | 811 | 2596 | 236 | 217 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16102 | STTC | 0.500000 | 3860 | 523 | 2574 | 344 | 419 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16103 | CD | 0.500000 | 3860 | 770 | 2589 | 243 | 258 |
| CPSC | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16103 | STTC | 0.500000 | 3860 | 480 | 2513 | 405 | 462 |
| Georgia | previously exposed test cohort | Base | 128 | 15101 | 16101 | CD | 0.500000 | 4081 | 394 | 2997 | 364 | 326 |
| Georgia | previously exposed test cohort | Base | 128 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1171 | 1675 | 630 | 605 |
| Georgia | previously exposed test cohort | Base | 128 | 15101 | 16102 | CD | 0.500000 | 4081 | 438 | 2897 | 464 | 282 |
| Georgia | previously exposed test cohort | Base | 128 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1005 | 1858 | 447 | 771 |
| Georgia | previously exposed test cohort | Base | 128 | 15101 | 16103 | CD | 0.500000 | 4081 | 378 | 3036 | 325 | 342 |
| Georgia | previously exposed test cohort | Base | 128 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1222 | 1596 | 709 | 554 |
| Georgia | previously exposed test cohort | Base | 128 | 15102 | 16101 | CD | 0.500000 | 4081 | 372 | 3025 | 336 | 348 |
| Georgia | previously exposed test cohort | Base | 128 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1253 | 1643 | 662 | 523 |
| Georgia | previously exposed test cohort | Base | 128 | 15102 | 16102 | CD | 0.500000 | 4081 | 453 | 2871 | 490 | 267 |
| Georgia | previously exposed test cohort | Base | 128 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1038 | 1844 | 461 | 738 |
| Georgia | previously exposed test cohort | Base | 128 | 15102 | 16103 | CD | 0.500000 | 4081 | 366 | 3009 | 352 | 354 |
| Georgia | previously exposed test cohort | Base | 128 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1297 | 1560 | 745 | 479 |
| Georgia | previously exposed test cohort | Base | 128 | 15103 | 16101 | CD | 0.500000 | 4081 | 325 | 3100 | 261 | 395 |
| Georgia | previously exposed test cohort | Base | 128 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1269 | 1715 | 590 | 507 |
| Georgia | previously exposed test cohort | Base | 128 | 15103 | 16102 | CD | 0.500000 | 4081 | 457 | 2902 | 459 | 263 |
| Georgia | previously exposed test cohort | Base | 128 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1119 | 1848 | 457 | 657 |
| Georgia | previously exposed test cohort | Base | 128 | 15103 | 16103 | CD | 0.500000 | 4081 | 402 | 2995 | 366 | 318 |
| Georgia | previously exposed test cohort | Base | 128 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1312 | 1672 | 633 | 464 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15101 | 16101 | CD | 0.500000 | 4081 | 454 | 2993 | 368 | 266 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1218 | 1755 | 550 | 558 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15101 | 16102 | CD | 0.500000 | 4081 | 422 | 2978 | 383 | 298 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1124 | 1886 | 419 | 652 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15101 | 16103 | CD | 0.500000 | 4081 | 432 | 3005 | 356 | 288 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1327 | 1651 | 654 | 449 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15102 | 16101 | CD | 0.500000 | 4081 | 442 | 2983 | 378 | 278 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1222 | 1655 | 650 | 554 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15102 | 16102 | CD | 0.500000 | 4081 | 500 | 2836 | 525 | 220 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1195 | 1708 | 597 | 581 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15102 | 16103 | CD | 0.500000 | 4081 | 396 | 3062 | 299 | 324 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1327 | 1606 | 699 | 449 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15103 | 16101 | CD | 0.500000 | 4081 | 446 | 3001 | 360 | 274 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1238 | 1705 | 600 | 538 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15103 | 16102 | CD | 0.500000 | 4081 | 460 | 2939 | 422 | 260 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1182 | 1816 | 489 | 594 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15103 | 16103 | CD | 0.500000 | 4081 | 421 | 3062 | 299 | 299 |
| Georgia | previously exposed test cohort | Flat CNN | 128 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1308 | 1680 | 625 | 468 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15101 | 16101 | CD | 0.500000 | 4081 | 480 | 2994 | 367 | 240 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1226 | 1640 | 665 | 550 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15101 | 16102 | CD | 0.500000 | 4081 | 486 | 2976 | 385 | 234 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1152 | 1789 | 516 | 624 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15101 | 16103 | CD | 0.500000 | 4081 | 400 | 3070 | 291 | 320 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1365 | 1545 | 760 | 411 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15102 | 16101 | CD | 0.500000 | 4081 | 469 | 2976 | 385 | 251 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1220 | 1684 | 621 | 556 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15102 | 16102 | CD | 0.500000 | 4081 | 487 | 2898 | 463 | 233 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1151 | 1780 | 525 | 625 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15102 | 16103 | CD | 0.500000 | 4081 | 378 | 3082 | 279 | 342 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1396 | 1515 | 790 | 380 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15103 | 16101 | CD | 0.500000 | 4081 | 469 | 2957 | 404 | 251 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1233 | 1686 | 619 | 543 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15103 | 16102 | CD | 0.500000 | 4081 | 532 | 2872 | 489 | 188 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1136 | 1824 | 481 | 640 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15103 | 16103 | CD | 0.500000 | 4081 | 409 | 3028 | 333 | 311 |
| Georgia | previously exposed test cohort | Five-view | 128 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1288 | 1628 | 677 | 488 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16101 | CD | 0.500000 | 4081 | 512 | 2940 | 421 | 208 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1214 | 1720 | 585 | 562 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16102 | CD | 0.500000 | 4081 | 492 | 2919 | 442 | 228 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1122 | 1814 | 491 | 654 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16103 | CD | 0.500000 | 4081 | 428 | 3066 | 295 | 292 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1392 | 1476 | 829 | 384 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16101 | CD | 0.500000 | 4081 | 508 | 2997 | 364 | 212 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1307 | 1604 | 701 | 469 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16102 | CD | 0.500000 | 4081 | 557 | 2912 | 449 | 163 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1232 | 1734 | 571 | 544 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16103 | CD | 0.500000 | 4081 | 481 | 3011 | 350 | 239 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1397 | 1478 | 827 | 379 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16101 | CD | 0.500000 | 4081 | 459 | 3023 | 338 | 261 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1193 | 1782 | 523 | 583 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16102 | CD | 0.500000 | 4081 | 471 | 2928 | 433 | 249 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1145 | 1792 | 513 | 631 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16103 | CD | 0.500000 | 4081 | 437 | 3036 | 325 | 283 |
| Georgia | previously exposed test cohort | Transfer Proposed | 128 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1317 | 1619 | 686 | 459 |
| Georgia | previously exposed test cohort | Base | 64 | 15101 | 16101 | CD | 0.500000 | 4081 | 497 | 2865 | 496 | 223 |
| Georgia | previously exposed test cohort | Base | 64 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1061 | 1873 | 432 | 715 |
| Georgia | previously exposed test cohort | Base | 64 | 15101 | 16102 | CD | 0.500000 | 4081 | 433 | 2889 | 472 | 287 |
| Georgia | previously exposed test cohort | Base | 64 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1259 | 1736 | 569 | 517 |
| Georgia | previously exposed test cohort | Base | 64 | 15101 | 16103 | CD | 0.500000 | 4081 | 399 | 3045 | 316 | 321 |
| Georgia | previously exposed test cohort | Base | 64 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1051 | 1807 | 498 | 725 |
| Georgia | previously exposed test cohort | Base | 64 | 15102 | 16101 | CD | 0.500000 | 4081 | 496 | 2813 | 548 | 224 |
| Georgia | previously exposed test cohort | Base | 64 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1100 | 1827 | 478 | 676 |
| Georgia | previously exposed test cohort | Base | 64 | 15102 | 16102 | CD | 0.500000 | 4081 | 408 | 2961 | 400 | 312 |
| Georgia | previously exposed test cohort | Base | 64 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1260 | 1713 | 592 | 516 |
| Georgia | previously exposed test cohort | Base | 64 | 15102 | 16103 | CD | 0.500000 | 4081 | 410 | 3021 | 340 | 310 |
| Georgia | previously exposed test cohort | Base | 64 | 15102 | 16103 | STTC | 0.500000 | 4081 | 997 | 1794 | 511 | 779 |
| Georgia | previously exposed test cohort | Base | 64 | 15103 | 16101 | CD | 0.500000 | 4081 | 492 | 2829 | 532 | 228 |
| Georgia | previously exposed test cohort | Base | 64 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1359 | 1568 | 737 | 417 |
| Georgia | previously exposed test cohort | Base | 64 | 15103 | 16102 | CD | 0.500000 | 4081 | 406 | 3016 | 345 | 314 |
| Georgia | previously exposed test cohort | Base | 64 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1312 | 1685 | 620 | 464 |
| Georgia | previously exposed test cohort | Base | 64 | 15103 | 16103 | CD | 0.500000 | 4081 | 351 | 3072 | 289 | 369 |
| Georgia | previously exposed test cohort | Base | 64 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1108 | 1862 | 443 | 668 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15101 | 16101 | CD | 0.500000 | 4081 | 530 | 2720 | 641 | 190 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1245 | 1637 | 668 | 531 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15101 | 16102 | CD | 0.500000 | 4081 | 338 | 3102 | 259 | 382 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1420 | 1489 | 816 | 356 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15101 | 16103 | CD | 0.500000 | 4081 | 455 | 2984 | 377 | 265 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1234 | 1771 | 534 | 542 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15102 | 16101 | CD | 0.500000 | 4081 | 548 | 2734 | 627 | 172 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1237 | 1623 | 682 | 539 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15102 | 16102 | CD | 0.500000 | 4081 | 426 | 2956 | 405 | 294 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1412 | 1454 | 851 | 364 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15102 | 16103 | CD | 0.500000 | 4081 | 384 | 3089 | 272 | 336 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1194 | 1694 | 611 | 582 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15103 | 16101 | CD | 0.500000 | 4081 | 566 | 2697 | 664 | 154 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1231 | 1675 | 630 | 545 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15103 | 16102 | CD | 0.500000 | 4081 | 410 | 2988 | 373 | 310 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1379 | 1601 | 704 | 397 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15103 | 16103 | CD | 0.500000 | 4081 | 418 | 3061 | 300 | 302 |
| Georgia | previously exposed test cohort | Flat CNN | 64 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1208 | 1739 | 566 | 568 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15101 | 16101 | CD | 0.500000 | 4081 | 563 | 2810 | 551 | 157 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1272 | 1560 | 745 | 504 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15101 | 16102 | CD | 0.500000 | 4081 | 440 | 3045 | 316 | 280 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1308 | 1660 | 645 | 468 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15101 | 16103 | CD | 0.500000 | 4081 | 418 | 3031 | 330 | 302 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1271 | 1642 | 663 | 505 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15102 | 16101 | CD | 0.500000 | 4081 | 571 | 2739 | 622 | 149 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1263 | 1622 | 683 | 513 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15102 | 16102 | CD | 0.500000 | 4081 | 446 | 2963 | 398 | 274 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1298 | 1610 | 695 | 478 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15102 | 16103 | CD | 0.500000 | 4081 | 409 | 3043 | 318 | 311 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1339 | 1573 | 732 | 437 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15103 | 16101 | CD | 0.500000 | 4081 | 587 | 2713 | 648 | 133 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1302 | 1639 | 666 | 474 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15103 | 16102 | CD | 0.500000 | 4081 | 478 | 2946 | 415 | 242 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1301 | 1676 | 629 | 475 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15103 | 16103 | CD | 0.500000 | 4081 | 403 | 3051 | 310 | 317 |
| Georgia | previously exposed test cohort | Five-view | 64 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1225 | 1679 | 626 | 551 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16101 | CD | 0.500000 | 4081 | 581 | 2724 | 637 | 139 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1267 | 1637 | 668 | 509 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16102 | CD | 0.500000 | 4081 | 438 | 3002 | 359 | 282 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1343 | 1596 | 709 | 433 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16103 | CD | 0.500000 | 4081 | 478 | 2988 | 373 | 242 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1277 | 1609 | 696 | 499 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16101 | CD | 0.500000 | 4081 | 599 | 2801 | 560 | 121 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1299 | 1533 | 772 | 477 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16102 | CD | 0.500000 | 4081 | 482 | 3006 | 355 | 238 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1342 | 1571 | 734 | 434 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16103 | CD | 0.500000 | 4081 | 483 | 3026 | 335 | 237 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1316 | 1553 | 752 | 460 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16101 | CD | 0.500000 | 4081 | 580 | 2738 | 623 | 140 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1240 | 1646 | 659 | 536 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16102 | CD | 0.500000 | 4081 | 410 | 2999 | 362 | 310 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1296 | 1651 | 654 | 480 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16103 | CD | 0.500000 | 4081 | 445 | 3011 | 350 | 275 |
| Georgia | previously exposed test cohort | Transfer Proposed | 64 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1208 | 1725 | 580 | 568 |
| Georgia | previously exposed test cohort | Base | 256 | 15101 | 16101 | CD | 0.500000 | 4081 | 410 | 2960 | 401 | 310 |
| Georgia | previously exposed test cohort | Base | 256 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1200 | 1669 | 636 | 576 |
| Georgia | previously exposed test cohort | Base | 256 | 15101 | 16102 | CD | 0.500000 | 4081 | 388 | 3000 | 361 | 332 |
| Georgia | previously exposed test cohort | Base | 256 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1219 | 1659 | 646 | 557 |
| Georgia | previously exposed test cohort | Base | 256 | 15101 | 16103 | CD | 0.500000 | 4081 | 367 | 3039 | 322 | 353 |
| Georgia | previously exposed test cohort | Base | 256 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1188 | 1654 | 651 | 588 |
| Georgia | previously exposed test cohort | Base | 256 | 15102 | 16101 | CD | 0.500000 | 4081 | 381 | 3001 | 360 | 339 |
| Georgia | previously exposed test cohort | Base | 256 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1257 | 1647 | 658 | 519 |
| Georgia | previously exposed test cohort | Base | 256 | 15102 | 16102 | CD | 0.500000 | 4081 | 370 | 3014 | 347 | 350 |
| Georgia | previously exposed test cohort | Base | 256 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1155 | 1765 | 540 | 621 |
| Georgia | previously exposed test cohort | Base | 256 | 15102 | 16103 | CD | 0.500000 | 4081 | 354 | 3032 | 329 | 366 |
| Georgia | previously exposed test cohort | Base | 256 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1165 | 1749 | 556 | 611 |
| Georgia | previously exposed test cohort | Base | 256 | 15103 | 16101 | CD | 0.500000 | 4081 | 351 | 3073 | 288 | 369 |
| Georgia | previously exposed test cohort | Base | 256 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1321 | 1675 | 630 | 455 |
| Georgia | previously exposed test cohort | Base | 256 | 15103 | 16102 | CD | 0.500000 | 4081 | 365 | 3045 | 316 | 355 |
| Georgia | previously exposed test cohort | Base | 256 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1214 | 1780 | 525 | 562 |
| Georgia | previously exposed test cohort | Base | 256 | 15103 | 16103 | CD | 0.500000 | 4081 | 340 | 3076 | 285 | 380 |
| Georgia | previously exposed test cohort | Base | 256 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1293 | 1704 | 601 | 483 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15101 | 16101 | CD | 0.500000 | 4081 | 384 | 3092 | 269 | 336 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1250 | 1795 | 510 | 526 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15101 | 16102 | CD | 0.500000 | 4081 | 357 | 3147 | 214 | 363 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1245 | 1849 | 456 | 531 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15101 | 16103 | CD | 0.500000 | 4081 | 384 | 3148 | 213 | 336 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1341 | 1702 | 603 | 435 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15102 | 16101 | CD | 0.500000 | 4081 | 417 | 3029 | 332 | 303 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1315 | 1606 | 699 | 461 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15102 | 16102 | CD | 0.500000 | 4081 | 394 | 3073 | 288 | 326 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1246 | 1791 | 514 | 530 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15102 | 16103 | CD | 0.500000 | 4081 | 426 | 3045 | 316 | 294 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1316 | 1659 | 646 | 460 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15103 | 16101 | CD | 0.500000 | 4081 | 393 | 3079 | 282 | 327 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1274 | 1711 | 594 | 502 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15103 | 16102 | CD | 0.500000 | 4081 | 383 | 3094 | 267 | 337 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1198 | 1859 | 446 | 578 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15103 | 16103 | CD | 0.500000 | 4081 | 374 | 3145 | 216 | 346 |
| Georgia | previously exposed test cohort | Flat CNN | 256 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1344 | 1671 | 634 | 432 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15101 | 16101 | CD | 0.500000 | 4081 | 407 | 3064 | 297 | 313 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1269 | 1673 | 632 | 507 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15101 | 16102 | CD | 0.500000 | 4081 | 389 | 3120 | 241 | 331 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1296 | 1693 | 612 | 480 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15101 | 16103 | CD | 0.500000 | 4081 | 361 | 3141 | 220 | 359 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1315 | 1637 | 668 | 461 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15102 | 16101 | CD | 0.500000 | 4081 | 406 | 3050 | 311 | 314 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1294 | 1698 | 607 | 482 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15102 | 16102 | CD | 0.500000 | 4081 | 372 | 3122 | 239 | 348 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1180 | 1850 | 455 | 596 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15102 | 16103 | CD | 0.500000 | 4081 | 385 | 3091 | 270 | 335 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1305 | 1692 | 613 | 471 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15103 | 16101 | CD | 0.500000 | 4081 | 447 | 3013 | 348 | 273 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1276 | 1672 | 633 | 500 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15103 | 16102 | CD | 0.500000 | 4081 | 435 | 3036 | 325 | 285 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1233 | 1783 | 522 | 543 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15103 | 16103 | CD | 0.500000 | 4081 | 394 | 3079 | 282 | 326 |
| Georgia | previously exposed test cohort | Five-view | 256 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1334 | 1649 | 656 | 442 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16101 | CD | 0.500000 | 4081 | 414 | 3059 | 302 | 306 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16101 | STTC | 0.500000 | 4081 | 1252 | 1747 | 558 | 524 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16102 | CD | 0.500000 | 4081 | 401 | 3075 | 286 | 319 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16102 | STTC | 0.500000 | 4081 | 1273 | 1762 | 543 | 503 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16103 | CD | 0.500000 | 4081 | 388 | 3119 | 242 | 332 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15101 | 16103 | STTC | 0.500000 | 4081 | 1358 | 1642 | 663 | 418 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16101 | CD | 0.500000 | 4081 | 439 | 3074 | 287 | 281 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16101 | STTC | 0.500000 | 4081 | 1316 | 1712 | 593 | 460 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16102 | CD | 0.500000 | 4081 | 447 | 3059 | 302 | 273 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16102 | STTC | 0.500000 | 4081 | 1200 | 1859 | 446 | 576 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16103 | CD | 0.500000 | 4081 | 447 | 3067 | 294 | 273 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15102 | 16103 | STTC | 0.500000 | 4081 | 1366 | 1629 | 676 | 410 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16101 | CD | 0.500000 | 4081 | 410 | 3062 | 299 | 310 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16101 | STTC | 0.500000 | 4081 | 1204 | 1799 | 506 | 572 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16102 | CD | 0.500000 | 4081 | 426 | 3042 | 319 | 294 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16102 | STTC | 0.500000 | 4081 | 1095 | 1938 | 367 | 681 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16103 | CD | 0.500000 | 4081 | 404 | 3102 | 259 | 316 |
| Georgia | previously exposed test cohort | Transfer Proposed | 256 | 15103 | 16103 | STTC | 0.500000 | 4081 | 1293 | 1702 | 603 | 483 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15101 | 16101 | CD | 0.500000 | 18025 | 974 | 15397 | 930 | 724 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15101 | 16101 | STTC | 0.500000 | 18025 | 1929 | 12261 | 1763 | 2072 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15101 | 16102 | CD | 0.500000 | 18025 | 957 | 15525 | 802 | 741 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15101 | 16102 | STTC | 0.500000 | 18025 | 1827 | 12216 | 1808 | 2174 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15101 | 16103 | CD | 0.500000 | 18025 | 903 | 15663 | 664 | 795 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2020 | 12280 | 1744 | 1981 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15102 | 16101 | CD | 0.500000 | 18025 | 952 | 15516 | 811 | 746 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15102 | 16101 | STTC | 0.500000 | 18025 | 1644 | 12261 | 1763 | 2357 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15102 | 16102 | CD | 0.500000 | 18025 | 929 | 15512 | 815 | 769 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15102 | 16102 | STTC | 0.500000 | 18025 | 1888 | 12280 | 1744 | 2113 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15102 | 16103 | CD | 0.500000 | 18025 | 932 | 15569 | 758 | 766 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15102 | 16103 | STTC | 0.500000 | 18025 | 1477 | 12420 | 1604 | 2524 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15103 | 16101 | CD | 0.500000 | 18025 | 1031 | 15289 | 1038 | 667 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2010 | 12218 | 1806 | 1991 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15103 | 16102 | CD | 0.500000 | 18025 | 1061 | 15182 | 1145 | 637 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15103 | 16102 | STTC | 0.500000 | 18025 | 1882 | 12334 | 1690 | 2119 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15103 | 16103 | CD | 0.500000 | 18025 | 981 | 15430 | 897 | 717 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 128 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2224 | 11742 | 2282 | 1777 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15101 | 16101 | CD | 0.500000 | 18025 | 971 | 15598 | 729 | 727 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15101 | 16101 | STTC | 0.500000 | 18025 | 2103 | 12246 | 1778 | 1898 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15101 | 16102 | CD | 0.500000 | 18025 | 958 | 15569 | 758 | 740 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2355 | 12153 | 1871 | 1646 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15101 | 16103 | CD | 0.500000 | 18025 | 908 | 15785 | 542 | 790 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2316 | 12176 | 1848 | 1685 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15102 | 16101 | CD | 0.500000 | 18025 | 1044 | 15370 | 957 | 654 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2259 | 11901 | 2123 | 1742 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15102 | 16102 | CD | 0.500000 | 18025 | 941 | 15625 | 702 | 757 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2011 | 12233 | 1791 | 1990 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15102 | 16103 | CD | 0.500000 | 18025 | 877 | 15875 | 452 | 821 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15102 | 16103 | STTC | 0.500000 | 18025 | 2191 | 12104 | 1920 | 1810 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15103 | 16101 | CD | 0.500000 | 18025 | 1068 | 15217 | 1110 | 630 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2068 | 12335 | 1689 | 1933 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15103 | 16102 | CD | 0.500000 | 18025 | 965 | 15646 | 681 | 733 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15103 | 16102 | STTC | 0.500000 | 18025 | 1811 | 12723 | 1301 | 2190 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15103 | 16103 | CD | 0.500000 | 18025 | 939 | 15748 | 579 | 759 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 128 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2174 | 12314 | 1710 | 1827 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15101 | 16101 | CD | 0.500000 | 18025 | 932 | 15669 | 658 | 766 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15101 | 16101 | STTC | 0.500000 | 18025 | 2232 | 12108 | 1916 | 1769 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15101 | 16102 | CD | 0.500000 | 18025 | 962 | 15521 | 806 | 736 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2204 | 11973 | 2051 | 1797 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15101 | 16103 | CD | 0.500000 | 18025 | 850 | 15820 | 507 | 848 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2048 | 12414 | 1610 | 1953 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15102 | 16101 | CD | 0.500000 | 18025 | 991 | 15454 | 873 | 707 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2432 | 11933 | 2091 | 1569 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15102 | 16102 | CD | 0.500000 | 18025 | 931 | 15434 | 893 | 767 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2246 | 12516 | 1508 | 1755 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15102 | 16103 | CD | 0.500000 | 18025 | 780 | 15925 | 402 | 918 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15102 | 16103 | STTC | 0.500000 | 18025 | 2164 | 12507 | 1517 | 1837 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15103 | 16101 | CD | 0.500000 | 18025 | 1018 | 15475 | 852 | 680 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2299 | 12062 | 1962 | 1702 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15103 | 16102 | CD | 0.500000 | 18025 | 950 | 15525 | 802 | 748 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15103 | 16102 | STTC | 0.500000 | 18025 | 1885 | 12658 | 1366 | 2116 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15103 | 16103 | CD | 0.500000 | 18025 | 885 | 15863 | 464 | 813 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 128 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2311 | 12219 | 1805 | 1690 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15101 | 16101 | CD | 0.500000 | 18025 | 1005 | 15432 | 895 | 693 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15101 | 16101 | STTC | 0.500000 | 18025 | 2674 | 11720 | 2304 | 1327 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15101 | 16102 | CD | 0.500000 | 18025 | 972 | 15466 | 861 | 726 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2351 | 12192 | 1832 | 1650 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15101 | 16103 | CD | 0.500000 | 18025 | 871 | 15872 | 455 | 827 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2272 | 12582 | 1442 | 1729 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15102 | 16101 | CD | 0.500000 | 18025 | 1018 | 15523 | 804 | 680 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2552 | 11972 | 2052 | 1449 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15102 | 16102 | CD | 0.500000 | 18025 | 944 | 15453 | 874 | 754 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2429 | 12257 | 1767 | 1572 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15102 | 16103 | CD | 0.500000 | 18025 | 850 | 15939 | 388 | 848 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15102 | 16103 | STTC | 0.500000 | 18025 | 2313 | 12517 | 1507 | 1688 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15103 | 16101 | CD | 0.500000 | 18025 | 1049 | 15251 | 1076 | 649 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2548 | 12074 | 1950 | 1453 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15103 | 16102 | CD | 0.500000 | 18025 | 985 | 15434 | 893 | 713 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15103 | 16102 | STTC | 0.500000 | 18025 | 2073 | 12605 | 1419 | 1928 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15103 | 16103 | CD | 0.500000 | 18025 | 919 | 15683 | 644 | 779 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 128 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2630 | 11903 | 2121 | 1371 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15101 | 16101 | CD | 0.500000 | 18025 | 922 | 15466 | 861 | 776 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15101 | 16101 | STTC | 0.500000 | 18025 | 1929 | 12333 | 1691 | 2072 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15101 | 16102 | CD | 0.500000 | 18025 | 952 | 15520 | 807 | 746 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15101 | 16102 | STTC | 0.500000 | 18025 | 1927 | 12360 | 1664 | 2074 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15101 | 16103 | CD | 0.500000 | 18025 | 1016 | 15218 | 1109 | 682 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2197 | 11996 | 2028 | 1804 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15102 | 16101 | CD | 0.500000 | 18025 | 906 | 15651 | 676 | 792 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15102 | 16101 | STTC | 0.500000 | 18025 | 1468 | 12516 | 1508 | 2533 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15102 | 16102 | CD | 0.500000 | 18025 | 879 | 15717 | 610 | 819 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15102 | 16102 | STTC | 0.500000 | 18025 | 1787 | 11953 | 2071 | 2214 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15102 | 16103 | CD | 0.500000 | 18025 | 985 | 15395 | 932 | 713 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15102 | 16103 | STTC | 0.500000 | 18025 | 1567 | 12279 | 1745 | 2434 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15103 | 16101 | CD | 0.500000 | 18025 | 1039 | 15252 | 1075 | 659 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15103 | 16101 | STTC | 0.500000 | 18025 | 1824 | 12287 | 1737 | 2177 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15103 | 16102 | CD | 0.500000 | 18025 | 1051 | 15142 | 1185 | 647 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15103 | 16102 | STTC | 0.500000 | 18025 | 2008 | 12175 | 1849 | 1993 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15103 | 16103 | CD | 0.500000 | 18025 | 987 | 15247 | 1080 | 711 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 64 | 15103 | 16103 | STTC | 0.500000 | 18025 | 1910 | 12377 | 1647 | 2091 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15101 | 16101 | CD | 0.500000 | 18025 | 980 | 15533 | 794 | 718 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15101 | 16101 | STTC | 0.500000 | 18025 | 1848 | 12290 | 1734 | 2153 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15101 | 16102 | CD | 0.500000 | 18025 | 933 | 15673 | 654 | 765 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2407 | 11933 | 2091 | 1594 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15101 | 16103 | CD | 0.500000 | 18025 | 1004 | 15358 | 969 | 694 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2250 | 12344 | 1680 | 1751 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15102 | 16101 | CD | 0.500000 | 18025 | 966 | 15666 | 661 | 732 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2026 | 11752 | 2272 | 1975 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15102 | 16102 | CD | 0.500000 | 18025 | 986 | 15386 | 941 | 712 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2314 | 11444 | 2580 | 1687 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15102 | 16103 | CD | 0.500000 | 18025 | 1012 | 15514 | 813 | 686 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15102 | 16103 | STTC | 0.500000 | 18025 | 2180 | 12217 | 1807 | 1821 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15103 | 16101 | CD | 0.500000 | 18025 | 1057 | 15194 | 1133 | 641 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15103 | 16101 | STTC | 0.500000 | 18025 | 1673 | 12729 | 1295 | 2328 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15103 | 16102 | CD | 0.500000 | 18025 | 1006 | 15401 | 926 | 692 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15103 | 16102 | STTC | 0.500000 | 18025 | 2117 | 12224 | 1800 | 1884 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15103 | 16103 | CD | 0.500000 | 18025 | 1111 | 15036 | 1291 | 587 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 64 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2218 | 12374 | 1650 | 1783 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15101 | 16101 | CD | 0.500000 | 18025 | 932 | 15655 | 672 | 766 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15101 | 16101 | STTC | 0.500000 | 18025 | 2276 | 11862 | 2162 | 1725 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15101 | 16102 | CD | 0.500000 | 18025 | 1013 | 15272 | 1055 | 685 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2089 | 12103 | 1921 | 1912 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15101 | 16103 | CD | 0.500000 | 18025 | 1059 | 15392 | 935 | 639 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2157 | 11954 | 2070 | 1844 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15102 | 16101 | CD | 0.500000 | 18025 | 996 | 15438 | 889 | 702 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2282 | 11602 | 2422 | 1719 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15102 | 16102 | CD | 0.500000 | 18025 | 971 | 15119 | 1208 | 727 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2590 | 11937 | 2087 | 1411 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15102 | 16103 | CD | 0.500000 | 18025 | 1024 | 15474 | 853 | 674 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15102 | 16103 | STTC | 0.500000 | 18025 | 2309 | 12184 | 1840 | 1692 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15103 | 16101 | CD | 0.500000 | 18025 | 1057 | 15378 | 949 | 641 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2280 | 11887 | 2137 | 1721 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15103 | 16102 | CD | 0.500000 | 18025 | 1045 | 14839 | 1488 | 653 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15103 | 16102 | STTC | 0.500000 | 18025 | 2134 | 12092 | 1932 | 1867 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15103 | 16103 | CD | 0.500000 | 18025 | 1052 | 15444 | 883 | 646 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 64 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2231 | 12128 | 1896 | 1770 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15101 | 16101 | CD | 0.500000 | 18025 | 1022 | 15336 | 991 | 676 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15101 | 16101 | STTC | 0.500000 | 18025 | 2504 | 11583 | 2441 | 1497 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15101 | 16102 | CD | 0.500000 | 18025 | 1059 | 15082 | 1245 | 639 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2350 | 12080 | 1944 | 1651 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15101 | 16103 | CD | 0.500000 | 18025 | 1041 | 15436 | 891 | 657 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2153 | 12582 | 1442 | 1848 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15102 | 16101 | CD | 0.500000 | 18025 | 1107 | 15342 | 985 | 591 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2351 | 11806 | 2218 | 1650 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15102 | 16102 | CD | 0.500000 | 18025 | 1093 | 14693 | 1634 | 605 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2542 | 11888 | 2136 | 1459 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15102 | 16103 | CD | 0.500000 | 18025 | 1055 | 15495 | 832 | 643 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15102 | 16103 | STTC | 0.500000 | 18025 | 2345 | 12138 | 1886 | 1656 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15103 | 16101 | CD | 0.500000 | 18025 | 1057 | 15240 | 1087 | 641 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2146 | 12130 | 1894 | 1855 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15103 | 16102 | CD | 0.500000 | 18025 | 1126 | 14463 | 1864 | 572 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15103 | 16102 | STTC | 0.500000 | 18025 | 2378 | 12094 | 1930 | 1623 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15103 | 16103 | CD | 0.500000 | 18025 | 1118 | 14956 | 1371 | 580 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 64 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2450 | 12031 | 1993 | 1551 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15101 | 16101 | CD | 0.500000 | 18025 | 983 | 15400 | 927 | 715 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15101 | 16101 | STTC | 0.500000 | 18025 | 1737 | 12406 | 1618 | 2264 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15101 | 16102 | CD | 0.500000 | 18025 | 916 | 15660 | 667 | 782 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15101 | 16102 | STTC | 0.500000 | 18025 | 1864 | 12346 | 1678 | 2137 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15101 | 16103 | CD | 0.500000 | 18025 | 896 | 15722 | 605 | 802 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15101 | 16103 | STTC | 0.500000 | 18025 | 1990 | 12164 | 1860 | 2011 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15102 | 16101 | CD | 0.500000 | 18025 | 948 | 15548 | 779 | 750 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15102 | 16101 | STTC | 0.500000 | 18025 | 1562 | 12314 | 1710 | 2439 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15102 | 16102 | CD | 0.500000 | 18025 | 899 | 15674 | 653 | 799 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15102 | 16102 | STTC | 0.500000 | 18025 | 1392 | 12532 | 1492 | 2609 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15102 | 16103 | CD | 0.500000 | 18025 | 740 | 15966 | 361 | 958 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15102 | 16103 | STTC | 0.500000 | 18025 | 1392 | 12445 | 1579 | 2609 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15103 | 16101 | CD | 0.500000 | 18025 | 1007 | 15388 | 939 | 691 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15103 | 16101 | STTC | 0.500000 | 18025 | 1973 | 12013 | 2011 | 2028 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15103 | 16102 | CD | 0.500000 | 18025 | 931 | 15552 | 775 | 767 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15103 | 16102 | STTC | 0.500000 | 18025 | 1805 | 12294 | 1730 | 2196 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15103 | 16103 | CD | 0.500000 | 18025 | 848 | 15747 | 580 | 850 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Base | 256 | 15103 | 16103 | STTC | 0.500000 | 18025 | 1911 | 12094 | 1930 | 2090 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15101 | 16101 | CD | 0.500000 | 18025 | 931 | 15739 | 588 | 767 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15101 | 16101 | STTC | 0.500000 | 18025 | 2224 | 12558 | 1466 | 1777 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15101 | 16102 | CD | 0.500000 | 18025 | 792 | 16082 | 245 | 906 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2205 | 12587 | 1437 | 1796 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15101 | 16103 | CD | 0.500000 | 18025 | 747 | 16149 | 178 | 951 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2130 | 12627 | 1397 | 1871 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15102 | 16101 | CD | 0.500000 | 18025 | 990 | 15627 | 700 | 708 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15102 | 16101 | STTC | 0.500000 | 18025 | 1913 | 12408 | 1616 | 2088 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15102 | 16102 | CD | 0.500000 | 18025 | 933 | 15797 | 530 | 765 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15102 | 16102 | STTC | 0.500000 | 18025 | 1826 | 12531 | 1493 | 2175 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15102 | 16103 | CD | 0.500000 | 18025 | 750 | 16134 | 193 | 948 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15102 | 16103 | STTC | 0.500000 | 18025 | 1988 | 12378 | 1646 | 2013 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15103 | 16101 | CD | 0.500000 | 18025 | 1003 | 15595 | 732 | 695 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15103 | 16101 | STTC | 0.500000 | 18025 | 1914 | 12681 | 1343 | 2087 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15103 | 16102 | CD | 0.500000 | 18025 | 927 | 15797 | 530 | 771 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15103 | 16102 | STTC | 0.500000 | 18025 | 1593 | 12947 | 1077 | 2408 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15103 | 16103 | CD | 0.500000 | 18025 | 763 | 16081 | 246 | 935 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Flat CNN | 256 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2044 | 12541 | 1483 | 1957 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15101 | 16101 | CD | 0.500000 | 18025 | 910 | 15776 | 551 | 788 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15101 | 16101 | STTC | 0.500000 | 18025 | 1945 | 12629 | 1395 | 2056 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15101 | 16102 | CD | 0.500000 | 18025 | 831 | 15895 | 432 | 867 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2285 | 12155 | 1869 | 1716 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15101 | 16103 | CD | 0.500000 | 18025 | 720 | 16054 | 273 | 978 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15101 | 16103 | STTC | 0.500000 | 18025 | 1916 | 12576 | 1448 | 2085 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15102 | 16101 | CD | 0.500000 | 18025 | 970 | 15562 | 765 | 728 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2276 | 12467 | 1557 | 1725 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15102 | 16102 | CD | 0.500000 | 18025 | 876 | 15811 | 516 | 822 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2050 | 12721 | 1303 | 1951 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15102 | 16103 | CD | 0.500000 | 18025 | 706 | 16067 | 260 | 992 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15102 | 16103 | STTC | 0.500000 | 18025 | 1909 | 12828 | 1196 | 2092 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15103 | 16101 | CD | 0.500000 | 18025 | 1057 | 15453 | 874 | 641 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2361 | 12232 | 1792 | 1640 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15103 | 16102 | CD | 0.500000 | 18025 | 903 | 15770 | 557 | 795 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15103 | 16102 | STTC | 0.500000 | 18025 | 2404 | 12028 | 1996 | 1597 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15103 | 16103 | CD | 0.500000 | 18025 | 744 | 16088 | 239 | 954 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Five-view | 256 | 15103 | 16103 | STTC | 0.500000 | 18025 | 1834 | 12605 | 1419 | 2167 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15101 | 16101 | CD | 0.500000 | 18025 | 966 | 15618 | 709 | 732 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15101 | 16101 | STTC | 0.500000 | 18025 | 2429 | 12424 | 1600 | 1572 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15101 | 16102 | CD | 0.500000 | 18025 | 830 | 15963 | 364 | 868 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15101 | 16102 | STTC | 0.500000 | 18025 | 2503 | 12310 | 1714 | 1498 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15101 | 16103 | CD | 0.500000 | 18025 | 752 | 16111 | 216 | 946 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15101 | 16103 | STTC | 0.500000 | 18025 | 2138 | 12688 | 1336 | 1863 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15102 | 16101 | CD | 0.500000 | 18025 | 947 | 15778 | 549 | 751 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15102 | 16101 | STTC | 0.500000 | 18025 | 2389 | 12464 | 1560 | 1612 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15102 | 16102 | CD | 0.500000 | 18025 | 943 | 15804 | 523 | 755 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15102 | 16102 | STTC | 0.500000 | 18025 | 2521 | 12378 | 1646 | 1480 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15102 | 16103 | CD | 0.500000 | 18025 | 749 | 16085 | 242 | 949 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15102 | 16103 | STTC | 0.500000 | 18025 | 2158 | 12683 | 1341 | 1843 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15103 | 16101 | CD | 0.500000 | 18025 | 1032 | 15362 | 965 | 666 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15103 | 16101 | STTC | 0.500000 | 18025 | 2459 | 12148 | 1876 | 1542 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15103 | 16102 | CD | 0.500000 | 18025 | 985 | 15532 | 795 | 713 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15103 | 16102 | STTC | 0.500000 | 18025 | 2517 | 11949 | 2075 | 1484 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15103 | 16103 | CD | 0.500000 | 18025 | 742 | 16090 | 237 | 956 |
| Chapman-Ningbo | unexposed external test (N = 18,025) | Transfer Proposed | 256 | 15103 | 16103 | STTC | 0.500000 | 18025 | 2183 | 12658 | 1366 | 1818 |

## Execution and preservation

The single label-access marker precedes every outcome read. Final prediction manifest: `private/phase6_amendment2_continuation_v2/PREDICTION_MANIFEST.json`, hash `da2f51f0f57df85680682e142d9f2eee9c1f6516a032a2db5d9c96b4dfeda0b1`. The Amendment2 author commitment and scientific analyses are unchanged. Original validation files, earlier experiments, failed operation and its229 frozen prediction arrays remain unchanged. Only108 missing Chapman arrays were generated on the uniformly amended18025-record cohort; flat leads were retained. No label or outcome informed that physical amendment. No agent commit, push or merge. Source checkpoints were reused; only fixed target authentication replays ran. This report is not clinical deployment validation.

