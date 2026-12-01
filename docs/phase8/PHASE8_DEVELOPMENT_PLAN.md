# Phase 8 — fixed development plan, before mortality decoding or fitting

Base: `6a52b32caba8ffd6c665e3e03ba4df4479c5c5de`; branch `phase8-prognosis`.
Part A has no test-outcome capability. No earlier experiment, signal rule,
partition, checkpoint or result is modified. No commit/push/merge is performed.

## Cohort and first-exam ascertainment

Reuse Phase7's seed97101 patient partition exactly. Assign all SSL+pool patients
80/20 to training/validation with PCG64 seed98101, sorted patient IDs followed
by one permutation, floor(0.8N) training. This allocation precedes outcomes and
physical/missingness exclusions. No outcome stratification or replacement.

The [publisher record](https://zenodo.org/records/4916206) places mortality
follow-up on the first exam only. The CSV has no exam-date field; neither CSV
order nor minimum exam ID is asserted to be chronological. For development,
identify the unique row per patient with either mortality field populated.
Require both death and timey; exclude missing pairs, unknown first-exam identity,
or missing age/sex, with separate counts. Multiple mortality-bearing rows for a
patient or malformed nonmissing outcomes fail closed. Death is a strict binary
event; timey is finite and nonnegative. Zero follow-up is retained and reported.
No later exam replaces a physically ineligible first exam. No outcome imputation.

Phase7's physical pipeline is reused unchanged: stored×1024/2000, exact edge
padding detection, at least ten real seconds, anti-aliased100Hz/first10seconds,
canonical12leads; short/all-zero/nonfinite exclusions and flat-lead retention.
Use its existing SSL/pool role caches without opening raw/test signals in PartA.

At test, first-exam identity cannot be obtained from these CSV columns without
examining mortality availability. Therefore seal predictions for **every
physically eligible locked-test exam**, using signals and age/sex only, before
reading any test death/timey. Then apply the identical unique-mortality-row and
missingness rule, one first exam per patient. Excluded first exams are never
replaced by later exams. Test first-exam N, outcome exclusions and prevalence
remain uncomputed until authorized PartB. This prediction overcoverage is not
an expansion of the scoring cohort.

Age and is_male are the only primary covariates. No diagnosis, normal_ecg or
nn_predicted_age enters B0/E1/E2/Flat. Read normal_ecg only for descriptive
subgroups, preserving unknown status. Publisher age gap is read only for its
separate descriptive Cox comparator, with missing values excluded there only.

## Model and training decisions

Six neural conditions, each seeds101/202/303: Five-view E1 ECG-only scratch and
P-patient; Five-view E2 ECG+age+sex scratch and P-patient; Flat E2 scratch and
P-patient. Reuse the two Phase7 P-patient **SSL** encoders directly, not the
subsequent diagnostic classifiers; train all encoder/fusion modules and a new
scalar log-hazard head. E2 concatenates standardized training age and binary sex
to the64-unit fusion2 representation. Cox heads have no unidentifiable bias.
Use identical frozen PTB source normalization for scratch and pretrained ECGs;
age mean/SD are fitted on training patients only. No target/test normalization.

AdamW lr0.0003, weight_decay0.01, betas(0.9,0.99), eps1e-8; constant LR,
batch512, four CPU threads per worker, deterministic per-epoch shuffles, no
ECG augmentation or MMD term. At most30epochs. Early stopping on validation
Harrell C, patience5, improvement>1e-12; earliest epoch wins ties. The scalar
loss is mean event-wise negative Cox partial log-likelihood with Breslow ties
within each minibatch; this is a minibatch risk-set approximation, not a claim
to the full-cohort likelihood. Skip event-free batches before forward/optimizer
updates and record their count. No extra hyperparameter search.

B0: unpenalized age+sex Cox, full training risk sets, Breslow ties, deterministic
SciPy optimization. Its three seeded roster references are aliases to the same
deterministic fit, not independent estimates. The external age-gap Cox is
descriptive only, unadjusted, and labelled "externally trained; may overlap
these patients". No primary contrast uses it.

Before any fit, benchmark the two neural architectures on invented inputs using
the exact batch/loss/optimizer and include validation overhead in a conservative
30epoch estimate. If the worst estimate exceeds6hours, select one common random
TRAIN-patient subset with seed98102, capped by the six-hour estimate. Keep
validation intact and use the same training subset for all primary models.
Persist and document the estimate and selection before fitting; never revise it
from observed performance. No changes to Phase7 preprocessing or raw caches.

## Survival metrics and horizons

Verify timey against publisher follow-up conventions and development-only
distributions. The [published study table](https://www.nature.com/articles/s41467-021-25351-7/tables/1)
reports CODE follow-up in years. Do not infer units from test outcomes.

Harrell C is primary, higher log-hazard means greater risk. Risk ties count0.5;
event/event time ties are not comparable, event/censor ties follow the standard
survival concordance convention. Use established survival implementations or
synthetically cross-validated equivalents. Ties use tolerance1e-8.

Secondary metrics: Uno C with tau=min(5, largest supported development horizon),
IPCW cumulative/dynamic AUROC at1/3years, IBS, and3year calibration slope.
Fit the censoring KM on TRAIN outcomes only. Fix tau before fitting: use5years
when training censoring survival is positive there and follow-up extends beyond5;
otherwise the largest observed development event horizon strictly inside the
training censoring support. If1/3year metrics are unsupported, mark them N/A;
never replace the registered3year classification horizon. IBS uses101 equally
spaced points from0 to tau, excluding any unsupported endpoint. Do not extend
censoring support or change horizons using test outcomes.

Fit Cox Breslow baseline hazards on training patients with the selected fixed
state. Three-year risk=1−exp(−H0(3)exp(log-hazard)). Calibration is a weighted
logistic slope with free intercept against logit3year risk, using training-KM
IPCW for known3year status; ideal slope1. No recalibration of predictions.

Three-year binary status: event at/before3years is positive; event after3years
or event-free follow-up at/beyond3years is negative. Censoring strictly before3
is excluded and counted. Event/censor boundary conventions are fixed now.
Choose each fit's validation Youden threshold on known3year status; ties prefer
the highest finite threshold. Keep threshold fixed for all subgroups and test.
Report TP/TN/FP/FN/N, accuracy, sensitivity, specificity, precision, F1,
balanced accuracy, NPV, ordinary horizon AUROC/AP, and censoring exclusions.
Time-dependent IPCW AUROC is a distinct secondary metric.

## Selection, reporting and exposure

Choose E2 initialization by higher mean validation C across three seeds; exact
ties choose scratch. Both E2 initializations remain in the test roster. E1 and
Flat use that chosen initialization. No subgroup-specific fitting or selection.
Primary roster has15 seeded references (B0 aliases counted explicitly). The
requested external age-gap comparator is a separate descriptive reference.

Report means over seeds, per-seed rows, censoring-aware secondary metrics,
known-status3year counts and exact fractional count means. Descriptive normal,
abnormal and unknown-normality subgroups use the same fits/thresholds. KM curves
use validation3year risk tertiles; validation cutpoints are frozen for test.
Mean-seed risk grouping, where used for a figure, is labelled descriptive and
does not replace seed-wise evaluation.

The Phase7 P-patient encoder saw ECGs of SSL patients, including some patients
allocated here to validation, without mortality labels. This unsupervised
validation-participant exposure is disclosed. Test patients were excluded from
SSL but previously scored for CD in Phase7; death/timey have not been read.
The mortality endpoint is new; the patient cohort is not claimed pristine.

Final protocol and tables are generated only after all development fits and
the fixed gate complete. PartB requires an author commit and exact
`CONTINUE <40-character hash>`, then bitwise authentication, signals/covariate
predictions sealed before any test mortality read, single scoring and fail-closed
receipts. Four primary patient-bootstrap contrasts,10000replicates, seed98211,
95% and98.75% Bonferroni intervals. No test access in PartA.

## Numerical implementation correction before neural fitting

The first operation completed B0 predictions but stopped at the descriptive
external-age-gap Cox fit: raw-gap BFGS reported precision loss with maximum
gradient1.11255e-6. Training-only centering/scaling of that single covariate
converged with gradient2.21638e-11. This is numerical preconditioning of the
same unpenalized Cox model (the arbitrary constant is absorbed by its baseline
hazard), not a changed comparator or tuned hyperparameter. Primary B0 and
neural recipes are unchanged. The original log, failure receipt, code-freeze
receipt and B0 array remain unchanged. Recovery first reproduces that array
bitwise; no neural fit had started. No mortality test access occurred.
