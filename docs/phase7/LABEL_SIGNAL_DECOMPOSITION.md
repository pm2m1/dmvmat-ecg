# Experiment4b — label-versus-signal associations



**Validation, descriptive; not test.** No test signal, annotation, prediction or metric is used.

Completed source/target analyses: 24; missing required analyses: 0.

The initial gap is source fold9 AP/AUROC minus target-pool AP/AUROC, averaged over fitted sources. CODE uses CD alone; the other pools use CD/STTC macro metrics. This difference is not a causal decomposition.

Strict harmonization compares CD only, with exact recorded1AVB/completeRBBB/completeLBBB codes and the same observed annotation subset in its broad-CD comparator. Generic AVB/RBBB or ambiguous LBBB does not become a complete subtype or a confirmed negative. CODE RBBB/LBBB columns define its operational endpoint but do not by themselves establish exact complete-subtype equivalence. This share uses the CD-only same-subset denominator, not a two-label macro gap.

Case-mix matches annotation strata and, where supported, fixed age/sex strata using pseudocount0.5 and weight cap20. ESS and unsupported target-stratum share are reported; missing demographics remain an explicit unknown stratum. Weights do not create missing outcome labels.

Signal transforms use only physical-mV per-lead moments and Welch PSD, fixed frequency-gain clipping0.1–10 and no outcome-dependent transform selection. Source-drop and target-recovery shares are both shown. Recordings/models remain unchanged; transformed predictions are separate validation outputs.

Shares are mean per-source ratios, not the ratio of means. They can be negative or exceed one, are neither additive nor causal, and are N/A for undefined/near-zero denominators. A row with fewer than three fits is incomplete. Pretraining seed variance is not estimated.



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



Per-source CSV and LaTeX appendices are in tables/ and tables_latex/. No per-record arrays are exported.
