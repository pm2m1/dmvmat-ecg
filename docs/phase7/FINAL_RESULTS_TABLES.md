# Phase 7 — final results tables



Protocol commit: `72df474770d7d61e2f149226840bfbf6cb43f4ac`. Prediction manifest SHA-256: `c51e89e9561db4daa3ed40709e9e9e6a3b49b9034f89c7f82cbf447eeddb5934`. **Single pre-registered Phase7 outcome/scoring operation.** No source/SSL retraining, tuning, threshold change, rescoring or analysis change after outcomes. Target fits were deterministic authentication replays only.



All22 sources reproduced fold9 predictions bitwise; all222 target fits reproduced A/B bitwise. Replayed target states were held in RAM only, not saved as checkpoints. 27 fits are labelled **arrays replayed, traces unavailable**; all recorded state/history fields were checked. All235 test prediction arrays, aliases and row/group ordering were sealed before labels.



Chosen SSL variant: **P-patient**, selected on validation A/B. SSL seed variance is not estimated. PTB-XL fold10: **previously exposed**. Chapman: **previously exposed once, out-of-pretraining-domain**. CODE: **unexposed, in-network pretraining (different patients)**. No CPSC or Georgia test cohort was opened in Phase7.



CODE: assigned69106 exams; physical test N=66746, determined label-blind with the same short/invalid/flat-lead rules and1024/2000 conversion. Chapman fixed N18025. PTB fixed N2158. CODE CD_strict=1dAVb OR RBBB OR LBBB; no CODE STTC label is manufactured. Mortality columns and SSL/pool diagnostic values were not decoded in PartB.



Fractional counts are exact means over fitted models/episodes, not fractional people or pooled independent cohorts. Each label row sums to its observed N; physical_N is shown separately and unknown labels are never negatives. Macro rows contain metric means, not a fabricated confusion matrix. Undefined denominators are N/A. Scores are not averaged before measuring per-fit metrics.



Bootstrap:10000 fixed paired group replicates, seed97211. Patients for PTB/CODE; frozen native-duplicate representative groups for Chapman. No seed/draw resampling or redraw; at least9500 finite replicates. Seven-primary Bonferroni confidence=0.992857142857; S1/S2 have descriptive95% intervals only.



## RESULTS 1 — PTB-XL fold10 TEST



### Table 1 — counts



| dataset | model | budget | source_seed | draw_seed | aggregation | fits | physical_N | label | TP | TN | FP | FN | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 857 | 1019 | 176 | 106 | 2158 |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 406 | 1449 | 159 | 144 | 2158 |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 412 | 1493 | 144 | 109 | 2158 |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 372 | 1517 | 145 | 124 | 2158 |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 155 | 1798 | 98 | 107 | 2158 |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 880 | 992 | 203 | 83 | 2158 |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 396 | 1492 | 116 | 154 | 2158 |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 431 | 1474 | 163 | 90 | 2158 |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 350 | 1576 | 86 | 146 | 2158 |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 162 | 1790 | 106 | 100 | 2158 |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | NORM | 873 | 986 | 209 | 90 | 2158 |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | MI | 408 | 1447 | 161 | 142 | 2158 |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | STTC | 425 | 1460 | 177 | 96 | 2158 |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | CD | 371 | 1509 | 153 | 125 | 2158 |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | HYP | 161 | 1779 | 117 | 101 | 2158 |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 867 | 998 | 197 | 96 | 2158 |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 447 | 1417 | 191 | 103 | 2158 |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 424 | 1466 | 171 | 97 | 2158 |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 363 | 1536 | 126 | 133 | 2158 |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 153 | 1768 | 128 | 109 | 2158 |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 877 | 983 | 212 | 86 | 2158 |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 443 | 1393 | 215 | 107 | 2158 |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 435 | 1461 | 176 | 86 | 2158 |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 342 | 1567 | 95 | 154 | 2158 |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 163 | 1764 | 132 | 99 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 887 | 988 | 207 | 76 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 463 | 1415 | 193 | 87 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 458 | 1381 | 256 | 63 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 374 | 1545 | 117 | 122 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 176 | 1733 | 163 | 86 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 902 | 980 | 215 | 61 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 461 | 1403 | 205 | 89 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 421 | 1468 | 169 | 100 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 336 | 1603 | 59 | 160 | 2158 |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 172 | 1756 | 140 | 90 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 867 | 1013 | 182 | 96 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 437 | 1429 | 179 | 113 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 415 | 1519 | 118 | 106 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 375 | 1531 | 131 | 121 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 167 | 1789 | 107 | 95 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 863 | 1011 | 184 | 100 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 404 | 1496 | 112 | 146 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 440 | 1445 | 192 | 81 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 352 | 1558 | 104 | 144 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 158 | 1814 | 82 | 104 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | NORM | 867 | 994 | 201 | 96 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | MI | 412 | 1477 | 131 | 138 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | STTC | 433 | 1454 | 183 | 88 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | CD | 368 | 1545 | 117 | 128 | 2158 |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | HYP | 148 | 1807 | 89 | 114 | 2158 |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 894 | 971 | 224 | 69 | 2158 |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 402 | 1478 | 130 | 148 | 2158 |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 444 | 1433 | 204 | 77 | 2158 |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 339 | 1566 | 96 | 157 | 2158 |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 145 | 1813 | 83 | 117 | 2158 |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 847 | 1007 | 188 | 116 | 2158 |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 404 | 1461 | 147 | 146 | 2158 |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 429 | 1484 | 153 | 92 | 2158 |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 362 | 1537 | 125 | 134 | 2158 |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 181 | 1687 | 209 | 81 | 2158 |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | NORM | 866 | 997 | 198 | 97 | 2158 |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | MI | 386 | 1463 | 145 | 164 | 2158 |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | STTC | 410 | 1495 | 142 | 111 | 2158 |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | CD | 378 | 1515 | 147 | 118 | 2158 |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | HYP | 175 | 1719 | 177 | 87 | 2158 |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | NORM | 870 | 999 | 196 | 93 | 2158 |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | MI | 1210/3 | 4388/3 | 436/3 | 440/3 | 2158 |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | STTC | 1268/3 | 4427/3 | 484/3 | 295/3 | 2158 |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | CD | 1093/3 | 1534 | 128 | 395/3 | 2158 |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | HYP | 478/3 | 1789 | 107 | 308/3 | 2158 |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | NORM | 872 | 1981/2 | 409/2 | 91 | 2158 |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | MI | 445 | 1405 | 203 | 105 | 2158 |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | STTC | 859/2 | 2927/2 | 347/2 | 183/2 | 2158 |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | CD | 705/2 | 3103/2 | 221/2 | 287/2 | 2158 |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | HYP | 158 | 1766 | 130 | 104 | 2158 |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | NORM | 1789/2 | 984 | 211 | 137/2 | 2158 |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | MI | 462 | 1409 | 199 | 88 | 2158 |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | STTC | 879/2 | 2849/2 | 425/2 | 163/2 | 2158 |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | CD | 355 | 1574 | 88 | 141 | 2158 |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | HYP | 174 | 3489/2 | 303/2 | 88 | 2158 |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | NORM | 2597/3 | 1006 | 189 | 292/3 | 2158 |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | MI | 1253/3 | 4402/3 | 422/3 | 397/3 | 2158 |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | STTC | 1288/3 | 4418/3 | 493/3 | 275/3 | 2158 |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | CD | 365 | 4634/3 | 352/3 | 131 | 2158 |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | HYP | 473/3 | 5410/3 | 278/3 | 313/3 | 2158 |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | NORM | 869 | 2975/3 | 610/3 | 94 | 2158 |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | MI | 1192/3 | 4402/3 | 422/3 | 458/3 | 2158 |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | STTC | 1283/3 | 4412/3 | 499/3 | 280/3 | 2158 |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | CD | 1079/3 | 4618/3 | 368/3 | 409/3 | 2158 |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | HYP | 167 | 5219/3 | 469/3 | 95 | 2158 |



### Table 2 — metrics



| dataset | model | budget | source_seed | draw_seed | aggregation | fits | physical_N | label | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV | CI95_AUROC_low | CI95_AUROC_high | CI95_AP_low | CI95_AP_high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 0.943500306 | 0.922749632 | 0.869323448 | 0.829622459 | 0.88992731 | 0.852719665 | 0.858717435 | 0.871323488 | 0.905777778 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 0.919921981 | 0.817591517 | 0.859592215 | 0.718584071 | 0.738181818 | 0.901119403 | 0.728251121 | 0.819650611 | 0.90960452 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 0.930000457 | 0.814933054 | 0.882761816 | 0.741007194 | 0.790786948 | 0.912034209 | 0.765088208 | 0.851410579 | 0.93196005 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 0.914119211 | 0.836671315 | 0.875347544 | 0.719535783 | 0.75 | 0.912755716 | 0.734452122 | 0.831377858 | 0.924436319 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 0.896733179 | 0.663178007 | 0.905004634 | 0.612648221 | 0.591603053 | 0.948312236 | 0.601941748 | 0.769957645 | 0.943832021 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | macro | 0.920855027 | 0.811024705 | 0.878405931 | 0.724279546 | 0.752099826 | 0.905388246 | 0.737690127 | 0.828744036 | 0.923122138 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 0.944355375 | 0.923362284 | 0.86746988 | 0.81255771 | 0.913811007 | 0.830125523 | 0.860215054 | 0.871968265 | 0.922790698 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 0.925558571 | 0.835816503 | 0.874884152 | 0.7734375 | 0.72 | 0.927860697 | 0.745762712 | 0.823930348 | 0.906439854 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 0.930612503 | 0.823426076 | 0.882761816 | 0.725589226 | 0.827255278 | 0.900427611 | 0.77309417 | 0.863841445 | 0.942455243 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 0.911747045 | 0.841152469 | 0.892493049 | 0.802752294 | 0.705645161 | 0.948255114 | 0.751072961 | 0.826950138 | 0.915214866 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 0.897347167 | 0.661598103 | 0.904541242 | 0.604477612 | 0.618320611 | 0.944092827 | 0.611320755 | 0.781206719 | 0.947089947 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | macro | 0.921924132 | 0.817071087 | 0.884430028 | 0.743762868 | 0.757006412 | 0.910152354 | 0.74829313 | 0.833579383 | 0.926798122 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | NORM | 0.94205173 | 0.924375341 | 0.861445783 | 0.806839187 | 0.906542056 | 0.825104603 | 0.853789731 | 0.865823329 | 0.916356877 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | MI | 0.917011533 | 0.81315134 | 0.859592215 | 0.717047452 | 0.741818182 | 0.899875622 | 0.72922252 | 0.820846902 | 0.91063562 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | STTC | 0.930049702 | 0.812743675 | 0.873493976 | 0.705980066 | 0.815738964 | 0.891875382 | 0.756901158 | 0.853807173 | 0.938303342 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | CD | 0.910015382 | 0.829059122 | 0.871177016 | 0.708015267 | 0.747983871 | 0.907942238 | 0.72745098 | 0.827963055 | 0.923500612 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | HYP | 0.892366815 | 0.646625001 | 0.898980538 | 0.579136691 | 0.614503817 | 0.938291139 | 0.596296296 | 0.776397478 | 0.946276596 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | macro | 0.918299032 | 0.805190896 | 0.872937905 | 0.703403733 | 0.765317378 | 0.892617797 | 0.732732137 | 0.828967587 | 0.927014609 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 0.940577084 | 0.916723021 | 0.864226135 | 0.814849624 | 0.900311526 | 0.835146444 | 0.855451406 | 0.867728985 | 0.912248629 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 0.92624152 | 0.841325808 | 0.863762743 | 0.700626959 | 0.812727273 | 0.881218905 | 0.752525253 | 0.846973089 | 0.932236842 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 0.930406143 | 0.825106054 | 0.875810936 | 0.712605042 | 0.813819578 | 0.895540623 | 0.759856631 | 0.8546801 | 0.937939859 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 0.904676643 | 0.825694432 | 0.879981464 | 0.742331288 | 0.731854839 | 0.924187726 | 0.737055838 | 0.828021282 | 0.920311564 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 0.881226447 | 0.627144277 | 0.890176089 | 0.544483986 | 0.583969466 | 0.932489451 | 0.563535912 | 0.758229459 | 0.941928609 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 101 | N/A | per seed | 1 | 2158 | macro | 0.916625567 | 0.807198718 | 0.874791474 | 0.70297938 | 0.768536536 | 0.89371663 | 0.733685008 | 0.831126583 | 0.928933101 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 0.944775957 | 0.926227611 | 0.861909175 | 0.805325987 | 0.910695742 | 0.822594142 | 0.854775828 | 0.866644942 | 0.919550982 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 0.920281547 | 0.828543147 | 0.850787766 | 0.67325228 | 0.805454545 | 0.866293532 | 0.733443709 | 0.835874039 | 0.928666667 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 0.929488074 | 0.813213617 | 0.878591288 | 0.711947627 | 0.834932821 | 0.892486255 | 0.768551237 | 0.863709538 | 0.944408533 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 0.905047844 | 0.827725609 | 0.884615385 | 0.782608696 | 0.689516129 | 0.942839952 | 0.733118971 | 0.81617804 | 0.910517141 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 0.89062349 | 0.633965317 | 0.892956441 | 0.552542373 | 0.622137405 | 0.930379747 | 0.585278276 | 0.776258576 | 0.946859903 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | 202 | N/A | per seed | 1 | 2158 | macro | 0.918043382 | 0.80593506 | 0.873772011 | 0.705135392 | 0.772547329 | 0.890918726 | 0.735033604 | 0.831733027 | 0.930000645 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 0.948088479 | 0.925321899 | 0.868860056 | 0.810786106 | 0.921079958 | 0.826778243 | 0.862421001 | 0.873929101 | 0.928571429 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 0.939097693 | 0.856345767 | 0.870250232 | 0.705792683 | 0.841818182 | 0.879975124 | 0.767827529 | 0.860896653 | 0.94207723 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 0.935620259 | 0.833898738 | 0.852177943 | 0.641456583 | 0.879078695 | 0.843616371 | 0.741700405 | 0.861347533 | 0.956371191 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 0.925181233 | 0.860485502 | 0.889249305 | 0.761710794 | 0.754032258 | 0.929602888 | 0.757852077 | 0.841817573 | 0.926814637 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 0.899328035 | 0.655926739 | 0.884615385 | 0.519174041 | 0.671755725 | 0.914029536 | 0.585690516 | 0.792892631 | 0.952721275 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 101 | N/A | per seed | 1 | 2158 | macro | 0.92946314 | 0.826395729 | 0.873030584 | 0.687784041 | 0.813552964 | 0.878800432 | 0.743098306 | 0.846176698 | 0.941311153 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 0.950063652 | 0.930683033 | 0.8721038 | 0.807520143 | 0.936656282 | 0.820083682 | 0.867307692 | 0.878369982 | 0.941402498 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 0.936733379 | 0.852453199 | 0.863762743 | 0.692192192 | 0.838181818 | 0.872512438 | 0.758223684 | 0.855347128 | 0.940348525 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 0.935474869 | 0.835016712 | 0.875347544 | 0.713559322 | 0.80806142 | 0.89676237 | 0.757875788 | 0.852411895 | 0.93622449 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 0.927210706 | 0.857045025 | 0.898517146 | 0.850632911 | 0.677419355 | 0.964500602 | 0.754208754 | 0.820959978 | 0.909245604 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 0.901747753 | 0.668730137 | 0.893419833 | 0.551282051 | 0.65648855 | 0.926160338 | 0.599303136 | 0.791324444 | 0.951245937 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | 202 | N/A | per seed | 1 | 2158 | macro | 0.930246072 | 0.828785621 | 0.880630213 | 0.723037324 | 0.783361485 | 0.896003886 | 0.747383811 | 0.839682685 | 0.935693411 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 0.948408695 | 0.932696185 | 0.871177016 | 0.82650143 | 0.900311526 | 0.847698745 | 0.861829026 | 0.874005136 | 0.913435528 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 0.926849842 | 0.847364213 | 0.864689527 | 0.709415584 | 0.794545455 | 0.888681592 | 0.749571184 | 0.841613523 | 0.926718547 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 0.933924822 | 0.82159772 | 0.896200185 | 0.778611632 | 0.796545106 | 0.927916921 | 0.787476281 | 0.862231013 | 0.934769231 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 0.910065118 | 0.841107697 | 0.883225209 | 0.741106719 | 0.756048387 | 0.921179302 | 0.748502994 | 0.838613845 | 0.926755448 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 0.89261241 | 0.668690574 | 0.90639481 | 0.609489051 | 0.63740458 | 0.943565401 | 0.623134328 | 0.79048499 | 0.949575372 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 101 | N/A | per seed | 1 | 2158 | macro | 0.922372177 | 0.822291278 | 0.884337349 | 0.733024883 | 0.776971011 | 0.905808392 | 0.754102763 | 0.841389701 | 0.930250825 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 0.945523273 | 0.927904123 | 0.868396664 | 0.82425979 | 0.89615784 | 0.846025105 | 0.858706468 | 0.871091472 | 0.909990999 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 0.933263229 | 0.855358082 | 0.880444856 | 0.782945736 | 0.734545455 | 0.930348259 | 0.757973734 | 0.832446857 | 0.911084044 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 0.932345461 | 0.82209694 | 0.873493976 | 0.696202532 | 0.84452975 | 0.882712279 | 0.763226366 | 0.863621015 | 0.946920052 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 0.913121458 | 0.835119434 | 0.885078777 | 0.771929825 | 0.709677419 | 0.937424789 | 0.739495798 | 0.823551104 | 0.915393655 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 0.898826779 | 0.665069411 | 0.913809082 | 0.658333333 | 0.603053435 | 0.956751055 | 0.629482072 | 0.779902245 | 0.945776851 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 202 | N/A | per seed | 1 | 2158 | macro | 0.92461604 | 0.821109598 | 0.884244671 | 0.746734243 | 0.75759278 | 0.910652297 | 0.749776887 | 0.834122539 | 0.92583312 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | NORM | 0.942345442 | 0.919907067 | 0.862372567 | 0.811797753 | 0.900311526 | 0.831799163 | 0.853766617 | 0.866055345 | 0.911926606 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | MI | 0.922457033 | 0.84495882 | 0.875347544 | 0.758747698 | 0.749090909 | 0.918532338 | 0.753888381 | 0.833811624 | 0.914551084 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | STTC | 0.930054392 | 0.825053028 | 0.87442076 | 0.702922078 | 0.83109405 | 0.888210141 | 0.761653474 | 0.859652095 | 0.942931258 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | CD | 0.914480707 | 0.841554911 | 0.886468953 | 0.758762887 | 0.741935484 | 0.929602888 | 0.750254842 | 0.835769186 | 0.923490735 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | HYP | 0.890510758 | 0.660546723 | 0.905931418 | 0.624472574 | 0.564885496 | 0.953059072 | 0.593186373 | 0.758972284 | 0.940655908 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | 303 | N/A | per seed | 1 | 2158 | macro | 0.919969667 | 0.81840411 | 0.880908248 | 0.731340598 | 0.757463493 | 0.90424072 | 0.742549937 | 0.830852107 | 0.926711118 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | NORM | 0.945396838 | 0.926216516 | 0.864226135 | 0.799642218 | 0.92834891 | 0.812552301 | 0.859202307 | 0.870450605 | 0.933653846 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | MI | 0.920315468 | 0.830177208 | 0.871177016 | 0.755639098 | 0.730909091 | 0.919154229 | 0.743068392 | 0.82503166 | 0.90897909 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | STTC | 0.929543181 | 0.8159864 | 0.86978684 | 0.685185185 | 0.852207294 | 0.875381796 | 0.75962361 | 0.863794545 | 0.949006623 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | CD | 0.905660446 | 0.827282759 | 0.882761816 | 0.779310345 | 0.683467742 | 0.942238267 | 0.728249194 | 0.812853005 | 0.908879861 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | HYP | 0.886965729 | 0.654263808 | 0.907321594 | 0.635964912 | 0.553435115 | 0.956223629 | 0.591836735 | 0.754829372 | 0.939378238 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 101 | N/A | per seed | 1 | 2158 | macro | 0.917576333 | 0.810785338 | 0.87905468 | 0.731148352 | 0.74967363 | 0.901110044 | 0.736396047 | 0.825391837 | 0.927979532 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | NORM | 0.940889914 | 0.922479436 | 0.859128823 | 0.818357488 | 0.879543094 | 0.842677824 | 0.847847848 | 0.861110459 | 0.896705254 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | MI | 0.922081637 | 0.823444235 | 0.864226135 | 0.733212341 | 0.734545455 | 0.90858209 | 0.733878292 | 0.821563772 | 0.90914748 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | STTC | 0.931614993 | 0.820738309 | 0.886468953 | 0.737113402 | 0.823416507 | 0.906536347 | 0.777878513 | 0.864976427 | 0.941624365 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | CD | 0.904444946 | 0.829020304 | 0.879981464 | 0.743326489 | 0.72983871 | 0.92478941 | 0.736520855 | 0.82731406 | 0.919808498 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | HYP | 0.889794102 | 0.637878363 | 0.865616311 | 0.464102564 | 0.690839695 | 0.889767932 | 0.555214724 | 0.790303814 | 0.95418552 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 202 | N/A | per seed | 1 | 2158 | macro | 0.917765118 | 0.806712129 | 0.871084337 | 0.699222457 | 0.771636692 | 0.894470721 | 0.730268046 | 0.833053706 | 0.924294223 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | NORM | 0.944543073 | 0.925834039 | 0.863299351 | 0.813909774 | 0.899273105 | 0.834309623 | 0.854464726 | 0.866791364 | 0.911334552 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | MI | 0.912125735 | 0.817387665 | 0.856811863 | 0.72693032 | 0.701818182 | 0.909825871 | 0.714153562 | 0.805822026 | 0.899200983 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | STTC | 0.933918959 | 0.820451986 | 0.882761816 | 0.742753623 | 0.786948177 | 0.913255956 | 0.764212488 | 0.850102066 | 0.930884184 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | CD | 0.908533005 | 0.831171752 | 0.877201112 | 0.72 | 0.762096774 | 0.911552347 | 0.740450539 | 0.83682456 | 0.927740355 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | HYP | 0.889971253 | 0.626895861 | 0.877664504 | 0.497159091 | 0.667938931 | 0.90664557 | 0.570032573 | 0.78729225 | 0.951827243 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | 303 | N/A | per seed | 1 | 2158 | macro | 0.917818405 | 0.804348261 | 0.871547729 | 0.700150562 | 0.763615034 | 0.895117873 | 0.728662778 | 0.829366454 | 0.924197464 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | NORM | 0.94330247 | 0.923495752 | 0.866079703 | 0.816339785 | 0.903426791 | 0.835983264 | 0.857574073 | 0.869705027 | 0.914975118 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | MI | 0.920830695 | 0.822186453 | 0.864689527 | 0.736356341 | 0.733333333 | 0.909618574 | 0.734412118 | 0.821475954 | 0.908893331 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | STTC | 0.930220888 | 0.817034268 | 0.879672536 | 0.724192162 | 0.811260397 | 0.901445734 | 0.765027845 | 0.856353065 | 0.937572878 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | CD | 0.911960546 | 0.835627635 | 0.879672536 | 0.743434448 | 0.734543011 | 0.922984356 | 0.737658688 | 0.828763683 | 0.921050599 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | HYP | 0.895482387 | 0.657133704 | 0.902842138 | 0.598754175 | 0.608142494 | 0.943565401 | 0.603186266 | 0.775853947 | 0.945732855 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_M4 | N/A | mean | mean | mean | 3 | 2158 | macro | 0.920359397 | 0.811095563 | 0.878591288 | 0.723815382 | 0.758141205 | 0.902719466 | 0.739571798 | 0.830430335 | 0.925644956 | 0.912713466 | 0.927409205 | 0.794211846 | 0.827526458 |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | NORM | 0.942676521 | 0.921475316 | 0.863067655 | 0.810087806 | 0.905503634 | 0.828870293 | 0.855113617 | 0.867186964 | 0.915899806 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | MI | 0.923261533 | 0.834934477 | 0.857275255 | 0.686939619 | 0.809090909 | 0.873756219 | 0.742984481 | 0.841423564 | 0.930451754 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | STTC | 0.929947108 | 0.819159835 | 0.877201112 | 0.712276334 | 0.8243762 | 0.894013439 | 0.764203934 | 0.859194819 | 0.941174196 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | CD | 0.904862243 | 0.826710021 | 0.882298424 | 0.762469992 | 0.710685484 | 0.933513839 | 0.735087404 | 0.822099661 | 0.915414353 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | HYP | 0.885924969 | 0.630554797 | 0.891566265 | 0.548513179 | 0.603053435 | 0.931434599 | 0.574407094 | 0.767244017 | 0.944394256 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_flat | N/A | mean | mean | mean | 2 | 2158 | macro | 0.917334475 | 0.806566889 | 0.874281742 | 0.704057386 | 0.770541932 | 0.892317678 | 0.734359306 | 0.831429805 | 0.929466873 | 0.909415524 | 0.924807866 | 0.789212216 | 0.823431518 |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | NORM | 0.949076065 | 0.928002466 | 0.870481928 | 0.809153125 | 0.92886812 | 0.823430962 | 0.864864347 | 0.876149541 | 0.934986963 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | MI | 0.937915536 | 0.854399483 | 0.867006487 | 0.698992438 | 0.84 | 0.876243781 | 0.763025607 | 0.858121891 | 0.941212878 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | STTC | 0.935547564 | 0.834457725 | 0.863762743 | 0.677507952 | 0.843570058 | 0.870189371 | 0.749788096 | 0.856879714 | 0.94629784 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | CD | 0.92619597 | 0.858765263 | 0.893883225 | 0.806171853 | 0.715725806 | 0.947051745 | 0.756030416 | 0.831388776 | 0.918030121 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | HYP | 0.900537894 | 0.662328438 | 0.889017609 | 0.535228046 | 0.664122137 | 0.920094937 | 0.592496826 | 0.792108537 | 0.951983606 | N/A | N/A | N/A | N/A |
| PTB-XL | scratch_xresnet | N/A | mean | mean | mean | 2 | 2158 | macro | 0.929854606 | 0.827590675 | 0.876830399 | 0.705410683 | 0.798457224 | 0.887402159 | 0.745241058 | 0.842929692 | 0.938502282 | 0.922961056 | 0.936437654 | 0.811729191 | 0.843323875 |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | NORM | 0.945425804 | 0.926835792 | 0.867315416 | 0.820852991 | 0.898926964 | 0.841841004 | 0.858100704 | 0.870383984 | 0.911784377 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | MI | 0.927523368 | 0.849227038 | 0.873493976 | 0.750369673 | 0.759393939 | 0.91252073 | 0.753811099 | 0.835957335 | 0.917451225 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | STTC | 0.932108225 | 0.822915896 | 0.88137164 | 0.725912081 | 0.824056302 | 0.899613113 | 0.770785374 | 0.861834708 | 0.94154018 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | CD | 0.912555761 | 0.839260681 | 0.884924313 | 0.757266477 | 0.735887097 | 0.929402327 | 0.746084545 | 0.832644712 | 0.921879946 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | HYP | 0.893983316 | 0.664768902 | 0.90871177 | 0.630764986 | 0.60178117 | 0.951125176 | 0.615267591 | 0.776453173 | 0.945336044 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_M4 | N/A | mean | mean | mean | 3 | 2158 | macro | 0.922319295 | 0.820601662 | 0.883163423 | 0.737033241 | 0.764009095 | 0.90690047 | 0.748809862 | 0.835454782 | 0.927598354 | 0.91472079 | 0.929502437 | 0.80421787 | 0.836928264 |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | NORM | 0.943609942 | 0.92484333 | 0.862218103 | 0.810636494 | 0.90238837 | 0.829846583 | 0.853838294 | 0.866117476 | 0.913897884 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | MI | 0.91817428 | 0.823669702 | 0.864071671 | 0.73859392 | 0.722424242 | 0.91252073 | 0.730366749 | 0.817472486 | 0.905775851 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | STTC | 0.931692378 | 0.819058898 | 0.879672536 | 0.72168407 | 0.820857326 | 0.898391366 | 0.767238204 | 0.859624346 | 0.940505057 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | CD | 0.906212799 | 0.829158272 | 0.879981464 | 0.747545611 | 0.725134409 | 0.926193341 | 0.735073529 | 0.825663875 | 0.918809571 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | HYP | 0.888910362 | 0.639679344 | 0.883534137 | 0.532408856 | 0.63740458 | 0.91754571 | 0.572361344 | 0.777475145 | 0.948463667 | N/A | N/A | N/A | N/A |
| PTB-XL | pretrained_flat | N/A | mean | mean | mean | 3 | 2158 | macro | 0.917719952 | 0.807281909 | 0.873895582 | 0.71017379 | 0.761641785 | 0.896899546 | 0.731775624 | 0.829270666 | 0.925490406 | 0.910204376 | 0.924854361 | 0.790974522 | 0.823539138 |



## RESULTS 2 — VALIDATION, NOT TEST



Existing PartA CSV/LaTeX tables are reused unchanged; no validation fits were repeated. Binary fold9 metrics describe the sample that selected F1 thresholds. Regular target validation has nine episodes; oracle rows have three.



### Table 3a — validation, not test



| family | architecture | source_seed | role | aggregation | fits | label | TP | TN | FP | FN | N |
|---|---|---|---|---|---|---|---|---|---|---|---|
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | NORM | 847 | 1046 | 145 | 108 | 2146 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | MI | 419 | 1440 | 166 | 121 | 2146 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | STTC | 413 | 1448 | 170 | 115 | 2146 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | CD | 386 | 1530 | 121 | 109 | 2146 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | HYP | 160 | 1776 | 102 | 108 | 2146 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | NORM | 871 | 1015 | 176 | 84 | 2146 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | MI | 402 | 1480 | 126 | 138 | 2146 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | STTC | 426 | 1439 | 179 | 102 | 2146 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | CD | 364 | 1571 | 80 | 131 | 2146 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | HYP | 158 | 1778 | 100 | 110 | 2146 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | NORM | 867 | 1009 | 182 | 88 | 2146 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | MI | 413 | 1461 | 145 | 127 | 2146 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | STTC | 416 | 1441 | 177 | 112 | 2146 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | CD | 397 | 1504 | 147 | 98 | 2146 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | HYP | 171 | 1762 | 116 | 97 | 2146 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | NORM | 855 | 1001 | 190 | 100 | 2146 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | MI | 438 | 1410 | 196 | 102 | 2146 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | STTC | 420 | 1463 | 155 | 108 | 2146 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | CD | 383 | 1534 | 117 | 112 | 2146 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | HYP | 166 | 1759 | 119 | 102 | 2146 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | NORM | 867 | 991 | 200 | 88 | 2146 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | MI | 444 | 1402 | 204 | 96 | 2146 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | STTC | 424 | 1435 | 183 | 104 | 2146 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | CD | 363 | 1558 | 93 | 132 | 2146 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | HYP | 174 | 1755 | 123 | 94 | 2146 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | NORM | 860 | 1033 | 158 | 95 | 2146 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | MI | 433 | 1429 | 177 | 107 | 2146 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | STTC | 436 | 1433 | 185 | 92 | 2146 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | CD | 364 | 1561 | 90 | 131 | 2146 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | HYP | 150 | 1810 | 68 | 118 | 2146 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | NORM | 835 | 1063 | 128 | 120 | 2146 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | MI | 402 | 1490 | 116 | 138 | 2146 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | STTC | 411 | 1465 | 153 | 117 | 2146 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | CD | 378 | 1537 | 114 | 117 | 2146 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | HYP | 164 | 1785 | 93 | 104 | 2146 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | NORM | 849 | 1049 | 142 | 106 | 2146 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | MI | 432 | 1438 | 168 | 108 | 2146 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | STTC | 430 | 1442 | 176 | 98 | 2146 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | CD | 402 | 1489 | 162 | 93 | 2146 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | HYP | 186 | 1739 | 139 | 82 | 2146 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | NORM | 855 | 997 | 194 | 100 | 2146 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | MI | 411 | 1445 | 161 | 129 | 2146 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | STTC | 418 | 1470 | 148 | 110 | 2146 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | CD | 371 | 1531 | 120 | 124 | 2146 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | HYP | 180 | 1740 | 138 | 88 | 2146 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | NORM | 838 | 1040 | 151 | 117 | 2146 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | MI | 434 | 1446 | 160 | 106 | 2146 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | STTC | 424 | 1441 | 177 | 104 | 2146 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | CD | 351 | 1577 | 74 | 144 | 2146 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | HYP | 172 | 1759 | 119 | 96 | 2146 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | NORM | 834 | 1032 | 159 | 121 | 2146 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | MI | 443 | 1407 | 199 | 97 | 2146 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | STTC | 429 | 1424 | 194 | 99 | 2146 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | CD | 380 | 1533 | 118 | 115 | 2146 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | HYP | 148 | 1815 | 63 | 120 | 2146 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | NORM | 851 | 1023 | 168 | 104 | 2146 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | MI | 447 | 1424 | 182 | 93 | 2146 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | STTC | 397 | 1482 | 136 | 131 | 2146 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | CD | 392 | 1527 | 124 | 103 | 2146 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | HYP | 162 | 1776 | 102 | 106 | 2146 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | NORM | 849 | 1039 | 152 | 106 | 2146 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | MI | 420 | 1465 | 141 | 120 | 2146 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | STTC | 442 | 1406 | 212 | 86 | 2146 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | CD | 372 | 1543 | 108 | 123 | 2146 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | HYP | 152 | 1787 | 91 | 116 | 2146 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | NORM | 865 | 1010 | 181 | 90 | 2146 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | MI | 406 | 1480 | 126 | 134 | 2146 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | STTC | 421 | 1436 | 182 | 107 | 2146 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | CD | 383 | 1536 | 115 | 112 | 2146 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | HYP | 159 | 1800 | 78 | 109 | 2146 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | NORM | 885 | 988 | 203 | 70 | 2146 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | MI | 411 | 1483 | 123 | 129 | 2146 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | STTC | 438 | 1405 | 213 | 90 | 2146 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | CD | 371 | 1554 | 97 | 124 | 2146 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | HYP | 155 | 1794 | 84 | 113 | 2146 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | NORM | 834 | 1034 | 157 | 121 | 2146 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | MI | 417 | 1458 | 148 | 123 | 2146 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | STTC | 420 | 1446 | 172 | 108 | 2146 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | CD | 372 | 1538 | 113 | 123 | 2146 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | HYP | 194 | 1691 | 187 | 74 | 2146 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | NORM | 860 | 1007 | 184 | 95 | 2146 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | MI | 405 | 1453 | 153 | 135 | 2146 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | STTC | 407 | 1477 | 141 | 121 | 2146 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | CD | 393 | 1518 | 133 | 102 | 2146 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | HYP | 188 | 1725 | 153 | 80 | 2146 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | NORM | 2585/3 | 3070/3 | 503/3 | 280/3 | 2146 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | MI | 1234/3 | 4381/3 | 437/3 | 386/3 | 2146 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | STTC | 1255/3 | 4328/3 | 526/3 | 329/3 | 2146 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | CD | 1147/3 | 1535 | 116 | 338/3 | 2146 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | HYP | 163 | 1772 | 106 | 105 | 2146 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | NORM | 861 | 996 | 195 | 94 | 2146 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | MI | 441 | 1406 | 200 | 99 | 2146 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | STTC | 422 | 1449 | 169 | 106 | 2146 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | CD | 373 | 1546 | 105 | 122 | 2146 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | HYP | 170 | 1757 | 121 | 98 | 2146 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | NORM | 848 | 3145/3 | 428/3 | 107 | 2146 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | MI | 1267/3 | 4357/3 | 461/3 | 353/3 | 2146 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | STTC | 1277/3 | 4340/3 | 514/3 | 307/3 | 2146 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | CD | 1144/3 | 1529 | 122 | 341/3 | 2146 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | HYP | 500/3 | 1778 | 100 | 304/3 | 2146 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | NORM | 2527/3 | 1023 | 168 | 338/3 | 2146 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | MI | 1288/3 | 4298/3 | 520/3 | 332/3 | 2146 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | STTC | 1271/3 | 1445 | 173 | 313/3 | 2146 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | CD | 1102/3 | 1547 | 104 | 383/3 | 2146 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | HYP | 500/3 | 5314/3 | 320/3 | 304/3 | 2146 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | NORM | 855 | 1024 | 167 | 100 | 2146 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | MI | 1273/3 | 4369/3 | 449/3 | 347/3 | 2146 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | STTC | 420 | 4324/3 | 530/3 | 108 | 2146 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | CD | 1147/3 | 4606/3 | 347/3 | 338/3 | 2146 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | HYP | 473/3 | 5363/3 | 271/3 | 331/3 | 2146 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | NORM | 2579/3 | 3029/3 | 544/3 | 286/3 | 2146 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | MI | 411 | 4394/3 | 424/3 | 129 | 2146 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | STTC | 1265/3 | 4328/3 | 526/3 | 319/3 | 2146 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | CD | 1136/3 | 4610/3 | 343/3 | 349/3 | 2146 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | HYP | 179 | 5210/3 | 424/3 | 89 | 2146 |



### Table 4a — validation, not test



| family | architecture | source_seed | role | aggregation | fits | label | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | NORM | 0.947378462 | 0.933680717 | 0.882106244 | 0.853830645 | 0.886910995 | 0.878253568 | 0.870056497 | 0.882582282 | 0.906412478 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | MI | 0.922396338 | 0.824037649 | 0.866262815 | 0.716239316 | 0.775925926 | 0.896637609 | 0.744888889 | 0.836281767 | 0.922485586 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | STTC | 0.922678578 | 0.781117221 | 0.867194781 | 0.708404803 | 0.78219697 | 0.894932015 | 0.743474347 | 0.838564492 | 0.926423544 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | CD | 0.926402731 | 0.852000005 | 0.892823858 | 0.761341223 | 0.77979798 | 0.926711084 | 0.770459082 | 0.853254532 | 0.933496034 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | HYP | 0.894338213 | 0.631813292 | 0.902143523 | 0.610687023 | 0.597014925 | 0.945686901 | 0.603773585 | 0.771350913 | 0.942675159 |
| scratch | M4 | 101 | fold9 validation, not test | per seed | 1 | macro | 0.922638865 | 0.804529777 | 0.882106244 | 0.730100602 | 0.764369359 | 0.908444235 | 0.74653048 | 0.836406797 | 0.92629856 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | NORM | 0.947661563 | 0.932001104 | 0.878844362 | 0.831900669 | 0.912041885 | 0.852225021 | 0.87012987 | 0.882133453 | 0.923566879 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | MI | 0.926184217 | 0.842545061 | 0.876980429 | 0.761363636 | 0.744444444 | 0.921544209 | 0.752808989 | 0.832994327 | 0.914709518 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | STTC | 0.928797009 | 0.795166268 | 0.869058714 | 0.704132231 | 0.806818182 | 0.889369592 | 0.751985878 | 0.848093887 | 0.933809215 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | CD | 0.925936531 | 0.856327153 | 0.90167754 | 0.81981982 | 0.735353535 | 0.951544518 | 0.775292865 | 0.843449027 | 0.923031727 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | HYP | 0.89324146 | 0.613241134 | 0.902143523 | 0.612403101 | 0.589552239 | 0.946751864 | 0.600760456 | 0.768152051 | 0.941737288 |
| scratch | M4 | 202 | fold9 validation, not test | per seed | 1 | macro | 0.924364156 | 0.807856144 | 0.885740913 | 0.745923891 | 0.757642057 | 0.912287041 | 0.750195612 | 0.834964549 | 0.927370925 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | NORM | 0.945438081 | 0.929569606 | 0.874184529 | 0.82650143 | 0.907853403 | 0.847187238 | 0.865269461 | 0.87752032 | 0.919781222 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | MI | 0.929864859 | 0.838359807 | 0.873252563 | 0.740143369 | 0.764814815 | 0.909713574 | 0.752276867 | 0.837264194 | 0.920025189 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | STTC | 0.924825355 | 0.779190632 | 0.865330848 | 0.701517707 | 0.787878788 | 0.890605686 | 0.742194469 | 0.839242237 | 0.92788152 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | CD | 0.928770442 | 0.847453452 | 0.88583411 | 0.729779412 | 0.802020202 | 0.910963053 | 0.764196343 | 0.856491627 | 0.938826467 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | HYP | 0.894348147 | 0.652819112 | 0.900745573 | 0.595818815 | 0.638059701 | 0.938232162 | 0.616216216 | 0.788145932 | 0.947821409 |
| scratch | M4 | 303 | fold9 validation, not test | per seed | 1 | macro | 0.924649377 | 0.809478522 | 0.879869525 | 0.718752147 | 0.780125382 | 0.899340342 | 0.748030671 | 0.839732862 | 0.930867161 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | NORM | 0.943621665 | 0.922741493 | 0.864864865 | 0.818181818 | 0.895287958 | 0.840470193 | 0.855 | 0.867879076 | 0.909173479 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | MI | 0.925126839 | 0.817467621 | 0.861136999 | 0.690851735 | 0.811111111 | 0.877957659 | 0.746166951 | 0.844534385 | 0.932539683 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | STTC | 0.928596846 | 0.778489291 | 0.877446412 | 0.730434783 | 0.795454545 | 0.904202719 | 0.761559383 | 0.849828632 | 0.931253978 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | CD | 0.930648704 | 0.853966824 | 0.893289842 | 0.766 | 0.773737374 | 0.929133858 | 0.769849246 | 0.851435616 | 0.931956258 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | HYP | 0.885454914 | 0.62325467 | 0.897017707 | 0.58245614 | 0.619402985 | 0.936634718 | 0.600361664 | 0.778018851 | 0.945190758 |
| scratch | flat | 101 | fold9 validation, not test | per seed | 1 | macro | 0.922689794 | 0.79918398 | 0.878751165 | 0.717584895 | 0.778998795 | 0.897679829 | 0.746587449 | 0.838339312 | 0.930022831 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | NORM | 0.946910731 | 0.930218955 | 0.865796831 | 0.812558575 | 0.907853403 | 0.832073887 | 0.857566766 | 0.869963645 | 0.918443003 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | MI | 0.928824777 | 0.832411151 | 0.860205033 | 0.685185185 | 0.822222222 | 0.872976339 | 0.747474747 | 0.84759928 | 0.935914553 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | STTC | 0.926471139 | 0.781164478 | 0.866262815 | 0.698517298 | 0.803030303 | 0.886897404 | 0.747136564 | 0.844963854 | 0.932423652 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | CD | 0.924627254 | 0.84873847 | 0.895153774 | 0.796052632 | 0.733333333 | 0.943670503 | 0.76340694 | 0.838501918 | 0.921893491 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | HYP | 0.891115509 | 0.633904476 | 0.89888164 | 0.585858586 | 0.649253731 | 0.934504792 | 0.615929204 | 0.791879262 | 0.949161709 |
| scratch | flat | 202 | fold9 validation, not test | per seed | 1 | macro | 0.923589882 | 0.805287506 | 0.877260019 | 0.715634455 | 0.783138599 | 0.894024585 | 0.746302844 | 0.838581592 | 0.931567281 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | NORM | 0.948873093 | 0.932978501 | 0.882106244 | 0.844793713 | 0.90052356 | 0.867338371 | 0.87176888 | 0.883930966 | 0.915780142 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | MI | 0.925005765 | 0.836902795 | 0.867660764 | 0.709836066 | 0.801851852 | 0.889788294 | 0.753043478 | 0.845820073 | 0.930338542 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | STTC | 0.926111782 | 0.786516095 | 0.870922647 | 0.702093398 | 0.825757576 | 0.88566131 | 0.758920801 | 0.855709443 | 0.939672131 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | CD | 0.92617269 | 0.842923613 | 0.897017707 | 0.801762115 | 0.735353535 | 0.945487583 | 0.767123288 | 0.840420559 | 0.922576832 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | HYP | 0.896791998 | 0.644071731 | 0.91332712 | 0.688073394 | 0.559701493 | 0.963791267 | 0.617283951 | 0.76174638 | 0.93879668 |
| P-inst | M4 | 101 | fold9 validation, not test | per seed | 1 | macro | 0.924591066 | 0.808678547 | 0.886206897 | 0.749311737 | 0.764637603 | 0.910413365 | 0.753628079 | 0.837525484 | 0.929432865 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | NORM | 0.949337307 | 0.935492512 | 0.88443616 | 0.867082035 | 0.87434555 | 0.892527288 | 0.870698644 | 0.883436419 | 0.898562975 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | MI | 0.928490383 | 0.841755839 | 0.881640261 | 0.776061776 | 0.744444444 | 0.927770859 | 0.759924386 | 0.836107652 | 0.915233415 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | STTC | 0.925082874 | 0.781778831 | 0.874184529 | 0.728723404 | 0.778409091 | 0.905438813 | 0.752747253 | 0.841923952 | 0.926042984 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | CD | 0.923131986 | 0.848759481 | 0.892357875 | 0.768292683 | 0.763636364 | 0.930950939 | 0.765957447 | 0.847293651 | 0.929262394 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | HYP | 0.906160094 | 0.644731659 | 0.908201305 | 0.638132296 | 0.611940299 | 0.950479233 | 0.624761905 | 0.781209766 | 0.944944415 |
| P-inst | M4 | 202 | fold9 validation, not test | per seed | 1 | macro | 0.926440529 | 0.810503664 | 0.888164026 | 0.755658439 | 0.754555149 | 0.921433427 | 0.754817927 | 0.837994288 | 0.922809237 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | NORM | 0.951529139 | 0.93913129 | 0.88443616 | 0.856710394 | 0.889005236 | 0.88077246 | 0.872559096 | 0.884888848 | 0.908225108 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | MI | 0.933744984 | 0.847371097 | 0.87138863 | 0.72 | 0.8 | 0.895392279 | 0.757894737 | 0.847696139 | 0.930142303 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | STTC | 0.92860504 | 0.788145918 | 0.872320596 | 0.709570957 | 0.814393939 | 0.891223733 | 0.758377425 | 0.852808836 | 0.936363636 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | CD | 0.928327491 | 0.853109187 | 0.881174278 | 0.712765957 | 0.812121212 | 0.90187765 | 0.759206799 | 0.856999431 | 0.941213654 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | HYP | 0.903326816 | 0.673168496 | 0.897017707 | 0.572307692 | 0.694029851 | 0.925985091 | 0.627318718 | 0.810007471 | 0.954969797 |
| P-inst | M4 | 303 | fold9 validation, not test | per seed | 1 | macro | 0.929106694 | 0.820185198 | 0.881267474 | 0.714271 | 0.801910048 | 0.899050243 | 0.755071355 | 0.850480145 | 0.9341829 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | NORM | 0.942476954 | 0.922533259 | 0.863000932 | 0.815061964 | 0.895287958 | 0.837111671 | 0.853293413 | 0.866199814 | 0.908842297 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | MI | 0.921944329 | 0.826560701 | 0.864864865 | 0.718531469 | 0.761111111 | 0.899750934 | 0.739208633 | 0.830431023 | 0.918043202 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | STTC | 0.927832481 | 0.783479549 | 0.879776328 | 0.738515901 | 0.791666667 | 0.908529048 | 0.76416819 | 0.850097857 | 0.930379747 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | CD | 0.927106315 | 0.845512633 | 0.886300093 | 0.755600815 | 0.749494949 | 0.927316778 | 0.752535497 | 0.838405864 | 0.925075529 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | HYP | 0.90261949 | 0.665678018 | 0.894687791 | 0.566037736 | 0.671641791 | 0.926517572 | 0.614334471 | 0.799079681 | 0.951859956 |
| P-inst | flat | 101 | fold9 validation, not test | per seed | 1 | macro | 0.924395914 | 0.808752832 | 0.877726002 | 0.718749577 | 0.773840495 | 0.899845201 | 0.744708041 | 0.836842848 | 0.926840146 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | NORM | 0.945140034 | 0.927959607 | 0.875116496 | 0.847320526 | 0.877486911 | 0.873215785 | 0.862139918 | 0.875351348 | 0.898876404 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | MI | 0.929005812 | 0.83593927 | 0.876048462 | 0.730639731 | 0.803703704 | 0.900373599 | 0.765432099 | 0.852038651 | 0.931701031 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | STTC | 0.924952944 | 0.78356435 | 0.869058714 | 0.705490849 | 0.803030303 | 0.890605686 | 0.751107174 | 0.846817995 | 0.932686084 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | CD | 0.92970529 | 0.854719256 | 0.898415657 | 0.825882353 | 0.709090909 | 0.95517868 | 0.763043478 | 0.832134794 | 0.916327716 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | HYP | 0.889243876 | 0.644029471 | 0.899813607 | 0.591065292 | 0.641791045 | 0.936634718 | 0.615384615 | 0.789212881 | 0.948247978 |
| P-inst | flat | 202 | fold9 validation, not test | per seed | 1 | macro | 0.923609591 | 0.809242391 | 0.883690587 | 0.74007975 | 0.767020574 | 0.911201693 | 0.751421457 | 0.839111134 | 0.925567843 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | NORM | 0.94504596 | 0.929209484 | 0.869524697 | 0.839879154 | 0.873298429 | 0.866498741 | 0.856262834 | 0.869898585 | 0.895056375 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | MI | 0.926681196 | 0.828353168 | 0.862068966 | 0.690031153 | 0.82037037 | 0.876089664 | 0.749576988 | 0.848230017 | 0.935505319 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | STTC | 0.922260694 | 0.781759764 | 0.863466915 | 0.688603531 | 0.8125 | 0.880098888 | 0.745438749 | 0.846299444 | 0.934996717 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | CD | 0.931452624 | 0.856370874 | 0.891425909 | 0.763052209 | 0.767676768 | 0.928528165 | 0.765357503 | 0.848102466 | 0.930218447 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | HYP | 0.903475832 | 0.661524764 | 0.91472507 | 0.701421801 | 0.552238806 | 0.966453674 | 0.617954071 | 0.75934624 | 0.937984496 |
| P-inst | flat | 303 | fold9 validation, not test | per seed | 1 | macro | 0.925783261 | 0.811443611 | 0.880242311 | 0.73659757 | 0.765216875 | 0.903533826 | 0.746918029 | 0.83437535 | 0.926752271 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | NORM | 0.946812261 | 0.932601983 | 0.873252563 | 0.835132483 | 0.891099476 | 0.858942065 | 0.862208713 | 0.875020771 | 0.90771961 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | MI | 0.928307043 | 0.833682692 | 0.871854613 | 0.710651828 | 0.827777778 | 0.886674969 | 0.764756202 | 0.857226373 | 0.938694792 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | STTC | 0.924650944 | 0.787259306 | 0.875582479 | 0.744840525 | 0.751893939 | 0.915945612 | 0.748350613 | 0.833919776 | 0.918784873 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | CD | 0.929786049 | 0.853803761 | 0.894221808 | 0.759689922 | 0.791919192 | 0.924894004 | 0.775469832 | 0.858406598 | 0.936809816 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | HYP | 0.89340041 | 0.635970219 | 0.903075489 | 0.613636364 | 0.604477612 | 0.945686901 | 0.609022556 | 0.775082256 | 0.943676939 |
| P-patient | M4 | 101 | fold9 validation, not test | per seed | 1 | macro | 0.924591342 | 0.808663592 | 0.88359739 | 0.732790225 | 0.773433599 | 0.90642871 | 0.751961583 | 0.839931155 | 0.929137206 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | NORM | 0.9480361 | 0.932816624 | 0.879776328 | 0.848151848 | 0.889005236 | 0.872376154 | 0.86809816 | 0.880690695 | 0.907423581 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | MI | 0.931369632 | 0.840833723 | 0.878378378 | 0.748663102 | 0.777777778 | 0.912204234 | 0.762942779 | 0.844991006 | 0.924290221 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | STTC | 0.9262581 | 0.78627042 | 0.861136999 | 0.675840979 | 0.837121212 | 0.868974042 | 0.747884941 | 0.853047627 | 0.942359249 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | CD | 0.927968969 | 0.847499204 | 0.892357875 | 0.775 | 0.751515152 | 0.9345851 | 0.763076923 | 0.843050126 | 0.926170468 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | HYP | 0.889041216 | 0.630809197 | 0.903541473 | 0.625514403 | 0.567164179 | 0.951544196 | 0.594911937 | 0.759354188 | 0.939043615 |
| P-patient | M4 | 202 | fold9 validation, not test | per seed | 1 | macro | 0.924534803 | 0.807645834 | 0.883038211 | 0.734634066 | 0.764516711 | 0.907936745 | 0.747382948 | 0.836226728 | 0.927857427 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | NORM | 0.946528281 | 0.928629986 | 0.873718546 | 0.826959847 | 0.905759162 | 0.848026868 | 0.864567716 | 0.876893015 | 0.918181818 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | MI | 0.923717771 | 0.840086149 | 0.878844362 | 0.763157895 | 0.751851852 | 0.921544209 | 0.757462687 | 0.836698031 | 0.916976456 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | STTC | 0.919720615 | 0.768901107 | 0.865330848 | 0.698175788 | 0.797348485 | 0.887515451 | 0.744473917 | 0.842431968 | 0.930654569 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | CD | 0.932232072 | 0.851512872 | 0.894221808 | 0.769076305 | 0.773737374 | 0.930345245 | 0.771399799 | 0.85204131 | 0.932038835 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | HYP | 0.903193696 | 0.675364232 | 0.912861137 | 0.670886076 | 0.593283582 | 0.958466454 | 0.62970297 | 0.775875018 | 0.942902043 |
| P-patient | M4 | 303 | fold9 validation, not test | per seed | 1 | macro | 0.925078487 | 0.812898869 | 0.88499534 | 0.745651182 | 0.764396091 | 0.909179646 | 0.753521418 | 0.836787868 | 0.928150744 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | NORM | 0.949935159 | 0.934496669 | 0.87278658 | 0.813419118 | 0.926701571 | 0.829554996 | 0.866372981 | 0.878128283 | 0.933837429 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | MI | 0.928254001 | 0.842786681 | 0.882572227 | 0.769662921 | 0.761111111 | 0.923412204 | 0.765363128 | 0.842261658 | 0.919975186 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | STTC | 0.925699751 | 0.779563064 | 0.858807083 | 0.67281106 | 0.829545455 | 0.868355995 | 0.743002545 | 0.848950725 | 0.939799331 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | CD | 0.928689683 | 0.856178152 | 0.897017707 | 0.792735043 | 0.749494949 | 0.941247729 | 0.770508827 | 0.845371339 | 0.926102503 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | HYP | 0.893497767 | 0.647865796 | 0.908201305 | 0.648535565 | 0.578358209 | 0.955271565 | 0.611439842 | 0.766814887 | 0.940744625 |
| P-patient | flat | 101 | fold9 validation, not test | per seed | 1 | macro | 0.925215272 | 0.812178072 | 0.88387698 | 0.739432741 | 0.769042259 | 0.903568498 | 0.751337465 | 0.836305378 | 0.932091815 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | NORM | 0.944507893 | 0.928838703 | 0.870456664 | 0.841574168 | 0.873298429 | 0.868178002 | 0.857142857 | 0.870738215 | 0.895238095 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | MI | 0.927187399 | 0.821388712 | 0.873718546 | 0.738053097 | 0.772222222 | 0.907845579 | 0.754751131 | 0.840033901 | 0.922201139 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | STTC | 0.927034171 | 0.791531378 | 0.869524697 | 0.709459459 | 0.795454545 | 0.893695921 | 0.75 | 0.844575233 | 0.930501931 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | CD | 0.929033521 | 0.851085756 | 0.890027959 | 0.767010309 | 0.751515152 | 0.931556632 | 0.759183673 | 0.841535892 | 0.925948224 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | HYP | 0.89693704 | 0.627998657 | 0.878378378 | 0.509186352 | 0.723880597 | 0.900425985 | 0.597842835 | 0.812153291 | 0.958073654 |
| P-patient | flat | 202 | fold9 validation, not test | per seed | 1 | macro | 0.924940005 | 0.804168641 | 0.876421249 | 0.713056677 | 0.783274189 | 0.900340424 | 0.743784099 | 0.841807306 | 0.926392609 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | NORM | 0.948257657 | 0.929547015 | 0.86999068 | 0.823754789 | 0.90052356 | 0.845507976 | 0.860430215 | 0.873015768 | 0.913793103 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | MI | 0.91709792 | 0.816103815 | 0.865796831 | 0.725806452 | 0.75 | 0.904732254 | 0.737704918 | 0.827366127 | 0.914987406 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | STTC | 0.930270723 | 0.78694364 | 0.877912395 | 0.74270073 | 0.770833333 | 0.912855377 | 0.756505576 | 0.841844355 | 0.92428035 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | CD | 0.931506464 | 0.849728336 | 0.890493942 | 0.747148289 | 0.793939394 | 0.919442762 | 0.769833497 | 0.856691078 | 0.937037037 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | HYP | 0.89709599 | 0.647995402 | 0.891425909 | 0.551319648 | 0.701492537 | 0.918530351 | 0.617405583 | 0.810011444 | 0.95567867 |
| P-patient | flat | 303 | fold9 validation, not test | per seed | 1 | macro | 0.924845751 | 0.806063641 | 0.879123952 | 0.718145982 | 0.783357765 | 0.900213744 | 0.748375958 | 0.841785755 | 0.929155313 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | NORM | 0.946826035 | 0.931750476 | 0.878378378 | 0.837410915 | 0.902268761 | 0.859221942 | 0.868485276 | 0.880745352 | 0.91658686 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | MI | 0.926148471 | 0.834980839 | 0.872165269 | 0.739248774 | 0.761728395 | 0.909298464 | 0.749991582 | 0.83551343 | 0.919073431 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | STTC | 0.925433647 | 0.78515804 | 0.867194781 | 0.704684914 | 0.79229798 | 0.891635764 | 0.745884898 | 0.841966872 | 0.929371426 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | CD | 0.927036568 | 0.85192687 | 0.893445169 | 0.770313485 | 0.772390572 | 0.929739552 | 0.769982763 | 0.851065062 | 0.931784743 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | HYP | 0.89397594 | 0.632624513 | 0.90167754 | 0.60630298 | 0.608208955 | 0.943556976 | 0.606916752 | 0.775882965 | 0.944077952 |
| scratch | M4 | N/A | fold9 validation, not test | mean | 3 | macro | 0.923884132 | 0.807288148 | 0.882572227 | 0.731592213 | 0.767378933 | 0.90669054 | 0.748252254 | 0.837034736 | 0.928178882 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | NORM | 0.945266198 | 0.926480224 | 0.865330848 | 0.815370197 | 0.901570681 | 0.83627204 | 0.856283383 | 0.86892136 | 0.913808241 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | MI | 0.926975808 | 0.824939386 | 0.860671016 | 0.68801846 | 0.816666667 | 0.875466999 | 0.746820849 | 0.846066833 | 0.934227118 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | STTC | 0.927533993 | 0.779826884 | 0.871854613 | 0.71447604 | 0.799242424 | 0.895550062 | 0.754347974 | 0.847396243 | 0.931838815 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | CD | 0.927637979 | 0.851352647 | 0.894221808 | 0.781026316 | 0.753535354 | 0.93640218 | 0.766628093 | 0.844968767 | 0.926924874 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | HYP | 0.888285211 | 0.628579573 | 0.897949674 | 0.584157363 | 0.634328358 | 0.935569755 | 0.608145434 | 0.784949057 | 0.947176233 |
| scratch | flat | N/A | fold9 validation, not test | mean | 2 | macro | 0.923139838 | 0.802235743 | 0.878005592 | 0.716609675 | 0.781068697 | 0.895852207 | 0.746445146 | 0.838460452 | 0.930795056 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | NORM | 0.94991318 | 0.935867435 | 0.883659522 | 0.856195381 | 0.887958115 | 0.880212706 | 0.87167554 | 0.884085411 | 0.907522742 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | MI | 0.929080378 | 0.84200991 | 0.873563218 | 0.735299281 | 0.782098765 | 0.904317144 | 0.7569542 | 0.843207955 | 0.925238087 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | STTC | 0.926599899 | 0.785480281 | 0.872475924 | 0.713462586 | 0.806186869 | 0.894107952 | 0.756681826 | 0.85014741 | 0.93402625 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | CD | 0.925877389 | 0.848264094 | 0.890183287 | 0.760940252 | 0.77037037 | 0.926105391 | 0.764095844 | 0.848237881 | 0.931017627 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | HYP | 0.90209297 | 0.653990629 | 0.906182044 | 0.632837794 | 0.621890547 | 0.946751864 | 0.623121525 | 0.784321205 | 0.946236964 |
| P-inst | M4 | N/A | fold9 validation, not test | mean | 3 | macro | 0.926712763 | 0.81312247 | 0.885212799 | 0.739747059 | 0.773700933 | 0.910299011 | 0.754505787 | 0.841999972 | 0.928808334 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | NORM | 0.944220983 | 0.92656745 | 0.869214042 | 0.834087215 | 0.882024433 | 0.858942065 | 0.857232055 | 0.870483249 | 0.900925025 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | MI | 0.925877112 | 0.830284379 | 0.867660764 | 0.713067451 | 0.795061728 | 0.892071399 | 0.751405907 | 0.843566564 | 0.928416517 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | STTC | 0.925015373 | 0.782934554 | 0.870767319 | 0.710870094 | 0.80239899 | 0.893077874 | 0.753571371 | 0.847738432 | 0.932687516 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | CD | 0.92942141 | 0.852200921 | 0.89204722 | 0.781511792 | 0.742087542 | 0.937007874 | 0.760312159 | 0.839547708 | 0.923873897 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | HYP | 0.8984464 | 0.657077418 | 0.903075489 | 0.619508276 | 0.621890547 | 0.943201988 | 0.615891052 | 0.782546268 | 0.94603081 |
| P-inst | flat | N/A | fold9 validation, not test | mean | 3 | macro | 0.924596255 | 0.809812945 | 0.880552967 | 0.731808965 | 0.768692648 | 0.90486024 | 0.747682509 | 0.836776444 | 0.926386753 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | NORM | 0.947125547 | 0.931349531 | 0.875582479 | 0.836748059 | 0.895287958 | 0.859781696 | 0.864958196 | 0.877534827 | 0.911108336 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | MI | 0.927798149 | 0.838200855 | 0.876359118 | 0.740824275 | 0.785802469 | 0.906807804 | 0.761720556 | 0.846305137 | 0.926653823 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | STTC | 0.92354322 | 0.780810278 | 0.867350109 | 0.706285764 | 0.795454545 | 0.890811702 | 0.746903157 | 0.843133124 | 0.930599564 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | CD | 0.929995697 | 0.850938613 | 0.893600497 | 0.767922076 | 0.772390572 | 0.92994145 | 0.769982185 | 0.851166011 | 0.93167304 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | HYP | 0.895211774 | 0.647381216 | 0.9064927 | 0.636678948 | 0.588308458 | 0.951899184 | 0.611212488 | 0.770103821 | 0.941874199 |
| P-patient | M4 | N/A | fold9 validation, not test | mean | 3 | macro | 0.924734877 | 0.809736098 | 0.88387698 | 0.737691824 | 0.767448801 | 0.907848367 | 0.750955316 | 0.837648584 | 0.928381792 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | NORM | 0.947566903 | 0.930960795 | 0.871077975 | 0.826249358 | 0.90017452 | 0.847746991 | 0.861315351 | 0.873960756 | 0.914289543 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | MI | 0.924179773 | 0.826759736 | 0.874029202 | 0.74450749 | 0.761111111 | 0.911996679 | 0.752606393 | 0.836553895 | 0.919054577 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | STTC | 0.927668215 | 0.786012694 | 0.868748058 | 0.70832375 | 0.798611111 | 0.891635764 | 0.74983604 | 0.845123438 | 0.931527204 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | CD | 0.929743223 | 0.852330748 | 0.892513203 | 0.768964547 | 0.764983165 | 0.930749041 | 0.766508666 | 0.847866103 | 0.929695921 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | HYP | 0.895843599 | 0.641286618 | 0.892668531 | 0.569680522 | 0.667910448 | 0.924742634 | 0.608896087 | 0.796326541 | 0.951498983 |
| P-patient | flat | N/A | fold9 validation, not test | mean | 3 | macro | 0.925000343 | 0.807470118 | 0.879807394 | 0.723545133 | 0.778558071 | 0.901374222 | 0.747832507 | 0.839966146 | 0.929213246 |



### Table 3b — validation, not test



| family | architecture | domain | budget | method | source_seed | draw_seed | role | aggregation | fits | label | TP | TN | FP | FN | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16101 | A | per episode | 1 | CD_strict | 11 | 457 | 13 | 19 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16101 | B | per episode | 1 | CD_strict | 10 | 469 | 7 | 14 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16101 | A | per episode | 1 | CD_strict | 26 | 386 | 84 | 4 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16101 | B | per episode | 1 | CD_strict | 16 | 393 | 83 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16101 | A | per episode | 1 | CD_strict | 25 | 398 | 72 | 5 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16101 | B | per episode | 1 | CD_strict | 16 | 410 | 66 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16102 | A | per episode | 1 | CD_strict | 2 | 468 | 2 | 28 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16102 | B | per episode | 1 | CD_strict | 5 | 475 | 1 | 19 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16102 | A | per episode | 1 | CD_strict | 26 | 386 | 84 | 4 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16102 | B | per episode | 1 | CD_strict | 16 | 393 | 83 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16102 | A | per episode | 1 | CD_strict | 23 | 420 | 50 | 7 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16102 | B | per episode | 1 | CD_strict | 15 | 423 | 53 | 9 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16103 | A | per episode | 1 | CD_strict | 12 | 460 | 10 | 18 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16103 | B | per episode | 1 | CD_strict | 9 | 469 | 7 | 15 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16103 | A | per episode | 1 | CD_strict | 26 | 386 | 84 | 4 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16103 | B | per episode | 1 | CD_strict | 16 | 393 | 83 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16103 | A | per episode | 1 | CD_strict | 24 | 414 | 56 | 6 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16103 | B | per episode | 1 | CD_strict | 16 | 420 | 56 | 8 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | CD | 27 | 428 | 26 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | STTC | 62 | 336 | 53 | 49 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | CD | 25 | 422 | 32 | 21 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | STTC | 71 | 345 | 44 | 40 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | A | per episode | 1 | CD | 29 | 418 | 36 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | A | per episode | 1 | STTC | 44 | 342 | 47 | 67 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | B | per episode | 1 | CD | 27 | 410 | 44 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | B | per episode | 1 | STTC | 38 | 351 | 38 | 73 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | A | per episode | 1 | CD | 29 | 416 | 38 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | A | per episode | 1 | STTC | 50 | 339 | 50 | 61 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | B | per episode | 1 | CD | 27 | 409 | 45 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | B | per episode | 1 | STTC | 52 | 336 | 53 | 59 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | CD | 27 | 428 | 26 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | STTC | 55 | 332 | 57 | 56 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | CD | 26 | 420 | 34 | 20 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | STTC | 65 | 347 | 42 | 46 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | A | per episode | 1 | CD | 29 | 416 | 38 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | A | per episode | 1 | STTC | 48 | 334 | 55 | 63 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | B | per episode | 1 | CD | 27 | 408 | 46 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | B | per episode | 1 | STTC | 43 | 344 | 45 | 68 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | A | per episode | 1 | CD | 27 | 426 | 28 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | A | per episode | 1 | STTC | 43 | 341 | 48 | 68 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | B | per episode | 1 | CD | 25 | 419 | 35 | 21 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | B | per episode | 1 | STTC | 39 | 350 | 39 | 72 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | CD | 18 | 435 | 19 | 28 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | STTC | 56 | 339 | 50 | 55 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | CD | 18 | 437 | 17 | 28 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | STTC | 61 | 342 | 47 | 50 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | A | per episode | 1 | CD | 29 | 417 | 37 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | A | per episode | 1 | STTC | 43 | 344 | 45 | 68 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | B | per episode | 1 | CD | 27 | 411 | 43 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | B | per episode | 1 | STTC | 37 | 350 | 39 | 74 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | A | per episode | 1 | CD | 29 | 427 | 27 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | A | per episode | 1 | STTC | 42 | 345 | 44 | 69 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | B | per episode | 1 | CD | 25 | 419 | 35 | 21 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | B | per episode | 1 | STTC | 38 | 350 | 39 | 73 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16101 | A | per episode | 1 | CD_strict | 11 | 459 | 11 | 19 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16101 | B | per episode | 1 | CD_strict | 6 | 461 | 15 | 18 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16102 | A | per episode | 1 | CD_strict | 5 | 468 | 2 | 25 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16102 | B | per episode | 1 | CD_strict | 4 | 471 | 5 | 20 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16103 | A | per episode | 1 | CD_strict | 9 | 466 | 4 | 21 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16103 | B | per episode | 1 | CD_strict | 6 | 469 | 7 | 18 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | CD | 28 | 440 | 14 | 18 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | STTC | 61 | 340 | 49 | 50 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | CD | 24 | 430 | 24 | 22 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | STTC | 64 | 339 | 50 | 47 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | CD | 25 | 436 | 18 | 21 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | STTC | 57 | 330 | 59 | 54 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | CD | 23 | 425 | 29 | 23 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | STTC | 62 | 338 | 51 | 49 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | CD | 23 | 443 | 11 | 23 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | STTC | 59 | 342 | 47 | 52 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | CD | 17 | 437 | 17 | 29 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | STTC | 54 | 345 | 44 | 57 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16101 | A | per episode | 1 | CD_strict | 8 | 461 | 9 | 22 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16101 | B | per episode | 1 | CD_strict | 9 | 465 | 11 | 15 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16101 | A | per episode | 1 | CD_strict | 24 | 416 | 54 | 6 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16101 | B | per episode | 1 | CD_strict | 16 | 414 | 62 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16101 | A | per episode | 1 | CD_strict | 22 | 442 | 28 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16101 | B | per episode | 1 | CD_strict | 14 | 439 | 37 | 10 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16102 | A | per episode | 1 | CD_strict | 7 | 470 | 0 | 23 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16102 | B | per episode | 1 | CD_strict | 4 | 474 | 2 | 20 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16102 | A | per episode | 1 | CD_strict | 24 | 417 | 53 | 6 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16102 | B | per episode | 1 | CD_strict | 16 | 415 | 61 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16102 | A | per episode | 1 | CD_strict | 19 | 448 | 22 | 11 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16102 | B | per episode | 1 | CD_strict | 12 | 441 | 35 | 12 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16103 | A | per episode | 1 | CD_strict | 9 | 465 | 5 | 21 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16103 | B | per episode | 1 | CD_strict | 6 | 473 | 3 | 18 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16103 | A | per episode | 1 | CD_strict | 24 | 417 | 53 | 6 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16103 | B | per episode | 1 | CD_strict | 16 | 415 | 61 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16103 | A | per episode | 1 | CD_strict | 19 | 443 | 27 | 11 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16103 | B | per episode | 1 | CD_strict | 9 | 448 | 28 | 15 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | CD | 25 | 439 | 15 | 21 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | STTC | 67 | 323 | 66 | 44 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | CD | 22 | 431 | 23 | 24 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | STTC | 67 | 338 | 51 | 44 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | A | per episode | 1 | CD | 30 | 422 | 32 | 16 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | A | per episode | 1 | STTC | 31 | 351 | 38 | 80 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | B | per episode | 1 | CD | 27 | 414 | 40 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | B | per episode | 1 | STTC | 23 | 365 | 24 | 88 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | A | per episode | 1 | CD | 29 | 426 | 28 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | A | per episode | 1 | STTC | 40 | 350 | 39 | 71 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | B | per episode | 1 | CD | 27 | 418 | 36 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | B | per episode | 1 | STTC | 24 | 362 | 27 | 87 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | CD | 26 | 436 | 18 | 20 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | STTC | 60 | 336 | 53 | 51 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | CD | 21 | 427 | 27 | 25 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | STTC | 60 | 347 | 42 | 51 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | A | per episode | 1 | CD | 29 | 425 | 29 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | A | per episode | 1 | STTC | 30 | 351 | 38 | 81 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | B | per episode | 1 | CD | 27 | 415 | 39 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | B | per episode | 1 | STTC | 23 | 366 | 23 | 88 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | A | per episode | 1 | CD | 29 | 428 | 26 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | A | per episode | 1 | STTC | 43 | 349 | 40 | 68 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | B | per episode | 1 | CD | 24 | 421 | 33 | 22 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | B | per episode | 1 | STTC | 28 | 361 | 28 | 83 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | CD | 23 | 447 | 7 | 23 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | STTC | 59 | 331 | 58 | 52 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | CD | 20 | 437 | 17 | 26 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | STTC | 64 | 346 | 43 | 47 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | A | per episode | 1 | CD | 29 | 423 | 31 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | A | per episode | 1 | STTC | 25 | 356 | 33 | 86 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | B | per episode | 1 | CD | 27 | 415 | 39 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | B | per episode | 1 | STTC | 21 | 367 | 22 | 90 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | A | per episode | 1 | CD | 29 | 433 | 21 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | A | per episode | 1 | STTC | 29 | 352 | 37 | 82 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | B | per episode | 1 | CD | 22 | 422 | 32 | 24 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | B | per episode | 1 | STTC | 23 | 365 | 24 | 88 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16101 | A | per episode | 1 | CD_strict | 12 | 460 | 10 | 18 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16101 | B | per episode | 1 | CD_strict | 9 | 463 | 13 | 15 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16102 | A | per episode | 1 | CD_strict | 8 | 467 | 3 | 22 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16102 | B | per episode | 1 | CD_strict | 8 | 471 | 5 | 16 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16103 | A | per episode | 1 | CD_strict | 15 | 467 | 3 | 15 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16103 | B | per episode | 1 | CD_strict | 10 | 471 | 5 | 14 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | CD | 25 | 435 | 19 | 21 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | STTC | 68 | 327 | 62 | 43 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | CD | 23 | 422 | 32 | 23 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | STTC | 68 | 344 | 45 | 43 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | CD | 25 | 433 | 21 | 21 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | STTC | 60 | 345 | 44 | 51 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | CD | 23 | 425 | 29 | 23 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | STTC | 70 | 354 | 35 | 41 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | CD | 21 | 444 | 10 | 25 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | STTC | 56 | 342 | 47 | 55 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | CD | 16 | 440 | 14 | 30 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | STTC | 60 | 356 | 33 | 51 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16101 | A | per episode | 1 | CD_strict | 9 | 464 | 6 | 21 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16101 | B | per episode | 1 | CD_strict | 10 | 465 | 11 | 14 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16101 | A | per episode | 1 | CD_strict | 23 | 398 | 72 | 7 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16101 | B | per episode | 1 | CD_strict | 16 | 396 | 80 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16101 | A | per episode | 1 | CD_strict | 18 | 440 | 30 | 12 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16101 | B | per episode | 1 | CD_strict | 15 | 437 | 39 | 9 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16102 | A | per episode | 1 | CD_strict | 1 | 470 | 0 | 29 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16102 | B | per episode | 1 | CD_strict | 4 | 475 | 1 | 20 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16102 | A | per episode | 1 | CD_strict | 23 | 398 | 72 | 7 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16102 | B | per episode | 1 | CD_strict | 16 | 396 | 80 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16102 | A | per episode | 1 | CD_strict | 22 | 424 | 46 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16102 | B | per episode | 1 | CD_strict | 15 | 427 | 49 | 9 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16103 | A | per episode | 1 | CD_strict | 7 | 467 | 3 | 23 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16103 | B | per episode | 1 | CD_strict | 7 | 471 | 5 | 17 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16103 | A | per episode | 1 | CD_strict | 23 | 398 | 72 | 7 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16103 | B | per episode | 1 | CD_strict | 16 | 396 | 80 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16103 | A | per episode | 1 | CD_strict | 21 | 433 | 37 | 9 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16103 | B | per episode | 1 | CD_strict | 12 | 429 | 47 | 12 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | CD | 25 | 439 | 15 | 21 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | STTC | 65 | 320 | 69 | 46 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | CD | 21 | 432 | 22 | 25 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | STTC | 68 | 336 | 53 | 43 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | A | per episode | 1 | CD | 29 | 413 | 41 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | A | per episode | 1 | STTC | 43 | 335 | 54 | 68 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | B | per episode | 1 | CD | 27 | 412 | 42 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | B | per episode | 1 | STTC | 40 | 355 | 34 | 71 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | A | per episode | 1 | CD | 29 | 419 | 35 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | A | per episode | 1 | STTC | 53 | 330 | 59 | 58 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | B | per episode | 1 | CD | 27 | 417 | 37 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | B | per episode | 1 | STTC | 53 | 342 | 47 | 58 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | CD | 22 | 438 | 16 | 24 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | STTC | 43 | 338 | 51 | 68 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | CD | 22 | 430 | 24 | 24 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | STTC | 51 | 352 | 37 | 60 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | A | per episode | 1 | CD | 29 | 414 | 40 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | A | per episode | 1 | STTC | 45 | 335 | 54 | 66 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | B | per episode | 1 | CD | 27 | 411 | 43 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | B | per episode | 1 | STTC | 41 | 355 | 34 | 70 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | A | per episode | 1 | CD | 29 | 419 | 35 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | A | per episode | 1 | STTC | 47 | 328 | 61 | 64 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | B | per episode | 1 | CD | 27 | 415 | 39 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | B | per episode | 1 | STTC | 42 | 347 | 42 | 69 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | CD | 22 | 449 | 5 | 24 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | STTC | 60 | 335 | 54 | 51 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | CD | 20 | 437 | 17 | 26 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | STTC | 61 | 349 | 40 | 50 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | A | per episode | 1 | CD | 29 | 413 | 41 | 17 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | A | per episode | 1 | STTC | 40 | 338 | 51 | 71 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | B | per episode | 1 | CD | 27 | 412 | 42 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | B | per episode | 1 | STTC | 34 | 359 | 30 | 77 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | A | per episode | 1 | CD | 28 | 420 | 34 | 18 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | A | per episode | 1 | STTC | 46 | 333 | 56 | 65 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | B | per episode | 1 | CD | 26 | 418 | 36 | 20 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | B | per episode | 1 | STTC | 43 | 353 | 36 | 68 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16101 | A | per episode | 1 | CD_strict | 12 | 446 | 24 | 18 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16101 | B | per episode | 1 | CD_strict | 8 | 458 | 18 | 16 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16102 | A | per episode | 1 | CD_strict | 5 | 467 | 3 | 25 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16102 | B | per episode | 1 | CD_strict | 3 | 474 | 2 | 21 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16103 | A | per episode | 1 | CD_strict | 11 | 467 | 3 | 19 | 500 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16103 | B | per episode | 1 | CD_strict | 5 | 472 | 4 | 19 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | CD | 29 | 436 | 18 | 17 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | STTC | 74 | 334 | 55 | 37 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | CD | 26 | 425 | 29 | 20 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | STTC | 68 | 347 | 42 | 43 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | CD | 25 | 435 | 19 | 21 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | STTC | 53 | 357 | 32 | 58 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | CD | 21 | 431 | 23 | 25 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | STTC | 56 | 359 | 30 | 55 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | CD | 26 | 442 | 12 | 20 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | STTC | 65 | 336 | 53 | 46 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | CD | 21 | 439 | 15 | 25 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | STTC | 66 | 349 | 40 | 45 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | CD_strict | 9 | 463 | 7 | 21 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | CD_strict | 12 | 466 | 10 | 12 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | CD_strict | 13 | 466 | 4 | 17 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | CD_strict | 10 | 468 | 8 | 14 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | CD_strict | 15 | 463 | 7 | 15 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | CD_strict | 10 | 462 | 14 | 14 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | CD | 27 | 429 | 25 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | STTC | 64 | 337 | 52 | 47 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | CD | 25 | 422 | 32 | 21 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | STTC | 70 | 346 | 43 | 41 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | CD | 26 | 439 | 15 | 20 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | STTC | 66 | 321 | 68 | 45 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | CD | 22 | 431 | 23 | 24 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | STTC | 67 | 341 | 48 | 44 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | CD | 25 | 438 | 16 | 21 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | STTC | 63 | 328 | 61 | 48 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | CD | 23 | 431 | 23 | 23 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | STTC | 65 | 336 | 53 | 46 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | N/A | N/A | A | mean | 9 | CD_strict | 22/3 | 1394/3 | 16/3 | 68/3 | 500 |
| P-patient | M4 | CODE-15% | 128 | full | N/A | N/A | B | mean | 9 | CD_strict | 64/9 | 1412/3 | 16/3 | 152/9 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | N/A | N/A | A | mean | 9 | CD_strict | 73/3 | 3602/9 | 628/9 | 17/3 | 500 |
| P-patient | M4 | CODE-15% | 128 | head | N/A | N/A | B | mean | 9 | CD_strict | 16 | 3611/9 | 673/9 | 8 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | N/A | N/A | A | mean | 9 | CD_strict | 193/9 | 3862/9 | 368/9 | 77/9 | 500 |
| P-patient | M4 | CODE-15% | 128 | random | N/A | N/A | B | mean | 9 | CD_strict | 124/9 | 3874/9 | 410/9 | 92/9 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | CD | 215/9 | 1313/3 | 49/3 | 199/9 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | STTC | 527/9 | 2990/9 | 511/9 | 472/9 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | CD | 65/3 | 1291/3 | 71/3 | 73/3 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | STTC | 568/9 | 1034/3 | 133/3 | 431/9 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | A | mean | 9 | CD | 262/9 | 3761/9 | 325/9 | 152/9 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | A | mean | 9 | STTC | 349/9 | 3086/9 | 415/9 | 650/9 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | B | mean | 9 | CD | 27 | 412 | 42 | 19 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | B | mean | 9 | STTC | 100/3 | 3212/9 | 289/9 | 233/3 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | A | mean | 9 | CD | 86/3 | 3814/9 | 272/9 | 52/3 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | A | mean | 9 | STTC | 131/3 | 3067/9 | 434/9 | 202/3 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | B | mean | 9 | CD | 230/9 | 3758/9 | 328/9 | 184/9 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | B | mean | 9 | STTC | 38 | 3166/9 | 335/9 | 73 | 500 |
| scratch | M4 | CODE-15% | 128 | full | N/A | N/A | A | mean | 9 | CD_strict | 88/9 | 463 | 7 | 182/9 | 500 |
| scratch | M4 | CODE-15% | 128 | full | N/A | N/A | B | mean | 9 | CD_strict | 59/9 | 4210/9 | 74/9 | 157/9 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | CD | 227/9 | 3944/9 | 142/9 | 187/9 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | STTC | 553/9 | 3053/9 | 448/9 | 446/9 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | CD | 194/9 | 3874/9 | 212/9 | 220/9 | 500 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | STTC | 568/9 | 3131/9 | 370/9 | 431/9 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | CD_strict | 37/3 | 464 | 6 | 53/3 | 500 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | CD_strict | 32/3 | 1396/3 | 32/3 | 40/3 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | CD | 26 | 1306/3 | 56/3 | 20 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | STTC | 193/3 | 986/3 | 181/3 | 140/3 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | CD | 70/3 | 428 | 26 | 68/3 | 500 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | STTC | 202/3 | 341 | 48 | 131/3 | 500 |



### Table 4b — validation, not test



| family | architecture | domain | budget | method | source_seed | draw_seed | role | aggregation | fits | label | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16101 | A | per episode | 1 | CD_strict | 0.884255319 | 0.491260761 | 0.936 | 0.458333333 | 0.366666667 | 0.972340426 | 0.407407407 | 0.669503546 | 0.960084034 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16101 | A | per episode | 1 | macro | 0.884255319 | 0.491260761 | 0.936 | 0.458333333 | 0.366666667 | 0.972340426 | 0.407407407 | 0.669503546 | 0.960084034 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16101 | B | per episode | 1 | CD_strict | 0.914828431 | 0.478311497 | 0.958 | 0.588235294 | 0.416666667 | 0.985294118 | 0.487804878 | 0.700980392 | 0.971014493 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16101 | B | per episode | 1 | macro | 0.914828431 | 0.478311497 | 0.958 | 0.588235294 | 0.416666667 | 0.985294118 | 0.487804878 | 0.700980392 | 0.971014493 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16101 | A | per episode | 1 | CD_strict | 0.904751773 | 0.32864737 | 0.824 | 0.236363636 | 0.866666667 | 0.821276596 | 0.371428571 | 0.843971631 | 0.98974359 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16101 | A | per episode | 1 | macro | 0.904751773 | 0.32864737 | 0.824 | 0.236363636 | 0.866666667 | 0.821276596 | 0.371428571 | 0.843971631 | 0.98974359 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16101 | B | per episode | 1 | CD_strict | 0.875787815 | 0.203433487 | 0.818 | 0.161616162 | 0.666666667 | 0.825630252 | 0.260162602 | 0.746148459 | 0.980049875 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16101 | B | per episode | 1 | macro | 0.875787815 | 0.203433487 | 0.818 | 0.161616162 | 0.666666667 | 0.825630252 | 0.260162602 | 0.746148459 | 0.980049875 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16101 | A | per episode | 1 | CD_strict | 0.915957447 | 0.385094173 | 0.846 | 0.257731959 | 0.833333333 | 0.846808511 | 0.393700787 | 0.840070922 | 0.987593052 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16101 | A | per episode | 1 | macro | 0.915957447 | 0.385094173 | 0.846 | 0.257731959 | 0.833333333 | 0.846808511 | 0.393700787 | 0.840070922 | 0.987593052 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16101 | B | per episode | 1 | CD_strict | 0.892331933 | 0.289931994 | 0.852 | 0.195121951 | 0.666666667 | 0.861344538 | 0.301886792 | 0.764005602 | 0.980861244 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16101 | B | per episode | 1 | macro | 0.892331933 | 0.289931994 | 0.852 | 0.195121951 | 0.666666667 | 0.861344538 | 0.301886792 | 0.764005602 | 0.980861244 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16102 | A | per episode | 1 | CD_strict | 0.920496454 | 0.516999211 | 0.94 | 0.5 | 0.0666666667 | 0.995744681 | 0.117647059 | 0.531205674 | 0.943548387 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16102 | A | per episode | 1 | macro | 0.920496454 | 0.516999211 | 0.94 | 0.5 | 0.0666666667 | 0.995744681 | 0.117647059 | 0.531205674 | 0.943548387 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16102 | B | per episode | 1 | CD_strict | 0.896883754 | 0.449614221 | 0.96 | 0.833333333 | 0.208333333 | 0.99789916 | 0.333333333 | 0.603116246 | 0.961538462 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16102 | B | per episode | 1 | macro | 0.896883754 | 0.449614221 | 0.96 | 0.833333333 | 0.208333333 | 0.99789916 | 0.333333333 | 0.603116246 | 0.961538462 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16102 | A | per episode | 1 | CD_strict | 0.904751773 | 0.328715191 | 0.824 | 0.236363636 | 0.866666667 | 0.821276596 | 0.371428571 | 0.843971631 | 0.98974359 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16102 | A | per episode | 1 | macro | 0.904751773 | 0.328715191 | 0.824 | 0.236363636 | 0.866666667 | 0.821276596 | 0.371428571 | 0.843971631 | 0.98974359 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16102 | B | per episode | 1 | CD_strict | 0.87570028 | 0.203312884 | 0.818 | 0.161616162 | 0.666666667 | 0.825630252 | 0.260162602 | 0.746148459 | 0.980049875 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16102 | B | per episode | 1 | macro | 0.87570028 | 0.203312884 | 0.818 | 0.161616162 | 0.666666667 | 0.825630252 | 0.260162602 | 0.746148459 | 0.980049875 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16102 | A | per episode | 1 | CD_strict | 0.899716312 | 0.302354418 | 0.886 | 0.315068493 | 0.766666667 | 0.893617021 | 0.446601942 | 0.830141844 | 0.983606557 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16102 | A | per episode | 1 | macro | 0.899716312 | 0.302354418 | 0.886 | 0.315068493 | 0.766666667 | 0.893617021 | 0.446601942 | 0.830141844 | 0.983606557 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16102 | B | per episode | 1 | CD_strict | 0.867209384 | 0.192738093 | 0.876 | 0.220588235 | 0.625 | 0.888655462 | 0.326086957 | 0.756827731 | 0.979166667 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16102 | B | per episode | 1 | macro | 0.867209384 | 0.192738093 | 0.876 | 0.220588235 | 0.625 | 0.888655462 | 0.326086957 | 0.756827731 | 0.979166667 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16103 | A | per episode | 1 | CD_strict | 0.922056738 | 0.507002899 | 0.944 | 0.545454545 | 0.4 | 0.978723404 | 0.461538462 | 0.689361702 | 0.962343096 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16103 | A | per episode | 1 | macro | 0.922056738 | 0.507002899 | 0.944 | 0.545454545 | 0.4 | 0.978723404 | 0.461538462 | 0.689361702 | 0.962343096 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16103 | B | per episode | 1 | CD_strict | 0.93802521 | 0.545981607 | 0.956 | 0.5625 | 0.375 | 0.985294118 | 0.45 | 0.680147059 | 0.969008264 |
| P-patient | M4 | CODE-15% | 128 | full | 15101 | 16103 | B | per episode | 1 | macro | 0.93802521 | 0.545981607 | 0.956 | 0.5625 | 0.375 | 0.985294118 | 0.45 | 0.680147059 | 0.969008264 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16103 | A | per episode | 1 | CD_strict | 0.904893617 | 0.329349244 | 0.824 | 0.236363636 | 0.866666667 | 0.821276596 | 0.371428571 | 0.843971631 | 0.98974359 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16103 | A | per episode | 1 | macro | 0.904893617 | 0.329349244 | 0.824 | 0.236363636 | 0.866666667 | 0.821276596 | 0.371428571 | 0.843971631 | 0.98974359 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16103 | B | per episode | 1 | CD_strict | 0.87605042 | 0.204571612 | 0.818 | 0.161616162 | 0.666666667 | 0.825630252 | 0.260162602 | 0.746148459 | 0.980049875 |
| P-patient | M4 | CODE-15% | 128 | head | 15101 | 16103 | B | per episode | 1 | macro | 0.87605042 | 0.204571612 | 0.818 | 0.161616162 | 0.666666667 | 0.825630252 | 0.260162602 | 0.746148459 | 0.980049875 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16103 | A | per episode | 1 | CD_strict | 0.918865248 | 0.424080113 | 0.876 | 0.3 | 0.8 | 0.880851064 | 0.436363636 | 0.840425532 | 0.985714286 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16103 | A | per episode | 1 | macro | 0.918865248 | 0.424080113 | 0.876 | 0.3 | 0.8 | 0.880851064 | 0.436363636 | 0.840425532 | 0.985714286 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16103 | B | per episode | 1 | CD_strict | 0.87429972 | 0.261427323 | 0.872 | 0.222222222 | 0.666666667 | 0.882352941 | 0.333333333 | 0.774509804 | 0.981308411 |
| P-patient | M4 | CODE-15% | 128 | random | 15101 | 16103 | B | per episode | 1 | macro | 0.87429972 | 0.261427323 | 0.872 | 0.222222222 | 0.666666667 | 0.882352941 | 0.333333333 | 0.774509804 | 0.981308411 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | CD | 0.898965715 | 0.574293254 | 0.91 | 0.509433962 | 0.586956522 | 0.942731278 | 0.545454545 | 0.7648439 | 0.957494407 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | STTC | 0.819889298 | 0.551714063 | 0.796 | 0.539130435 | 0.558558559 | 0.863753213 | 0.548672566 | 0.711155886 | 0.872727273 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | macro | 0.859427507 | 0.563003659 | 0.853 | 0.524282199 | 0.57275754 | 0.903242245 | 0.547063556 | 0.737999893 | 0.91511084 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | CD | 0.875550661 | 0.543898338 | 0.894 | 0.438596491 | 0.543478261 | 0.929515419 | 0.485436893 | 0.73649684 | 0.952595937 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | STTC | 0.848908034 | 0.638877975 | 0.832 | 0.617391304 | 0.63963964 | 0.88688946 | 0.628318584 | 0.76326455 | 0.896103896 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | macro | 0.862229347 | 0.591388157 | 0.863 | 0.527993898 | 0.59155895 | 0.908202439 | 0.556877739 | 0.749880695 | 0.924349916 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | A | per episode | 1 | CD | 0.890586095 | 0.626674343 | 0.894 | 0.446153846 | 0.630434783 | 0.920704846 | 0.522522523 | 0.775569814 | 0.96091954 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | A | per episode | 1 | STTC | 0.74260636 | 0.445146312 | 0.772 | 0.483516484 | 0.396396396 | 0.879177378 | 0.435643564 | 0.637786887 | 0.836185819 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | A | per episode | 1 | macro | 0.816596227 | 0.535910327 | 0.833 | 0.464835165 | 0.51341559 | 0.899941112 | 0.479083043 | 0.706678351 | 0.89855268 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | B | per episode | 1 | CD | 0.844809423 | 0.496733562 | 0.874 | 0.38028169 | 0.586956522 | 0.9030837 | 0.461538462 | 0.745020111 | 0.955710956 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | B | per episode | 1 | STTC | 0.771370342 | 0.501740913 | 0.778 | 0.5 | 0.342342342 | 0.902313625 | 0.406417112 | 0.622327984 | 0.827830189 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16101 | B | per episode | 1 | macro | 0.808089883 | 0.499237238 | 0.826 | 0.440140845 | 0.464649432 | 0.902698663 | 0.433977787 | 0.683674047 | 0.891770572 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | A | per episode | 1 | CD | 0.891447998 | 0.622293372 | 0.89 | 0.432835821 | 0.630434783 | 0.916299559 | 0.513274336 | 0.773367171 | 0.96073903 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | A | per episode | 1 | STTC | 0.746520299 | 0.458179586 | 0.778 | 0.5 | 0.45045045 | 0.871465296 | 0.473933649 | 0.660957873 | 0.8475 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | A | per episode | 1 | macro | 0.818984149 | 0.540236479 | 0.834 | 0.46641791 | 0.540442617 | 0.893882428 | 0.493603993 | 0.717162522 | 0.904119515 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | B | per episode | 1 | CD | 0.844833365 | 0.494717868 | 0.872 | 0.375 | 0.586956522 | 0.900881057 | 0.457627119 | 0.74391879 | 0.955607477 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | B | per episode | 1 | STTC | 0.774242108 | 0.488740496 | 0.776 | 0.495238095 | 0.468468468 | 0.863753213 | 0.481481481 | 0.666110841 | 0.850632911 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16101 | B | per episode | 1 | macro | 0.809537737 | 0.491729182 | 0.824 | 0.435119048 | 0.527712495 | 0.882317135 | 0.4695543 | 0.705014815 | 0.903120194 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | CD | 0.898917832 | 0.57547961 | 0.91 | 0.509433962 | 0.586956522 | 0.942731278 | 0.545454545 | 0.7648439 | 0.957494407 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | STTC | 0.800041687 | 0.522151769 | 0.774 | 0.491071429 | 0.495495495 | 0.853470437 | 0.493273543 | 0.674482966 | 0.855670103 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | macro | 0.849479759 | 0.548815689 | 0.842 | 0.500252695 | 0.541226009 | 0.898100857 | 0.519364044 | 0.719663433 | 0.906582255 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | CD | 0.870762306 | 0.466105378 | 0.892 | 0.433333333 | 0.565217391 | 0.925110132 | 0.490566038 | 0.745163762 | 0.954545455 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | STTC | 0.836795665 | 0.573332047 | 0.824 | 0.607476636 | 0.585585586 | 0.892030848 | 0.596330275 | 0.738808217 | 0.882951654 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | macro | 0.853778985 | 0.519718712 | 0.858 | 0.520404984 | 0.575401488 | 0.90857049 | 0.543448156 | 0.741985989 | 0.918748554 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | A | per episode | 1 | CD | 0.892022601 | 0.616432962 | 0.89 | 0.432835821 | 0.630434783 | 0.916299559 | 0.513274336 | 0.773367171 | 0.96073903 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | A | per episode | 1 | STTC | 0.739433521 | 0.441561269 | 0.764 | 0.466019417 | 0.432432432 | 0.858611825 | 0.448598131 | 0.645522129 | 0.841309824 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | A | per episode | 1 | macro | 0.815728061 | 0.528997116 | 0.827 | 0.449427619 | 0.531433608 | 0.887455692 | 0.480936234 | 0.70944465 | 0.901024427 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | B | per episode | 1 | CD | 0.84476154 | 0.489106 | 0.87 | 0.369863014 | 0.586956522 | 0.898678414 | 0.453781513 | 0.742817468 | 0.955503513 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | B | per episode | 1 | STTC | 0.762546608 | 0.503032251 | 0.774 | 0.488636364 | 0.387387387 | 0.884318766 | 0.432160804 | 0.635853077 | 0.834951456 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16102 | B | per episode | 1 | macro | 0.803654074 | 0.496069126 | 0.822 | 0.429249689 | 0.487171955 | 0.89149859 | 0.442971158 | 0.689335272 | 0.895227485 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | A | per episode | 1 | CD | 0.891591649 | 0.610759599 | 0.906 | 0.490909091 | 0.586956522 | 0.938325991 | 0.534653465 | 0.762641256 | 0.957303371 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | A | per episode | 1 | STTC | 0.739757753 | 0.444068349 | 0.768 | 0.472527473 | 0.387387387 | 0.876606684 | 0.425742574 | 0.631997036 | 0.833740831 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | A | per episode | 1 | macro | 0.815674701 | 0.527413974 | 0.837 | 0.481718282 | 0.487171955 | 0.907466337 | 0.48019802 | 0.697319146 | 0.895522101 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | B | per episode | 1 | CD | 0.845048841 | 0.492740125 | 0.888 | 0.416666667 | 0.543478261 | 0.922907489 | 0.471698113 | 0.733192875 | 0.952272727 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | B | per episode | 1 | STTC | 0.757914727 | 0.504093018 | 0.778 | 0.5 | 0.351351351 | 0.899742931 | 0.412698413 | 0.625547141 | 0.829383886 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16102 | B | per episode | 1 | macro | 0.801481784 | 0.498416572 | 0.833 | 0.458333333 | 0.447414806 | 0.91132521 | 0.442198263 | 0.679370008 | 0.890828307 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | CD | 0.876412565 | 0.534327105 | 0.906 | 0.486486486 | 0.391304348 | 0.95814978 | 0.43373494 | 0.674727064 | 0.939524838 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | STTC | 0.816114315 | 0.515638118 | 0.79 | 0.528301887 | 0.504504505 | 0.871465296 | 0.516129032 | 0.6879849 | 0.860406091 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | macro | 0.84626344 | 0.524982612 | 0.848 | 0.507394187 | 0.447904426 | 0.914807538 | 0.474931986 | 0.681355982 | 0.899965465 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | CD | 0.85299751 | 0.511997505 | 0.91 | 0.514285714 | 0.391304348 | 0.962555066 | 0.444444444 | 0.676929707 | 0.939784946 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | STTC | 0.842492878 | 0.567281554 | 0.806 | 0.564814815 | 0.54954955 | 0.879177378 | 0.557077626 | 0.714363464 | 0.87244898 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | macro | 0.847745194 | 0.53963953 | 0.858 | 0.539550265 | 0.470426949 | 0.920866222 | 0.500761035 | 0.695646585 | 0.906116963 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | A | per episode | 1 | CD | 0.889963609 | 0.623859177 | 0.892 | 0.439393939 | 0.630434783 | 0.918502203 | 0.517857143 | 0.774468493 | 0.960829493 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | A | per episode | 1 | STTC | 0.743324301 | 0.437680343 | 0.774 | 0.488636364 | 0.387387387 | 0.884318766 | 0.432160804 | 0.635853077 | 0.834951456 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | A | per episode | 1 | macro | 0.816643955 | 0.53076976 | 0.833 | 0.464015152 | 0.508911085 | 0.901410484 | 0.475008973 | 0.705160785 | 0.897890475 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | B | per episode | 1 | CD | 0.844713656 | 0.499790011 | 0.876 | 0.385714286 | 0.586956522 | 0.905286344 | 0.465517241 | 0.746121433 | 0.955813953 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | B | per episode | 1 | STTC | 0.772852544 | 0.501519684 | 0.774 | 0.486842105 | 0.333333333 | 0.899742931 | 0.395721925 | 0.616538132 | 0.825471698 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15101 | 16103 | B | per episode | 1 | macro | 0.8087831 | 0.500654848 | 0.825 | 0.436278195 | 0.460144928 | 0.902514637 | 0.430619583 | 0.681329782 | 0.890642826 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | A | per episode | 1 | CD | 0.890538211 | 0.617385895 | 0.912 | 0.517857143 | 0.630434783 | 0.940528634 | 0.568627451 | 0.785481708 | 0.961711712 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | A | per episode | 1 | STTC | 0.754116584 | 0.458259026 | 0.774 | 0.488372093 | 0.378378378 | 0.88688946 | 0.426395939 | 0.632633919 | 0.833333333 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | A | per episode | 1 | macro | 0.822327398 | 0.53782246 | 0.843 | 0.503114618 | 0.50440658 | 0.913709047 | 0.497511695 | 0.709057814 | 0.897522523 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | B | per episode | 1 | CD | 0.849597778 | 0.506824957 | 0.888 | 0.416666667 | 0.543478261 | 0.922907489 | 0.471698113 | 0.733192875 | 0.952272727 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | B | per episode | 1 | STTC | 0.779615091 | 0.523247009 | 0.776 | 0.493506494 | 0.342342342 | 0.899742931 | 0.404255319 | 0.621042636 | 0.827423168 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15101 | 16103 | B | per episode | 1 | macro | 0.814606434 | 0.515035983 | 0.832 | 0.45508658 | 0.442910302 | 0.91132521 | 0.437976716 | 0.677117756 | 0.889847948 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16101 | A | per episode | 1 | CD_strict | 0.869716312 | 0.460902106 | 0.94 | 0.5 | 0.366666667 | 0.976595745 | 0.423076923 | 0.671631206 | 0.960251046 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16101 | A | per episode | 1 | macro | 0.869716312 | 0.460902106 | 0.94 | 0.5 | 0.366666667 | 0.976595745 | 0.423076923 | 0.671631206 | 0.960251046 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16101 | B | per episode | 1 | CD_strict | 0.901610644 | 0.34266082 | 0.934 | 0.285714286 | 0.25 | 0.968487395 | 0.266666667 | 0.609243697 | 0.962421712 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16101 | B | per episode | 1 | macro | 0.901610644 | 0.34266082 | 0.934 | 0.285714286 | 0.25 | 0.968487395 | 0.266666667 | 0.609243697 | 0.962421712 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16102 | A | per episode | 1 | CD_strict | 0.897021277 | 0.52295295 | 0.946 | 0.714285714 | 0.166666667 | 0.995744681 | 0.27027027 | 0.581205674 | 0.949290061 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16102 | A | per episode | 1 | macro | 0.897021277 | 0.52295295 | 0.946 | 0.714285714 | 0.166666667 | 0.995744681 | 0.27027027 | 0.581205674 | 0.949290061 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16102 | B | per episode | 1 | CD_strict | 0.920868347 | 0.436678387 | 0.95 | 0.444444444 | 0.166666667 | 0.989495798 | 0.242424242 | 0.578081232 | 0.959266802 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16102 | B | per episode | 1 | macro | 0.920868347 | 0.436678387 | 0.95 | 0.444444444 | 0.166666667 | 0.989495798 | 0.242424242 | 0.578081232 | 0.959266802 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16103 | A | per episode | 1 | CD_strict | 0.898439716 | 0.515256811 | 0.95 | 0.692307692 | 0.3 | 0.991489362 | 0.418604651 | 0.645744681 | 0.95687885 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16103 | A | per episode | 1 | macro | 0.898439716 | 0.515256811 | 0.95 | 0.692307692 | 0.3 | 0.991489362 | 0.418604651 | 0.645744681 | 0.95687885 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16103 | B | per episode | 1 | CD_strict | 0.913515406 | 0.358903177 | 0.95 | 0.461538462 | 0.25 | 0.985294118 | 0.324324324 | 0.617647059 | 0.963039014 |
| scratch | M4 | CODE-15% | 128 | full | 15101 | 16103 | B | per episode | 1 | macro | 0.913515406 | 0.358903177 | 0.95 | 0.461538462 | 0.25 | 0.985294118 | 0.324324324 | 0.617647059 | 0.963039014 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | CD | 0.915868608 | 0.654925082 | 0.936 | 0.666666667 | 0.608695652 | 0.969162996 | 0.636363636 | 0.788929324 | 0.96069869 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | STTC | 0.800574353 | 0.534216942 | 0.802 | 0.554545455 | 0.54954955 | 0.87403599 | 0.552036199 | 0.71179277 | 0.871794872 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | A | per episode | 1 | macro | 0.85822148 | 0.594571012 | 0.869 | 0.610606061 | 0.579122601 | 0.921599493 | 0.594199918 | 0.750361047 | 0.916246781 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | CD | 0.895613867 | 0.516245811 | 0.908 | 0.5 | 0.52173913 | 0.947136564 | 0.510638298 | 0.734437847 | 0.951327434 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | STTC | 0.840825401 | 0.60812828 | 0.806 | 0.561403509 | 0.576576577 | 0.871465296 | 0.568888889 | 0.724020936 | 0.878238342 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16101 | B | per episode | 1 | macro | 0.868219634 | 0.562187045 | 0.857 | 0.530701754 | 0.549157854 | 0.90930093 | 0.539763593 | 0.729229392 | 0.914782888 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | CD | 0.919172572 | 0.630513145 | 0.922 | 0.581395349 | 0.543478261 | 0.960352423 | 0.561797753 | 0.751915342 | 0.95404814 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | STTC | 0.794228676 | 0.489571764 | 0.774 | 0.49137931 | 0.513513514 | 0.848329049 | 0.502202643 | 0.680921281 | 0.859375 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | A | per episode | 1 | macro | 0.856700624 | 0.560042455 | 0.848 | 0.53638733 | 0.528495887 | 0.904340736 | 0.532000198 | 0.716418312 | 0.90671157 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | CD | 0.886276575 | 0.50664164 | 0.896 | 0.442307692 | 0.5 | 0.936123348 | 0.469387755 | 0.718061674 | 0.948660714 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | STTC | 0.840616967 | 0.58124824 | 0.8 | 0.548672566 | 0.558558559 | 0.868894602 | 0.553571429 | 0.71372658 | 0.873385013 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16102 | B | per episode | 1 | macro | 0.863446771 | 0.54394494 | 0.848 | 0.495490129 | 0.529279279 | 0.902508975 | 0.511479592 | 0.715894127 | 0.911022864 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | CD | 0.903706187 | 0.607442815 | 0.932 | 0.676470588 | 0.5 | 0.975770925 | 0.575 | 0.737885463 | 0.950643777 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | STTC | 0.81319623 | 0.538411346 | 0.802 | 0.556603774 | 0.531531532 | 0.879177378 | 0.543778802 | 0.705354455 | 0.868020305 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | A | per episode | 1 | macro | 0.858451208 | 0.57292708 | 0.867 | 0.616537181 | 0.515765766 | 0.927474152 | 0.559389401 | 0.721619959 | 0.909332041 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | CD | 0.905286344 | 0.509787532 | 0.908 | 0.5 | 0.369565217 | 0.962555066 | 0.425 | 0.666060142 | 0.93776824 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | STTC | 0.853123046 | 0.598661388 | 0.798 | 0.551020408 | 0.486486486 | 0.88688946 | 0.516746411 | 0.686687973 | 0.858208955 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15101 | 16103 | B | per episode | 1 | macro | 0.879204695 | 0.55422446 | 0.853 | 0.525510204 | 0.428025852 | 0.924722263 | 0.470873206 | 0.676374058 | 0.897988598 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16101 | A | per episode | 1 | CD_strict | 0.843191489 | 0.384870476 | 0.938 | 0.470588235 | 0.266666667 | 0.980851064 | 0.340425532 | 0.623758865 | 0.954451346 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16101 | A | per episode | 1 | macro | 0.843191489 | 0.384870476 | 0.938 | 0.470588235 | 0.266666667 | 0.980851064 | 0.340425532 | 0.623758865 | 0.954451346 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16101 | B | per episode | 1 | CD_strict | 0.924107143 | 0.344865172 | 0.948 | 0.45 | 0.375 | 0.976890756 | 0.409090909 | 0.675945378 | 0.96875 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16101 | B | per episode | 1 | macro | 0.924107143 | 0.344865172 | 0.948 | 0.45 | 0.375 | 0.976890756 | 0.409090909 | 0.675945378 | 0.96875 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16101 | A | per episode | 1 | CD_strict | 0.898085106 | 0.47596821 | 0.88 | 0.307692308 | 0.8 | 0.885106383 | 0.444444444 | 0.842553191 | 0.985781991 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16101 | A | per episode | 1 | macro | 0.898085106 | 0.47596821 | 0.88 | 0.307692308 | 0.8 | 0.885106383 | 0.444444444 | 0.842553191 | 0.985781991 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16101 | B | per episode | 1 | CD_strict | 0.858981092 | 0.231334972 | 0.86 | 0.205128205 | 0.666666667 | 0.869747899 | 0.31372549 | 0.768207283 | 0.981042654 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16101 | B | per episode | 1 | macro | 0.858981092 | 0.231334972 | 0.86 | 0.205128205 | 0.666666667 | 0.869747899 | 0.31372549 | 0.768207283 | 0.981042654 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16101 | A | per episode | 1 | CD_strict | 0.908723404 | 0.549651373 | 0.928 | 0.44 | 0.733333333 | 0.940425532 | 0.55 | 0.836879433 | 0.982222222 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16101 | A | per episode | 1 | macro | 0.908723404 | 0.549651373 | 0.928 | 0.44 | 0.733333333 | 0.940425532 | 0.55 | 0.836879433 | 0.982222222 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16101 | B | per episode | 1 | CD_strict | 0.867296919 | 0.280937786 | 0.906 | 0.274509804 | 0.583333333 | 0.922268908 | 0.373333333 | 0.75280112 | 0.977728285 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16101 | B | per episode | 1 | macro | 0.867296919 | 0.280937786 | 0.906 | 0.274509804 | 0.583333333 | 0.922268908 | 0.373333333 | 0.75280112 | 0.977728285 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16102 | A | per episode | 1 | CD_strict | 0.900992908 | 0.568233402 | 0.954 | 1 | 0.233333333 | 1 | 0.378378378 | 0.616666667 | 0.953346856 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16102 | A | per episode | 1 | macro | 0.900992908 | 0.568233402 | 0.954 | 1 | 0.233333333 | 1 | 0.378378378 | 0.616666667 | 0.953346856 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16102 | B | per episode | 1 | CD_strict | 0.902661064 | 0.446543285 | 0.956 | 0.666666667 | 0.166666667 | 0.995798319 | 0.266666667 | 0.581232493 | 0.95951417 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16102 | B | per episode | 1 | macro | 0.902661064 | 0.446543285 | 0.956 | 0.666666667 | 0.166666667 | 0.995798319 | 0.266666667 | 0.581232493 | 0.95951417 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16102 | A | per episode | 1 | CD_strict | 0.89858156 | 0.486578259 | 0.882 | 0.311688312 | 0.8 | 0.887234043 | 0.448598131 | 0.843617021 | 0.985815603 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16102 | A | per episode | 1 | macro | 0.89858156 | 0.486578259 | 0.882 | 0.311688312 | 0.8 | 0.887234043 | 0.448598131 | 0.843617021 | 0.985815603 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16102 | B | per episode | 1 | CD_strict | 0.858806022 | 0.236287628 | 0.862 | 0.207792208 | 0.666666667 | 0.871848739 | 0.316831683 | 0.769257703 | 0.98108747 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16102 | B | per episode | 1 | macro | 0.858806022 | 0.236287628 | 0.862 | 0.207792208 | 0.666666667 | 0.871848739 | 0.316831683 | 0.769257703 | 0.98108747 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16102 | A | per episode | 1 | CD_strict | 0.912624113 | 0.581775184 | 0.934 | 0.463414634 | 0.633333333 | 0.953191489 | 0.535211268 | 0.793262411 | 0.976034858 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16102 | A | per episode | 1 | macro | 0.912624113 | 0.581775184 | 0.934 | 0.463414634 | 0.633333333 | 0.953191489 | 0.535211268 | 0.793262411 | 0.976034858 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16102 | B | per episode | 1 | CD_strict | 0.863532913 | 0.309877794 | 0.906 | 0.255319149 | 0.5 | 0.926470588 | 0.338028169 | 0.713235294 | 0.973509934 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16102 | B | per episode | 1 | macro | 0.863532913 | 0.309877794 | 0.906 | 0.255319149 | 0.5 | 0.926470588 | 0.338028169 | 0.713235294 | 0.973509934 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16103 | A | per episode | 1 | CD_strict | 0.899219858 | 0.442879015 | 0.948 | 0.642857143 | 0.3 | 0.989361702 | 0.409090909 | 0.644680851 | 0.956790123 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16103 | A | per episode | 1 | macro | 0.899219858 | 0.442879015 | 0.948 | 0.642857143 | 0.3 | 0.989361702 | 0.409090909 | 0.644680851 | 0.956790123 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16103 | B | per episode | 1 | CD_strict | 0.928921569 | 0.474115838 | 0.958 | 0.666666667 | 0.25 | 0.993697479 | 0.363636364 | 0.621848739 | 0.963340122 |
| P-patient | M4 | CODE-15% | 128 | full | 15102 | 16103 | B | per episode | 1 | macro | 0.928921569 | 0.474115838 | 0.958 | 0.666666667 | 0.25 | 0.993697479 | 0.363636364 | 0.621848739 | 0.963340122 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16103 | A | per episode | 1 | CD_strict | 0.897234043 | 0.465297517 | 0.882 | 0.311688312 | 0.8 | 0.887234043 | 0.448598131 | 0.843617021 | 0.985815603 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16103 | A | per episode | 1 | macro | 0.897234043 | 0.465297517 | 0.882 | 0.311688312 | 0.8 | 0.887234043 | 0.448598131 | 0.843617021 | 0.985815603 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16103 | B | per episode | 1 | CD_strict | 0.858718487 | 0.22792092 | 0.862 | 0.207792208 | 0.666666667 | 0.871848739 | 0.316831683 | 0.769257703 | 0.98108747 |
| P-patient | M4 | CODE-15% | 128 | head | 15102 | 16103 | B | per episode | 1 | macro | 0.858718487 | 0.22792092 | 0.862 | 0.207792208 | 0.666666667 | 0.871848739 | 0.316831683 | 0.769257703 | 0.98108747 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16103 | A | per episode | 1 | CD_strict | 0.896666667 | 0.454974378 | 0.924 | 0.413043478 | 0.633333333 | 0.942553191 | 0.5 | 0.787943262 | 0.975770925 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16103 | A | per episode | 1 | macro | 0.896666667 | 0.454974378 | 0.924 | 0.413043478 | 0.633333333 | 0.942553191 | 0.5 | 0.787943262 | 0.975770925 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16103 | B | per episode | 1 | CD_strict | 0.858543417 | 0.219763822 | 0.914 | 0.243243243 | 0.375 | 0.941176471 | 0.295081967 | 0.658088235 | 0.967602592 |
| P-patient | M4 | CODE-15% | 128 | random | 15102 | 16103 | B | per episode | 1 | macro | 0.858543417 | 0.219763822 | 0.914 | 0.243243243 | 0.375 | 0.941176471 | 0.295081967 | 0.658088235 | 0.967602592 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | CD | 0.905429994 | 0.633595005 | 0.928 | 0.625 | 0.543478261 | 0.966960352 | 0.581395349 | 0.755219307 | 0.954347826 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | STTC | 0.817156488 | 0.524053093 | 0.78 | 0.503759398 | 0.603603604 | 0.83033419 | 0.549180328 | 0.716968897 | 0.880108992 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | macro | 0.861293241 | 0.578824049 | 0.854 | 0.564379699 | 0.573540932 | 0.898647271 | 0.565287838 | 0.736094102 | 0.917228409 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | CD | 0.860371576 | 0.530889025 | 0.906 | 0.488888889 | 0.47826087 | 0.949339207 | 0.483516484 | 0.713800038 | 0.947252747 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | STTC | 0.857083304 | 0.581566138 | 0.81 | 0.56779661 | 0.603603604 | 0.868894602 | 0.585152838 | 0.736249103 | 0.884816754 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | macro | 0.85872744 | 0.556227582 | 0.858 | 0.52834275 | 0.540932237 | 0.909116904 | 0.534334661 | 0.72502457 | 0.916034751 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | A | per episode | 1 | CD | 0.892740854 | 0.587175567 | 0.904 | 0.483870968 | 0.652173913 | 0.929515419 | 0.555555556 | 0.790844666 | 0.96347032 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | A | per episode | 1 | STTC | 0.722226082 | 0.41076508 | 0.764 | 0.449275362 | 0.279279279 | 0.902313625 | 0.344444444 | 0.590796452 | 0.814385151 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | A | per episode | 1 | macro | 0.807483468 | 0.498970323 | 0.834 | 0.466573165 | 0.465726596 | 0.915914522 | 0.45 | 0.690820559 | 0.888927735 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | B | per episode | 1 | CD | 0.846293813 | 0.486983725 | 0.882 | 0.402985075 | 0.586956522 | 0.911894273 | 0.477876106 | 0.749425397 | 0.956120092 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | B | per episode | 1 | STTC | 0.749345747 | 0.416683478 | 0.776 | 0.489361702 | 0.207207207 | 0.938303342 | 0.291139241 | 0.572755275 | 0.805739514 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16101 | B | per episode | 1 | macro | 0.79781978 | 0.451833601 | 0.829 | 0.446173388 | 0.397081864 | 0.925098808 | 0.384507673 | 0.661090336 | 0.880929803 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | A | per episode | 1 | CD | 0.893315457 | 0.603047421 | 0.91 | 0.50877193 | 0.630434783 | 0.938325991 | 0.563106796 | 0.784380387 | 0.961625282 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | A | per episode | 1 | STTC | 0.722967183 | 0.41650568 | 0.78 | 0.506329114 | 0.36036036 | 0.899742931 | 0.421052632 | 0.630051645 | 0.831353919 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | A | per episode | 1 | macro | 0.80814132 | 0.50977655 | 0.845 | 0.507550522 | 0.495397571 | 0.919034461 | 0.492079714 | 0.707216016 | 0.896489601 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | B | per episode | 1 | CD | 0.845671327 | 0.487402588 | 0.89 | 0.428571429 | 0.586956522 | 0.920704846 | 0.495412844 | 0.753830684 | 0.956521739 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | B | per episode | 1 | STTC | 0.756779916 | 0.426972273 | 0.772 | 0.470588235 | 0.216216216 | 0.93059126 | 0.296296296 | 0.573403738 | 0.80623608 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16101 | B | per episode | 1 | macro | 0.801225622 | 0.45718743 | 0.831 | 0.449579832 | 0.401586369 | 0.925648053 | 0.39585457 | 0.663617211 | 0.88137891 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | CD | 0.905860946 | 0.629429427 | 0.924 | 0.590909091 | 0.565217391 | 0.960352423 | 0.577777778 | 0.762784907 | 0.956140351 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | STTC | 0.816021677 | 0.493549403 | 0.792 | 0.530973451 | 0.540540541 | 0.863753213 | 0.535714286 | 0.702146877 | 0.868217054 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | macro | 0.860941312 | 0.561489415 | 0.858 | 0.560941271 | 0.552878966 | 0.912052818 | 0.556746032 | 0.732465892 | 0.912178703 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | CD | 0.860946179 | 0.530710365 | 0.896 | 0.4375 | 0.456521739 | 0.940528634 | 0.446808511 | 0.698525187 | 0.944690265 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | STTC | 0.862988953 | 0.585053083 | 0.814 | 0.588235294 | 0.540540541 | 0.892030848 | 0.563380282 | 0.716285694 | 0.871859296 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | macro | 0.861967566 | 0.557881724 | 0.855 | 0.512867647 | 0.49853114 | 0.916279741 | 0.505094396 | 0.707405441 | 0.908274781 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | A | per episode | 1 | CD | 0.892309902 | 0.587382998 | 0.908 | 0.5 | 0.630434783 | 0.936123348 | 0.557692308 | 0.783279065 | 0.961538462 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | A | per episode | 1 | STTC | 0.724704139 | 0.411713069 | 0.762 | 0.441176471 | 0.27027027 | 0.902313625 | 0.335195531 | 0.586291947 | 0.8125 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | A | per episode | 1 | macro | 0.80850702 | 0.499548033 | 0.835 | 0.470588235 | 0.450352526 | 0.919218486 | 0.446443919 | 0.684785506 | 0.887019231 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | B | per episode | 1 | CD | 0.845288259 | 0.482631075 | 0.884 | 0.409090909 | 0.586956522 | 0.914096916 | 0.482142857 | 0.750526719 | 0.956221198 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | B | per episode | 1 | STTC | 0.750735311 | 0.417108134 | 0.778 | 0.5 | 0.207207207 | 0.940874036 | 0.292993631 | 0.574040622 | 0.806167401 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16102 | B | per episode | 1 | macro | 0.798011785 | 0.449869604 | 0.831 | 0.454545455 | 0.397081864 | 0.927485476 | 0.387568244 | 0.66228367 | 0.8811943 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | A | per episode | 1 | CD | 0.892357786 | 0.596761129 | 0.914 | 0.527272727 | 0.630434783 | 0.942731278 | 0.574257426 | 0.78658303 | 0.961797753 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | A | per episode | 1 | STTC | 0.728386484 | 0.420954742 | 0.784 | 0.518072289 | 0.387387387 | 0.897172237 | 0.443298969 | 0.642279812 | 0.836930456 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | A | per episode | 1 | macro | 0.810372135 | 0.508857935 | 0.849 | 0.522672508 | 0.508911085 | 0.919951757 | 0.508778197 | 0.714431421 | 0.899364104 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | B | per episode | 1 | CD | 0.846293813 | 0.483345956 | 0.89 | 0.421052632 | 0.52173913 | 0.927312775 | 0.466019417 | 0.724525953 | 0.9503386 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | B | per episode | 1 | STTC | 0.759420088 | 0.433059478 | 0.778 | 0.5 | 0.252252252 | 0.928020566 | 0.335329341 | 0.590136409 | 0.813063063 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16102 | B | per episode | 1 | macro | 0.802856951 | 0.458202717 | 0.834 | 0.460526316 | 0.386995691 | 0.92766667 | 0.400674379 | 0.657331181 | 0.881700832 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | CD | 0.904280789 | 0.644988024 | 0.94 | 0.766666667 | 0.5 | 0.984581498 | 0.605263158 | 0.742290749 | 0.95106383 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | STTC | 0.818615531 | 0.498242377 | 0.78 | 0.504273504 | 0.531531532 | 0.850899743 | 0.51754386 | 0.691215637 | 0.864229765 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | macro | 0.86144816 | 0.5716152 | 0.86 | 0.635470085 | 0.515765766 | 0.91774062 | 0.561403509 | 0.716753193 | 0.907646797 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | CD | 0.890538211 | 0.572194349 | 0.914 | 0.540540541 | 0.434782609 | 0.962555066 | 0.481927711 | 0.698668837 | 0.943844492 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | STTC | 0.85919081 | 0.570420036 | 0.82 | 0.598130841 | 0.576576577 | 0.889460154 | 0.587155963 | 0.733018365 | 0.880407125 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | macro | 0.874864511 | 0.571307193 | 0.867 | 0.569335691 | 0.505679593 | 0.92600761 | 0.534541837 | 0.715843601 | 0.912125809 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | A | per episode | 1 | CD | 0.892405669 | 0.587295641 | 0.904 | 0.483333333 | 0.630434783 | 0.931718062 | 0.547169811 | 0.781076422 | 0.961363636 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | A | per episode | 1 | STTC | 0.733064684 | 0.415737261 | 0.762 | 0.431034483 | 0.225225225 | 0.915167095 | 0.295857988 | 0.57019616 | 0.805429864 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | A | per episode | 1 | macro | 0.812735177 | 0.501516451 | 0.833 | 0.457183908 | 0.427830004 | 0.923442578 | 0.4215139 | 0.675636291 | 0.88339675 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | B | per episode | 1 | CD | 0.845192492 | 0.483939427 | 0.884 | 0.409090909 | 0.586956522 | 0.914096916 | 0.482142857 | 0.750526719 | 0.956221198 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | B | per episode | 1 | STTC | 0.764769911 | 0.420251881 | 0.776 | 0.488372093 | 0.189189189 | 0.94344473 | 0.272727273 | 0.56631696 | 0.803063457 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15102 | 16103 | B | per episode | 1 | macro | 0.804981202 | 0.452095654 | 0.83 | 0.448731501 | 0.388072855 | 0.928770823 | 0.377435065 | 0.658421839 | 0.879642328 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | A | per episode | 1 | CD | 0.893554875 | 0.590979589 | 0.924 | 0.58 | 0.630434783 | 0.953744493 | 0.604166667 | 0.792089638 | 0.962222222 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | A | per episode | 1 | STTC | 0.738831376 | 0.416474827 | 0.762 | 0.439393939 | 0.261261261 | 0.904884319 | 0.327683616 | 0.58307279 | 0.811059908 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | A | per episode | 1 | macro | 0.816193125 | 0.503727208 | 0.843 | 0.50969697 | 0.445848022 | 0.929314406 | 0.465925141 | 0.687581214 | 0.886641065 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | B | per episode | 1 | CD | 0.845240375 | 0.494188917 | 0.888 | 0.407407407 | 0.47826087 | 0.929515419 | 0.44 | 0.703888144 | 0.946188341 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | B | per episode | 1 | STTC | 0.768174344 | 0.42320068 | 0.776 | 0.489361702 | 0.207207207 | 0.938303342 | 0.291139241 | 0.572755275 | 0.805739514 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15102 | 16103 | B | per episode | 1 | macro | 0.80670736 | 0.458694798 | 0.832 | 0.448384555 | 0.342734038 | 0.93390938 | 0.36556962 | 0.638321709 | 0.875963928 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16101 | A | per episode | 1 | CD_strict | 0.87751773 | 0.53760738 | 0.944 | 0.545454545 | 0.4 | 0.978723404 | 0.461538462 | 0.689361702 | 0.962343096 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16101 | A | per episode | 1 | macro | 0.87751773 | 0.53760738 | 0.944 | 0.545454545 | 0.4 | 0.978723404 | 0.461538462 | 0.689361702 | 0.962343096 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16101 | B | per episode | 1 | CD_strict | 0.923231793 | 0.45314918 | 0.944 | 0.409090909 | 0.375 | 0.972689076 | 0.391304348 | 0.673844538 | 0.968619247 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16101 | B | per episode | 1 | macro | 0.923231793 | 0.45314918 | 0.944 | 0.409090909 | 0.375 | 0.972689076 | 0.391304348 | 0.673844538 | 0.968619247 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16102 | A | per episode | 1 | CD_strict | 0.867659574 | 0.543502136 | 0.95 | 0.727272727 | 0.266666667 | 0.993617021 | 0.390243902 | 0.630141844 | 0.955010225 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16102 | A | per episode | 1 | macro | 0.867659574 | 0.543502136 | 0.95 | 0.727272727 | 0.266666667 | 0.993617021 | 0.390243902 | 0.630141844 | 0.955010225 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16102 | B | per episode | 1 | CD_strict | 0.919905462 | 0.526554387 | 0.958 | 0.615384615 | 0.333333333 | 0.989495798 | 0.432432432 | 0.661414566 | 0.967145791 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16102 | B | per episode | 1 | macro | 0.919905462 | 0.526554387 | 0.958 | 0.615384615 | 0.333333333 | 0.989495798 | 0.432432432 | 0.661414566 | 0.967145791 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16103 | A | per episode | 1 | CD_strict | 0.905886525 | 0.577120044 | 0.964 | 0.833333333 | 0.5 | 0.993617021 | 0.625 | 0.746808511 | 0.968879668 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16103 | A | per episode | 1 | macro | 0.905886525 | 0.577120044 | 0.964 | 0.833333333 | 0.5 | 0.993617021 | 0.625 | 0.746808511 | 0.968879668 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16103 | B | per episode | 1 | CD_strict | 0.900297619 | 0.562440987 | 0.962 | 0.666666667 | 0.416666667 | 0.989495798 | 0.512820513 | 0.703081232 | 0.971134021 |
| scratch | M4 | CODE-15% | 128 | full | 15102 | 16103 | B | per episode | 1 | macro | 0.900297619 | 0.562440987 | 0.962 | 0.666666667 | 0.416666667 | 0.989495798 | 0.512820513 | 0.703081232 | 0.971134021 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | CD | 0.882398008 | 0.548012631 | 0.92 | 0.568181818 | 0.543478261 | 0.95814978 | 0.555555556 | 0.75081402 | 0.953947368 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | STTC | 0.80891174 | 0.512604318 | 0.79 | 0.523076923 | 0.612612613 | 0.840616967 | 0.564315353 | 0.72661479 | 0.883783784 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | A | per episode | 1 | macro | 0.845654874 | 0.530308474 | 0.855 | 0.545629371 | 0.578045437 | 0.899383373 | 0.559935454 | 0.738714405 | 0.918865576 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | CD | 0.864728979 | 0.514021177 | 0.89 | 0.418181818 | 0.5 | 0.929515419 | 0.455445545 | 0.714757709 | 0.948314607 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | STTC | 0.847055282 | 0.605054623 | 0.824 | 0.601769912 | 0.612612613 | 0.884318766 | 0.607142857 | 0.748465689 | 0.888888889 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16101 | B | per episode | 1 | macro | 0.85589213 | 0.5595379 | 0.857 | 0.509975865 | 0.556306306 | 0.906917092 | 0.531294201 | 0.731611699 | 0.918601748 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | CD | 0.889915725 | 0.518095208 | 0.916 | 0.543478261 | 0.543478261 | 0.953744493 | 0.543478261 | 0.748611377 | 0.953744493 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | STTC | 0.824382223 | 0.542364784 | 0.81 | 0.576923077 | 0.540540541 | 0.88688946 | 0.558139535 | 0.713715 | 0.871212121 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | A | per episode | 1 | macro | 0.857148974 | 0.530229996 | 0.863 | 0.560200669 | 0.542009401 | 0.920316977 | 0.550808898 | 0.731163189 | 0.912478307 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | CD | 0.85812105 | 0.495189829 | 0.896 | 0.442307692 | 0.5 | 0.936123348 | 0.469387755 | 0.718061674 | 0.948660714 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | STTC | 0.865513328 | 0.656528156 | 0.848 | 0.666666667 | 0.630630631 | 0.910025707 | 0.648148148 | 0.770328169 | 0.896202532 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16102 | B | per episode | 1 | macro | 0.861817189 | 0.575858992 | 0.872 | 0.554487179 | 0.565315315 | 0.923074527 | 0.558767952 | 0.744194921 | 0.922431623 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | CD | 0.870762306 | 0.561247965 | 0.93 | 0.677419355 | 0.456521739 | 0.977973568 | 0.545454545 | 0.717247654 | 0.946695096 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | STTC | 0.827485583 | 0.519269532 | 0.796 | 0.54368932 | 0.504504505 | 0.879177378 | 0.523364486 | 0.691840941 | 0.861460957 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | A | per episode | 1 | macro | 0.849123945 | 0.540258749 | 0.863 | 0.610554338 | 0.480513122 | 0.928575473 | 0.534409516 | 0.704544297 | 0.904078027 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | CD | 0.857115495 | 0.492398538 | 0.912 | 0.533333333 | 0.347826087 | 0.969162996 | 0.421052632 | 0.658494541 | 0.936170213 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | STTC | 0.863151069 | 0.608505994 | 0.832 | 0.64516129 | 0.540540541 | 0.915167095 | 0.588235294 | 0.727853818 | 0.874692875 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15102 | 16103 | B | per episode | 1 | macro | 0.860133282 | 0.550452266 | 0.872 | 0.589247312 | 0.444183314 | 0.942165045 | 0.504643963 | 0.69317418 | 0.905431544 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16101 | A | per episode | 1 | CD_strict | 0.859503546 | 0.450228878 | 0.946 | 0.6 | 0.3 | 0.987234043 | 0.4 | 0.643617021 | 0.956701031 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16101 | A | per episode | 1 | macro | 0.859503546 | 0.450228878 | 0.946 | 0.6 | 0.3 | 0.987234043 | 0.4 | 0.643617021 | 0.956701031 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16101 | B | per episode | 1 | CD_strict | 0.927083333 | 0.430023063 | 0.95 | 0.476190476 | 0.416666667 | 0.976890756 | 0.444444444 | 0.696778711 | 0.970772443 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16101 | B | per episode | 1 | macro | 0.927083333 | 0.430023063 | 0.95 | 0.476190476 | 0.416666667 | 0.976890756 | 0.444444444 | 0.696778711 | 0.970772443 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16101 | A | per episode | 1 | CD_strict | 0.892340426 | 0.359800539 | 0.842 | 0.242105263 | 0.766666667 | 0.846808511 | 0.368 | 0.806737589 | 0.982716049 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16101 | A | per episode | 1 | macro | 0.892340426 | 0.359800539 | 0.842 | 0.242105263 | 0.766666667 | 0.846808511 | 0.368 | 0.806737589 | 0.982716049 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16101 | B | per episode | 1 | CD_strict | 0.852240896 | 0.206237853 | 0.824 | 0.166666667 | 0.666666667 | 0.831932773 | 0.266666667 | 0.74929972 | 0.98019802 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16101 | B | per episode | 1 | macro | 0.852240896 | 0.206237853 | 0.824 | 0.166666667 | 0.666666667 | 0.831932773 | 0.266666667 | 0.74929972 | 0.98019802 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16101 | A | per episode | 1 | CD_strict | 0.885106383 | 0.364422804 | 0.916 | 0.375 | 0.6 | 0.936170213 | 0.461538462 | 0.768085106 | 0.973451327 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16101 | A | per episode | 1 | macro | 0.885106383 | 0.364422804 | 0.916 | 0.375 | 0.6 | 0.936170213 | 0.461538462 | 0.768085106 | 0.973451327 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16101 | B | per episode | 1 | CD_strict | 0.858105742 | 0.240993359 | 0.904 | 0.277777778 | 0.625 | 0.918067227 | 0.384615385 | 0.771533613 | 0.979820628 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16101 | B | per episode | 1 | macro | 0.858105742 | 0.240993359 | 0.904 | 0.277777778 | 0.625 | 0.918067227 | 0.384615385 | 0.771533613 | 0.979820628 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16102 | A | per episode | 1 | CD_strict | 0.827092199 | 0.428733614 | 0.942 | 1 | 0.0333333333 | 1 | 0.064516129 | 0.516666667 | 0.941883768 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16102 | A | per episode | 1 | macro | 0.827092199 | 0.428733614 | 0.942 | 1 | 0.0333333333 | 1 | 0.064516129 | 0.516666667 | 0.941883768 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16102 | B | per episode | 1 | CD_strict | 0.906512605 | 0.492007059 | 0.958 | 0.8 | 0.166666667 | 0.99789916 | 0.275862069 | 0.582282913 | 0.95959596 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16102 | B | per episode | 1 | macro | 0.906512605 | 0.492007059 | 0.958 | 0.8 | 0.166666667 | 0.99789916 | 0.275862069 | 0.582282913 | 0.95959596 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16102 | A | per episode | 1 | CD_strict | 0.892624113 | 0.360371109 | 0.842 | 0.242105263 | 0.766666667 | 0.846808511 | 0.368 | 0.806737589 | 0.982716049 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16102 | A | per episode | 1 | macro | 0.892624113 | 0.360371109 | 0.842 | 0.242105263 | 0.766666667 | 0.846808511 | 0.368 | 0.806737589 | 0.982716049 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16102 | B | per episode | 1 | CD_strict | 0.852503501 | 0.206531598 | 0.824 | 0.166666667 | 0.666666667 | 0.831932773 | 0.266666667 | 0.74929972 | 0.98019802 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16102 | B | per episode | 1 | macro | 0.852503501 | 0.206531598 | 0.824 | 0.166666667 | 0.666666667 | 0.831932773 | 0.266666667 | 0.74929972 | 0.98019802 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16102 | A | per episode | 1 | CD_strict | 0.909858156 | 0.384236922 | 0.892 | 0.323529412 | 0.733333333 | 0.90212766 | 0.448979592 | 0.817730496 | 0.981481481 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16102 | A | per episode | 1 | macro | 0.909858156 | 0.384236922 | 0.892 | 0.323529412 | 0.733333333 | 0.90212766 | 0.448979592 | 0.817730496 | 0.981481481 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16102 | B | per episode | 1 | CD_strict | 0.883403361 | 0.279676329 | 0.884 | 0.234375 | 0.625 | 0.897058824 | 0.340909091 | 0.761029412 | 0.979357798 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16102 | B | per episode | 1 | macro | 0.883403361 | 0.279676329 | 0.884 | 0.234375 | 0.625 | 0.897058824 | 0.340909091 | 0.761029412 | 0.979357798 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16103 | A | per episode | 1 | CD_strict | 0.857092199 | 0.501192209 | 0.948 | 0.7 | 0.233333333 | 0.993617021 | 0.35 | 0.613475177 | 0.953061224 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16103 | A | per episode | 1 | macro | 0.857092199 | 0.501192209 | 0.948 | 0.7 | 0.233333333 | 0.993617021 | 0.35 | 0.613475177 | 0.953061224 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16103 | B | per episode | 1 | CD_strict | 0.905462185 | 0.445780325 | 0.956 | 0.583333333 | 0.291666667 | 0.989495798 | 0.388888889 | 0.640581232 | 0.965163934 |
| P-patient | M4 | CODE-15% | 128 | full | 15103 | 16103 | B | per episode | 1 | macro | 0.905462185 | 0.445780325 | 0.956 | 0.583333333 | 0.291666667 | 0.989495798 | 0.388888889 | 0.640581232 | 0.965163934 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16103 | A | per episode | 1 | CD_strict | 0.892624113 | 0.359812272 | 0.842 | 0.242105263 | 0.766666667 | 0.846808511 | 0.368 | 0.806737589 | 0.982716049 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16103 | A | per episode | 1 | macro | 0.892624113 | 0.359812272 | 0.842 | 0.242105263 | 0.766666667 | 0.846808511 | 0.368 | 0.806737589 | 0.982716049 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16103 | B | per episode | 1 | CD_strict | 0.852853641 | 0.2064827 | 0.824 | 0.166666667 | 0.666666667 | 0.831932773 | 0.266666667 | 0.74929972 | 0.98019802 |
| P-patient | M4 | CODE-15% | 128 | head | 15103 | 16103 | B | per episode | 1 | macro | 0.852853641 | 0.2064827 | 0.824 | 0.166666667 | 0.666666667 | 0.831932773 | 0.266666667 | 0.74929972 | 0.98019802 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16103 | A | per episode | 1 | CD_strict | 0.906028369 | 0.419488853 | 0.908 | 0.362068966 | 0.7 | 0.921276596 | 0.477272727 | 0.810638298 | 0.979638009 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16103 | A | per episode | 1 | macro | 0.906028369 | 0.419488853 | 0.908 | 0.362068966 | 0.7 | 0.921276596 | 0.477272727 | 0.810638298 | 0.979638009 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16103 | B | per episode | 1 | CD_strict | 0.823792017 | 0.204806966 | 0.882 | 0.203389831 | 0.5 | 0.901260504 | 0.289156627 | 0.700630252 | 0.972789116 |
| P-patient | M4 | CODE-15% | 128 | random | 15103 | 16103 | B | per episode | 1 | macro | 0.823792017 | 0.204806966 | 0.882 | 0.203389831 | 0.5 | 0.901260504 | 0.289156627 | 0.700630252 | 0.972789116 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | CD | 0.865973951 | 0.615045462 | 0.928 | 0.625 | 0.543478261 | 0.966960352 | 0.581395349 | 0.755219307 | 0.954347826 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | STTC | 0.796081428 | 0.494687948 | 0.77 | 0.485074627 | 0.585585586 | 0.822622108 | 0.530612245 | 0.704103847 | 0.87431694 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | macro | 0.83102769 | 0.554866705 | 0.849 | 0.555037313 | 0.564531923 | 0.89479123 | 0.556003797 | 0.729661577 | 0.914332383 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | CD | 0.854673434 | 0.505882291 | 0.906 | 0.488372093 | 0.456521739 | 0.95154185 | 0.471910112 | 0.704031795 | 0.945295405 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | STTC | 0.848051136 | 0.585327494 | 0.808 | 0.561983471 | 0.612612613 | 0.863753213 | 0.586206897 | 0.738182913 | 0.886543536 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | macro | 0.851362285 | 0.545604892 | 0.857 | 0.525177782 | 0.534567176 | 0.907647532 | 0.529058504 | 0.721107354 | 0.91591947 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | A | per episode | 1 | CD | 0.864968397 | 0.55922551 | 0.884 | 0.414285714 | 0.630434783 | 0.90969163 | 0.5 | 0.770063206 | 0.960465116 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | A | per episode | 1 | STTC | 0.727043239 | 0.415188284 | 0.756 | 0.443298969 | 0.387387387 | 0.861182519 | 0.413461538 | 0.624284953 | 0.831265509 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | A | per episode | 1 | macro | 0.796005818 | 0.487206897 | 0.82 | 0.428792342 | 0.508911085 | 0.885437075 | 0.456730769 | 0.69717408 | 0.895865312 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | B | per episode | 1 | CD | 0.842223712 | 0.47593111 | 0.878 | 0.391304348 | 0.586956522 | 0.907488987 | 0.469565217 | 0.747222754 | 0.955916473 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | B | per episode | 1 | STTC | 0.767085852 | 0.468807645 | 0.79 | 0.540540541 | 0.36036036 | 0.912596401 | 0.432432432 | 0.636478381 | 0.833333333 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16101 | B | per episode | 1 | macro | 0.804654782 | 0.472369378 | 0.834 | 0.465922444 | 0.473658441 | 0.910042694 | 0.450998825 | 0.691850567 | 0.894624903 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | A | per episode | 1 | CD | 0.870187704 | 0.557344828 | 0.896 | 0.453125 | 0.630434783 | 0.922907489 | 0.527272727 | 0.776671136 | 0.961009174 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | A | per episode | 1 | STTC | 0.767247968 | 0.458680043 | 0.766 | 0.473214286 | 0.477477477 | 0.848329049 | 0.475336323 | 0.662903263 | 0.850515464 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | A | per episode | 1 | macro | 0.818717836 | 0.508012435 | 0.831 | 0.463169643 | 0.55395613 | 0.885618269 | 0.501304525 | 0.719787199 | 0.905762319 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | B | per episode | 1 | CD | 0.838440912 | 0.465641025 | 0.888 | 0.421875 | 0.586956522 | 0.918502203 | 0.490909091 | 0.752729362 | 0.956422018 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | B | per episode | 1 | STTC | 0.815373214 | 0.521000854 | 0.79 | 0.53 | 0.477477477 | 0.879177378 | 0.502369668 | 0.678327428 | 0.855 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16101 | B | per episode | 1 | macro | 0.826907063 | 0.493320939 | 0.839 | 0.4759375 | 0.532217 | 0.89883979 | 0.49663938 | 0.715528395 | 0.905711009 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | CD | 0.854529784 | 0.496943324 | 0.92 | 0.578947368 | 0.47826087 | 0.964757709 | 0.523809524 | 0.721509289 | 0.948051948 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | STTC | 0.775214803 | 0.475489478 | 0.762 | 0.457446809 | 0.387387387 | 0.868894602 | 0.419512195 | 0.628140994 | 0.832512315 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | macro | 0.814872294 | 0.486216401 | 0.841 | 0.518197088 | 0.432824128 | 0.916826155 | 0.471660859 | 0.674825142 | 0.890282132 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | CD | 0.870379238 | 0.461577503 | 0.904 | 0.47826087 | 0.47826087 | 0.947136564 | 0.47826087 | 0.712698717 | 0.947136564 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | STTC | 0.829593089 | 0.556456105 | 0.806 | 0.579545455 | 0.459459459 | 0.904884319 | 0.512562814 | 0.682171889 | 0.854368932 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | macro | 0.849986163 | 0.509016804 | 0.855 | 0.528903162 | 0.468860165 | 0.926010441 | 0.495411842 | 0.697435303 | 0.900752748 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | A | per episode | 1 | CD | 0.860323693 | 0.539583186 | 0.886 | 0.420289855 | 0.630434783 | 0.911894273 | 0.504347826 | 0.771164528 | 0.960556845 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | A | per episode | 1 | STTC | 0.721438662 | 0.411575101 | 0.76 | 0.454545455 | 0.405405405 | 0.861182519 | 0.428571429 | 0.633293962 | 0.835411471 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | A | per episode | 1 | macro | 0.790881178 | 0.475579144 | 0.823 | 0.437417655 | 0.517920094 | 0.886538396 | 0.466459627 | 0.702229245 | 0.897984158 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | B | per episode | 1 | CD | 0.840404137 | 0.482778368 | 0.876 | 0.385714286 | 0.586956522 | 0.905286344 | 0.465517241 | 0.746121433 | 0.955813953 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | B | per episode | 1 | STTC | 0.766089997 | 0.472170792 | 0.792 | 0.546666667 | 0.369369369 | 0.912596401 | 0.440860215 | 0.640982885 | 0.835294118 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16102 | B | per episode | 1 | macro | 0.803247067 | 0.47747458 | 0.834 | 0.466190476 | 0.478162946 | 0.908941372 | 0.453188728 | 0.693552159 | 0.895554036 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | A | per episode | 1 | CD | 0.864681096 | 0.549743829 | 0.896 | 0.453125 | 0.630434783 | 0.922907489 | 0.527272727 | 0.776671136 | 0.961009174 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | A | per episode | 1 | STTC | 0.728502281 | 0.408302637 | 0.75 | 0.435185185 | 0.423423423 | 0.843187661 | 0.429223744 | 0.633305542 | 0.836734694 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | A | per episode | 1 | macro | 0.796591688 | 0.479023233 | 0.823 | 0.444155093 | 0.526929103 | 0.883047575 | 0.478248236 | 0.704988339 | 0.898871934 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | B | per episode | 1 | CD | 0.845240375 | 0.480885989 | 0.884 | 0.409090909 | 0.586956522 | 0.914096916 | 0.482142857 | 0.750526719 | 0.956221198 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | B | per episode | 1 | STTC | 0.772389356 | 0.473136244 | 0.778 | 0.5 | 0.378378378 | 0.892030848 | 0.430769231 | 0.635204613 | 0.834134615 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16102 | B | per episode | 1 | macro | 0.808814866 | 0.477011117 | 0.831 | 0.454545455 | 0.48266745 | 0.903063882 | 0.456456044 | 0.692865666 | 0.895177907 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | CD | 0.852662325 | 0.658787589 | 0.942 | 0.814814815 | 0.47826087 | 0.988986784 | 0.602739726 | 0.733623827 | 0.949260042 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | STTC | 0.815095301 | 0.523600854 | 0.79 | 0.526315789 | 0.540540541 | 0.861182519 | 0.533333333 | 0.70086153 | 0.867875648 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | macro | 0.833878813 | 0.591194222 | 0.866 | 0.670565302 | 0.509400705 | 0.925084652 | 0.56803653 | 0.717242678 | 0.908567845 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | CD | 0.878184256 | 0.561162427 | 0.914 | 0.540540541 | 0.434782609 | 0.962555066 | 0.481927711 | 0.698668837 | 0.943844492 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | STTC | 0.851131337 | 0.565157935 | 0.82 | 0.603960396 | 0.54954955 | 0.897172237 | 0.575471698 | 0.723360893 | 0.874686717 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | macro | 0.864657796 | 0.563160181 | 0.867 | 0.572250468 | 0.492166079 | 0.929863651 | 0.528699704 | 0.711014865 | 0.909265605 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | A | per episode | 1 | CD | 0.862574219 | 0.557147639 | 0.884 | 0.414285714 | 0.630434783 | 0.90969163 | 0.5 | 0.770063206 | 0.960465116 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | A | per episode | 1 | STTC | 0.735380625 | 0.420286034 | 0.756 | 0.43956044 | 0.36036036 | 0.868894602 | 0.396039604 | 0.614627481 | 0.826405868 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | A | per episode | 1 | macro | 0.798977422 | 0.488716836 | 0.82 | 0.426923077 | 0.495397571 | 0.889293116 | 0.448019802 | 0.692345344 | 0.893435492 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | B | per episode | 1 | CD | 0.839925302 | 0.477113413 | 0.878 | 0.391304348 | 0.586956522 | 0.907488987 | 0.469565217 | 0.747222754 | 0.955916473 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | B | per episode | 1 | STTC | 0.772065124 | 0.470145577 | 0.786 | 0.53125 | 0.306306306 | 0.922879177 | 0.388571429 | 0.614592742 | 0.823394495 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | 15103 | 16103 | B | per episode | 1 | macro | 0.805995213 | 0.473629495 | 0.832 | 0.461277174 | 0.446631414 | 0.915184082 | 0.429068323 | 0.680907748 | 0.889655484 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | A | per episode | 1 | CD | 0.862957288 | 0.601918505 | 0.896 | 0.451612903 | 0.608695652 | 0.925110132 | 0.518518519 | 0.766902892 | 0.95890411 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | A | per episode | 1 | STTC | 0.756872554 | 0.442209253 | 0.758 | 0.450980392 | 0.414414414 | 0.856041131 | 0.431924883 | 0.635227773 | 0.836683417 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | A | per episode | 1 | macro | 0.809914921 | 0.522063879 | 0.827 | 0.451296648 | 0.511555033 | 0.890575632 | 0.475221701 | 0.701065332 | 0.897793763 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | B | per episode | 1 | CD | 0.844665773 | 0.511598009 | 0.888 | 0.419354839 | 0.565217391 | 0.920704846 | 0.481481481 | 0.742961119 | 0.9543379 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | B | per episode | 1 | STTC | 0.808795942 | 0.489881675 | 0.792 | 0.544303797 | 0.387387387 | 0.907455013 | 0.452631579 | 0.6474212 | 0.83847981 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | 15103 | 16103 | B | per episode | 1 | macro | 0.826730858 | 0.500739842 | 0.84 | 0.481829318 | 0.476302389 | 0.914079929 | 0.46705653 | 0.695191159 | 0.896408855 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16101 | A | per episode | 1 | CD_strict | 0.853687943 | 0.312197926 | 0.916 | 0.333333333 | 0.4 | 0.94893617 | 0.363636364 | 0.674468085 | 0.961206897 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16101 | A | per episode | 1 | macro | 0.853687943 | 0.312197926 | 0.916 | 0.333333333 | 0.4 | 0.94893617 | 0.363636364 | 0.674468085 | 0.961206897 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16101 | B | per episode | 1 | CD_strict | 0.875962885 | 0.288784946 | 0.932 | 0.307692308 | 0.333333333 | 0.962184874 | 0.32 | 0.647759104 | 0.966244726 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16101 | B | per episode | 1 | macro | 0.875962885 | 0.288784946 | 0.932 | 0.307692308 | 0.333333333 | 0.962184874 | 0.32 | 0.647759104 | 0.966244726 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16102 | A | per episode | 1 | CD_strict | 0.823120567 | 0.432570992 | 0.944 | 0.625 | 0.166666667 | 0.993617021 | 0.263157895 | 0.580141844 | 0.949186992 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16102 | A | per episode | 1 | macro | 0.823120567 | 0.432570992 | 0.944 | 0.625 | 0.166666667 | 0.993617021 | 0.263157895 | 0.580141844 | 0.949186992 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16102 | B | per episode | 1 | CD_strict | 0.859593838 | 0.374631575 | 0.954 | 0.6 | 0.125 | 0.995798319 | 0.206896552 | 0.56039916 | 0.957575758 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16102 | B | per episode | 1 | macro | 0.859593838 | 0.374631575 | 0.954 | 0.6 | 0.125 | 0.995798319 | 0.206896552 | 0.56039916 | 0.957575758 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16103 | A | per episode | 1 | CD_strict | 0.895319149 | 0.582469727 | 0.956 | 0.785714286 | 0.366666667 | 0.993617021 | 0.5 | 0.680141844 | 0.96090535 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16103 | A | per episode | 1 | macro | 0.895319149 | 0.582469727 | 0.956 | 0.785714286 | 0.366666667 | 0.993617021 | 0.5 | 0.680141844 | 0.96090535 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16103 | B | per episode | 1 | CD_strict | 0.889530812 | 0.377356341 | 0.954 | 0.555555556 | 0.208333333 | 0.991596639 | 0.303030303 | 0.599964986 | 0.961303462 |
| scratch | M4 | CODE-15% | 128 | full | 15103 | 16103 | B | per episode | 1 | macro | 0.889530812 | 0.377356341 | 0.954 | 0.555555556 | 0.208333333 | 0.991596639 | 0.303030303 | 0.599964986 | 0.961303462 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | CD | 0.90226968 | 0.614036574 | 0.93 | 0.617021277 | 0.630434783 | 0.960352423 | 0.623655914 | 0.795393603 | 0.962472406 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | STTC | 0.822390514 | 0.536035282 | 0.816 | 0.573643411 | 0.666666667 | 0.858611825 | 0.616666667 | 0.762639246 | 0.900269542 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | A | per episode | 1 | macro | 0.862330097 | 0.575035928 | 0.873 | 0.595332344 | 0.648550725 | 0.909482124 | 0.62016129 | 0.779016424 | 0.931370974 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | CD | 0.882445892 | 0.543752758 | 0.902 | 0.472727273 | 0.565217391 | 0.936123348 | 0.514851485 | 0.75067037 | 0.95505618 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | STTC | 0.86854721 | 0.602168252 | 0.83 | 0.618181818 | 0.612612613 | 0.892030848 | 0.615384615 | 0.75232173 | 0.88974359 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16101 | B | per episode | 1 | macro | 0.875496551 | 0.572960505 | 0.866 | 0.545454545 | 0.588915002 | 0.914077098 | 0.56511805 | 0.75149605 | 0.922399885 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | CD | 0.905956713 | 0.616837472 | 0.92 | 0.568181818 | 0.543478261 | 0.95814978 | 0.555555556 | 0.75081402 | 0.953947368 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | STTC | 0.838555779 | 0.552344653 | 0.82 | 0.623529412 | 0.477477477 | 0.917737789 | 0.540816327 | 0.697607633 | 0.860240964 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | A | per episode | 1 | macro | 0.872256246 | 0.584591063 | 0.87 | 0.595855615 | 0.510477869 | 0.937943784 | 0.548185941 | 0.724210827 | 0.907094166 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | CD | 0.867745643 | 0.510540775 | 0.904 | 0.477272727 | 0.456521739 | 0.949339207 | 0.466666667 | 0.702930473 | 0.945175439 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | STTC | 0.878181523 | 0.595697989 | 0.83 | 0.651162791 | 0.504504505 | 0.922879177 | 0.568527919 | 0.713691841 | 0.867149758 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16102 | B | per episode | 1 | macro | 0.872963583 | 0.553119382 | 0.867 | 0.564217759 | 0.480513122 | 0.936109192 | 0.517597293 | 0.708311157 | 0.906162599 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | CD | 0.896619422 | 0.646728885 | 0.936 | 0.684210526 | 0.565217391 | 0.973568282 | 0.619047619 | 0.769392837 | 0.956709957 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | STTC | 0.830218393 | 0.531226745 | 0.802 | 0.550847458 | 0.585585586 | 0.863753213 | 0.56768559 | 0.724669399 | 0.879581152 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | A | per episode | 1 | macro | 0.863418907 | 0.588977815 | 0.869 | 0.617528992 | 0.575401488 | 0.918660748 | 0.593366604 | 0.747031118 | 0.918145554 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | CD | 0.864441678 | 0.552115415 | 0.92 | 0.583333333 | 0.456521739 | 0.966960352 | 0.512195122 | 0.711741046 | 0.94612069 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | STTC | 0.88103013 | 0.606447036 | 0.83 | 0.622641509 | 0.594594595 | 0.897172237 | 0.608294931 | 0.745883416 | 0.885786802 |
| scratch | M4 | Chapman-Ningbo | 128 | full | 15103 | 16103 | B | per episode | 1 | macro | 0.872735904 | 0.579281225 | 0.875 | 0.602987421 | 0.525558167 | 0.932066294 | 0.560245026 | 0.728812231 | 0.915953746 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | CD_strict | 0.913049645 | 0.507043893 | 0.944 | 0.5625 | 0.3 | 0.985106383 | 0.391304348 | 0.642553191 | 0.95661157 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | macro | 0.913049645 | 0.507043893 | 0.944 | 0.5625 | 0.3 | 0.985106383 | 0.391304348 | 0.642553191 | 0.95661157 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | CD_strict | 0.904761905 | 0.404749612 | 0.956 | 0.545454545 | 0.5 | 0.978991597 | 0.52173913 | 0.739495798 | 0.974895397 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | macro | 0.904761905 | 0.404749612 | 0.956 | 0.545454545 | 0.5 | 0.978991597 | 0.52173913 | 0.739495798 | 0.974895397 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | CD_strict | 0.889361702 | 0.555096009 | 0.958 | 0.764705882 | 0.433333333 | 0.991489362 | 0.553191489 | 0.712411348 | 0.964803313 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | macro | 0.889361702 | 0.555096009 | 0.958 | 0.764705882 | 0.433333333 | 0.991489362 | 0.553191489 | 0.712411348 | 0.964803313 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | CD_strict | 0.901085434 | 0.424329653 | 0.956 | 0.555555556 | 0.416666667 | 0.983193277 | 0.476190476 | 0.699929972 | 0.970954357 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | macro | 0.901085434 | 0.424329653 | 0.956 | 0.555555556 | 0.416666667 | 0.983193277 | 0.476190476 | 0.699929972 | 0.970954357 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | CD_strict | 0.869361702 | 0.471696917 | 0.956 | 0.681818182 | 0.5 | 0.985106383 | 0.576923077 | 0.742553191 | 0.968619247 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | macro | 0.869361702 | 0.471696917 | 0.956 | 0.681818182 | 0.5 | 0.985106383 | 0.576923077 | 0.742553191 | 0.968619247 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | CD_strict | 0.902398459 | 0.312674948 | 0.944 | 0.416666667 | 0.416666667 | 0.970588235 | 0.416666667 | 0.693627451 | 0.970588235 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | macro | 0.902398459 | 0.312674948 | 0.944 | 0.416666667 | 0.416666667 | 0.970588235 | 0.416666667 | 0.693627451 | 0.970588235 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | CD | 0.899923386 | 0.579982274 | 0.912 | 0.519230769 | 0.586956522 | 0.944933921 | 0.551020408 | 0.765945221 | 0.957589286 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | STTC | 0.81474791 | 0.55360921 | 0.802 | 0.551724138 | 0.576576577 | 0.866323907 | 0.563876652 | 0.721450242 | 0.877604167 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | A | per episode | 1 | macro | 0.857335648 | 0.566795742 | 0.857 | 0.535477454 | 0.581766549 | 0.905628914 | 0.55744853 | 0.743697732 | 0.917596726 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | CD | 0.876699866 | 0.54380292 | 0.894 | 0.438596491 | 0.543478261 | 0.929515419 | 0.485436893 | 0.73649684 | 0.952595937 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | STTC | 0.852821974 | 0.657211306 | 0.832 | 0.619469027 | 0.630630631 | 0.889460154 | 0.625 | 0.760045392 | 0.894056848 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15101 | 16101 | B | per episode | 1 | macro | 0.86476092 | 0.600507113 | 0.863 | 0.529032759 | 0.587054446 | 0.909487786 | 0.555218447 | 0.748271116 | 0.923326392 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | CD | 0.896380004 | 0.649770754 | 0.93 | 0.634146341 | 0.565217391 | 0.966960352 | 0.597701149 | 0.766088872 | 0.956427015 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | STTC | 0.817573357 | 0.535443116 | 0.774 | 0.492537313 | 0.594594595 | 0.825192802 | 0.53877551 | 0.709893698 | 0.87704918 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | A | per episode | 1 | macro | 0.856976681 | 0.592606935 | 0.852 | 0.563341827 | 0.579905993 | 0.896076577 | 0.56823833 | 0.737991285 | 0.916738098 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | CD | 0.869421567 | 0.536754862 | 0.906 | 0.488888889 | 0.47826087 | 0.949339207 | 0.483516484 | 0.713800038 | 0.947252747 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | STTC | 0.86155307 | 0.593238954 | 0.816 | 0.582608696 | 0.603603604 | 0.876606684 | 0.592920354 | 0.740105144 | 0.885714286 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15102 | 16101 | B | per episode | 1 | macro | 0.865487318 | 0.564996908 | 0.861 | 0.535748792 | 0.540932237 | 0.912972945 | 0.538218419 | 0.726952591 | 0.916483516 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | CD | 0.86798506 | 0.619307557 | 0.926 | 0.609756098 | 0.543478261 | 0.964757709 | 0.574712644 | 0.754117985 | 0.954248366 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | STTC | 0.796660414 | 0.500139509 | 0.782 | 0.508064516 | 0.567567568 | 0.843187661 | 0.536170213 | 0.705377614 | 0.872340426 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | A | per episode | 1 | macro | 0.832322737 | 0.559723533 | 0.854 | 0.558910307 | 0.555522914 | 0.903972685 | 0.555441428 | 0.7297478 | 0.913294396 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | CD | 0.84840069 | 0.506191576 | 0.908 | 0.5 | 0.5 | 0.949339207 | 0.5 | 0.724669604 | 0.949339207 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | STTC | 0.847217397 | 0.563936661 | 0.802 | 0.550847458 | 0.585585586 | 0.863753213 | 0.56768559 | 0.724669399 | 0.879581152 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | 15103 | 16101 | B | per episode | 1 | macro | 0.847809043 | 0.535064118 | 0.855 | 0.525423729 | 0.542792793 | 0.90654621 | 0.533842795 | 0.724669502 | 0.914460179 |
| P-patient | M4 | CODE-15% | 128 | full | N/A | N/A | A | mean | 9 | CD_strict | 0.879322301 | 0.476822274 | 0.944 | 0.657470362 | 0.244444444 | 0.988652482 | 0.325444875 | 0.616548463 | 0.953578874 |
| P-patient | M4 | CODE-15% | 128 | full | N/A | N/A | A | mean | 9 | macro | 0.879322301 | 0.476822274 | 0.944 | 0.657470362 | 0.244444444 | 0.988652482 | 0.325444875 | 0.616548463 | 0.953578874 |
| P-patient | M4 | CODE-15% | 128 | full | N/A | N/A | B | mean | 9 | CD_strict | 0.916053922 | 0.45636023 | 0.955555556 | 0.625213974 | 0.296296296 | 0.988795518 | 0.379969728 | 0.642545907 | 0.965410872 |
| P-patient | M4 | CODE-15% | 128 | full | N/A | N/A | B | mean | 9 | macro | 0.916053922 | 0.45636023 | 0.955555556 | 0.625213974 | 0.296296296 | 0.988795518 | 0.379969728 | 0.642545907 | 0.965410872 |
| P-patient | M4 | CODE-15% | 128 | head | N/A | N/A | A | mean | 9 | CD_strict | 0.898431836 | 0.38828219 | 0.849111111 | 0.262941737 | 0.811111111 | 0.851536643 | 0.39554738 | 0.831323877 | 0.986088013 |
| P-patient | M4 | CODE-15% | 128 | head | N/A | N/A | A | mean | 9 | macro | 0.898431836 | 0.38828219 | 0.849111111 | 0.262941737 | 0.811111111 | 0.851536643 | 0.39554738 | 0.831323877 | 0.986088013 |
| P-patient | M4 | CODE-15% | 128 | head | N/A | N/A | B | mean | 9 | CD_strict | 0.862404684 | 0.214012628 | 0.834444444 | 0.178395678 | 0.666666667 | 0.842903828 | 0.280875185 | 0.754785247 | 0.980440142 |
| P-patient | M4 | CODE-15% | 128 | head | N/A | N/A | B | mean | 9 | macro | 0.862404684 | 0.214012628 | 0.834444444 | 0.178395678 | 0.666666667 | 0.842903828 | 0.280875185 | 0.754785247 | 0.980440142 |
| P-patient | M4 | CODE-15% | 128 | random | N/A | N/A | A | mean | 9 | CD_strict | 0.905949567 | 0.429564246 | 0.901111111 | 0.361095216 | 0.714814815 | 0.913002364 | 0.472185379 | 0.813908589 | 0.980612524 |
| P-patient | M4 | CODE-15% | 128 | random | N/A | N/A | A | mean | 9 | macro | 0.905949567 | 0.429564246 | 0.901111111 | 0.361095216 | 0.714814815 | 0.913002364 | 0.472185379 | 0.813908589 | 0.980612524 |
| P-patient | M4 | CODE-15% | 128 | random | N/A | N/A | B | mean | 9 | CD_strict | 0.865390601 | 0.253350385 | 0.888444444 | 0.236283024 | 0.574074074 | 0.904295051 | 0.331381295 | 0.739184563 | 0.976904964 |
| P-patient | M4 | CODE-15% | 128 | random | N/A | N/A | B | mean | 9 | macro | 0.865390601 | 0.253350385 | 0.888444444 | 0.236283024 | 0.574074074 | 0.904295051 | 0.331381295 | 0.739184563 | 0.976904964 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | CD | 0.884781545 | 0.595876533 | 0.923111111 | 0.611854706 | 0.519323671 | 0.964023495 | 0.55522499 | 0.741673583 | 0.951969497 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | STTC | 0.808247837 | 0.511014123 | 0.781555556 | 0.507371925 | 0.527527528 | 0.854041702 | 0.515996821 | 0.690784615 | 0.864007131 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | macro | 0.846514691 | 0.553445328 | 0.852333333 | 0.559613316 | 0.5234256 | 0.909032599 | 0.535610906 | 0.716229099 | 0.907988314 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | CD | 0.868267041 | 0.520490798 | 0.904 | 0.48447983 | 0.471014493 | 0.947870778 | 0.47386653 | 0.709442636 | 0.946554478 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | STTC | 0.848470579 | 0.580385819 | 0.815555556 | 0.587703869 | 0.568568569 | 0.886032562 | 0.576850775 | 0.727300565 | 0.878242988 |
| P-patient | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | macro | 0.85836881 | 0.550438308 | 0.859777778 | 0.53609185 | 0.519791531 | 0.91695167 | 0.525358653 | 0.7183716 | 0.912398733 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | A | mean | 9 | CD | 0.881988338 | 0.587197447 | 0.894 | 0.448272132 | 0.632850242 | 0.920460108 | 0.524268834 | 0.776655175 | 0.961149729 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | A | mean | 9 | STTC | 0.732135735 | 0.42329475 | 0.763333333 | 0.455229271 | 0.349349349 | 0.881462439 | 0.392219226 | 0.615405894 | 0.826427218 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | A | mean | 9 | macro | 0.807062036 | 0.505246099 | 0.828666667 | 0.451750702 | 0.491099795 | 0.900961273 | 0.45824403 | 0.696030534 | 0.893788473 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | B | mean | 9 | CD | 0.843734704 | 0.486111855 | 0.878 | 0.391705429 | 0.586956522 | 0.907488987 | 0.469738524 | 0.747222754 | 0.955915312 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | B | mean | 9 | STTC | 0.764095715 | 0.463495595 | 0.780444444 | 0.507963275 | 0.3003003 | 0.917452157 | 0.372558229 | 0.608876228 | 0.821693962 |
| P-patient | M4 | Chapman-Ningbo | 128 | head | N/A | N/A | B | mean | 9 | macro | 0.80391521 | 0.474803725 | 0.829222222 | 0.449834352 | 0.443628411 | 0.912470572 | 0.421148376 | 0.678049491 | 0.888804637 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | A | mean | 9 | CD | 0.883403563 | 0.594470463 | 0.904888889 | 0.490612179 | 0.623188406 | 0.933431229 | 0.547905568 | 0.778309817 | 0.960702425 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | A | mean | 9 | STTC | 0.742578054 | 0.435959349 | 0.768888889 | 0.476008308 | 0.393393393 | 0.876035418 | 0.428288037 | 0.634714406 | 0.835316891 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | A | mean | 9 | macro | 0.812990808 | 0.515214906 | 0.836888889 | 0.483310244 | 0.5082909 | 0.904733324 | 0.488096802 | 0.706512112 | 0.898009658 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | B | mean | 9 | CD | 0.845003618 | 0.490816159 | 0.886222222 | 0.41285395 | 0.555555556 | 0.919725893 | 0.472998782 | 0.737640724 | 0.953353636 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | B | mean | 9 | STTC | 0.776967199 | 0.475925747 | 0.779555556 | 0.502555369 | 0.342342342 | 0.904313053 | 0.400774508 | 0.623327698 | 0.828899228 |
| P-patient | M4 | Chapman-Ningbo | 128 | random | N/A | N/A | B | mean | 9 | macro | 0.810985408 | 0.483370953 | 0.832888889 | 0.45770466 | 0.448948949 | 0.912019473 | 0.436886645 | 0.680484211 | 0.891126432 |
| scratch | M4 | CODE-15% | 128 | full | N/A | N/A | A | mean | 9 | CD_strict | 0.876485422 | 0.498286675 | 0.945555556 | 0.639633515 | 0.325925926 | 0.985106383 | 0.412836496 | 0.655516154 | 0.958216909 |
| scratch | M4 | CODE-15% | 128 | full | N/A | N/A | A | mean | 9 | macro | 0.876485422 | 0.498286675 | 0.945555556 | 0.639633515 | 0.325925926 | 0.985106383 | 0.412836496 | 0.655516154 | 0.958216909 |
| scratch | M4 | CODE-15% | 128 | full | N/A | N/A | B | mean | 9 | CD_strict | 0.900501867 | 0.4134622 | 0.948666667 | 0.482898583 | 0.273148148 | 0.982726424 | 0.333322153 | 0.627937286 | 0.964083392 |
| scratch | M4 | CODE-15% | 128 | full | N/A | N/A | B | mean | 9 | macro | 0.900501867 | 0.4134622 | 0.948666667 | 0.482898583 | 0.273148148 | 0.982726424 | 0.333322153 | 0.627937286 | 0.964083392 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | CD | 0.898518802 | 0.599759975 | 0.926888889 | 0.620336184 | 0.548309179 | 0.965247186 | 0.579545427 | 0.756778182 | 0.954767477 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | STTC | 0.817771499 | 0.528449485 | 0.801333333 | 0.554915349 | 0.553553554 | 0.872036561 | 0.552111733 | 0.712795057 | 0.872859855 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | A | mean | 9 | macro | 0.858145151 | 0.56410473 | 0.864111111 | 0.587625767 | 0.550931366 | 0.918641873 | 0.56582858 | 0.73478662 | 0.913813666 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | CD | 0.875752836 | 0.515632608 | 0.904 | 0.485495985 | 0.468599034 | 0.948115516 | 0.471625029 | 0.708357275 | 0.946361581 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | STTC | 0.859782662 | 0.606937773 | 0.822 | 0.607408941 | 0.568568569 | 0.89431591 | 0.586104499 | 0.731442239 | 0.879144084 |
| scratch | M4 | Chapman-Ningbo | 128 | full | N/A | N/A | B | mean | 9 | macro | 0.867767749 | 0.561285191 | 0.863 | 0.546452463 | 0.518583801 | 0.921215713 | 0.528864764 | 0.719899757 | 0.912752833 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | CD_strict | 0.890591017 | 0.51127894 | 0.952666667 | 0.669674688 | 0.411111111 | 0.987234043 | 0.507139638 | 0.699172577 | 0.96334471 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | macro | 0.890591017 | 0.51127894 | 0.952666667 | 0.669674688 | 0.411111111 | 0.987234043 | 0.507139638 | 0.699172577 | 0.96334471 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | CD_strict | 0.902748599 | 0.380584737 | 0.952 | 0.505892256 | 0.444444444 | 0.977591036 | 0.471532091 | 0.71101774 | 0.972145997 |
| P-patient | M4 | CODE-15% | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | macro | 0.902748599 | 0.380584737 | 0.952 | 0.505892256 | 0.444444444 | 0.977591036 | 0.471532091 | 0.71101774 | 0.972145997 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | CD | 0.88809615 | 0.616353528 | 0.922666667 | 0.587711069 | 0.565217391 | 0.958883994 | 0.574478067 | 0.762050693 | 0.956088222 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | STTC | 0.80966056 | 0.529730612 | 0.786 | 0.517441989 | 0.57957958 | 0.844901457 | 0.546274125 | 0.712240518 | 0.875664591 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | A | mean | 3 | macro | 0.848878355 | 0.57304207 | 0.854333333 | 0.552576529 | 0.572398485 | 0.901892725 | 0.560376096 | 0.737145605 | 0.915876407 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | CD | 0.864840707 | 0.528916452 | 0.902666667 | 0.47582846 | 0.507246377 | 0.942731278 | 0.489651126 | 0.724988827 | 0.949729297 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | STTC | 0.853864147 | 0.60479564 | 0.816666667 | 0.584308393 | 0.606606607 | 0.876606684 | 0.595201981 | 0.741606645 | 0.886450762 |
| P-patient | M4 | Chapman-Ningbo | 128 | oracle-best-A | N/A | N/A | B | mean | 3 | macro | 0.859352427 | 0.566856046 | 0.859666667 | 0.530068427 | 0.556926492 | 0.909668981 | 0.542426553 | 0.733297736 | 0.918090029 |



## RESULTS 3 — OTHER DATASETS, TEST



128 labels primary;64/256 descriptive. Exposure labels above apply to every row.



### Table 5 — count means



| dataset | model | budget | source_seed | draw_seed | aggregation | fits | physical_N | label | TP | TN | FP | FN | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chapman-Ningbo | scratch_M4_full | 64 | mean | mean | mean | 9 | 18025 | CD | 9149/9 | 138011/9 | 8932/9 | 6133/9 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | mean | mean | mean | 9 | 18025 | STTC | 20348/9 | 107749/9 | 18467/9 | 15661/9 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | mean | mean | mean | 9 | 18025 | CD | 8299/9 | 140686/9 | 6257/9 | 6983/9 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | mean | mean | mean | 9 | 18025 | STTC | 6607/3 | 110390/9 | 15826/9 | 5396/3 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | mean | mean | mean | 9 | 18025 | CD | 7717/9 | 47492/3 | 1489/3 | 7565/9 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | mean | mean | mean | 9 | 18025 | STTC | 18980/9 | 112241/9 | 13975/9 | 17029/9 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | mean | mean | mean | 9 | 18025 | CD | 9062/9 | 137624/9 | 9319/9 | 6220/9 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | mean | mean | mean | 9 | 18025 | STTC | 19981/9 | 107999/9 | 18217/9 | 16028/9 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | mean | mean | mean | 9 | 18025 | CD | 2771/3 | 140563/9 | 6380/9 | 2323/3 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | mean | mean | mean | 9 | 18025 | STTC | 6614/3 | 110267/9 | 15949/9 | 5389/3 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | mean | mean | mean | 9 | 18025 | CD | 854 | 142580/9 | 4363/9 | 844 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | mean | mean | mean | 9 | 18025 | STTC | 19295/9 | 37343/3 | 4729/3 | 16714/9 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | mean | mean | mean | 9 | 18025 | CD | 3356/3 | 133316/9 | 13627/9 | 1738/3 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | mean | mean | mean | 9 | 18025 | STTC | 4288/3 | 112972/9 | 13244/9 | 7715/3 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | mean | mean | mean | 9 | 18025 | CD | 1100 | 134251/9 | 12692/9 | 598 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | mean | mean | mean | 9 | 18025 | STTC | 4169/3 | 37852/3 | 4220/3 | 7834/3 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | mean | mean | mean | 9 | 18025 | CD | 1089 | 134612/9 | 12331/9 | 609 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | mean | mean | mean | 9 | 18025 | STTC | 12335/9 | 37936/3 | 4136/3 | 23674/9 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | mean | mean | mean | 9 | 18025 | CD | 9257/9 | 46031/3 | 2950/3 | 6025/9 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | mean | mean | mean | 9 | 18025 | STTC | 6532/3 | 108833/9 | 17383/9 | 5471/3 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | mean | mean | mean | 9 | 18025 | CD | 8803/9 | 140272/9 | 6671/9 | 6479/9 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | mean | mean | mean | 9 | 18025 | STTC | 20569/9 | 109309/9 | 16907/9 | 15440/9 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | mean | mean | mean | 9 | 18025 | CD | 7916/9 | 15892 | 435 | 7366/9 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | mean | mean | mean | 9 | 18025 | STTC | 18263/9 | 113104/9 | 13112/9 | 17746/9 | 18025 |
| CODE-15% | scratch_M4_full | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 12602/9 | 61166 | 1632 | 22930/9 | 66746 |
| CODE-15% | scratch_M4_full | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 3896/3 | 553735/9 | 11447/9 | 7948/3 | 66746 |
| CODE-15% | scratch_M4_full | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 11284/9 | 556111/9 | 9071/9 | 24248/9 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 3155/3 | 184742/3 | 3652/3 | 8689/3 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 3206/3 | 185230/3 | 3164/3 | 8638/3 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 10105/9 | 555305/9 | 9877/9 | 25427/9 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 25684/9 | 464656/9 | 100526/9 | 9848/9 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 8566/3 | 464560/9 | 100622/9 | 3278/3 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 8570/3 | 464521/9 | 100661/9 | 3274/3 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 1259 | 556436/9 | 8746/9 | 2689 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 10475/9 | 556838/9 | 8344/9 | 25057/9 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 12361/9 | 558263/9 | 6919/9 | 23171/9 | 66746 |



### Table 6 — metrics



| dataset | model | budget | source_seed | draw_seed | aggregation | fits | physical_N | label | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV | CI95_AUROC_low | CI95_AUROC_high | CI95_AP_low | CI95_AP_high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.907025931 | 0.628943619 | 0.920221914 | 0.581047382 | 0.548881037 | 0.958841183 | 0.56450636 | 0.75386111 | 0.953352415 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.797696905 | 0.502241839 | 0.784355062 | 0.512843623 | 0.568857786 | 0.84583571 | 0.539400403 | 0.707346748 | 0.873040406 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.852361418 | 0.565592729 | 0.852288488 | 0.546945502 | 0.558869411 | 0.902338447 | 0.551953381 | 0.730603929 | 0.91319641 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.893230937 | 0.568433212 | 0.903467406 | 0.489845261 | 0.596584217 | 0.935383108 | 0.537971322 | 0.765983662 | 0.957072131 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.804627423 | 0.500970268 | 0.787350902 | 0.520947631 | 0.52211947 | 0.863020536 | 0.521532892 | 0.692570003 | 0.863574741 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.84892918 | 0.53470174 | 0.845409154 | 0.505396446 | 0.559351843 | 0.899201822 | 0.529752107 | 0.729276833 | 0.910323436 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.909093023 | 0.62334552 | 0.912676838 | 0.53109328 | 0.623674912 | 0.942732896 | 0.573672806 | 0.783203904 | 0.960139729 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.805458567 | 0.509029752 | 0.782857143 | 0.510290987 | 0.539115221 | 0.852395893 | 0.524307244 | 0.695755557 | 0.866357443 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.857275795 | 0.566187636 | 0.84776699 | 0.520692133 | 0.581395066 | 0.897564395 | 0.548990025 | 0.739479731 | 0.913248586 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.880259963 | 0.610118272 | 0.911733703 | 0.528381963 | 0.586572438 | 0.945550315 | 0.555958694 | 0.766061377 | 0.956505576 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.787169223 | 0.489102635 | 0.770263523 | 0.485119048 | 0.570357411 | 0.827296064 | 0.524296381 | 0.698826737 | 0.870955634 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.833714593 | 0.549610453 | 0.840998613 | 0.506750505 | 0.578464924 | 0.88642319 | 0.540127538 | 0.732444057 | 0.913730605 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.879251838 | 0.501401196 | 0.892649098 | 0.445617256 | 0.571849234 | 0.926012127 | 0.50090276 | 0.748930681 | 0.954120914 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.831712565 | 0.560473029 | 0.8059362 | 0.553773787 | 0.647338165 | 0.851183685 | 0.596911731 | 0.749260925 | 0.89429128 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.855482202 | 0.530937113 | 0.849292649 | 0.499695521 | 0.6095937 | 0.888597906 | 0.548907245 | 0.749095803 | 0.924206097 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.895151022 | 0.631032351 | 0.915284327 | 0.545551412 | 0.603062426 | 0.947755252 | 0.572867133 | 0.775408839 | 0.958261085 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.825641172 | 0.544905799 | 0.804049931 | 0.556519643 | 0.577105724 | 0.868796349 | 0.566625767 | 0.722951036 | 0.878062842 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.860396097 | 0.587969075 | 0.859667129 | 0.551035528 | 0.590084075 | 0.908275801 | 0.56974645 | 0.749179938 | 0.918161964 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.897467165 | 0.611446079 | 0.911789182 | 0.526919242 | 0.622497055 | 0.941875421 | 0.570734341 | 0.782186238 | 0.959985018 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.805111311 | 0.502016999 | 0.785963939 | 0.516187458 | 0.569857536 | 0.847618369 | 0.541696365 | 0.708737952 | 0.873530276 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.851289238 | 0.556731539 | 0.84887656 | 0.52155335 | 0.596177295 | 0.894746895 | 0.556215353 | 0.745462095 | 0.916757647 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.883966834 | 0.519131559 | 0.881220527 | 0.412554283 | 0.615429918 | 0.90886262 | 0.493973056 | 0.762146269 | 0.957849212 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.808302497 | 0.49456002 | 0.789237171 | 0.524840138 | 0.533366658 | 0.862236167 | 0.529069047 | 0.697801412 | 0.866251164 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.846134666 | 0.50684579 | 0.835228849 | 0.468697211 | 0.574398288 | 0.885549393 | 0.511521051 | 0.729973841 | 0.912050188 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.894688234 | 0.619827671 | 0.91517337 | 0.543669251 | 0.619552415 | 0.945917805 | 0.579135701 | 0.78273511 | 0.959850839 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.816101371 | 0.512545553 | 0.796615811 | 0.540586382 | 0.557610597 | 0.864803195 | 0.548966535 | 0.711206896 | 0.872643546 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.855394802 | 0.566186612 | 0.855894591 | 0.542127817 | 0.588581506 | 0.9053605 | 0.564051118 | 0.746971003 | 0.916247192 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.912252627 | 0.622109829 | 0.920998613 | 0.586163522 | 0.548881037 | 0.959698659 | 0.566909976 | 0.754289848 | 0.953392151 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.812826252 | 0.534875075 | 0.79556172 | 0.538090646 | 0.557860535 | 0.863377068 | 0.547797276 | 0.710618801 | 0.87252288 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.86253944 | 0.578492452 | 0.858280166 | 0.562127084 | 0.553370786 | 0.911537863 | 0.557353626 | 0.732454324 | 0.912957515 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.912114404 | 0.604997031 | 0.91445215 | 0.544117647 | 0.566548881 | 0.950633919 | 0.555106751 | 0.7585914 | 0.954727194 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.812225584 | 0.506682745 | 0.786518724 | 0.517978848 | 0.550862284 | 0.853750713 | 0.533914729 | 0.702306499 | 0.869498911 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.862169994 | 0.555839888 | 0.850485437 | 0.531048248 | 0.558705583 | 0.902192316 | 0.54451074 | 0.730448949 | 0.912113053 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.909883027 | 0.627802281 | 0.92482663 | 0.626381724 | 0.500588928 | 0.968947143 | 0.556464812 | 0.734768035 | 0.94912407 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.818978557 | 0.535729713 | 0.802330097 | 0.559868781 | 0.511872032 | 0.885196805 | 0.534795665 | 0.698534419 | 0.864063479 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.864430792 | 0.581765997 | 0.863578363 | 0.593125253 | 0.50623048 | 0.927071974 | 0.545630239 | 0.716651227 | 0.906593774 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.901871736 | 0.599849342 | 0.912343967 | 0.531652361 | 0.583627797 | 0.946530287 | 0.556428972 | 0.765079042 | 0.956252707 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.817567686 | 0.541924213 | 0.796948682 | 0.537696219 | 0.607848038 | 0.85089846 | 0.57062412 | 0.729373249 | 0.883794993 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.859719711 | 0.570886777 | 0.854646325 | 0.53467429 | 0.595737918 | 0.898714374 | 0.563526546 | 0.747226146 | 0.92002385 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.903547676 | 0.559263144 | 0.907905687 | 0.510416667 | 0.548292108 | 0.945305322 | 0.528676888 | 0.746798715 | 0.952657243 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.838219879 | 0.573552961 | 0.818973648 | 0.598295152 | 0.56135966 | 0.892470051 | 0.579239201 | 0.726914856 | 0.877023334 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.870883777 | 0.566408053 | 0.863439667 | 0.554355909 | 0.554825884 | 0.918887687 | 0.553958044 | 0.736856786 | 0.914840289 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.901506808 | 0.62467168 | 0.926768377 | 0.659898477 | 0.459363958 | 0.975378208 | 0.541666667 | 0.717371083 | 0.945496645 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.835314845 | 0.562454898 | 0.813925104 | 0.587883727 | 0.540864784 | 0.891828294 | 0.563394949 | 0.716346539 | 0.871932515 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.868410826 | 0.593563289 | 0.870346741 | 0.623891102 | 0.500114371 | 0.933603251 | 0.552530808 | 0.716858811 | 0.90871458 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.910496321 | 0.604792491 | 0.915006935 | 0.544385027 | 0.599528857 | 0.9478165 | 0.570627803 | 0.773672679 | 0.957907768 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.822550985 | 0.534689939 | 0.796726768 | 0.539544708 | 0.574606348 | 0.860096977 | 0.556523844 | 0.717351663 | 0.876344086 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.866523653 | 0.569741215 | 0.855866852 | 0.541964867 | 0.587067603 | 0.903956738 | 0.563575823 | 0.745512171 | 0.917125927 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.90039855 | 0.595378861 | 0.914008322 | 0.542237443 | 0.559481743 | 0.950878912 | 0.550724638 | 0.755180328 | 0.95403429 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.828154859 | 0.530137788 | 0.806823856 | 0.579821593 | 0.471132217 | 0.90259555 | 0.519856591 | 0.686863884 | 0.856775416 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.864276704 | 0.562758325 | 0.860416089 | 0.561029518 | 0.51530698 | 0.926737231 | 0.535290614 | 0.721022106 | 0.905404853 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.906338854 | 0.645311827 | 0.929153953 | 0.656041512 | 0.521201413 | 0.971580817 | 0.580899245 | 0.746391115 | 0.951247302 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.831442435 | 0.541940079 | 0.806102635 | 0.561467444 | 0.577605599 | 0.871292071 | 0.5694222 | 0.724448835 | 0.878495938 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.868890644 | 0.593625953 | 0.867628294 | 0.608754478 | 0.549403506 | 0.921436444 | 0.575160723 | 0.735419975 | 0.91487162 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.918123386 | 0.624031833 | 0.925714286 | 0.622861054 | 0.535924617 | 0.96625222 | 0.576131687 | 0.751088419 | 0.95242695 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.824537252 | 0.550889876 | 0.808543689 | 0.582335329 | 0.486128468 | 0.900527667 | 0.529900559 | 0.693328067 | 0.85999319 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.871330319 | 0.587460855 | 0.867128988 | 0.602598192 | 0.511026543 | 0.933389944 | 0.553016123 | 0.722208243 | 0.90621007 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.916259932 | 0.620452148 | 0.927933426 | 0.657957245 | 0.489399293 | 0.973540761 | 0.561296859 | 0.731470027 | 0.948275862 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.819887548 | 0.541169558 | 0.80110957 | 0.55007222 | 0.571107223 | 0.866728465 | 0.560392397 | 0.718917844 | 0.87628866 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.86807374 | 0.580810853 | 0.864521498 | 0.604014732 | 0.530253258 | 0.920134613 | 0.560844628 | 0.725193936 | 0.912282261 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.915982277 | 0.631061355 | 0.930596394 | 0.725075529 | 0.424028269 | 0.983279231 | 0.535117057 | 0.70365375 | 0.942578675 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.818723157 | 0.539113832 | 0.803994452 | 0.569560048 | 0.47888028 | 0.896748431 | 0.52029871 | 0.687814356 | 0.857785963 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.867352717 | 0.585087594 | 0.867295423 | 0.647317788 | 0.451454274 | 0.940013831 | 0.527707883 | 0.695734053 | 0.900182319 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.90567966 | 0.618044798 | 0.917170596 | 0.55907781 | 0.571260306 | 0.953145097 | 0.565103408 | 0.762202702 | 0.955310006 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.835703528 | 0.57609891 | 0.817919556 | 0.593790764 | 0.568857786 | 0.888976041 | 0.581056931 | 0.728916913 | 0.878452649 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.870691594 | 0.597071854 | 0.867545076 | 0.576434287 | 0.570059046 | 0.921060569 | 0.57308017 | 0.745559807 | 0.916881328 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.913408048 | 0.601155912 | 0.925769764 | 0.629310345 | 0.51590106 | 0.968395909 | 0.566990291 | 0.742148484 | 0.950580172 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.843956714 | 0.580320352 | 0.819472954 | 0.611392783 | 0.512371907 | 0.907087849 | 0.557519717 | 0.709729878 | 0.867025627 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.878682381 | 0.590738132 | 0.872621359 | 0.620351564 | 0.514136484 | 0.937741879 | 0.562255004 | 0.725939181 | 0.908802899 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.90460428 | 0.625272438 | 0.930540915 | 0.730848861 | 0.415783274 | 0.984075458 | 0.53003003 | 0.699929366 | 0.941848877 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.840463702 | 0.564443089 | 0.817586685 | 0.614814815 | 0.477130717 | 0.914717627 | 0.537292429 | 0.695924172 | 0.859785523 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.872533991 | 0.594857764 | 0.8740638 | 0.672831838 | 0.446456996 | 0.949396542 | 0.533661229 | 0.697926769 | 0.9008172 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.917747727 | 0.624605434 | 0.915950069 | 0.547384775 | 0.622497055 | 0.946469039 | 0.582529622 | 0.784483047 | 0.960171492 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.831751605 | 0.555339263 | 0.809597781 | 0.568504695 | 0.590102474 | 0.872219053 | 0.579102281 | 0.731160764 | 0.88177624 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.874749666 | 0.589972349 | 0.862773925 | 0.557944735 | 0.606299765 | 0.909344046 | 0.580815952 | 0.757821905 | 0.920973866 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.914892758 | 0.614648072 | 0.924993065 | 0.618493151 | 0.53180212 | 0.965884731 | 0.571880937 | 0.748843425 | 0.952007244 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.826091306 | 0.542035121 | 0.800665742 | 0.546363636 | 0.600849788 | 0.857672561 | 0.57231282 | 0.729261174 | 0.882788991 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.870492032 | 0.578341596 | 0.862829404 | 0.582428394 | 0.566325954 | 0.911778646 | 0.572096879 | 0.7390523 | 0.917398118 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.905993187 | 0.634627644 | 0.933814147 | 0.756866734 | 0.438162544 | 0.985361671 | 0.555016785 | 0.711762108 | 0.944020655 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.82430069 | 0.524000799 | 0.801054092 | 0.563787273 | 0.458385404 | 0.898816315 | 0.505652054 | 0.678600859 | 0.853303547 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.865146939 | 0.579314222 | 0.867434119 | 0.660327004 | 0.448273974 | 0.942088993 | 0.530334419 | 0.695181483 | 0.898662101 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.879993995 | 0.602310738 | 0.903744799 | 0.49131863 | 0.616607774 | 0.933606909 | 0.546879081 | 0.775107341 | 0.959041148 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.800871035 | 0.519685845 | 0.793065187 | 0.533951391 | 0.532616846 | 0.867370222 | 0.533283283 | 0.699993534 | 0.866752173 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.840432515 | 0.560998292 | 0.848404993 | 0.51263501 | 0.57461231 | 0.900488566 | 0.540081182 | 0.737550438 | 0.91289666 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.875263831 | 0.534703744 | 0.895090153 | 0.456977263 | 0.603651355 | 0.925399645 | 0.520172545 | 0.7645255 | 0.957356482 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.799616598 | 0.515709659 | 0.788737864 | 0.522405387 | 0.56235941 | 0.853322875 | 0.541646606 | 0.707841143 | 0.872357487 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.837440214 | 0.525206701 | 0.841914008 | 0.489691325 | 0.583005382 | 0.88936126 | 0.530909575 | 0.736183321 | 0.914856984 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.87175993 | 0.571146066 | 0.90518724 | 0.497438286 | 0.628975265 | 0.93391315 | 0.555526658 | 0.781444208 | 0.960322459 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.826816355 | 0.554973456 | 0.808987517 | 0.569541376 | 0.571107223 | 0.876853965 | 0.570323225 | 0.723980594 | 0.877542282 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.849288142 | 0.563059761 | 0.857087379 | 0.533489831 | 0.600041244 | 0.905383557 | 0.562924941 | 0.752712401 | 0.91893237 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.857896817 | 0.567013467 | 0.916171983 | 0.561231172 | 0.504711425 | 0.95896368 | 0.531472868 | 0.731837553 | 0.949024124 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.799349346 | 0.496778539 | 0.78074896 | 0.505544241 | 0.55836041 | 0.844195665 | 0.53064133 | 0.701278037 | 0.870130825 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.828623082 | 0.531896003 | 0.848460472 | 0.533387707 | 0.531535918 | 0.901579672 | 0.531057099 | 0.716557795 | 0.909577474 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.866259492 | 0.536481372 | 0.885325936 | 0.423028786 | 0.597173145 | 0.915293685 | 0.495238095 | 0.756233415 | 0.956232403 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.811538077 | 0.500588508 | 0.785020804 | 0.514037433 | 0.576605849 | 0.84448089 | 0.543526917 | 0.710543369 | 0.874861491 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.838898785 | 0.51853494 | 0.83517337 | 0.46853311 | 0.586889497 | 0.879887288 | 0.519382506 | 0.733388392 | 0.915546947 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.886805409 | 0.59461925 | 0.912676838 | 0.531504065 | 0.616018846 | 0.943529124 | 0.570649209 | 0.779773985 | 0.959394657 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.812059776 | 0.509275059 | 0.787128988 | 0.518602541 | 0.571357161 | 0.848687963 | 0.543703175 | 0.710022562 | 0.874054491 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.849432592 | 0.551947155 | 0.849902913 | 0.525053303 | 0.593688003 | 0.896108544 | 0.557176192 | 0.744898273 | 0.916724574 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.867362718 | 0.602492256 | 0.918557559 | 0.571251549 | 0.542991755 | 0.957616219 | 0.556763285 | 0.750303987 | 0.952714643 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.782023111 | 0.483364578 | 0.769486824 | 0.483762126 | 0.573356661 | 0.825442099 | 0.524762667 | 0.69939938 | 0.871489874 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.824692914 | 0.542928417 | 0.844022191 | 0.527506837 | 0.558174208 | 0.891529159 | 0.540762976 | 0.724851683 | 0.912102258 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.884427513 | 0.529699947 | 0.891040222 | 0.443644068 | 0.616607774 | 0.919581062 | 0.516017743 | 0.768094418 | 0.958442387 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.786685504 | 0.486480004 | 0.786574202 | 0.520062533 | 0.498875281 | 0.868653736 | 0.509248629 | 0.683764509 | 0.858673433 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.835556508 | 0.508089976 | 0.838807212 | 0.4818533 | 0.557741528 | 0.894117399 | 0.512633186 | 0.725929463 | 0.90855791 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.872682784 | 0.594401313 | 0.910124827 | 0.519558676 | 0.610129564 | 0.941324187 | 0.561213434 | 0.775726876 | 0.958705009 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.809890573 | 0.519585159 | 0.80038835 | 0.550463311 | 0.549362659 | 0.872005134 | 0.549912434 | 0.710683897 | 0.871507982 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.841286679 | 0.556993236 | 0.855256588 | 0.535010993 | 0.579746112 | 0.90666466 | 0.555562934 | 0.743205386 | 0.915106495 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.89904144 | 0.612861039 | 0.905797503 | 0.5 | 0.619552415 | 0.935566852 | 0.553392951 | 0.777559634 | 0.959424659 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.829849467 | 0.570344604 | 0.810818308 | 0.573967459 | 0.573106723 | 0.878636623 | 0.573536768 | 0.725871673 | 0.87826087 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.864445453 | 0.591602822 | 0.858307906 | 0.53698373 | 0.596329569 | 0.907101738 | 0.56346486 | 0.751715653 | 0.918842764 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.890166721 | 0.525305585 | 0.906463245 | 0.502970297 | 0.598351001 | 0.938506768 | 0.546530393 | 0.768428885 | 0.957388316 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.814464239 | 0.530397715 | 0.804105409 | 0.564242756 | 0.515871032 | 0.886337707 | 0.538973756 | 0.70110437 | 0.865177142 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.85231548 | 0.52785165 | 0.855284327 | 0.533606526 | 0.557111017 | 0.912422237 | 0.542752075 | 0.734766627 | 0.911282729 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.871400503 | 0.570680884 | 0.919556172 | 0.586230876 | 0.496466431 | 0.963557298 | 0.537627551 | 0.730011864 | 0.948453608 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.827858806 | 0.554536065 | 0.810818308 | 0.578402759 | 0.544863784 | 0.886694238 | 0.561132561 | 0.715779011 | 0.87226431 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.849629655 | 0.562608475 | 0.86518724 | 0.582316818 | 0.520665108 | 0.925125768 | 0.549380056 | 0.722895438 | 0.910358959 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.895674139 | 0.617000918 | 0.920221914 | 0.57840772 | 0.564782097 | 0.957187481 | 0.571513707 | 0.760984789 | 0.95484817 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.820921125 | 0.535737556 | 0.792676838 | 0.528229256 | 0.617345664 | 0.842698232 | 0.569321194 | 0.730021948 | 0.885309761 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.858297632 | 0.576369237 | 0.856449376 | 0.553318488 | 0.59106388 | 0.899942856 | 0.57041745 | 0.745503368 | 0.920078966 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.893635597 | 0.558452482 | 0.912732316 | 0.536743092 | 0.537691402 | 0.951736388 | 0.537216828 | 0.744713895 | 0.951911296 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.821467533 | 0.527283417 | 0.79667129 | 0.541338583 | 0.549862534 | 0.867084997 | 0.545567266 | 0.708473766 | 0.87099778 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.857551565 | 0.54286795 | 0.854701803 | 0.539040837 | 0.543776968 | 0.909410692 | 0.541392047 | 0.72659383 | 0.911454538 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.899240551 | 0.628463331 | 0.928321775 | 0.656394453 | 0.501766784 | 0.972683285 | 0.568758344 | 0.737225035 | 0.949423088 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.826406597 | 0.538677649 | 0.802884882 | 0.553562889 | 0.578605349 | 0.866871078 | 0.565807161 | 0.722738213 | 0.878205591 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.862823574 | 0.58357049 | 0.865603329 | 0.604978671 | 0.540186067 | 0.919777182 | 0.567282753 | 0.729981624 | 0.91381434 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.896697522 | 0.623019009 | 0.920055479 | 0.577643505 | 0.563015312 | 0.957187481 | 0.57023561 | 0.760101396 | 0.954673183 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.812038336 | 0.538931482 | 0.79223301 | 0.528256071 | 0.598100475 | 0.847618369 | 0.561012777 | 0.722859422 | 0.880844757 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.854367929 | 0.580975246 | 0.856144244 | 0.552949788 | 0.580557894 | 0.902402925 | 0.565624193 | 0.741480409 | 0.91775897 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.898042603 | 0.551783696 | 0.917669903 | 0.571524064 | 0.503533569 | 0.960739879 | 0.535378835 | 0.732136724 | 0.94899873 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.80307737 | 0.51282788 | 0.798834951 | 0.55735699 | 0.455386153 | 0.896819738 | 0.501237964 | 0.676102946 | 0.852331255 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.850559986 | 0.532305788 | 0.858252427 | 0.564440527 | 0.479459861 | 0.928779808 | 0.5183084 | 0.704119835 | 0.900664992 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.891708316 | 0.626518516 | 0.928599168 | 0.655328798 | 0.510600707 | 0.972070803 | 0.573982125 | 0.741335755 | 0.95024548 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.825681905 | 0.549352729 | 0.809209431 | 0.577028509 | 0.52611847 | 0.88997433 | 0.550398745 | 0.7080464 | 0.868122696 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.85869511 | 0.587935622 | 0.8689043 | 0.616178653 | 0.518359589 | 0.931022566 | 0.562190435 | 0.724691077 | 0.909184088 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.907981663 | 0.620547584 | 0.919667129 | 0.572421784 | 0.581861013 | 0.9547988 | 0.577102804 | 0.768329906 | 0.956439045 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.840213578 | 0.588077988 | 0.818196949 | 0.603903559 | 0.525868533 | 0.901597262 | 0.562191049 | 0.713732897 | 0.869541297 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.87409762 | 0.604312786 | 0.868932039 | 0.588162672 | 0.553864773 | 0.928198031 | 0.569646926 | 0.741031402 | 0.912990171 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.899178022 | 0.565090221 | 0.921941748 | 0.608017817 | 0.482332155 | 0.96766093 | 0.537931034 | 0.724996543 | 0.947295839 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.829804769 | 0.570316911 | 0.814757282 | 0.605615826 | 0.474381405 | 0.911865374 | 0.532025228 | 0.693123389 | 0.858773756 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.864491395 | 0.567703566 | 0.868349515 | 0.606816822 | 0.47835678 | 0.939763152 | 0.534978131 | 0.709059966 | 0.903034797 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.899527476 | 0.620525537 | 0.92926491 | 0.682170543 | 0.466431095 | 0.9773994 | 0.554039874 | 0.721915248 | 0.946276091 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.836253741 | 0.569775927 | 0.815977809 | 0.593596059 | 0.542114471 | 0.894110097 | 0.566688439 | 0.718112284 | 0.872521049 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.867890609 | 0.595150732 | 0.872621359 | 0.637883301 | 0.504272783 | 0.935754748 | 0.560364157 | 0.720013766 | 0.90939857 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.900238161 | 0.606401853 | 0.922385576 | 0.597776324 | 0.53828033 | 0.962332333 | 0.566470406 | 0.750306331 | 0.952473327 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.832293219 | 0.558512593 | 0.808099861 | 0.564278937 | 0.59460135 | 0.869010268 | 0.579043447 | 0.731805809 | 0.882540372 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.86626569 | 0.582457223 | 0.865242718 | 0.581027631 | 0.56644084 | 0.915671301 | 0.572756926 | 0.74105607 | 0.91750685 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.906762163 | 0.607684071 | 0.929764216 | 0.661434978 | 0.521201413 | 0.972254548 | 0.583003953 | 0.746727981 | 0.951279439 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.83122816 | 0.546365377 | 0.805048544 | 0.562709245 | 0.546113472 | 0.878921848 | 0.554287164 | 0.71251766 | 0.871588177 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.868995161 | 0.577024724 | 0.86740638 | 0.612072112 | 0.533657443 | 0.925588198 | 0.568645558 | 0.72962282 | 0.911433808 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.902306462 | 0.625378007 | 0.932482663 | 0.73147257 | 0.447585395 | 0.982911741 | 0.555352576 | 0.715248568 | 0.944778053 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.829511934 | 0.541803193 | 0.806380028 | 0.577073906 | 0.478130467 | 0.900028523 | 0.522963368 | 0.689079495 | 0.858055744 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.865909198 | 0.5835906 | 0.869431345 | 0.654273238 | 0.462857931 | 0.941470132 | 0.539157972 | 0.702164031 | 0.901416898 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.905243924 | 0.624900574 | 0.922829404 | 0.593540524 | 0.573616019 | 0.959147425 | 0.583408206 | 0.766381722 | 0.955810547 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.831358422 | 0.562977216 | 0.800610264 | 0.54270724 | 0.646338415 | 0.844623503 | 0.590006845 | 0.745480959 | 0.893288084 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.868301173 | 0.593938895 | 0.861719834 | 0.568123882 | 0.609977217 | 0.901885464 | 0.586707525 | 0.75593134 | 0.924549316 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.908210748 | 0.578770289 | 0.925492372 | 0.655565294 | 0.440518257 | 0.975929442 | 0.526946108 | 0.708223849 | 0.943733712 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.826210171 | 0.553660039 | 0.805214979 | 0.559064609 | 0.579605099 | 0.869580719 | 0.569149589 | 0.724592909 | 0.878792246 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.86721046 | 0.566215164 | 0.865353675 | 0.607314952 | 0.510061678 | 0.92275508 | 0.548047848 | 0.716408379 | 0.911262979 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.895925679 | 0.638572206 | 0.932704577 | 0.715173026 | 0.47467609 | 0.980339315 | 0.570619469 | 0.727507702 | 0.947212688 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.829304056 | 0.553219582 | 0.811373093 | 0.604231703 | 0.435391152 | 0.918639475 | 0.506101104 | 0.677015314 | 0.85081231 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.862614868 | 0.595895894 | 0.872038835 | 0.659702364 | 0.455033621 | 0.949489395 | 0.538360287 | 0.702261508 | 0.899012499 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.889128477 | 0.608432586 | 0.886601942 | 0.432527301 | 0.653121319 | 0.910883812 | 0.520412952 | 0.782002566 | 0.961904146 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.758254006 | 0.469525589 | 0.779694868 | 0.50447494 | 0.422644339 | 0.881560183 | 0.45994832 | 0.652102261 | 0.842567982 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.823691242 | 0.538979088 | 0.833148405 | 0.468501121 | 0.537882829 | 0.896221997 | 0.490180636 | 0.717052413 | 0.902236064 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.881947626 | 0.599823535 | 0.880943135 | 0.417037037 | 0.663133098 | 0.903595272 | 0.512050932 | 0.783364185 | 0.962675367 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.755601869 | 0.468564363 | 0.775977809 | 0.494772535 | 0.43764059 | 0.872504278 | 0.464456233 | 0.655072434 | 0.84467762 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.818774748 | 0.534193949 | 0.828460472 | 0.455904786 | 0.550386844 | 0.888049775 | 0.488253583 | 0.719218309 | 0.903676493 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.889237573 | 0.608339012 | 0.886712899 | 0.432917317 | 0.653710247 | 0.91094506 | 0.520882215 | 0.782327654 | 0.961968825 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.753352904 | 0.466694095 | 0.780194175 | 0.505921652 | 0.416395901 | 0.883984598 | 0.45681382 | 0.650190249 | 0.841501493 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.821295238 | 0.537516554 | 0.833453537 | 0.469419484 | 0.535053074 | 0.897464829 | 0.488848017 | 0.716258952 | 0.901735159 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.891223777 | 0.601535242 | 0.888321775 | 0.436568667 | 0.638398115 | 0.914313713 | 0.518536235 | 0.776355914 | 0.960494145 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.733860032 | 0.411010334 | 0.769153953 | 0.462121212 | 0.243939015 | 0.918996007 | 0.319319483 | 0.581467511 | 0.809903852 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.812541904 | 0.506272788 | 0.828737864 | 0.44934494 | 0.441168565 | 0.91665486 | 0.418927859 | 0.678911713 | 0.885198999 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.892066391 | 0.60081928 | 0.885769764 | 0.428964974 | 0.641931684 | 0.911128805 | 0.514272234 | 0.776530245 | 0.960733661 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.730535563 | 0.409442883 | 0.768044383 | 0.457865169 | 0.24443889 | 0.917427268 | 0.318722503 | 0.580933079 | 0.809742589 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.811300977 | 0.505131082 | 0.826907074 | 0.443415071 | 0.443185287 | 0.914278036 | 0.416497368 | 0.678731662 | 0.885238125 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.890697648 | 0.601454467 | 0.881608877 | 0.417047184 | 0.645465253 | 0.906167698 | 0.506703652 | 0.775816475 | 0.960901474 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.731208349 | 0.410210674 | 0.768321775 | 0.458353165 | 0.240689828 | 0.918853394 | 0.315634218 | 0.579771611 | 0.809218789 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.810952998 | 0.505832571 | 0.824965326 | 0.437700175 | 0.44307754 | 0.912510546 | 0.411168935 | 0.677794043 | 0.885060132 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.899510937 | 0.600187672 | 0.887877947 | 0.436840047 | 0.657832744 | 0.911802536 | 0.525029377 | 0.78481764 | 0.962438583 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.756958837 | 0.461462382 | 0.781081831 | 0.508833922 | 0.395901025 | 0.890972618 | 0.445319089 | 0.643436822 | 0.837915773 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.828234887 | 0.530825027 | 0.834479889 | 0.472836985 | 0.526866885 | 0.901387577 | 0.485174233 | 0.714127231 | 0.900177178 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.892705548 | 0.591413091 | 0.875006935 | 0.404737384 | 0.69434629 | 0.893795553 | 0.511385817 | 0.794070922 | 0.965656432 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.750327749 | 0.458104115 | 0.776366158 | 0.495709382 | 0.433141715 | 0.874286937 | 0.462318261 | 0.653714326 | 0.84389841 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.821516648 | 0.524758603 | 0.825686546 | 0.450223383 | 0.563744002 | 0.884041245 | 0.486852039 | 0.723892624 | 0.904777421 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.895522119 | 0.596173165 | 0.881886269 | 0.421493625 | 0.68138987 | 0.902737796 | 0.520819266 | 0.792063833 | 0.964594241 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.757084964 | 0.46128891 | 0.782357836 | 0.513149022 | 0.380404899 | 0.897033657 | 0.436916894 | 0.638719278 | 0.835380835 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.826303541 | 0.528731038 | 0.832122053 | 0.467321324 | 0.530897385 | 0.899885726 | 0.47886808 | 0.715391556 | 0.899987538 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.89009467 | 0.608397296 | 0.888321775 | 0.437075509 | 0.644287397 | 0.913701231 | 0.520828374 | 0.778994314 | 0.961087489 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.760672059 | 0.469430248 | 0.781192788 | 0.509027558 | 0.401649588 | 0.889475185 | 0.449008103 | 0.645562386 | 0.838983051 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.825383365 | 0.538913772 | 0.834757282 | 0.473051534 | 0.522968492 | 0.901588208 | 0.484918239 | 0.71227835 | 0.90003527 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.888961848 | 0.607928243 | 0.887212205 | 0.434287956 | 0.651943463 | 0.911680039 | 0.521309159 | 0.781811751 | 0.961811838 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.754793831 | 0.468027952 | 0.777087379 | 0.497567954 | 0.43464134 | 0.874786081 | 0.46398079 | 0.65471371 | 0.844322092 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.82187784 | 0.537978097 | 0.832149792 | 0.465927955 | 0.543292401 | 0.89323306 | 0.492644975 | 0.718262731 | 0.903066965 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.890320672 | 0.607400664 | 0.888488211 | 0.437299035 | 0.640753828 | 0.914252465 | 0.519827998 | 0.777503147 | 0.960738881 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.762166543 | 0.469226398 | 0.782191401 | 0.51206952 | 0.397650587 | 0.891899601 | 0.447664603 | 0.644775094 | 0.838450194 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.826243607 | 0.538313531 | 0.835339806 | 0.474684278 | 0.519202208 | 0.903076033 | 0.483746301 | 0.71113912 | 0.899594538 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.891417765 | 0.600878477 | 0.888654646 | 0.437525273 | 0.637220259 | 0.914803699 | 0.518820427 | 0.776011979 | 0.960390947 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.732140107 | 0.410096368 | 0.768266297 | 0.458568738 | 0.24343914 | 0.917997718 | 0.318040816 | 0.580718429 | 0.809634614 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.811778936 | 0.505487422 | 0.828460472 | 0.448047006 | 0.4403297 | 0.916400709 | 0.418430622 | 0.678365204 | 0.88501278 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.891525924 | 0.600117035 | 0.893536755 | 0.45291862 | 0.626030624 | 0.921357261 | 0.525587145 | 0.773693943 | 0.959497385 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.733673969 | 0.410939712 | 0.76887656 | 0.460844803 | 0.242689328 | 0.918996007 | 0.31794368 | 0.580842667 | 0.809649453 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.812599946 | 0.505528373 | 0.831206657 | 0.456881711 | 0.434359976 | 0.920176634 | 0.421765413 | 0.677268305 | 0.884573419 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.89150383 | 0.600035644 | 0.892316227 | 0.449056604 | 0.630742049 | 0.919519814 | 0.524614254 | 0.775130932 | 0.959910486 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.742656473 | 0.415843216 | 0.772094313 | 0.471344403 | 0.219945014 | 0.92962065 | 0.299931834 | 0.574782832 | 0.806844907 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.817080151 | 0.50793943 | 0.83220527 | 0.460200503 | 0.425343532 | 0.924570232 | 0.412273044 | 0.674956882 | 0.883377696 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.89865357 | 0.599010712 | 0.885658807 | 0.43069874 | 0.664310954 | 0.908678875 | 0.522585129 | 0.786494915 | 0.963001428 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.755031552 | 0.460698499 | 0.780083218 | 0.505786675 | 0.404148963 | 0.887335995 | 0.44929147 | 0.645742479 | 0.839223091 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.826842561 | 0.529854605 | 0.832871012 | 0.468242707 | 0.534229958 | 0.898007435 | 0.485938299 | 0.716118697 | 0.90111226 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.897415007 | 0.596254446 | 0.886712899 | 0.434300993 | 0.669611307 | 0.909291358 | 0.526876738 | 0.789451333 | 0.963587979 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.752649972 | 0.459394511 | 0.779084605 | 0.502888416 | 0.413396651 | 0.883414147 | 0.453772291 | 0.648405399 | 0.840730185 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.82503249 | 0.527824479 | 0.832898752 | 0.468594705 | 0.541503979 | 0.896352753 | 0.490324514 | 0.718928366 | 0.902159082 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.897995999 | 0.598428385 | 0.886380028 | 0.432950192 | 0.66548881 | 0.909352606 | 0.524605385 | 0.787420708 | 0.963152773 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.761825142 | 0.463046534 | 0.784909847 | 0.521954674 | 0.368407898 | 0.903736452 | 0.431941392 | 0.636072175 | 0.833760937 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.829910571 | 0.53073746 | 0.835644938 | 0.477452433 | 0.516948354 | 0.906544529 | 0.478273389 | 0.711746442 | 0.898456855 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.889966168 | 0.608131755 | 0.887711512 | 0.435266084 | 0.645465253 | 0.912905004 | 0.519924099 | 0.779185129 | 0.961178822 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.758854211 | 0.469360951 | 0.78036061 | 0.506429884 | 0.413396651 | 0.885054193 | 0.455208477 | 0.649225422 | 0.840978386 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.824410189 | 0.538746353 | 0.834036061 | 0.470847984 | 0.529430952 | 0.898979598 | 0.487566288 | 0.714205275 | 0.901078604 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.890526798 | 0.60804178 | 0.889597781 | 0.440794809 | 0.6401649 | 0.915538678 | 0.52209414 | 0.777851789 | 0.960730124 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.757390827 | 0.469016472 | 0.780249653 | 0.506045949 | 0.418395401 | 0.883485454 | 0.458065399 | 0.650940427 | 0.841883536 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.823958813 | 0.538529126 | 0.834923717 | 0.473420379 | 0.529280151 | 0.899512066 | 0.49007977 | 0.714396108 | 0.90130683 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.890650846 | 0.606029938 | 0.889930652 | 0.441441441 | 0.634864547 | 0.916457402 | 0.520772947 | 0.775660974 | 0.960213053 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.763323297 | 0.469156502 | 0.783411928 | 0.516368545 | 0.382404399 | 0.897818026 | 0.439402642 | 0.640111213 | 0.835944762 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.826987071 | 0.53759322 | 0.83667129 | 0.478904993 | 0.508634473 | 0.907137714 | 0.480087795 | 0.707886093 | 0.898078907 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.891589066 | 0.600723602 | 0.888599168 | 0.437145174 | 0.634864547 | 0.914987444 | 0.517771374 | 0.774925995 | 0.960151681 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.733354017 | 0.410728474 | 0.768987517 | 0.461023434 | 0.240939765 | 0.919637764 | 0.31648063 | 0.580288764 | 0.80940128 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.812471541 | 0.505726038 | 0.828793343 | 0.449084304 | 0.437902156 | 0.917312604 | 0.417126002 | 0.67760738 | 0.88477648 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.890905885 | 0.597866415 | 0.897309293 | 0.466015104 | 0.61778563 | 0.926379617 | 0.53127374 | 0.772082623 | 0.958856346 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.73738941 | 0.412949618 | 0.769819695 | 0.46333003 | 0.233691577 | 0.922775242 | 0.310682838 | 0.57823341 | 0.808458799 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.814147647 | 0.505408017 | 0.833564494 | 0.464672567 | 0.425738604 | 0.92457743 | 0.420978289 | 0.675158017 | 0.883657573 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.891008019 | 0.596976482 | 0.895700416 | 0.460331299 | 0.621908127 | 0.92417468 | 0.529058116 | 0.773041404 | 0.959188863 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.744038026 | 0.416984872 | 0.771650485 | 0.467930842 | 0.209697576 | 0.931973759 | 0.289609941 | 0.570835667 | 0.805199606 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.817523023 | 0.506980677 | 0.833675451 | 0.464131071 | 0.415802851 | 0.92807422 | 0.409334029 | 0.671938536 | 0.882194234 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.898686846 | 0.598947167 | 0.8859362 | 0.431522571 | 0.664310954 | 0.908985117 | 0.523191095 | 0.786648035 | 0.963013432 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.753550881 | 0.459947327 | 0.779750347 | 0.50475606 | 0.411147213 | 0.88491158 | 0.453168044 | 0.648029397 | 0.840444264 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.826118863 | 0.529447247 | 0.832843273 | 0.468139315 | 0.537729084 | 0.896948348 | 0.488179569 | 0.717338716 | 0.901728848 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.899052784 | 0.598772387 | 0.888210818 | 0.437867503 | 0.657832744 | 0.912170025 | 0.52577077 | 0.785001385 | 0.962453147 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.754188031 | 0.460272737 | 0.779417476 | 0.503868771 | 0.406898275 | 0.88569595 | 0.450221239 | 0.646297113 | 0.839597134 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.826620407 | 0.529522562 | 0.833814147 | 0.470868137 | 0.53236551 | 0.898932987 | 0.487996004 | 0.715649249 | 0.901025141 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.899278407 | 0.60000561 | 0.888821082 | 0.439525692 | 0.654888104 | 0.913149997 | 0.526017029 | 0.78401905 | 0.962181349 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.762119359 | 0.463108114 | 0.784576976 | 0.520966596 | 0.366408398 | 0.903879064 | 0.430227439 | 0.635143731 | 0.83334429 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.830698883 | 0.531556862 | 0.836699029 | 0.480246144 | 0.510648251 | 0.908514531 | 0.478122234 | 0.709581391 | 0.89776282 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.886559694 | 0.637154136 | 0.913619972 | 0.535951045 | 0.618963486 | 0.944264102 | 0.5744739 | 0.781613794 | 0.959723606 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.79053184 | 0.488789538 | 0.782080444 | 0.509433962 | 0.492626843 | 0.864660582 | 0.500889454 | 0.678643713 | 0.856597909 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.838545767 | 0.562971837 | 0.847850208 | 0.522692504 | 0.555795165 | 0.904462342 | 0.537681677 | 0.730128754 | 0.908160757 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.882989243 | 0.580472582 | 0.908349515 | 0.512221041 | 0.567726737 | 0.943774116 | 0.538547486 | 0.755750427 | 0.954531376 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.80751131 | 0.512417151 | 0.784632455 | 0.512270571 | 0.620844789 | 0.831360525 | 0.561355932 | 0.726102657 | 0.884866424 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.845250277 | 0.546444867 | 0.846490985 | 0.512245806 | 0.594285763 | 0.887567321 | 0.549951709 | 0.740926542 | 0.9196989 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.874667454 | 0.63561736 | 0.903411928 | 0.490541135 | 0.656654888 | 0.929074539 | 0.561571393 | 0.792864714 | 0.962988827 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.819216616 | 0.523533579 | 0.800443828 | 0.549005337 | 0.565608598 | 0.867441529 | 0.557183307 | 0.716525063 | 0.874991009 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.846942035 | 0.579575469 | 0.851927878 | 0.519773236 | 0.611131743 | 0.898258034 | 0.55937735 | 0.754694888 | 0.918989918 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.877976771 | 0.611723097 | 0.923772538 | 0.599386503 | 0.575382803 | 0.9600049 | 0.587139423 | 0.767693852 | 0.956023178 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.800447929 | 0.513709028 | 0.796061026 | 0.54163464 | 0.528367908 | 0.872432972 | 0.534919028 | 0.70040044 | 0.8663787 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.83921235 | 0.562716063 | 0.859916782 | 0.570510572 | 0.551875356 | 0.916218936 | 0.561029226 | 0.734047146 | 0.911200939 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.853962195 | 0.534236168 | 0.896809986 | 0.461354962 | 0.569493522 | 0.930850738 | 0.50975224 | 0.75017213 | 0.954108858 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.819051566 | 0.517335989 | 0.799001387 | 0.54375 | 0.587103224 | 0.85945522 | 0.564595601 | 0.723279222 | 0.879460051 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.83650688 | 0.525786079 | 0.847905687 | 0.502552481 | 0.578298373 | 0.895152979 | 0.537173921 | 0.736725676 | 0.916784455 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.870060039 | 0.622214539 | 0.896477115 | 0.465742251 | 0.672555948 | 0.919764807 | 0.550361446 | 0.796160377 | 0.964297181 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.804493864 | 0.524379343 | 0.794674064 | 0.533318525 | 0.600099975 | 0.850185396 | 0.564741856 | 0.725142686 | 0.881683058 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.837276951 | 0.573296941 | 0.845575589 | 0.499530388 | 0.636327962 | 0.884975102 | 0.557551651 | 0.760651532 | 0.92299012 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.874473574 | 0.60450042 | 0.92149792 | 0.586018237 | 0.567726737 | 0.958289949 | 0.57672749 | 0.763008343 | 0.955189255 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.773192104 | 0.477699629 | 0.782413315 | 0.510690122 | 0.471632092 | 0.871078152 | 0.490384615 | 0.671355122 | 0.85247732 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.823832839 | 0.541100024 | 0.851955617 | 0.548354179 | 0.519679415 | 0.91468405 | 0.533556053 | 0.717181733 | 0.903833288 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.874078183 | 0.552719999 | 0.901525659 | 0.481933365 | 0.604829211 | 0.932381944 | 0.536432489 | 0.768605577 | 0.957782811 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.776518978 | 0.475866508 | 0.787184466 | 0.523364486 | 0.461884529 | 0.879991443 | 0.49070632 | 0.670937986 | 0.851455775 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.825298581 | 0.514293254 | 0.844355062 | 0.502648925 | 0.53335687 | 0.906186694 | 0.513569404 | 0.719771782 | 0.904619293 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.857934601 | 0.606336031 | 0.909292649 | 0.515463918 | 0.618374558 | 0.939547988 | 0.562248996 | 0.778961273 | 0.959469602 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.810081992 | 0.525668801 | 0.798557559 | 0.54417383 | 0.569607598 | 0.863876212 | 0.556600317 | 0.716741905 | 0.875551059 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.834008296 | 0.566002416 | 0.853925104 | 0.529818874 | 0.593991078 | 0.9017121 | 0.559424657 | 0.747851589 | 0.91751033 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.904541932 | 0.655078493 | 0.913509015 | 0.534185932 | 0.639575972 | 0.941997918 | 0.582149558 | 0.790786945 | 0.961730865 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.817966964 | 0.533232289 | 0.794840499 | 0.539711664 | 0.514621345 | 0.874786081 | 0.526867963 | 0.694703713 | 0.863335679 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.861254448 | 0.594155391 | 0.854174757 | 0.536948798 | 0.577098658 | 0.908391999 | 0.55450876 | 0.742745329 | 0.912533272 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.900709372 | 0.610562617 | 0.917337032 | 0.558558559 | 0.584216726 | 0.951981381 | 0.571099597 | 0.768099053 | 0.956551172 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.830180762 | 0.553860658 | 0.812760055 | 0.581510417 | 0.558110472 | 0.885410724 | 0.569570208 | 0.721760598 | 0.875361297 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.865445067 | 0.582211638 | 0.865048544 | 0.570034488 | 0.571163599 | 0.918696053 | 0.570334902 | 0.744929826 | 0.915956235 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.899260372 | 0.648720655 | 0.92482663 | 0.609865471 | 0.5606596 | 0.962699822 | 0.584228291 | 0.761679711 | 0.954689018 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.820291531 | 0.54202832 | 0.803772538 | 0.55568891 | 0.578605349 | 0.868011979 | 0.566915636 | 0.723308664 | 0.878346201 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.859775951 | 0.595374488 | 0.864299584 | 0.582777191 | 0.569632474 | 0.915355901 | 0.575571963 | 0.742494188 | 0.91651761 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.910350722 | 0.634737545 | 0.916171983 | 0.550842849 | 0.596584217 | 0.949408954 | 0.572801809 | 0.772996586 | 0.957679476 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.828404912 | 0.558934131 | 0.801664355 | 0.545649378 | 0.636340915 | 0.848830576 | 0.587515865 | 0.742585745 | 0.891084662 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.869377817 | 0.596835838 | 0.858918169 | 0.548246114 | 0.616462566 | 0.899119765 | 0.580158837 | 0.757791166 | 0.924382069 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.881591102 | 0.597281095 | 0.913675451 | 0.539932508 | 0.565371025 | 0.94989894 | 0.552359033 | 0.757634983 | 0.954576229 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.828370364 | 0.545508344 | 0.810984743 | 0.576153846 | 0.561609598 | 0.882130633 | 0.568788761 | 0.721870115 | 0.875823009 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.854980733 | 0.57139472 | 0.862330097 | 0.558043177 | 0.563490311 | 0.916014787 | 0.560573897 | 0.739752549 | 0.915199619 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.892978928 | 0.64756533 | 0.92221914 | 0.588095238 | 0.581861013 | 0.957616219 | 0.584961516 | 0.769738616 | 0.95656164 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.82201707 | 0.560784424 | 0.800221914 | 0.542863266 | 0.633091727 | 0.847903594 | 0.58451598 | 0.74049766 | 0.890111535 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.857497999 | 0.604174877 | 0.861220527 | 0.565479252 | 0.60747637 | 0.902759906 | 0.584738748 | 0.755118138 | 0.923336587 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.899265313 | 0.617220919 | 0.920665742 | 0.578546307 | 0.581272085 | 0.955962516 | 0.579905993 | 0.7686173 | 0.956431154 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.819110655 | 0.533077643 | 0.788682386 | 0.519631902 | 0.635091227 | 0.832501426 | 0.571589248 | 0.733796327 | 0.888846593 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.859187984 | 0.575149281 | 0.854674064 | 0.549089104 | 0.608181656 | 0.894231971 | 0.57574762 | 0.751206814 | 0.922638873 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.891199248 | 0.578706277 | 0.916837725 | 0.559688062 | 0.549469965 | 0.955043792 | 0.554531947 | 0.752256879 | 0.953233892 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.805132466 | 0.4998975 | 0.799223301 | 0.559650219 | 0.447888028 | 0.899458072 | 0.497570457 | 0.67367305 | 0.850974836 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.848165857 | 0.539301888 | 0.858030513 | 0.559669141 | 0.498678996 | 0.927250932 | 0.526051202 | 0.712964964 | 0.902104364 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.875318514 | 0.631924773 | 0.925214979 | 0.622036262 | 0.52532391 | 0.966803454 | 0.569604087 | 0.746063682 | 0.951419444 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.808041813 | 0.527000422 | 0.793287101 | 0.531747864 | 0.575606098 | 0.855390759 | 0.552808449 | 0.715498429 | 0.876004089 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.841680163 | 0.579462598 | 0.85925104 | 0.576892063 | 0.550465004 | 0.911097107 | 0.561206268 | 0.730781056 | 0.913711767 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.912286317 | 0.647502308 | 0.923051318 | 0.592725104 | 0.585394582 | 0.958167453 | 0.589037037 | 0.771781017 | 0.956936628 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.830293594 | 0.568013806 | 0.810208044 | 0.584894614 | 0.499375156 | 0.898887621 | 0.538762303 | 0.699131389 | 0.862892737 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.871289956 | 0.607758057 | 0.866629681 | 0.588809859 | 0.542384869 | 0.928527537 | 0.56389967 | 0.735456203 | 0.909914683 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 0.912776808 | 0.645742679 | 0.929375867 | 0.65590609 | 0.526501767 | 0.971274576 | 0.584122836 | 0.748888171 | 0.951746489 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 0.821116722 | 0.548795444 | 0.812704577 | 0.601362309 | 0.463384154 | 0.912364518 | 0.523433089 | 0.687874336 | 0.856311069 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | macro | 0.866946765 | 0.597269062 | 0.871040222 | 0.628634199 | 0.49494296 | 0.941819547 | 0.553777962 | 0.718381254 | 0.904028779 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 0.914883308 | 0.65898376 | 0.936255201 | 0.762679426 | 0.469375736 | 0.984810437 | 0.581115567 | 0.727093086 | 0.946937574 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 0.831929826 | 0.55396594 | 0.810319001 | 0.574538934 | 0.560609848 | 0.881560183 | 0.567488931 | 0.721085015 | 0.875504568 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | macro | 0.873406567 | 0.60647485 | 0.873287101 | 0.66860918 | 0.514992792 | 0.93318531 | 0.574302249 | 0.724089051 | 0.911221071 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.918393647 | 0.643384133 | 0.9259362 | 0.616870573 | 0.564193168 | 0.963557298 | 0.589357121 | 0.763875233 | 0.955075279 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.828033766 | 0.561305545 | 0.810873786 | 0.608903606 | 0.413646588 | 0.924201369 | 0.492632832 | 0.668923979 | 0.846736787 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.873213707 | 0.602344839 | 0.868404993 | 0.612887089 | 0.488919878 | 0.943879333 | 0.540994977 | 0.716399606 | 0.900906033 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 0.91567407 | 0.645805985 | 0.928821082 | 0.641445126 | 0.55418139 | 0.967783426 | 0.594628752 | 0.760982408 | 0.954281918 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 0.831781742 | 0.556618768 | 0.813925104 | 0.592507864 | 0.517870532 | 0.898388477 | 0.552680715 | 0.708129505 | 0.867221916 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | macro | 0.873727906 | 0.601212377 | 0.871373093 | 0.616976495 | 0.536025961 | 0.933085952 | 0.573654733 | 0.734555956 | 0.910751917 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 0.911337655 | 0.658862635 | 0.936920943 | 0.788877446 | 0.451118963 | 0.987444111 | 0.573997752 | 0.719281537 | 0.945350065 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 0.828301526 | 0.550806745 | 0.810873786 | 0.577976818 | 0.548362909 | 0.885767256 | 0.562780557 | 0.717065083 | 0.873005833 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | macro | 0.86981959 | 0.60483469 | 0.873897365 | 0.683427132 | 0.499740936 | 0.936605684 | 0.568389154 | 0.71817331 | 0.909177949 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.906998679 | 0.631469098 | 0.928710125 | 0.642709053 | 0.54770318 | 0.96833466 | 0.591414944 | 0.75801892 | 0.953673543 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.828883276 | 0.550423412 | 0.806546463 | 0.562713519 | 0.576355911 | 0.872219053 | 0.569453019 | 0.724287482 | 0.878293961 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.867940977 | 0.590946255 | 0.867628294 | 0.602711286 | 0.562029546 | 0.920276857 | 0.580433982 | 0.741153201 | 0.915983752 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 0.906210658 | 0.635932353 | 0.929708738 | 0.659275684 | 0.52532391 | 0.971764562 | 0.584726319 | 0.748544236 | 0.95165547 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 0.822559103 | 0.541031979 | 0.809098474 | 0.586633663 | 0.47388153 | 0.90473474 | 0.524263791 | 0.689308135 | 0.857702968 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | macro | 0.86438488 | 0.588482166 | 0.869403606 | 0.622954674 | 0.49960272 | 0.938249651 | 0.554495055 | 0.718926186 | 0.904679219 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 0.898228295 | 0.644974655 | 0.935367545 | 0.779057592 | 0.438162544 | 0.987076622 | 0.560874482 | 0.712619583 | 0.944112478 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 0.820518291 | 0.530894718 | 0.803495146 | 0.563205728 | 0.511122219 | 0.886908157 | 0.535901468 | 0.699015188 | 0.864110046 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | macro | 0.859373293 | 0.587934686 | 0.869431345 | 0.67113166 | 0.474642382 | 0.936992389 | 0.548387975 | 0.705817386 | 0.904111262 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.885313881 | 0.441453962 | 0.93644563 | 0.468277946 | 0.54964539 | 0.960763082 | 0.505709625 | 0.755204236 | 0.971374292 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.885313881 | 0.441453962 | 0.93644563 | 0.468277946 | 0.54964539 | 0.960763082 | 0.505709625 | 0.755204236 | 0.971374292 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.870713046 | 0.450512063 | 0.946513649 | 0.61426844 | 0.257345491 | 0.989840441 | 0.362727597 | 0.623592966 | 0.954956062 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.870713046 | 0.450512063 | 0.946513649 | 0.61426844 | 0.257345491 | 0.989840441 | 0.362727597 | 0.623592966 | 0.954956062 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.874498674 | 0.36971705 | 0.944565966 | 0.605982906 | 0.1795846 | 0.992659002 | 0.277061352 | 0.586121801 | 0.950606929 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.874498674 | 0.36971705 | 0.944565966 | 0.605982906 | 0.1795846 | 0.992659002 | 0.277061352 | 0.586121801 | 0.950606929 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.879130061 | 0.464824743 | 0.936220897 | 0.465976657 | 0.535967579 | 0.961384121 | 0.498527506 | 0.74867585 | 0.970548991 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.879130061 | 0.464824743 | 0.936220897 | 0.465976657 | 0.535967579 | 0.961384121 | 0.498527506 | 0.74867585 | 0.970548991 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.858055946 | 0.445717377 | 0.943741947 | 0.535438854 | 0.369300912 | 0.979856046 | 0.437115875 | 0.674578479 | 0.961107727 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.858055946 | 0.445717377 | 0.943741947 | 0.535438854 | 0.369300912 | 0.979856046 | 0.437115875 | 0.674578479 | 0.961107727 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.827040188 | 0.320876143 | 0.939531957 | 0.473933649 | 0.202634245 | 0.985859422 | 0.283889283 | 0.594246834 | 0.951612407 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.827040188 | 0.320876143 | 0.939531957 | 0.473933649 | 0.202634245 | 0.985859422 | 0.283889283 | 0.594246834 | 0.951612407 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.860686204 | 0.37717538 | 0.913852516 | 0.352391874 | 0.544832827 | 0.937052135 | 0.427974532 | 0.740942481 | 0.970367072 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.860686204 | 0.37717538 | 0.913852516 | 0.352391874 | 0.544832827 | 0.937052135 | 0.427974532 | 0.740942481 | 0.970367072 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.830153468 | 0.377503083 | 0.938423276 | 0.466528926 | 0.285967579 | 0.97944202 | 0.354585427 | 0.632704799 | 0.956176352 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.830153468 | 0.377503083 | 0.938423276 | 0.466528926 | 0.285967579 | 0.97944202 | 0.354585427 | 0.632704799 | 0.956176352 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.81388608 | 0.329858825 | 0.937104845 | 0.446943973 | 0.266717325 | 0.979250932 | 0.334073604 | 0.622984128 | 0.955039602 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.81388608 | 0.329858825 | 0.937104845 | 0.446943973 | 0.266717325 | 0.979250932 | 0.334073604 | 0.622984128 | 0.955039602 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.882476996 | 0.382697702 | 0.938797831 | 0.478546821 | 0.387031408 | 0.973486417 | 0.427951267 | 0.680258913 | 0.961921546 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.882476996 | 0.382697702 | 0.938797831 | 0.478546821 | 0.387031408 | 0.973486417 | 0.427951267 | 0.680258913 | 0.961921546 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.882008325 | 0.452719145 | 0.94679831 | 0.665554629 | 0.20212766 | 0.993614446 | 0.310083544 | 0.597871053 | 0.951942881 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.882008325 | 0.452719145 | 0.94679831 | 0.665554629 | 0.20212766 | 0.993614446 | 0.310083544 | 0.597871053 | 0.951942881 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.898407138 | 0.461985712 | 0.947772151 | 0.619813278 | 0.302684904 | 0.988327654 | 0.406739278 | 0.645506279 | 0.95752723 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.898407138 | 0.461985712 | 0.947772151 | 0.619813278 | 0.302684904 | 0.988327654 | 0.406739278 | 0.645506279 | 0.95752723 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.869074153 | 0.406259941 | 0.937149792 | 0.464784716 | 0.412867275 | 0.970110513 | 0.437290409 | 0.691488894 | 0.963345404 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.869074153 | 0.406259941 | 0.937149792 | 0.464784716 | 0.412867275 | 0.970110513 | 0.437290409 | 0.691488894 | 0.963345404 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.859663146 | 0.43508983 | 0.946468702 | 0.605633803 | 0.272289767 | 0.988853148 | 0.375677092 | 0.630571458 | 0.955780271 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.859663146 | 0.43508983 | 0.946468702 | 0.605633803 | 0.272289767 | 0.988853148 | 0.375677092 | 0.630571458 | 0.955780271 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.901940817 | 0.522138172 | 0.950214245 | 0.615016562 | 0.42325228 | 0.983343419 | 0.501425356 | 0.703297849 | 0.964437989 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.901940817 | 0.522138172 | 0.950214245 | 0.615016562 | 0.42325228 | 0.983343419 | 0.501425356 | 0.703297849 | 0.964437989 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.853262715 | 0.297694822 | 0.913433015 | 0.319597792 | 0.410587639 | 0.945046021 | 0.359423503 | 0.67781683 | 0.962269352 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.853262715 | 0.297694822 | 0.913433015 | 0.319597792 | 0.410587639 | 0.945046021 | 0.359423503 | 0.67781683 | 0.962269352 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.835666065 | 0.396392177 | 0.945884398 | 0.613055182 | 0.230749747 | 0.990843657 | 0.335296283 | 0.610796702 | 0.953463071 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.835666065 | 0.396392177 | 0.945884398 | 0.613055182 | 0.230749747 | 0.990843657 | 0.335296283 | 0.610796702 | 0.953463071 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.873782068 | 0.437792739 | 0.944745753 | 0.557573074 | 0.318895643 | 0.98409185 | 0.405736384 | 0.651493747 | 0.95830232 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.873782068 | 0.437792739 | 0.944745753 | 0.557573074 | 0.318895643 | 0.98409185 | 0.405736384 | 0.651493747 | 0.95830232 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.889444851 | 0.409978864 | 0.942333623 | 0.51856018 | 0.350303951 | 0.979553489 | 0.41814059 | 0.66492872 | 0.959971285 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.889444851 | 0.409978864 | 0.942333623 | 0.51856018 | 0.350303951 | 0.979553489 | 0.41814059 | 0.66492872 | 0.959971285 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.880910334 | 0.399774047 | 0.943322446 | 0.565841979 | 0.1795846 | 0.991337304 | 0.272639877 | 0.585460952 | 0.950544333 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.880910334 | 0.399774047 | 0.943322446 | 0.565841979 | 0.1795846 | 0.991337304 | 0.272639877 | 0.585460952 | 0.950544333 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.898431529 | 0.457686395 | 0.947427561 | 0.663683818 | 0.225430598 | 0.992818243 | 0.336547552 | 0.60912442 | 0.953245165 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.898431529 | 0.457686395 | 0.947427561 | 0.663683818 | 0.225430598 | 0.992818243 | 0.336547552 | 0.60912442 | 0.953245165 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.887430976 | 0.465311238 | 0.943037785 | 0.520940906 | 0.459979737 | 0.973406796 | 0.488566048 | 0.716693266 | 0.966297819 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.887430976 | 0.465311238 | 0.943037785 | 0.520940906 | 0.459979737 | 0.973406796 | 0.488566048 | 0.716693266 | 0.966297819 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.888103214 | 0.433786419 | 0.944940521 | 0.560747664 | 0.319148936 | 0.984282939 | 0.406779661 | 0.651715938 | 0.958324935 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.888103214 | 0.433786419 | 0.944940521 | 0.560747664 | 0.319148936 | 0.984282939 | 0.406779661 | 0.651715938 | 0.958324935 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.894933192 | 0.500618434 | 0.949105564 | 0.618088298 | 0.365248227 | 0.98581165 | 0.459162554 | 0.675529939 | 0.96109481 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.894933192 | 0.500618434 | 0.949105564 | 0.618088298 | 0.365248227 | 0.98581165 | 0.459162554 | 0.675529939 | 0.96109481 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.872380232 | 0.423413462 | 0.941045156 | 0.501958421 | 0.421985816 | 0.973677506 | 0.458511077 | 0.697831661 | 0.964021631 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.872380232 | 0.423413462 | 0.941045156 | 0.501958421 | 0.421985816 | 0.973677506 | 0.458511077 | 0.697831661 | 0.964021631 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.856807117 | 0.402082824 | 0.944296287 | 0.56403118 | 0.256585613 | 0.98753145 | 0.352715877 | 0.622058532 | 0.954811393 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.856807117 | 0.402082824 | 0.944296287 | 0.56403118 | 0.256585613 | 0.98753145 | 0.352715877 | 0.622058532 | 0.954811393 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.860207233 | 0.421622098 | 0.945300093 | 0.577626764 | 0.279888551 | 0.987133348 | 0.37706876 | 0.63351095 | 0.956148875 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.860207233 | 0.421622098 | 0.945300093 | 0.577626764 | 0.279888551 | 0.987133348 | 0.37706876 | 0.63351095 | 0.956148875 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.869195054 | 0.379843415 | 0.933943607 | 0.445623968 | 0.478470111 | 0.962578426 | 0.461463295 | 0.720524269 | 0.967059689 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.869195054 | 0.379843415 | 0.933943607 | 0.445623968 | 0.478470111 | 0.962578426 | 0.461463295 | 0.720524269 | 0.967059689 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.858472136 | 0.403006496 | 0.944940521 | 0.636363636 | 0.161347518 | 0.994203637 | 0.257425743 | 0.577775577 | 0.949638756 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.858472136 | 0.403006496 | 0.944940521 | 0.636363636 | 0.161347518 | 0.994203637 | 0.257425743 | 0.577775577 | 0.949638756 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.817629282 | 0.268150348 | 0.934602823 | 0.394323365 | 0.197061803 | 0.980970732 | 0.262793447 | 0.589016267 | 0.951059855 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.817629282 | 0.268150348 | 0.934602823 | 0.394323365 | 0.197061803 | 0.980970732 | 0.262793447 | 0.589016267 | 0.951059855 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.869459592 | 0.371729443 | 0.932730051 | 0.422438466 | 0.373860182 | 0.967865219 | 0.396667562 | 0.670862701 | 0.960918232 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.869459592 | 0.371729443 | 0.932730051 | 0.422438466 | 0.373860182 | 0.967865219 | 0.396667562 | 0.670862701 | 0.960918232 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.864598298 | 0.364314128 | 0.943741947 | 0.566874567 | 0.207193516 | 0.990047454 | 0.303468744 | 0.598620485 | 0.952069583 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.864598298 | 0.364314128 | 0.943741947 | 0.566874567 | 0.207193516 | 0.990047454 | 0.303468744 | 0.598620485 | 0.952069583 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.814922643 | 0.263313511 | 0.939382135 | 0.460737179 | 0.145643364 | 0.989283098 | 0.221324095 | 0.567463231 | 0.948502244 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.814922643 | 0.263313511 | 0.939382135 | 0.460737179 | 0.145643364 | 0.989283098 | 0.221324095 | 0.567463231 | 0.948502244 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.88346301 | 0.403282895 | 0.932385461 | 0.436416835 | 0.491134752 | 0.960126119 | 0.46216184 | 0.725630435 | 0.967754362 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.88346301 | 0.403282895 | 0.932385461 | 0.436416835 | 0.491134752 | 0.960126119 | 0.46216184 | 0.725630435 | 0.967754362 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.88265838 | 0.436336683 | 0.944985467 | 0.614427861 | 0.18768997 | 0.992595306 | 0.287543655 | 0.590142638 | 0.95106805 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.88265838 | 0.436336683 | 0.944985467 | 0.614427861 | 0.18768997 | 0.992595306 | 0.287543655 | 0.590142638 | 0.95106805 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.833536319 | 0.291400922 | 0.938603062 | 0.445414847 | 0.155015198 | 0.987865856 | 0.229988726 | 0.571440527 | 0.948968978 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.833536319 | 0.291400922 | 0.938603062 | 0.445414847 | 0.155015198 | 0.987865856 | 0.229988726 | 0.571440527 | 0.948968978 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.844115755 | 0.363184478 | 0.939906511 | 0.489171537 | 0.360435664 | 0.976336826 | 0.415050314 | 0.668386245 | 0.960446136 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.844115755 | 0.363184478 | 0.939906511 | 0.489171537 | 0.360435664 | 0.976336826 | 0.415050314 | 0.668386245 | 0.960446136 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.859504321 | 0.388290386 | 0.944670842 | 0.63322884 | 0.153495441 | 0.99441065 | 0.247094801 | 0.573953045 | 0.949201234 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.859504321 | 0.388290386 | 0.944670842 | 0.63322884 | 0.153495441 | 0.99441065 | 0.247094801 | 0.573953045 | 0.949201234 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.871079247 | 0.395738135 | 0.942258712 | 0.51712828 | 0.359422492 | 0.978900602 | 0.424088464 | 0.669161547 | 0.96048561 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.871079247 | 0.395738135 | 0.942258712 | 0.51712828 | 0.359422492 | 0.978900602 | 0.424088464 | 0.669161547 | 0.96048561 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.871626704 | 0.361815298 | 0.935217092 | 0.436486486 | 0.327254306 | 0.973438645 | 0.374059062 | 0.650346475 | 0.958360769 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.871626704 | 0.361815298 | 0.935217092 | 0.436486486 | 0.327254306 | 0.973438645 | 0.374059062 | 0.650346475 | 0.958360769 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.871826739 | 0.370864978 | 0.945060378 | 0.622067767 | 0.181357649 | 0.993073028 | 0.28083938 | 0.587215339 | 0.950727952 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.871826739 | 0.370864978 | 0.945060378 | 0.622067767 | 0.181357649 | 0.993073028 | 0.28083938 | 0.587215339 | 0.950727952 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.879526376 | 0.361128913 | 0.940086297 | 0.486862442 | 0.239361702 | 0.984139622 | 0.320937341 | 0.611750662 | 0.953660983 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.879526376 | 0.361128913 | 0.940086297 | 0.486862442 | 0.239361702 | 0.984139622 | 0.320937341 | 0.611750662 | 0.953660983 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.872167941 | 0.375937381 | 0.936580469 | 0.455648926 | 0.370820669 | 0.972148795 | 0.408881441 | 0.671484732 | 0.960902208 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.872167941 | 0.375937381 | 0.936580469 | 0.455648926 | 0.370820669 | 0.972148795 | 0.408881441 | 0.671484732 | 0.960902208 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.881471349 | 0.418884347 | 0.943202589 | 0.595382746 | 0.124113475 | 0.994697283 | 0.205407671 | 0.559405379 | 0.947544863 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.881471349 | 0.418884347 | 0.943202589 | 0.595382746 | 0.124113475 | 0.994697283 | 0.205407671 | 0.559405379 | 0.947544863 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.888726592 | 0.436167011 | 0.942558356 | 0.523631841 | 0.319908815 | 0.981703239 | 0.397169811 | 0.650806027 | 0.958264681 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.888726592 | 0.436167011 | 0.942558356 | 0.523631841 | 0.319908815 | 0.981703239 | 0.397169811 | 0.650806027 | 0.958264681 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.874393877 | 0.379088213 | 0.940925299 | 0.500840336 | 0.377406282 | 0.97635275 | 0.430449227 | 0.676879516 | 0.961455834 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.874393877 | 0.379088213 | 0.940925299 | 0.500840336 | 0.377406282 | 0.97635275 | 0.430449227 | 0.676879516 | 0.961455834 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.867650405 | 0.339535315 | 0.939681779 | 0.474442988 | 0.183383992 | 0.987228893 | 0.264523201 | 0.585306442 | 0.950567311 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.867650405 | 0.339535315 | 0.939681779 | 0.474442988 | 0.183383992 | 0.987228893 | 0.264523201 | 0.585306442 | 0.950567311 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.866954479 | 0.384702127 | 0.941794265 | 0.514390132 | 0.2852077 | 0.983072709 | 0.366954538 | 0.634140205 | 0.956286692 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.866954479 | 0.384702127 | 0.941794265 | 0.514390132 | 0.2852077 | 0.983072709 | 0.366954538 | 0.634140205 | 0.956286692 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.879798501 | 0.37763719 | 0.933239445 | 0.421701603 | 0.346504559 | 0.970126437 | 0.380422692 | 0.658315498 | 0.959371358 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.879798501 | 0.37763719 | 0.933239445 | 0.421701603 | 0.346504559 | 0.970126437 | 0.380422692 | 0.658315498 | 0.959371358 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.87843386 | 0.372265827 | 0.943592125 | 0.561866126 | 0.210486322 | 0.9896812 | 0.306246545 | 0.600083761 | 0.952242328 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.87843386 | 0.372265827 | 0.943592125 | 0.561866126 | 0.210486322 | 0.9896812 | 0.306246545 | 0.600083761 | 0.952242328 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.886888118 | 0.415730063 | 0.945300093 | 0.591497227 | 0.243161094 | 0.989442339 | 0.344641896 | 0.616301717 | 0.954117593 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.886888118 | 0.415730063 | 0.945300093 | 0.591497227 | 0.243161094 | 0.989442339 | 0.344641896 | 0.616301717 | 0.954117593 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.893166349 | 0.411072936 | 0.938962634 | 0.482421875 | 0.437943262 | 0.970460843 | 0.459107807 | 0.704202053 | 0.964868117 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.893166349 | 0.411072936 | 0.938962634 | 0.482421875 | 0.437943262 | 0.970460843 | 0.459107807 | 0.704202053 | 0.964868117 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.892155788 | 0.433061976 | 0.943786894 | 0.580991736 | 0.178064843 | 0.991926494 | 0.272586274 | 0.584995669 | 0.950485229 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.892155788 | 0.433061976 | 0.943786894 | 0.580991736 | 0.178064843 | 0.991926494 | 0.272586274 | 0.584995669 | 0.950485229 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.880577024 | 0.444000883 | 0.943786894 | 0.545539033 | 0.297365755 | 0.984426256 | 0.384918033 | 0.640896005 | 0.957054835 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.880577024 | 0.444000883 | 0.943786894 | 0.545539033 | 0.297365755 | 0.984426256 | 0.384918033 | 0.640896005 | 0.957054835 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.849920656 | 0.248815896 | 0.79720133 | 0.191148048 | 0.751519757 | 0.800073251 | 0.304776579 | 0.775796504 | 0.980848821 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.849920656 | 0.248815896 | 0.79720133 | 0.191148048 | 0.751519757 | 0.800073251 | 0.304776579 | 0.775796504 | 0.980848821 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.849772435 | 0.248374194 | 0.798534744 | 0.192010894 | 0.75 | 0.801586038 | 0.305746296 | 0.775793019 | 0.980769605 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.849772435 | 0.248374194 | 0.798534744 | 0.192010894 | 0.75 | 0.801586038 | 0.305746296 | 0.775793019 | 0.980769605 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.849930145 | 0.24923149 | 0.797800617 | 0.191442606 | 0.750253293 | 0.800789834 | 0.305046344 | 0.775521563 | 0.980769981 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.849930145 | 0.24923149 | 0.797800617 | 0.191442606 | 0.750253293 | 0.800789834 | 0.305046344 | 0.775521563 | 0.980769981 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.85770983 | 0.247215624 | 0.842027987 | 0.223785595 | 0.676798379 | 0.852415682 | 0.336354481 | 0.76460703 | 0.976717878 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.85770983 | 0.247215624 | 0.842027987 | 0.223785595 | 0.676798379 | 0.852415682 | 0.336354481 | 0.76460703 | 0.976717878 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.857706615 | 0.251747156 | 0.847736194 | 0.229759109 | 0.669199595 | 0.858960476 | 0.342072894 | 0.764080036 | 0.976360707 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.857706615 | 0.251747156 | 0.847736194 | 0.229759109 | 0.669199595 | 0.858960476 | 0.342072894 | 0.764080036 | 0.976360707 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.857585912 | 0.247815781 | 0.844904564 | 0.226838423 | 0.673505572 | 0.855680117 | 0.339374601 | 0.764592845 | 0.976573859 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.857585912 | 0.247815781 | 0.844904564 | 0.226838423 | 0.673505572 | 0.855680117 | 0.339374601 | 0.764592845 | 0.976573859 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.854844154 | 0.257349009 | 0.804977077 | 0.196992984 | 0.746707194 | 0.808640403 | 0.311743245 | 0.777673798 | 0.980687897 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.854844154 | 0.257349009 | 0.804977077 | 0.196992984 | 0.746707194 | 0.808640403 | 0.311743245 | 0.777673798 | 0.980687897 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.854444451 | 0.256883173 | 0.807733797 | 0.198670556 | 0.74189463 | 0.81187299 | 0.313412873 | 0.77688381 | 0.980404977 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.854444451 | 0.256883173 | 0.807733797 | 0.198670556 | 0.74189463 | 0.81187299 | 0.313412873 | 0.77688381 | 0.980404977 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.854892462 | 0.257135343 | 0.805441525 | 0.197239716 | 0.745694022 | 0.809197745 | 0.311963548 | 0.777445884 | 0.980625241 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.854892462 | 0.257135343 | 0.805441525 | 0.197239716 | 0.745694022 | 0.809197745 | 0.311963548 | 0.777445884 | 0.980625241 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.849703628 | 0.247740889 | 0.798070296 | 0.19162568 | 0.75 | 0.801092391 | 0.305257732 | 0.775546196 | 0.980757983 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.849703628 | 0.247740889 | 0.798070296 | 0.19162568 | 0.75 | 0.801092391 | 0.305257732 | 0.775546196 | 0.980757983 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.84970865 | 0.24765696 | 0.797860546 | 0.191492113 | 0.750253293 | 0.80085353 | 0.305109188 | 0.775553412 | 0.980771481 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.84970865 | 0.24765696 | 0.797860546 | 0.191492113 | 0.750253293 | 0.80085353 | 0.305109188 | 0.775553412 | 0.980771481 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.849850335 | 0.248472301 | 0.797515956 | 0.191287512 | 0.750759878 | 0.800455429 | 0.30489122 | 0.775607653 | 0.980800375 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.849850335 | 0.248472301 | 0.797515956 | 0.191287512 | 0.750759878 | 0.800455429 | 0.30489122 | 0.775607653 | 0.980800375 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.857929465 | 0.249162976 | 0.841548557 | 0.223372287 | 0.67781155 | 0.851842415 | 0.336012054 | 0.764826983 | 0.976773911 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.857929465 | 0.249162976 | 0.841548557 | 0.223372287 | 0.67781155 | 0.851842415 | 0.336012054 | 0.764826983 | 0.976773911 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.857834959 | 0.250942806 | 0.845309082 | 0.227595045 | 0.674772036 | 0.856030447 | 0.340382035 | 0.765401242 | 0.976671935 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.857834959 | 0.250942806 | 0.845309082 | 0.227595045 | 0.674772036 | 0.856030447 | 0.340382035 | 0.765401242 | 0.976671935 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.857516046 | 0.246691518 | 0.844035598 | 0.225907703 | 0.674518744 | 0.854692825 | 0.338459583 | 0.764605784 | 0.976618509 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.857516046 | 0.246691518 | 0.844035598 | 0.225907703 | 0.674518744 | 0.854692825 | 0.338459583 | 0.764605784 | 0.976618509 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.854489966 | 0.256734779 | 0.807179456 | 0.198458835 | 0.74366768 | 0.81117233 | 0.313307011 | 0.777420005 | 0.98052048 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.854489966 | 0.256734779 | 0.807179456 | 0.198458835 | 0.74366768 | 0.81117233 | 0.313307011 | 0.777420005 | 0.98052048 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.854533826 | 0.25662041 | 0.807404189 | 0.198497055 | 0.742654509 | 0.811474888 | 0.313264597 | 0.777064698 | 0.98045214 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.854533826 | 0.25662041 | 0.807404189 | 0.198497055 | 0.742654509 | 0.811474888 | 0.313264597 | 0.777064698 | 0.98045214 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.854772985 | 0.256976841 | 0.806205615 | 0.197753414 | 0.744680851 | 0.810073569 | 0.312516609 | 0.77737721 | 0.980570173 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.854772985 | 0.256976841 | 0.806205615 | 0.197753414 | 0.744680851 | 0.810073569 | 0.312516609 | 0.77737721 | 0.980570173 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.84991943 | 0.248703638 | 0.796976598 | 0.191003282 | 0.75177305 | 0.799818466 | 0.304613332 | 0.775795758 | 0.980861992 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.84991943 | 0.248703638 | 0.796976598 | 0.191003282 | 0.75177305 | 0.799818466 | 0.304613332 | 0.775795758 | 0.980861992 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.849716545 | 0.247692869 | 0.79789051 | 0.191516876 | 0.750253293 | 0.800885379 | 0.30514062 | 0.775569336 | 0.980772231 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.849716545 | 0.247692869 | 0.79789051 | 0.191516876 | 0.750253293 | 0.800885379 | 0.30514062 | 0.775569336 | 0.980772231 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.849815177 | 0.248077181 | 0.797216313 | 0.191200155 | 0.75177305 | 0.800073251 | 0.304863643 | 0.77592315 | 0.980867969 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.849815177 | 0.248077181 | 0.797216313 | 0.191200155 | 0.75177305 | 0.800073251 | 0.304863643 | 0.77592315 | 0.980867969 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.857941769 | 0.250197061 | 0.843181614 | 0.225238135 | 0.676798379 | 0.853641836 | 0.337992537 | 0.765220107 | 0.976750542 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.857941769 | 0.250197061 | 0.843181614 | 0.225238135 | 0.676798379 | 0.853641836 | 0.337992537 | 0.765220107 | 0.976750542 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.85766256 | 0.250340066 | 0.846447727 | 0.228475394 | 0.67147923 | 0.857447689 | 0.340942705 | 0.76446346 | 0.976479336 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.85766256 | 0.250340066 | 0.846447727 | 0.228475394 | 0.67147923 | 0.857447689 | 0.340942705 | 0.76446346 | 0.976479336 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.85761897 | 0.248208602 | 0.844619902 | 0.226657588 | 0.674518744 | 0.855313863 | 0.339300503 | 0.764916304 | 0.976635089 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.85761897 | 0.248208602 | 0.844619902 | 0.226657588 | 0.674518744 | 0.855313863 | 0.339300503 | 0.764916304 | 0.976635089 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.854953753 | 0.257643819 | 0.804557576 | 0.196786881 | 0.747720365 | 0.808130832 | 0.31157317 | 0.777925598 | 0.980751763 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.854953753 | 0.257643819 | 0.804557576 | 0.196786881 | 0.747720365 | 0.808130832 | 0.31157317 | 0.777925598 | 0.980751763 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.854623137 | 0.25760176 | 0.806879813 | 0.198231641 | 0.743920973 | 0.810837925 | 0.313046259 | 0.777379449 | 0.980531485 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.854623137 | 0.25760176 | 0.806879813 | 0.198231641 | 0.743920973 | 0.810837925 | 0.313046259 | 0.777379449 | 0.980531485 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.854673875 | 0.257436239 | 0.806954724 | 0.198298562 | 0.743920973 | 0.810917545 | 0.313129698 | 0.777419259 | 0.980533359 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.854673875 | 0.257436239 | 0.806954724 | 0.198298562 | 0.743920973 | 0.810917545 | 0.313129698 | 0.777419259 | 0.980533359 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.839832572 | 0.439407111 | 0.940910317 | 0.500535619 | 0.473404255 | 0.970301602 | 0.486592033 | 0.721852929 | 0.967006285 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.839832572 | 0.439407111 | 0.940910317 | 0.500535619 | 0.473404255 | 0.970301602 | 0.486592033 | 0.721852929 | 0.967006285 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.83798236 | 0.479714768 | 0.951682498 | 0.682483594 | 0.342451874 | 0.989983757 | 0.456063417 | 0.666217816 | 0.959916622 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.83798236 | 0.479714768 | 0.951682498 | 0.682483594 | 0.342451874 | 0.989983757 | 0.456063417 | 0.666217816 | 0.959916622 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.843672454 | 0.398656149 | 0.946468702 | 0.611806798 | 0.259878419 | 0.989633428 | 0.3648 | 0.624755924 | 0.955093823 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.843672454 | 0.398656149 | 0.946468702 | 0.611806798 | 0.259878419 | 0.989633428 | 0.3648 | 0.624755924 | 0.955093823 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.855129073 | 0.370986588 | 0.936475594 | 0.463789683 | 0.473657548 | 0.965572152 | 0.468671679 | 0.71961485 | 0.966865453 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.855129073 | 0.370986588 | 0.936475594 | 0.463789683 | 0.473657548 | 0.965572152 | 0.468671679 | 0.71961485 | 0.966865453 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.838528399 | 0.410144536 | 0.947067989 | 0.612710483 | 0.285714286 | 0.988646135 | 0.389704612 | 0.63718021 | 0.956551884 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.838528399 | 0.410144536 | 0.947067989 | 0.612710483 | 0.285714286 | 0.988646135 | 0.389704612 | 0.63718021 | 0.956551884 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.857840179 | 0.406392956 | 0.94666347 | 0.641812865 | 0.222391084 | 0.992197204 | 0.330323552 | 0.607294144 | 0.953042308 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.857840179 | 0.406392956 | 0.94666347 | 0.641812865 | 0.222391084 | 0.992197204 | 0.330323552 | 0.607294144 | 0.953042308 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.837305109 | 0.415001698 | 0.945135289 | 0.550962224 | 0.391590679 | 0.979935667 | 0.457802784 | 0.685763173 | 0.962433531 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.837305109 | 0.415001698 | 0.945135289 | 0.550962224 | 0.391590679 | 0.979935667 | 0.457802784 | 0.685763173 | 0.962433531 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.844019902 | 0.45362682 | 0.94852126 | 0.716949153 | 0.214285714 | 0.994681359 | 0.329953198 | 0.604483537 | 0.952688894 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.844019902 | 0.45362682 | 0.94852126 | 0.716949153 | 0.214285714 | 0.994681359 | 0.329953198 | 0.604483537 | 0.952688894 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.846118725 | 0.364213918 | 0.943457286 | 0.559670782 | 0.20668693 | 0.989776744 | 0.301886792 | 0.598231837 | 0.952027938 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.846118725 | 0.364213918 | 0.943457286 | 0.559670782 | 0.20668693 | 0.989776744 | 0.301886792 | 0.598231837 | 0.952027938 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.831163085 | 0.388144002 | 0.94245348 | 0.519018841 | 0.369807497 | 0.978454728 | 0.431888774 | 0.674131113 | 0.96108426 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.831163085 | 0.388144002 | 0.94245348 | 0.519018841 | 0.369807497 | 0.978454728 | 0.431888774 | 0.674131113 | 0.96108426 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.842856718 | 0.467698434 | 0.949105564 | 0.720223821 | 0.228216819 | 0.994426574 | 0.346605116 | 0.611321696 | 0.953477365 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.842856718 | 0.467698434 | 0.949105564 | 0.720223821 | 0.228216819 | 0.994426574 | 0.346605116 | 0.611321696 | 0.953477365 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.863323687 | 0.437830199 | 0.947337668 | 0.582918422 | 0.385511651 | 0.982658683 | 0.464095136 | 0.684085167 | 0.96217354 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.863323687 | 0.437830199 | 0.947337668 | 0.582918422 | 0.385511651 | 0.982658683 | 0.464095136 | 0.684085167 | 0.96217354 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.846736931 | 0.302831854 | 0.933239445 | 0.419772584 | 0.33662614 | 0.970747476 | 0.373629463 | 0.653686808 | 0.958807801 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.846736931 | 0.302831854 | 0.933239445 | 0.419772584 | 0.33662614 | 0.970747476 | 0.373629463 | 0.653686808 | 0.958807801 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.831088027 | 0.456126256 | 0.947592365 | 0.753950339 | 0.169199595 | 0.996528552 | 0.276375672 | 0.582864073 | 0.950197388 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.831088027 | 0.456126256 | 0.947592365 | 0.753950339 | 0.169199595 | 0.996528552 | 0.276375672 | 0.582864073 | 0.950197388 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.851067224 | 0.426814381 | 0.947247775 | 0.580172738 | 0.391337386 | 0.982196885 | 0.467402813 | 0.686767136 | 0.962501756 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.851067224 | 0.426814381 | 0.947247775 | 0.580172738 | 0.391337386 | 0.982196885 | 0.467402813 | 0.686767136 | 0.962501756 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.835567348 | 0.377192659 | 0.944835646 | 0.574384787 | 0.260131712 | 0.98788178 | 0.358089261 | 0.624006746 | 0.955032483 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.835567348 | 0.377192659 | 0.944835646 | 0.574384787 | 0.260131712 | 0.98788178 | 0.358089261 | 0.624006746 | 0.955032483 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.835600876 | 0.410991643 | 0.944341234 | 0.657219973 | 0.123353597 | 0.995955285 | 0.207720196 | 0.559654441 | 0.947564578 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.835600876 | 0.410991643 | 0.944341234 | 0.657219973 | 0.123353597 | 0.995955285 | 0.207720196 | 0.559654441 | 0.947564578 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.857353488 | 0.408137848 | 0.943427321 | 0.529655172 | 0.389057751 | 0.978279563 | 0.448598131 | 0.683668657 | 0.962221596 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.857353488 | 0.408137848 | 0.943427321 | 0.529655172 | 0.389057751 | 0.978279563 | 0.448598131 | 0.683668657 | 0.962221596 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.851634793 | 0.441632237 | 0.948161688 | 0.616858238 | 0.326241135 | 0.987260741 | 0.426772697 | 0.656750938 | 0.958860466 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.851634793 | 0.441632237 | 0.948161688 | 0.616858238 | 0.326241135 | 0.987260741 | 0.426772697 | 0.656750938 | 0.958860466 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 0.851653168 | 0.414406783 | 0.947951937 | 0.629366812 | 0.292046606 | 0.989187554 | 0.398961938 | 0.64061708 | 0.956943032 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | macro | 0.851653168 | 0.414406783 | 0.947951937 | 0.629366812 | 0.292046606 | 0.989187554 | 0.398961938 | 0.64061708 | 0.956943032 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 0.87516131 | 0.453857182 | 0.949540047 | 0.641878669 | 0.332320162 | 0.988343578 | 0.437917223 | 0.66033187 | 0.959259374 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | macro | 0.87516131 | 0.453857182 | 0.949540047 | 0.641878669 | 0.332320162 | 0.988343578 | 0.437917223 | 0.66033187 | 0.959259374 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.863590399 | 0.481224333 | 0.950364067 | 0.619316047 | 0.417426545 | 0.983868913 | 0.498713875 | 0.700647729 | 0.964110166 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.863590399 | 0.481224333 | 0.950364067 | 0.619316047 | 0.417426545 | 0.983868913 | 0.498713875 | 0.700647729 | 0.964110166 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 0.875090019 | 0.526114557 | 0.953270608 | 0.720596062 | 0.34295846 | 0.991639861 | 0.464733139 | 0.667299161 | 0.960010483 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | macro | 0.875090019 | 0.526114557 | 0.953270608 | 0.720596062 | 0.34295846 | 0.991639861 | 0.464733139 | 0.667299161 | 0.960010483 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 0.859615473 | 0.473899942 | 0.9510083 | 0.655362053 | 0.362208713 | 0.988025096 | 0.466557912 | 0.675116905 | 0.960999938 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | macro | 0.859615473 | 0.473899942 | 0.9510083 | 0.655362053 | 0.362208713 | 0.988025096 | 0.466557912 | 0.675116905 | 0.960999938 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.864562128 | 0.483002048 | 0.951412819 | 0.62235335 | 0.454154002 | 0.982674607 | 0.525113487 | 0.718414305 | 0.966256948 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.864562128 | 0.483002048 | 0.951412819 | 0.62235335 | 0.454154002 | 0.982674607 | 0.525113487 | 0.718414305 | 0.966256948 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 0.868674523 | 0.475349399 | 0.94852126 | 0.69047619 | 0.235055724 | 0.993375585 | 0.350718065 | 0.614215655 | 0.953824042 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | macro | 0.868674523 | 0.475349399 | 0.94852126 | 0.69047619 | 0.235055724 | 0.993375585 | 0.350718065 | 0.614215655 | 0.953824042 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 0.865209806 | 0.442012297 | 0.948955743 | 0.6141832 | 0.368541033 | 0.985445396 | 0.460661707 | 0.676993215 | 0.96127499 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | macro | 0.865209806 | 0.442012297 | 0.948955743 | 0.6141832 | 0.368541033 | 0.985445396 | 0.460661707 | 0.676993215 | 0.96127499 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | mean | mean | mean | 9 | 18025 | CD | 0.893348327 | 0.590408831 | 0.907135152 | 0.511631037 | 0.598678183 | 0.939214525 | 0.54996913 | 0.768946354 | 0.957459658 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | mean | mean | mean | 9 | 18025 | STTC | 0.809091226 | 0.512871766 | 0.78962552 | 0.524567633 | 0.565080952 | 0.85368733 | 0.543645152 | 0.709384141 | 0.873189704 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 64 | mean | mean | mean | 9 | 18025 | macro | 0.851219777 | 0.551640299 | 0.848380336 | 0.518099335 | 0.581879568 | 0.896450928 | 0.546807141 | 0.739165248 | 0.915324681 | 0.846276977 | 0.856083664 | 0.538452145 | 0.565297894 |
| Chapman-Ningbo | scratch_M4_full | 128 | mean | mean | mean | 9 | 18025 | CD | 0.90649 | 0.609352943 | 0.918384959 | 0.577921598 | 0.543057191 | 0.957418863 | 0.556389528 | 0.750238027 | 0.95275993 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | mean | mean | mean | 9 | 18025 | STTC | 0.824142342 | 0.540220823 | 0.802656804 | 0.55784968 | 0.550445722 | 0.874611777 | 0.552840953 | 0.712528749 | 0.872272395 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 128 | mean | mean | mean | 9 | 18025 | macro | 0.865316171 | 0.574786883 | 0.860520881 | 0.567885639 | 0.546751457 | 0.91601532 | 0.55461524 | 0.731383388 | 0.912516162 | 0.860705938 | 0.869892939 | 0.561470504 | 0.58841226 |
| Chapman-Ningbo | scratch_M4_full | 256 | mean | mean | mean | 9 | 18025 | CD | 0.912521251 | 0.621544404 | 0.925831407 | 0.649763945 | 0.504973171 | 0.969600457 | 0.560455186 | 0.737286814 | 0.949691104 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | mean | mean | mean | 9 | 18025 | STTC | 0.829490611 | 0.5526012 | 0.808882725 | 0.57784684 | 0.52709045 | 0.889277112 | 0.549280878 | 0.708183781 | 0.868577821 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | scratch_M4_full | 256 | mean | mean | mean | 9 | 18025 | macro | 0.871005931 | 0.587072802 | 0.867357066 | 0.613805393 | 0.51603181 | 0.929438785 | 0.554868032 | 0.722735298 | 0.909134462 | 0.866463876 | 0.875454574 | 0.573707387 | 0.600849336 |
| Chapman-Ningbo | pretrained_M4_full | 64 | mean | mean | mean | 9 | 18025 | CD | 0.873605832 | 0.570318684 | 0.904213284 | 0.499550277 | 0.592985211 | 0.936580851 | 0.53932588 | 0.764783031 | 0.956803701 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | mean | mean | mean | 9 | 18025 | STTC | 0.803205597 | 0.509604534 | 0.7889043 | 0.524263371 | 0.554889056 | 0.855668061 | 0.538560919 | 0.705278558 | 0.870818893 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 64 | mean | mean | mean | 9 | 18025 | macro | 0.838405715 | 0.539961609 | 0.846558792 | 0.511906824 | 0.573937133 | 0.896124456 | 0.538943399 | 0.735030795 | 0.913811297 | 0.832874244 | 0.84397097 | 0.526652288 | 0.553744667 |
| Chapman-Ningbo | pretrained_M4_full | 128 | mean | mean | mean | 9 | 18025 | CD | 0.892845266 | 0.59045394 | 0.917713053 | 0.573915867 | 0.543973302 | 0.956581804 | 0.554959594 | 0.750277553 | 0.952818503 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | mean | mean | mean | 9 | 18025 | STTC | 0.820196153 | 0.539787677 | 0.802028047 | 0.555820586 | 0.551028909 | 0.873637257 | 0.551887577 | 0.712333083 | 0.872390462 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 128 | mean | mean | mean | 9 | 18025 | macro | 0.856520709 | 0.565120809 | 0.85987055 | 0.564868226 | 0.547501106 | 0.91510953 | 0.553423585 | 0.731305318 | 0.912604483 | 0.851488969 | 0.861528118 | 0.551721944 | 0.578879018 |
| Chapman-Ningbo | pretrained_M4_full | 256 | mean | mean | mean | 9 | 18025 | CD | 0.902819366 | 0.609763371 | 0.926281399 | 0.646396984 | 0.502944641 | 0.970308215 | 0.561652714 | 0.736626428 | 0.949477638 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | mean | mean | mean | 9 | 18025 | STTC | 0.831797561 | 0.560523203 | 0.809517645 | 0.579242343 | 0.535838263 | 0.887597452 | 0.553606248 | 0.711717857 | 0.870657004 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_full | 256 | mean | mean | mean | 9 | 18025 | macro | 0.867308464 | 0.585143287 | 0.867899522 | 0.612819664 | 0.519391452 | 0.928952833 | 0.557629481 | 0.724172143 | 0.910067321 | 0.862482259 | 0.872089164 | 0.57148432 | 0.598943061 |
| Chapman-Ningbo | pretrained_M4_head | 64 | mean | mean | mean | 9 | 18025 | CD | 0.891337788 | 0.600908672 | 0.883858838 | 0.425348171 | 0.658814291 | 0.907263361 | 0.516676965 | 0.783038826 | 0.962374097 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | mean | mean | mean | 9 | 18025 | STTC | 0.747464919 | 0.446255927 | 0.775688088 | 0.489022333 | 0.357244022 | 0.895068771 | 0.408827647 | 0.626156397 | 0.830534149 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 64 | mean | mean | mean | 9 | 18025 | macro | 0.819401354 | 0.5235823 | 0.829773463 | 0.457185252 | 0.508029157 | 0.901166066 | 0.462752306 | 0.704597611 | 0.896454123 | 0.813848223 | 0.824977772 | 0.50993527 | 0.537353288 |
| Chapman-Ningbo | pretrained_M4_head | 128 | mean | mean | mean | 9 | 18025 | CD | 0.89309881 | 0.6020501 | 0.888586839 | 0.438456991 | 0.647820966 | 0.913626372 | 0.522783845 | 0.780723669 | 0.961464356 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | mean | mean | mean | 9 | 18025 | STTC | 0.750623294 | 0.447411493 | 0.777087379 | 0.493339194 | 0.347329834 | 0.89969576 | 0.403508331 | 0.623512797 | 0.829066503 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 128 | mean | mean | mean | 9 | 18025 | macro | 0.821861052 | 0.524730797 | 0.832837109 | 0.465898092 | 0.4975754 | 0.906661066 | 0.463146088 | 0.702118233 | 0.895265429 | 0.816361679 | 0.827319879 | 0.511181001 | 0.538399121 |
| Chapman-Ningbo | pretrained_M4_head | 256 | mean | mean | mean | 9 | 18025 | CD | 0.893518313 | 0.601721682 | 0.89020188 | 0.443323298 | 0.641342756 | 0.916083107 | 0.523985923 | 0.778712932 | 0.960885202 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | mean | mean | mean | 9 | 18025 | STTC | 0.751578673 | 0.44794723 | 0.777580521 | 0.494524457 | 0.342553251 | 0.901692337 | 0.400340739 | 0.622122794 | 0.82836134 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_head | 256 | mean | mean | mean | 9 | 18025 | macro | 0.822548493 | 0.524834456 | 0.8338912 | 0.468923877 | 0.491948003 | 0.908887722 | 0.462163331 | 0.700417863 | 0.894623271 | 0.817079023 | 0.827967699 | 0.511443606 | 0.538457418 |
| Chapman-Ningbo | pretrained_flat_full | 64 | mean | mean | mean | 9 | 18025 | CD | 0.872522417 | 0.598330481 | 0.908306365 | 0.516512495 | 0.605745321 | 0.939772565 | 0.55525054 | 0.772758943 | 0.958234966 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | mean | mean | mean | 9 | 18025 | STTC | 0.800116244 | 0.506599952 | 0.79167206 | 0.529737942 | 0.544197284 | 0.862275781 | 0.535708492 | 0.703236533 | 0.869273478 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 64 | mean | mean | mean | 9 | 18025 | macro | 0.836319331 | 0.552465217 | 0.849989213 | 0.523125218 | 0.574971303 | 0.901024173 | 0.545479516 | 0.737997738 | 0.913754222 | 0.830539844 | 0.841963212 | 0.539580807 | 0.565839692 |
| Chapman-Ningbo | pretrained_flat_full | 128 | mean | mean | mean | 9 | 18025 | CD | 0.895023945 | 0.624644189 | 0.918939744 | 0.571305688 | 0.576037168 | 0.954601444 | 0.572404648 | 0.765319306 | 0.955874766 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | mean | mean | mean | 9 | 18025 | STTC | 0.819946282 | 0.539369303 | 0.800604099 | 0.550289719 | 0.571218307 | 0.866047094 | 0.558460285 | 0.7186327 | 0.876654211 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 128 | mean | mean | mean | 9 | 18025 | macro | 0.857485113 | 0.582006746 | 0.859771922 | 0.560797703 | 0.573627737 | 0.910324269 | 0.565432467 | 0.741976003 | 0.916264489 | 0.852354382 | 0.862507896 | 0.569337449 | 0.595004694 |
| Chapman-Ningbo | pretrained_flat_full | 256 | mean | mean | mean | 9 | 18025 | CD | 0.910754382 | 0.645850845 | 0.93046078 | 0.682171788 | 0.517995027 | 0.973357016 | 0.583252757 | 0.745676021 | 0.951085494 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | mean | mean | mean | 9 | 18025 | STTC | 0.827046427 | 0.551317373 | 0.809782709 | 0.583637451 | 0.507178761 | 0.896114597 | 0.540821856 | 0.701646679 | 0.86464221 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_flat_full | 256 | mean | mean | mean | 9 | 18025 | macro | 0.868900405 | 0.598584109 | 0.870121744 | 0.632904619 | 0.512586894 | 0.934735807 | 0.562037306 | 0.72366135 | 0.907863852 | 0.864153765 | 0.873587204 | 0.585478188 | 0.611839121 |
| CODE-15% | scratch_M4_full | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 0.855497505 | 0.397515403 | 0.937377854 | 0.492193692 | 0.354666216 | 0.974011911 | 0.386851645 | 0.664339064 | 0.960198826 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 64 | mean | mean | mean | 9 | 66746 | macro | 0.855497505 | 0.397515403 | 0.937377854 | 0.492193692 | 0.354666216 | 0.974011911 | 0.386851645 | 0.664339064 | 0.960198826 | 0.849039225 | 0.861657532 | 0.380231858 | 0.4154722 |
| CODE-15% | scratch_M4_full | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 0.872920158 | 0.421418916 | 0.941251577 | 0.548841762 | 0.328942925 | 0.979746347 | 0.39551368 | 0.654344636 | 0.958776674 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 128 | mean | mean | mean | 9 | 66746 | macro | 0.872920158 | 0.421418916 | 0.941251577 | 0.548841762 | 0.328942925 | 0.979746347 | 0.39551368 | 0.654344636 | 0.958776674 | 0.866969816 | 0.878574068 | 0.404133716 | 0.439016862 |
| CODE-15% | scratch_M4_full | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 0.880960964 | 0.434919309 | 0.944534337 | 0.565719912 | 0.317572892 | 0.983950303 | 0.396681333 | 0.650761597 | 0.958273361 | N/A | N/A | N/A | N/A |
| CODE-15% | scratch_M4_full | 256 | mean | mean | mean | 9 | 66746 | macro | 0.880960964 | 0.434919309 | 0.944534337 | 0.565719912 | 0.317572892 | 0.983950303 | 0.396681333 | 0.650761597 | 0.958273361 | 0.875240878 | 0.886406106 | 0.417611793 | 0.453045915 |
| CODE-15% | pretrained_M4_full | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 0.854881635 | 0.353486427 | 0.938368342 | 0.491402303 | 0.266379601 | 0.980615094 | 0.320315234 | 0.623497348 | 0.955226639 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 64 | mean | mean | mean | 9 | 66746 | macro | 0.854881635 | 0.353486427 | 0.938368342 | 0.491402303 | 0.266379601 | 0.980615094 | 0.320315234 | 0.623497348 | 0.955226639 | 0.848757353 | 0.860755075 | 0.337355002 | 0.370298546 |
| CODE-15% | pretrained_M4_full | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 0.871116114 | 0.385778992 | 0.941060138 | 0.528845429 | 0.270685579 | 0.98320541 | 0.341503143 | 0.626945495 | 0.955510493 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 128 | mean | mean | mean | 9 | 66746 | macro | 0.871116114 | 0.385778992 | 0.941060138 | 0.528845429 | 0.270685579 | 0.98320541 | 0.341503143 | 0.626945495 | 0.955510493 | 0.865051154 | 0.876822246 | 0.36895829 | 0.403471534 |
| CODE-15% | pretrained_M4_full | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 0.880002044 | 0.395232726 | 0.941229936 | 0.519299006 | 0.284391534 | 0.982524213 | 0.356650024 | 0.633457874 | 0.956272144 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_full | 256 | mean | mean | mean | 9 | 66746 | macro | 0.880002044 | 0.395232726 | 0.941229936 | 0.519299006 | 0.284391534 | 0.982524213 | 0.356650024 | 0.633457874 | 0.956272144 | 0.874310529 | 0.885362619 | 0.378582276 | 0.412920742 |
| CODE-15% | pretrained_M4_head | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 0.854089629 | 0.25161863 | 0.816261982 | 0.205320881 | 0.722841382 | 0.822135171 | 0.318943429 | 0.772488277 | 0.979306552 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 64 | mean | mean | mean | 9 | 66746 | macro | 0.854089629 | 0.25161863 | 0.816261982 | 0.205320881 | 0.722841382 | 0.822135171 | 0.318943429 | 0.772488277 | 0.979306552 | 0.847779149 | 0.860118043 | 0.239512543 | 0.264141759 |
| CODE-15% | pretrained_M4_head | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 0.854037762 | 0.251222164 | 0.816125477 | 0.20510996 | 0.723235393 | 0.821965314 | 0.318800003 | 0.772600354 | 0.979326332 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 128 | mean | mean | mean | 9 | 66746 | macro | 0.854037762 | 0.251222164 | 0.816125477 | 0.20510996 | 0.723235393 | 0.821965314 | 0.318800003 | 0.772600354 | 0.979326332 | 0.847731233 | 0.860066737 | 0.239114191 | 0.263767004 |
| CODE-15% | pretrained_M4_head | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 0.854102802 | 0.251766804 | 0.816080531 | 0.205267613 | 0.723573117 | 0.82189631 | 0.31895583 | 0.772734713 | 0.979353752 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_head | 256 | mean | mean | mean | 9 | 66746 | macro | 0.854102802 | 0.251766804 | 0.816080531 | 0.205267613 | 0.723573117 | 0.82189631 | 0.31895583 | 0.772734713 | 0.979353752 | 0.847789637 | 0.86013609 | 0.239615924 | 0.264329267 |
| CODE-15% | pretrained_flat_full | 64 | mean | mean | mean | 9 | 66746 | CD_strict | 0.844492086 | 0.415349394 | 0.945153601 | 0.593413467 | 0.318895643 | 0.984525339 | 0.398422007 | 0.651710491 | 0.958402971 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 64 | mean | mean | mean | 9 | 66746 | macro | 0.844492086 | 0.415349394 | 0.945153601 | 0.593413467 | 0.318895643 | 0.984525339 | 0.398422007 | 0.651710491 | 0.958402971 | 0.836855634 | 0.8518627 | 0.397268879 | 0.4342036 |
| CODE-15% | pretrained_flat_full | 128 | mean | mean | mean | 9 | 66746 | CD_strict | 0.843861932 | 0.408418586 | 0.944397833 | 0.593035186 | 0.294804683 | 0.985236614 | 0.37493384 | 0.640020649 | 0.957006752 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 128 | mean | mean | mean | 9 | 66746 | macro | 0.843861932 | 0.408418586 | 0.944397833 | 0.593035186 | 0.294804683 | 0.985236614 | 0.37493384 | 0.640020649 | 0.957006752 | 0.836298706 | 0.851221066 | 0.390504945 | 0.426640158 |
| CODE-15% | pretrained_flat_full | 256 | mean | mean | mean | 9 | 66746 | CD_strict | 0.86391018 | 0.465722086 | 0.949909608 | 0.645598958 | 0.347883598 | 0.987757926 | 0.447794449 | 0.667820762 | 0.960171049 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_flat_full | 256 | mean | mean | mean | 9 | 66746 | macro | 0.86391018 | 0.465722086 | 0.949909608 | 0.645598958 | 0.347883598 | 0.987757926 | 0.447794449 | 0.667820762 | 0.960171049 | 0.856781219 | 0.870823451 | 0.446793963 | 0.484874584 |



## Experiment 4b — Table 7: validation, descriptive



Parts are non-additive and non-causal. Strict-code shares use the same-subset CD denominator; broad subtype equivalence is not assumed. See LABEL_SIGNAL_DECOMPOSITION.md for unsupported strata, age/sex reweighting and exact denominators.



| family | domain | metric | role | fits | aggregation | gap | strict_CD_gap | broad_CD_gap_same_subset | strict_CD_share | strict_source_observed | strict_target_observed | label_case_mix_gap | label_case_mix_share | case_mix_ESS | unsupported_target_share | demographic_gap | demographic_share | source_matched_metric | target_matched_metric | source_drop_share | target_recovery_share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| scratch | CPSC | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.158344542 | 0.298405703 | 0.559756273 | 0.46781045 | 2146 | 3113 | 0.243285734 | -0.540442029 | 1838.31543 | 0 | 0.197261115 | -0.247048758 | 0.648545383 | 0.562341532 | 0.345328871 | 0.118465459 |
| scratch | CPSC | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.128504214 | 0.113860685 | 0.13762734 | 0.17786413 | 2146 | 3113 | 0.132141322 | -0.0282090744 | 1838.31543 | 0 | 0.112746322 | 0.12282915 | 0.878812058 | 0.776802744 | 0.18733122 | 0.0188430611 |
| scratch | Georgia | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0594980537 | 0.323400536 | 0.332931405 | 0.0287986491 | 2146 | 5713 | 0.15885232 | -1.70249971 | 1404.88491 | 0 | 0.148370807 | -1.52006627 | 0.661844968 | 0.656727949 | 0.691561741 | 0.215167604 |
| scratch | Georgia | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0841917748 | 0.100547398 | 0.0636779947 | -0.592218928 | 2146 | 5713 | 0.0741405412 | 0.122402502 | 1404.88491 | 0 | 0.0708667854 | 0.161748997 | 0.893995984 | 0.817452653 | 0.1033067 | -0.0207191259 |
| scratch | Chapman-Ningbo | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.176612215 | 0.0276007814 | 0.308360384 | 0.912853692 | 2146 | 26433 | 0.132952847 | 0.247077749 | 1925.59897 | 0 | 0.118454069 | 0.329200706 | 0.629096157 | 0.524266956 | 0.41289886 | -0.00720021945 |
| scratch | Chapman-Ningbo | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0723780963 | -0.00368371883 | 0.0480682341 | 1.0760445 | 2146 | 26433 | 0.0676600363 | 0.0657987723 | 1925.59897 | 0 | 0.0653562383 | 0.0978384863 | 0.870812722 | 0.824806838 | 0.438019149 | -0.0806533531 |
| scratch | CODE-15% | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.50084399 | 0.228899928 | 0.50084399 | 0.552324519 | 2146 | 33327 | 0.30893361 | 0.38899295 | 1869.02495 | 0 | 0.291504819 | 0.422314138 | 0.735710493 | 0.392899085 | 0.205875979 | 0.0974176552 |
| scratch | CODE-15% | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0651699284 | 0.0374608259 | 0.0651699284 | 0.418688905 | 2146 | 33327 | 0.0651699284 | 1.80901907e-14 | 1869.02495 | 0 | 0.0643213113 | 0.0120581049 | 0.886735863 | 0.899810851 | 0.66923105 | 0.529261732 |
| P-patient | CPSC | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.134795584 | 0.238147295 | 0.527321191 | 0.548183732 | 2146 | 3113 | 0.216098424 | -0.614042117 | 1838.31543 | 0 | 0.172693321 | -0.291197315 | 0.656095338 | 0.55723097 | 0.340624375 | -0.0725423985 |
| P-patient | CPSC | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.119390448 | 0.0930806228 | 0.111650378 | 0.165005461 | 2146 | 3113 | 0.122289909 | -0.0289954974 | 1838.31543 | 0 | 0.103474861 | 0.126654813 | 0.88058792 | 0.767245719 | 0.16083002 | -0.106005922 |
| P-patient | Georgia | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0503333257 | 0.284389406 | 0.300915235 | 0.0541701466 | 2146 | 5713 | 0.151345296 | -2.08246173 | 1404.88491 | 0 | 0.142980925 | -1.91117417 | 0.661873031 | 0.661168777 | 0.807994541 | 0.185889275 |
| P-patient | Georgia | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0887595038 | 0.0978822237 | 0.0606680963 | -0.619270664 | 2146 | 5713 | 0.0781421945 | 0.120253166 | 1404.88491 | 0 | 0.076869565 | 0.134952293 | 0.892041544 | 0.810334124 | 0.080543884 | -0.00151217388 |
| P-patient | Chapman-Ningbo | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.183344524 | 0.0235658767 | 0.32346698 | 0.927582327 | 2146 | 26433 | 0.142942488 | 0.223102801 | 1925.59897 | 0 | 0.130167207 | 0.293993114 | 0.642964407 | 0.517143165 | 0.321663888 | -0.00655106679 |
| P-patient | Chapman-Ningbo | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0810207159 | 0.00417312965 | 0.0574408609 | 0.928157716 | 2146 | 26433 | 0.0759401484 | 0.0626015224 | 1925.59897 | 0 | 0.0747194197 | 0.0777098088 | 0.871938326 | 0.817847316 | 0.336700819 | -0.00447442896 |
| P-patient | CODE-15% | AP | validation, descriptive; not test | 3 | mean over fixed source fits | 0.574348542 | 0.274856201 | 0.574348542 | 0.521296594 | 2146 | 33327 | 0.387413222 | 0.325455417 | 1869.02495 | 0 | 0.380253359 | 0.337950119 | 0.748785907 | 0.418767945 | 0.16468668 | 0.260571043 |
| P-patient | CODE-15% | AUROC | validation, descriptive; not test | 3 | mean over fixed source fits | 0.0776612926 | 0.0559708105 | 0.0776612926 | 0.279102715 | 2146 | 33327 | 0.0776612926 | 1.62370637e-14 | 1869.02495 | 0 | 0.0768580223 | 0.0108208416 | 0.877412112 | 0.90189398 | 0.685628048 | 0.630382006 |



## Registered contrasts and verdicts



| contrast_id | analysis_role | dataset | metric | budget | episodes | draw_seed | left | right | difference | CI95_low | CI95_high | Bonferroni_low | Bonferroni_high | valid_bootstrap | verdict | interpretation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | primary | CODE-15% | AP | 128 | 9 | all registered | pretrained_M4_full | scratch_M4_full | -0.0356399235 | -0.0429724019 | -0.0280266905 | -0.0460272397 | -0.025091279 | 10000 | FAMILY_WISE_NEGATIVE_CONTRAST | The contrast is negative under the Bonferroni interval. |
| P2 | primary | CODE-15% | AP | 128 | 9 | all registered | pretrained_M4_head | pretrained_M4_full | -0.134556828 | -0.145819975 | -0.123458454 | -0.149559206 | -0.119525336 | 10000 | FAMILY_WISE_NEGATIVE_CONTRAST | The contrast is negative under the Bonferroni interval. |
| P3 | primary | CODE-15% | AP | 128 | 9 | all registered | pretrained_M4_full | pretrained_flat_full | -0.0226395941 | -0.0342712342 | -0.0108538194 | -0.0378562184 | -0.00654278723 | 10000 | FAMILY_WISE_NEGATIVE_CONTRAST | The contrast is negative under the Bonferroni interval. |
| P4 | primary | Chapman-Ningbo | AP | 128 | 9 | all registered | pretrained_M4_full | scratch_M4_full | -0.00966607448 | -0.0147843671 | -0.00455645995 | -0.0167448819 | -0.00276924122 | 10000 | FAMILY_WISE_NEGATIVE_CONTRAST | The contrast is negative under the Bonferroni interval. |
| P5 | primary | Chapman-Ningbo | AP | 128 | 9 | all registered | pretrained_M4_head | pretrained_M4_full | -0.040390012 | -0.0459014147 | -0.0350362193 | -0.0480014791 | -0.0330657205 | 10000 | FAMILY_WISE_NEGATIVE_CONTRAST | The contrast is negative under the Bonferroni interval. |
| P6 | primary | Chapman-Ningbo | AP | 128 | 9 | all registered | pretrained_M4_full | pretrained_flat_full | -0.0168859377 | -0.0242079901 | -0.00968172858 | -0.0267651306 | -0.00720107924 | 10000 | FAMILY_WISE_NEGATIVE_CONTRAST | The contrast is negative under the Bonferroni interval. |
| P7 | primary | PTB-XL | AUROC | N/A | 3 | all registered | pretrained_M4 | scratch_M4 | 0.00195989746 | -0.000306799538 | 0.00417225318 | -0.00112126165 | 0.00498097933 | 10000 | POSITIVE_SUPPORT_NOT_ESTABLISHED | Positive support was not established under the registered family-wise rule. |
| S1 | secondary, descriptive | CODE-15% | AP | 128 | 3 | 16101 | pretrained_M4_oracle_A | pretrained_M4_full | -0.0401898224 | -0.0501082063 | -0.0305319309 | N/A | N/A | 10000 | DESCRIPTIVE_ONLY | Secondary, descriptive; no confirmatory claim. |
| S2 | secondary, descriptive | Chapman-Ningbo | AP | 128 | 3 | 16101 | pretrained_M4_oracle_A | pretrained_M4_full | 0.00129495069 | -0.000634473703 | 0.00322408218 | N/A | N/A | 10000 | DESCRIPTIVE_ONLY | Secondary, descriptive; no confirmatory claim. |



- **P1 (primary):** The contrast is negative under the Bonferroni interval.

- **P2 (primary):** The contrast is negative under the Bonferroni interval.

- **P3 (primary):** The contrast is negative under the Bonferroni interval.

- **P4 (primary):** The contrast is negative under the Bonferroni interval.

- **P5 (primary):** The contrast is negative under the Bonferroni interval.

- **P6 (primary):** The contrast is negative under the Bonferroni interval.

- **P7 (primary):** Positive support was not established under the registered family-wise rule.

- **S1 (secondary, descriptive):** Secondary, descriptive; no confirmatory claim.

- **S2 (secondary, descriptive):** Secondary, descriptive; no confirmatory claim.



## Appendices — individual episodes and secondary masks



### Transfer count rows



| dataset | model | budget | source_seed | draw_seed | aggregation | fits | physical_N | label | TP | TN | FP | FN | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 932 | 15655 | 672 | 766 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 2276 | 11862 | 2162 | 1725 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 1013 | 15272 | 1055 | 685 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 2089 | 12103 | 1921 | 1912 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 1059 | 15392 | 935 | 639 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2157 | 11954 | 2070 | 1844 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 996 | 15438 | 889 | 702 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2282 | 11602 | 2422 | 1719 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 971 | 15119 | 1208 | 727 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2590 | 11937 | 2087 | 1411 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 1024 | 15474 | 853 | 674 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 2309 | 12184 | 1840 | 1692 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 1057 | 15378 | 949 | 641 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2280 | 11887 | 2137 | 1721 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 1045 | 14839 | 1488 | 653 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 2134 | 12092 | 1932 | 1867 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 1052 | 15444 | 883 | 646 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 2231 | 12128 | 1896 | 1770 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 932 | 15669 | 658 | 766 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 2232 | 12108 | 1916 | 1769 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 962 | 15521 | 806 | 736 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 2204 | 11973 | 2051 | 1797 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 850 | 15820 | 507 | 848 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2048 | 12414 | 1610 | 1953 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 991 | 15454 | 873 | 707 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2432 | 11933 | 2091 | 1569 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 931 | 15434 | 893 | 767 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2246 | 12516 | 1508 | 1755 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 780 | 15925 | 402 | 918 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 2164 | 12507 | 1517 | 1837 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 1018 | 15475 | 852 | 680 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2299 | 12062 | 1962 | 1702 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 950 | 15525 | 802 | 748 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1885 | 12658 | 1366 | 2116 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 885 | 15863 | 464 | 813 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 2311 | 12219 | 1805 | 1690 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 910 | 15776 | 551 | 788 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 1945 | 12629 | 1395 | 2056 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 831 | 15895 | 432 | 867 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 2285 | 12155 | 1869 | 1716 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 720 | 16054 | 273 | 978 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 1916 | 12576 | 1448 | 2085 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 970 | 15562 | 765 | 728 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2276 | 12467 | 1557 | 1725 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 876 | 15811 | 516 | 822 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2050 | 12721 | 1303 | 1951 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 706 | 16067 | 260 | 992 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 1909 | 12828 | 1196 | 2092 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 1057 | 15453 | 874 | 641 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2361 | 12232 | 1792 | 1640 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 903 | 15770 | 557 | 795 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 2404 | 12028 | 1996 | 1597 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 744 | 16088 | 239 | 954 | 18025 |
| Chapman-Ningbo | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 1834 | 12605 | 1419 | 2167 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1047 | 15243 | 1084 | 651 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 2131 | 12164 | 1860 | 1870 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 1025 | 15109 | 1218 | 673 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 2250 | 11967 | 2057 | 1751 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 1068 | 15248 | 1079 | 630 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2285 | 12297 | 1727 | 1716 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 857 | 15657 | 670 | 841 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2234 | 11839 | 2185 | 1767 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 1014 | 14944 | 1383 | 684 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2307 | 11843 | 2181 | 1694 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 1046 | 15405 | 922 | 652 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 2286 | 11902 | 2122 | 1715 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 922 | 15635 | 692 | 776 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2294 | 11576 | 2448 | 1707 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 1047 | 15014 | 1313 | 651 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1996 | 12182 | 1842 | 2005 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 1036 | 15369 | 958 | 662 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 2198 | 12229 | 1795 | 1803 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1052 | 15275 | 1052 | 646 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 2293 | 12322 | 1702 | 1708 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 1016 | 15323 | 1004 | 682 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 2064 | 12430 | 1594 | 1937 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 843 | 15732 | 595 | 855 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2180 | 12435 | 1589 | 1821 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 959 | 15628 | 699 | 739 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2470 | 11818 | 2206 | 1531 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 913 | 15539 | 788 | 785 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2200 | 12160 | 1864 | 1801 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 852 | 15881 | 446 | 846 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 2315 | 12157 | 1867 | 1686 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 956 | 15628 | 699 | 742 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2393 | 11887 | 2137 | 1608 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 855 | 15686 | 641 | 843 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1822 | 12577 | 1447 | 2179 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 867 | 15871 | 456 | 831 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 2105 | 12481 | 1543 | 1896 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 988 | 15589 | 738 | 710 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 2104 | 12644 | 1380 | 1897 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 819 | 15799 | 528 | 879 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 1898 | 12788 | 1236 | 2103 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 792 | 15958 | 369 | 906 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2169 | 12539 | 1485 | 1832 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 914 | 15712 | 615 | 784 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2379 | 12187 | 1837 | 1622 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 885 | 15874 | 453 | 813 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2185 | 12326 | 1698 | 1816 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 760 | 16048 | 279 | 938 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 1913 | 12622 | 1402 | 2088 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 974 | 15660 | 667 | 724 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2586 | 11845 | 2179 | 1415 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 748 | 15934 | 393 | 950 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 2319 | 12195 | 1829 | 1682 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 806 | 16006 | 321 | 892 | 18025 |
| Chapman-Ningbo | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 1742 | 12883 | 1141 | 2259 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1109 | 14872 | 1455 | 589 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 1691 | 12363 | 1661 | 2310 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 1126 | 14753 | 1574 | 572 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 1751 | 12236 | 1788 | 2250 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 1110 | 14873 | 1454 | 588 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 1666 | 12397 | 1627 | 2335 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 1084 | 14928 | 1399 | 614 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 976 | 12888 | 1136 | 3025 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 1090 | 14876 | 1451 | 608 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 978 | 12866 | 1158 | 3023 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 1096 | 14795 | 1532 | 602 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 963 | 12886 | 1138 | 3038 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 1117 | 14887 | 1440 | 581 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 1584 | 12495 | 1529 | 2417 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 1179 | 14593 | 1734 | 519 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1733 | 12261 | 1763 | 2268 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 1157 | 14739 | 1588 | 541 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 1522 | 12580 | 1444 | 2479 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1094 | 14918 | 1409 | 604 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 1607 | 12474 | 1550 | 2394 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 1107 | 14885 | 1442 | 591 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 1739 | 12268 | 1756 | 2262 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 1088 | 14927 | 1400 | 610 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 1591 | 12508 | 1516 | 2410 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 1082 | 14936 | 1391 | 616 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 974 | 12874 | 1150 | 3027 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 1063 | 15043 | 1284 | 635 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 971 | 12888 | 1136 | 3030 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 1071 | 15013 | 1314 | 627 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 880 | 13037 | 987 | 3121 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 1128 | 14836 | 1491 | 570 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 1617 | 12444 | 1580 | 2384 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 1137 | 14846 | 1481 | 561 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1654 | 12389 | 1635 | 2347 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 1130 | 14847 | 1480 | 568 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 1474 | 12674 | 1350 | 2527 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1096 | 14905 | 1422 | 602 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 1654 | 12412 | 1612 | 2347 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 1087 | 14948 | 1379 | 611 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 1674 | 12390 | 1634 | 2327 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 1078 | 14963 | 1364 | 620 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 1530 | 12591 | 1433 | 2471 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 1078 | 14939 | 1388 | 620 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 964 | 12897 | 1127 | 3037 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 1049 | 15125 | 1202 | 649 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 935 | 12941 | 1083 | 3066 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 1056 | 15089 | 1238 | 642 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 839 | 13070 | 954 | 3162 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 1128 | 14841 | 1486 | 570 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 1645 | 12410 | 1614 | 2356 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 1117 | 14893 | 1434 | 581 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1628 | 12421 | 1603 | 2373 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 1112 | 14909 | 1418 | 586 | 18025 |
| Chapman-Ningbo | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 1466 | 12676 | 1348 | 2535 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1051 | 15417 | 910 | 647 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 1971 | 12126 | 1898 | 2030 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | CD | 964 | 15409 | 918 | 734 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 2484 | 11659 | 2365 | 1517 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | CD | 1115 | 15169 | 1158 | 583 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2263 | 12165 | 1859 | 1738 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | CD | 977 | 15674 | 653 | 721 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2114 | 12235 | 1789 | 1887 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | CD | 967 | 15198 | 1129 | 731 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2349 | 12053 | 1971 | 1652 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | CD | 1142 | 15017 | 1310 | 556 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 2401 | 11923 | 2101 | 1600 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | CD | 964 | 15646 | 681 | 734 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 1887 | 12216 | 1808 | 2114 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | CD | 1027 | 15223 | 1104 | 671 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1848 | 12341 | 1683 | 2153 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | CD | 1050 | 15340 | 987 | 648 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 2279 | 12115 | 1909 | 1722 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1086 | 15380 | 947 | 612 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 2059 | 12268 | 1756 | 1942 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | CD | 992 | 15543 | 784 | 706 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 2233 | 12417 | 1607 | 1768 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | CD | 952 | 15718 | 609 | 746 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2315 | 12173 | 1851 | 1686 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 1013 | 15501 | 826 | 685 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2546 | 11904 | 2120 | 1455 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | CD | 960 | 15509 | 818 | 738 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2247 | 12371 | 1653 | 1754 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | CD | 988 | 15635 | 692 | 710 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 2533 | 11891 | 2133 | 1468 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 987 | 15608 | 719 | 711 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2541 | 11675 | 2349 | 1460 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | CD | 933 | 15593 | 734 | 765 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1792 | 12614 | 1410 | 2209 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | CD | 892 | 15785 | 542 | 806 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 2303 | 11996 | 2028 | 1698 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | CD | 994 | 15644 | 683 | 704 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 1998 | 12606 | 1418 | 2003 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | CD | 894 | 15858 | 469 | 804 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 18025 | STTC | 1854 | 12795 | 1229 | 2147 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | CD | 797 | 16079 | 248 | 901 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 18025 | STTC | 2243 | 12363 | 1661 | 1758 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | CD | 958 | 15732 | 595 | 740 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 1655 | 12961 | 1063 | 2346 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | CD | 941 | 15801 | 526 | 757 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 18025 | STTC | 2072 | 12599 | 1425 | 1929 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | CD | 766 | 16122 | 205 | 932 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 18025 | STTC | 2194 | 12422 | 1602 | 1807 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | CD | 930 | 15810 | 517 | 768 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2306 | 12232 | 1792 | 1695 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | CD | 892 | 15866 | 461 | 806 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 18025 | STTC | 1896 | 12688 | 1336 | 2105 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | CD | 744 | 16116 | 211 | 954 | 18025 |
| Chapman-Ningbo | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 18025 | STTC | 2045 | 12438 | 1586 | 1956 | 18025 |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 2170 | 60334 | 2464 | 1778 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 1016 | 62160 | 638 | 2932 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 709 | 62337 | 461 | 3239 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 2116 | 60373 | 2425 | 1832 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 1458 | 61533 | 1265 | 2490 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 800 | 61910 | 888 | 3148 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 2151 | 58845 | 3953 | 1797 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 1129 | 61507 | 1291 | 2819 | 66746 |
| CODE-15% | scratch_M4_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 1053 | 61495 | 1303 | 2895 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1528 | 61133 | 1665 | 2420 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 798 | 62397 | 401 | 3150 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 1195 | 62065 | 733 | 2753 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1630 | 60921 | 1877 | 2318 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 1075 | 62098 | 700 | 2873 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 1671 | 61752 | 1046 | 2277 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1621 | 59347 | 3451 | 2327 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 911 | 62223 | 575 | 3037 | 66746 |
| CODE-15% | scratch_M4_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 1259 | 61799 | 999 | 2689 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1383 | 61514 | 1284 | 2565 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 709 | 62254 | 544 | 3239 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 890 | 62347 | 451 | 3058 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1816 | 61128 | 1670 | 2132 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 1260 | 61811 | 987 | 2688 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 1442 | 61907 | 891 | 2506 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1666 | 61145 | 1653 | 2282 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 1013 | 62015 | 783 | 2935 | 66746 |
| CODE-15% | scratch_M4_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 1105 | 61990 | 808 | 2843 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1889 | 60448 | 2350 | 2059 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 637 | 62434 | 364 | 3311 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 778 | 61603 | 1195 | 3170 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1476 | 60780 | 2018 | 2472 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 818 | 62173 | 625 | 3130 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 575 | 62125 | 673 | 3373 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1939 | 60294 | 2504 | 2009 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 741 | 62333 | 465 | 3207 | 66746 |
| CODE-15% | pretrained_M4_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 612 | 62036 | 762 | 3336 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1423 | 61312 | 1486 | 2525 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 606 | 62447 | 351 | 3342 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 1419 | 61473 | 1325 | 2529 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1292 | 61130 | 1668 | 2656 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 716 | 62363 | 435 | 3232 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 945 | 61802 | 996 | 3003 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1464 | 61049 | 1749 | 2484 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 490 | 62465 | 333 | 3458 | 66746 |
| CODE-15% | pretrained_M4_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 1263 | 61649 | 1149 | 2685 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1490 | 61313 | 1485 | 2458 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 724 | 61996 | 802 | 3224 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 1126 | 61735 | 1063 | 2822 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1368 | 60922 | 1876 | 2580 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 831 | 62150 | 648 | 3117 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 960 | 62135 | 663 | 2988 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1729 | 60943 | 1855 | 2219 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 703 | 62291 | 507 | 3245 | 66746 |
| CODE-15% | pretrained_M4_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 1174 | 61820 | 978 | 2774 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 2967 | 50243 | 12555 | 981 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 2961 | 50338 | 12460 | 987 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 2962 | 50288 | 12510 | 986 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 2672 | 53530 | 9268 | 1276 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 2642 | 53941 | 8857 | 1306 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 2659 | 53735 | 9063 | 1289 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 2948 | 50781 | 12017 | 1000 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 2929 | 50984 | 11814 | 1019 | 66746 |
| CODE-15% | pretrained_M4_head | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 2944 | 50816 | 11982 | 1004 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 2961 | 50307 | 12491 | 987 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 2962 | 50292 | 12506 | 986 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 2964 | 50267 | 12531 | 984 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 2676 | 53494 | 9304 | 1272 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 2664 | 53757 | 9041 | 1284 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 2663 | 53673 | 9125 | 1285 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 2936 | 50940 | 11858 | 1012 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 2932 | 50959 | 11839 | 1016 | 66746 |
| CODE-15% | pretrained_M4_head | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 2940 | 50871 | 11927 | 1008 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 2968 | 50227 | 12571 | 980 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 2962 | 50294 | 12504 | 986 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 2968 | 50243 | 12555 | 980 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 2672 | 53607 | 9191 | 1276 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 2651 | 53846 | 8952 | 1297 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 2663 | 53712 | 9086 | 1285 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 2952 | 50749 | 12049 | 996 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 2937 | 50919 | 11879 | 1011 | 66746 |
| CODE-15% | pretrained_M4_head | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 2937 | 50924 | 11874 | 1011 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1869 | 60933 | 1865 | 2079 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 1352 | 62169 | 629 | 2596 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 1026 | 62147 | 651 | 2922 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1870 | 60636 | 2162 | 2078 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 1128 | 62085 | 713 | 2820 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 878 | 62308 | 490 | 3070 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1546 | 61538 | 1260 | 2402 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 846 | 62464 | 334 | 3102 | 66746 |
| CODE-15% | pretrained_flat_full | 64 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 816 | 62156 | 642 | 3132 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1460 | 61445 | 1353 | 2488 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 901 | 62448 | 350 | 3047 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 1522 | 61709 | 1089 | 2426 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1329 | 60961 | 1837 | 2619 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 668 | 62580 | 218 | 3280 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 1545 | 61680 | 1118 | 2403 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1027 | 62037 | 761 | 2921 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 487 | 62544 | 254 | 3461 | 66746 |
| CODE-15% | pretrained_flat_full | 128 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 1536 | 61434 | 1364 | 2412 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1288 | 61998 | 800 | 2660 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16102 | per episode | 1 | 66746 | CD_strict | 1153 | 62119 | 679 | 2795 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15101 | 16103 | per episode | 1 | 66746 | CD_strict | 1312 | 62066 | 732 | 2636 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1648 | 61785 | 1013 | 2300 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16102 | per episode | 1 | 66746 | CD_strict | 1354 | 62273 | 525 | 2594 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15102 | 16103 | per episode | 1 | 66746 | CD_strict | 1430 | 62046 | 752 | 2518 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1793 | 61710 | 1088 | 2155 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16102 | per episode | 1 | 66746 | CD_strict | 928 | 62382 | 416 | 3020 | 66746 |
| CODE-15% | pretrained_flat_full | 256 | 15103 | 16103 | per episode | 1 | 66746 | CD_strict | 1455 | 61884 | 914 | 2493 | 66746 |



### A-selected oracle mask counts — secondary, descriptive



| dataset | model | budget | source_seed | draw_seed | aggregation | fits | physical_N | label | TP | TN | FP | FN | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 1052 | 15271 | 1056 | 646 | 18025 |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 2308 | 12356 | 1668 | 1693 | 18025 |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 956 | 15627 | 700 | 742 | 18025 |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 2475 | 11825 | 2199 | 1526 | 18025 |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 988 | 15574 | 753 | 710 | 18025 |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 2369 | 11999 | 2025 | 1632 | 18025 |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 1192 | 61395 | 1403 | 2756 | 66746 |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 1521 | 61079 | 1719 | 2427 | 66746 |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 1542 | 60381 | 2417 | 2406 | 66746 |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 18025 | CD | 2996/3 | 46472/3 | 2509/3 | 2098/3 | 18025 |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 18025 | STTC | 2384 | 12060 | 1964 | 1617 | 18025 |
| CODE-15% | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 66746 | CD_strict | 4255/3 | 182855/3 | 5539/3 | 7589/3 | 66746 |



### A-selected oracle mask metrics — secondary, descriptive



| dataset | model | budget | source_seed | draw_seed | aggregation | fits | physical_N | label | AUROC | AP | accuracy | precision | recall | specificity | F1 | balanced_accuracy | NPV | CI95_AUROC_low | CI95_AUROC_high | CI95_AP_low | CI95_AP_high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 18025 | CD | 0.898839425 | 0.613319977 | 0.905575589 | 0.499051233 | 0.619552415 | 0.935321859 | 0.55281135 | 0.777437137 | 0.959414463 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 18025 | STTC | 0.830841642 | 0.577353926 | 0.813536755 | 0.580482897 | 0.576855786 | 0.881061038 | 0.578663658 | 0.728958412 | 0.879493202 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 18025 | macro | 0.864840534 | 0.595336951 | 0.859556172 | 0.539767065 | 0.5982041 | 0.908191449 | 0.565737504 | 0.753197775 | 0.919453832 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 18025 | CD | 0.896805969 | 0.614670444 | 0.92 | 0.577294686 | 0.563015312 | 0.957126233 | 0.570065593 | 0.760070772 | 0.954670414 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 18025 | STTC | 0.821556911 | 0.541339769 | 0.79334258 | 0.529525032 | 0.618595351 | 0.843197376 | 0.570605187 | 0.730896364 | 0.885701446 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 18025 | macro | 0.85918144 | 0.578005106 | 0.85667129 | 0.553409859 | 0.590805332 | 0.900161804 | 0.57033539 | 0.745483568 | 0.92018593 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 18025 | CD | 0.895425449 | 0.617423897 | 0.918834951 | 0.567489948 | 0.581861013 | 0.953880076 | 0.574585635 | 0.767870544 | 0.956398919 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 18025 | STTC | 0.817848144 | 0.5415563 | 0.797115118 | 0.539144288 | 0.592101975 | 0.855604678 | 0.564383562 | 0.723853326 | 0.880272907 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 18025 | macro | 0.856636797 | 0.579490098 | 0.857975035 | 0.553317118 | 0.586981494 | 0.904742377 | 0.569484599 | 0.745861935 | 0.918335913 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 66746 | CD_strict | 0.843473419 | 0.325586074 | 0.93768915 | 0.459344894 | 0.301925025 | 0.977658524 | 0.364358857 | 0.639791775 | 0.957038861 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15101 | 16101 | per episode | 1 | 66746 | macro | 0.843473419 | 0.325586074 | 0.93768915 | 0.459344894 | 0.301925025 | 0.977658524 | 0.364358857 | 0.639791775 | 0.957038861 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 66746 | CD_strict | 0.85218751 | 0.339909915 | 0.937883918 | 0.469444444 | 0.385258359 | 0.972626517 | 0.423205342 | 0.678942438 | 0.961783139 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15102 | 16101 | per episode | 1 | 66746 | macro | 0.85218751 | 0.339909915 | 0.937883918 | 0.469444444 | 0.385258359 | 0.972626517 | 0.423205342 | 0.678942438 | 0.961783139 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 66746 | CD_strict | 0.843644036 | 0.314871701 | 0.927740988 | 0.389492296 | 0.390577508 | 0.961511513 | 0.390034147 | 0.67604451 | 0.961679966 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_oracle_A | 128 | 15103 | 16101 | per episode | 1 | 66746 | macro | 0.843644036 | 0.314871701 | 0.927740988 | 0.389492296 | 0.390577508 | 0.961511513 | 0.390034147 | 0.67604451 | 0.961679966 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 18025 | CD | 0.897023615 | 0.615138106 | 0.914803514 | 0.547945289 | 0.588142913 | 0.948776056 | 0.56582086 | 0.768459485 | 0.956827932 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 18025 | STTC | 0.823415566 | 0.553416665 | 0.801331484 | 0.549717406 | 0.595851037 | 0.859954364 | 0.571217469 | 0.727902701 | 0.881822518 | N/A | N/A | N/A | N/A |
| Chapman-Ningbo | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 18025 | macro | 0.86021959 | 0.584277385 | 0.858067499 | 0.548831347 | 0.591996975 | 0.90436521 | 0.568519164 | 0.748181093 | 0.919325225 | 0.855070381 | 0.865371306 | 0.570643503 | 0.598202751 |
| CODE-15% | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 66746 | CD_strict | 0.846434988 | 0.32678923 | 0.934438019 | 0.439427212 | 0.359253631 | 0.970598851 | 0.392532782 | 0.664926241 | 0.960167322 | N/A | N/A | N/A | N/A |
| CODE-15% | pretrained_M4_oracle_A | 128 | mean | 16101 | mean | 3 | 66746 | macro | 0.846434988 | 0.32678923 | 0.934438019 | 0.439427212 | 0.359253631 | 0.970598851 | 0.392532782 | 0.664926241 | 0.960167322 | 0.839121736 | 0.853387934 | 0.310450748 | 0.343850377 |



All original results, source checkpoints, validation artifacts, failure receipts and Phase6 frozen arrays remain unchanged. No new target checkpoint was saved. This is research evaluation, not clinical validation. No commit, push or merge was performed.
