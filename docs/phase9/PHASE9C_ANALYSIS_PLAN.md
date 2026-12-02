# Phase 9c — explanation corrections

**Exploratory, specified after Phase 9/9b results; validation only.** Written
before new Phase 9c calculations. No neural training, fine-tuning, locked-test
access, or changes to prior empirical values. Classical Cox regression refits
are performed only because explicitly requested for this descriptive analysis.

## Authentication and access

Verify recorded SHA-256 for all original M5 and E2 Phase 9 artifacts before
loading them. Verify all six checkpoint hashes; load only M5 for new gradient,
SmoothGrad, randomisation and perturbation computations. E2 log-risk is reused
from saved arrays, with no new prognosis inference. Verify the Phase 9b beat
geometry and Phase 9 prognosis clinical cache hashes. Preserve all old receipts.

Diagnosis remains PTB-XL fold9 (2,146 ECGs), seeds101/202/303, original per-seed
thresholds. Prognosis remains the same 5,326 Phase 8 development-validation
patients selected in Phase 9 (all1,326 deaths and4,000 survivors). Read the six
requested CODE labels only after an exam/patient is matched to this sample and
its original SSL/pool assignment is verified. Never decode test labels, raw
death/timey CSV cells, or unselected diagnostic cells. This authorises these
diagnostic labels for validation associations only, not retrospective SSL use.

## T9 — lead and beat contrasts

Use sum(IG) / total sum(abs(IG)) for signed lead share, and sum(abs(IG)) / total
sum(abs(IG)) for absolute lead share. Zero total mass is undefined, not zero.
Do not divide signed mass by a potentially cancelling signed denominator.

Rows: NORM, MI, STTC, CD, HYP, IMI-only, AMI/ASMI-only. Cases use the same
seed-specific TP and mixed-territory rules as Phase 9b. Controls are seed-specific
NORM true positives. **Use the same class output head in cases and NORM
controls**, including the MI head for both MI subgroups. Thus NORM-minus-NORM is
identically zero; other rows are not differences between distinct output heads.
Retain co-label overlap rather than silently excluding records.

Average seeds within records, then records within patient. Resample the shared
patient universe with the same multiplicity for case and control means (1,000,
seed99102). Report their means, difference and pointwise95%CI. These are not
simultaneous confidence bands or confirmatory tests.

For lead-II beat curves (plus CD/V1), reuse Phase 9b complete R-centred windows
and full-lead/view unit-mass normalisation. Add only missing NORM-control V1
signal delineations using the identical NeuroKit2 recipe. Average across beats,
TP seeds and patients, with head-matched class-minus-NORM curves and pointwise
patient-bootstrap bands for |IG| and view CAM. Keep the original median beat and
mean maps; add contrast panels. Report every 10ms position and contiguous
positive-lower-bound runs. Label where such runs intersect the operational
terminal-QRS window (R=0 to mean QRS offset), without interpreting them as adjusted discoveries.
Positive runs are descriptive; adjacent positions and methods are dependent.

Withdraw the heart schematic from the public figure directory, preserving an
exact private archive. Keep T7 and all prior numbers. Replace its report link
with the lead heatmap. Explicitly note leadII also supplies the temporal view,
and that gradients include derived temporal/frequency paths.

## Two additional methods and T10

Vanilla saliency = absolute derivative of the existing class logit with respect
to the normalised ECG, differentiating through the original derived views.
SmoothGrad = absolute value of the mean signed derivative over25 Gaussian-noised
inputs. Sigma is0.1 times each record/lead's temporal signal SD in normalised
coordinates; zero SD means zero noise. Noise seed99105 is keyed to global record
index and shared across source seeds and parameter-randomisation stages. No
method, sigma or sample-count tuning.

Apply both methods to all2,146 records for all3M5 seeds. Reuse the old IG and
CAM arrays. Run the original64-record sanity sample (seed99103), cumulative
top-down eight-module randomisation and 5/10/20% deletion/insertion checks using
the original100ms non-overlapping segments. Reuse original random-segment
controls and zero-input predictions. Original Grad-CAM/IG sanity outcomes stay
in force; do not rescue a failed old method using new outcomes. For new methods,
use the same operational gate: >=80% defined correlations, upper95%CI of fully
randomised median absolute Spearman <0.9, and both20% deletion and insertion AP
advantages over random with lower95%CI >0. Report every class and macro result.

Report P/QRS/ST/T/ST+T enrichment for all four methods side by side, using the
original hash-verified lead-II segmentation. Compare same-head class TP against
NORM TP with shared-patient bootstrap CIs. Absolute enrichment alone is not
interpreted. New differences also require method sanity support; a positive
contrast does not establish causality or anatomical localisation.

Signed IG: per segment, report positive mass and absolute negative mass divided
by total absolute IG across leads/time, plus their net and class-minus-NORM net
contrast. Negative IG is evidence relative to the original zero baseline, not
a causal protective effect. Retain all signs and null results.

## T11 — prognosis descriptions

Project only ST (sinus tachycardia), SB, AF, 1dAVb, RBBB and LBBB for the fixed
validation sample. Do not interpret ST as ST/T abnormality. Binary values must
be authenticated; missing values stay missing, never negative-imputed. Report
age/sex-adjusted partial Spearman associations per E2 seed and their mean, using
1,000 patient bootstrap replicates, seed99102. Labels are publisher annotations.

On the same complete-case validation patients with finite heart rate, fit
unpenalised Breslow Cox regressions: age+sex; age+sex+HR; age+sex+HR+E2 log-risk
(one final model per existing E2 seed). Use the committed Phase 8 analytic solver
with no tuning. These are **apparent validation-refit C-indices**, not held-out
validation or new test estimates. Report paired patient-bootstrap CIs conditional
on fitted coefficients (1,000,99102); these do not correct fitting optimism.
Do not save neural checkpoints. No outcome-conditioned record selection except
the unchanged Phase 9 mortality sampling.

## Correction and outputs

QRS enrichment from IG/Grad-CAM is partly expected from known method bias and
signal morphology; it is not by itself evidence for clinical specificity.
[Wagner et al.(2024)](https://arxiv.org/html/2305.17043v2), particularly their
sanity checks and discussion, motivates controls, not a claim that bias has been
quantitatively separated in this study. Only head-matched class-vs-NORM
differences passing the relevant checks are considered for interpretation.

T9 lead/beat contrasts, T10 method comparison and signed IG, T11 prognosis labels
and HR-adjusted Cox comparisons; CSV and LaTeX booktabs. Add a Phase9c section,
the lead heatmap and updated beat figure, preserving negative results. All arrays,
IDs and regression working artifacts remain gitignored. Run pytest/Ruff and
refresh public hashes. Stop before committing, pushing or merging.
