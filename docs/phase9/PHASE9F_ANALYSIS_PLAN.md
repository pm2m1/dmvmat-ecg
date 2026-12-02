# Phase 9f — recording-quality shortcut check

**Exploratory, specified after Phase 9/9b/9c/9e results; validation only.**

Written before inspecting flat-run counts or their associations. Base branch `phase9-xai`, commit `1f3101eabd6ab4246f16ba2af2790abd27d2265b`. No training, inference, attribution, locked-test access, commits or pushes.

## Fixed inputs and detection

Reuse the exact 5,326-patient Phase 9 prognosis sample from Phase 8 development validation: all 1,326 validation deaths over observed follow-up plus 4,000 sampled survivors. Use its saved, source-normalised float32 wave input, 12 leads by 1,000 samples at 100 Hz. Verify recorded wave/order/cohort, saved E2 seed101/202/303 array and checkpoint hashes before loading. Never load a model or change the inputs.

On each lead find maximal consecutive runs of exactly equal sample values, including zero runs. No epsilon, rounding, filtering, baseline subtraction or amplitude rescaling. A run of at least 50 samples qualifies (sample-occupancy convention: 50/100 = 0.5 seconds; 49 equal-value transitions). Exact zero is a special case of an equal-value run. Singleton nonzero values are not counted as flat runs. Count each qualifying lead once even if it has multiple runs. Record the longest repeated-value/zero run, its sample duration, whether any qualifying run starts at sample0 or ends at sample999, and whether any qualifying run touches neither edge. Edge/internal flags can coexist. Store all per-record/per-lead features only in the gitignored operation folder.

PRIMARY FLAG: any lead has a qualifying run. SECONDARY FLAG: at least three leads qualify. Report both edge/internal breakdowns. For the existing first normal-ECG triptych case, use the original private Phase9e case binding without reselection; publish only lead names, flat-run durations and edge/internal status, never identifiers or global row indices.

## Outcomes and uncertainty

Project outcomes/covariates only for these already selected development-validation patients from the existing cache; verify validation and SSL/pool roles before decoding. No raw mortality CSV, test outcomes or test signals. Death by three years: event=1 and follow-up<=3. Alive at three years: follow-up>=3 and no event by three years, including deaths after three years. Exclude and count patients censored before three years for these prevalence comparisons. Keep them in survival concordance and risk association, which use observed follow-up and continuous predictions as appropriate.

Report flag prevalence in each known-status group and death-minus-alive prevalence differences. Use 1,000 shared patient-bootstrap resamples, seed99102, percentile pointwise 95% CIs. There is one exam per patient; resample patients in saved sample order with replacement. This is a death-enriched sample, not a representative population prevalence estimate. Confidence intervals condition on the three existing fitted models; do not resample source seeds or claim external validation. Report undefined/degenerate cases explicitly; never silently replace records or comparisons.

## Fixed association and interpretation rule

OLS: saved E2 log-risk = intercept + flag + age (centred, in decades) + sex. Report the unstandardised flag coefficient (log-risk units), per seed and the mean over seeds. The primary coefficient equals that obtained using the per-patient arithmetic mean of the three saved E2 log-risks. Refit this descriptive linear equation in each patient bootstrap; no neural/predictive training, new covariates, interactions or tuning. Run the same descriptive association for the secondary flag without using it to choose the verdict. Report missing-covariate counts and rank-deficient resamples; a non-identifiable primary contrast is not interpretable.

Apply the requested rule literally to point estimates, fixed before computation: **if the PRIMARY flag's age/sex-adjusted mean coefficient is >0.1 log-risk AND its prevalence is higher among deaths by three years than among those alive at three years, report “possible recording-quality shortcut”; otherwise report “no evidence of shortcut”.** The rule does not require either confidence interval to exclude its boundary; display both intervals and explain uncertainty. Do not substitute the secondary flag or change the threshold after seeing results. If the primary comparison is non-identifiable, say the rule is not evaluable rather than manufacturing a negative finding.

## Descriptive concordance and outputs

Using only saved E2 predictions, report Harrell's C for all 5,326 patients versus the subset excluding the PRIMARY flag, per seed and mean of per-seed C, with paired patient-bootstrap CIs and the subset-minus-all difference. This changes the evaluation population; it is not an improvement caused by retraining or an independent performance comparison. Reuse the Phase8 concordance estimator, compiling its unchanged kernel only in the new gitignored operation folder if needed. No outcome model is refit.

Write aggregate T12 CSV and booktabs LaTeX, append a Phase9f section to XAI_RESULTS.md, and retain every result including null or negative associations. Flags can describe padding, acquisition/quantisation/clipping or genuine constant segments; association alone cannot identify a causal shortcut. Preserve all earlier files/receipts; add only new code, tests and outputs plus the appended report and refreshed public hash index. Run pytest and Ruff and audit ignored/staged boundaries. Stop for the author commit.
