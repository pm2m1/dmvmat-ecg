# Phase 9 — fixed validation-only analysis plan

Branch starts from main `02adeba1c44b2ebd7b1e11158fb3a14269e875ee`.
No training, fine-tuning, test access, commit or push. Checkpoint SHA-256 must
match the original fit receipt before loading. All numerical source files from
earlier phases remain unchanged. New outputs are resumable at completed-model
boundaries; original files are read-only. A failed analysis receipt is retained.

## Population and models

- Diagnosis: M5 primary, M4 secondary; seeds 101/202/303; original 2,146 fold-9
  ECGs, original five-class thresholds. Patient-grouped resampling.
- Prognosis: M4 E2 P-patient primary, E1 P-patient secondary; same seeds, original
  best-validation checkpoints. All 1,326 development-validation deaths plus
  4,000 survivors sampled without replacement with PCG64 seed 99101; preserve
  original order. All deaths means observed events at any follow-up, not just
  events by year 3. No excluded patient is replaced. The case-enriched sample's
  C-index and associations are descriptive of this sample, not population risk.
- Training signals may be read only to compute fixed replacement embedding
  means, using the actual training records/cap from the original recipe.
  No training outcomes are decoded. Neither test memberships nor test payloads
  are needed. The raw PTB metadata is field-projected by fold before decoding
  codes; CODE raw CSV and locked partitions are never opened.

## Attribution definitions

Targets are pre-sigmoid diagnostic logits and Cox log-risk eta, not survival
probabilities or a newly chosen horizon. Model eval mode is retained throughout.
Grad-CAM uses the final Conv1d of each M4 view, and the last residual multi-scale
block for M5. ReLU of channel-weighted activation is linearly upsampled to 1,000
samples for each of the first four views; frequency CAM stays on its 396 bins
(0.5–40 Hz). The equally averaged four time-view maps define the time CAM.
Frequency CAM is never treated as a time or beat map.

IG uses 50 fixed midpoint integration nodes from zero **normalized ECG input**
to the input, through differentiable versions of *all* derived views, including
FFT and temporal features. Covariates are held at their observed values for
prognosis ECG IG. This zero is the training-normalized reference, not a missing
physical ECG. Signed lead×time IG is saved privately; mean absolute lead IG is
used for time-map comparisons. Record absolute/relative completeness errors.
Numerical agreement of the differentiable feature adapter with the original
forward path is checked at atol=1e-4, rtol=1e-4 before attribution.

Report per-record Spearman of time CAM vs mean absolute IG (undefined for a
constant map; never silently assign zero), and gradient×activation magnitude
(mean absolute product over the 64 coordinates) at each embedding.

## Perturbation and uncertainty

Replace each view's embedding with its own checkpoint-specific mean over the
original training records. Never replace it with a validation mean or zero.
Metric drops are baseline minus ablated AUROC/AP (per class and macro) or
Harrell C. Prognosis age/sex permutation uses fixed seed 99102, separately and
without retraining. Report overall and normal-ECG subgroup drops. Subgroups
retain the same training embedding means and overall permutation.

All intervals use 1,000 paired patient-group bootstrap replicates, seed 99102,
conditional on the three existing fits. Mean metrics are means of seed-wise
metrics; not score ensembles. Report finite replicate counts. A 95% CI requires
at least 950 finite replicates, otherwise N/A. Map-mass CIs resample patients
and average available seed-specific values within a patient first. Intervals
are pointwise exploratory, with no multiplicity-controlled clinical claim.

Faithfulness uses disjoint 100-ms (10-sample) segments, averaged saliency per
segment, k=5/10/20% of the 100 segments. Delete by replacing all leads with the
zero normalized baseline; insert by restoring those segments into zero.
Recompute *all* derived views. Random controls use the same number/length of
segments, a single fixed PCG64 seed 99102 permutation per record. Metrics:
AUROC/AP per class and macro, or Harrell C. Insertion reports improvement over
the empty baseline; deletion reports loss from the intact baseline. These are
out-of-distribution interventions, not causal physiology experiments.

Randomisation uses a fixed uniform subset of 64 records per population (seed
99103), all diagnostic targets and the risk target, for every seed/model.
Cumulatively reset head, fusion_2, fusion_1, view_5 through view_1, top down;
BatchNorm parameters/statistics are reset too. Never save randomized states.
Report each stage's per-record map rank correlations for CAM and IG, including
constant-map/undefined counts. Fixed conservative interpretation gate per
model/target/method: at least 80% finite full-random correlations and upper
95% CI for median absolute correlation <0.9; *and* deletion and insertion must
beat random at 20% under their pointwise paired 95% intervals (AP for
diagnosis, Harrell C for prognosis; AUROC is additionally reported, not an
alternative gate). A failed or
unsupported component blocks physiological interpretation; raw results still
appear, with explicit failure status. This gate is an operational diagnostic,
not a validated universal saliency-quality threshold.

## Beat segmentation and clinical expectations

NeuroKit2 0.2.13: clean lead II and detect peaks at 100 Hz; DWT delineation.
P=onset–offset, QRS=R-onset–R-offset, ST=R-offset–T-onset,
T=T-onset–T-offset. Invalid/missing/reversed boundaries are excluded, never
imputed. Fixed overlap priority QRS, ST, T, P makes masks disjoint; other samples
remain unassigned. Segments must have positive duration. Record failure and
coverage counts. HR is 60/mean RR; PR and QRS durations use onset boundaries;
QTc uses Bazett correction. Units: bpm and ms. Ten seconds at 100 Hz limits
interval resolution and reliability, especially for pathological morphology.

For each model/seed/class, clinical alignment uses its true-positive validation
records under its frozen fold-9 threshold. Enrichment = saliency mass share /
segment time share. Report P/QRS/ST/T and ST+T; total positive time-map mass
must be positive. Expectations: STTC ST+T; CD QRS; MI QRS **and** ST; HYP QRS.
NORM has no directional expectation. Supported only if the relevant lower95%
bound exceeds 1 and the method passes the sanity gate. Otherwise report not
supported, or interpretation blocked if sanity/coverage is inadequate. QRS
localisation is not specific evidence that Q waves were identified.

MI territories use SCP key presence: IMI vs AMI/ASMI; mixed inferior/anterior
records excluded from this comparison only and counted. Within MI true-positive
records, compare limb embedding importance to the mean of V1–V3 and V4–V6;
reverse for anterior. Report gradient×activation and direct view-ablation
probability-drop comparisons. These are view-level measurements, not per-lead
localisation. Negative results remain reported.

Prognosis high/low groups are top/bottom risk tertiles per seed in the fixed
sample, including within normal_ecg=True. Report view and segment patterns,
not causal mechanisms. ECG-measure associations are partial Spearman
correlations with eta after residualising ranks on age and sex; complete cases
per measure, bootstrap 95% intervals, no outcome-model refitting.

## Figures and release boundary

Diagnosis examples use primary M5 seed101: three highest-confidence true
positives per class, then three random true positives excluding those three
(seed99103). Prognosis primary E2 seed101: three random high-risk deaths,
three low-risk survivors, three high-risk normal-ECG records; fixed seed99103.
Use opaque case labels, never identifiers. Plot every selected case regardless
of map quality, with sanity status; failed maps are labelled uninterpretable.
Case waveform figures and per-record explanation arrays remain gitignored
under the new private run directory. Public `docs/phase9/figures/` contains only
aggregate heatmaps, segment bars and sanity/faithfulness panels; the results
index lists local case assets without exposing private paths/IDs. This avoids
putting individual ECG traces in an author-staged public docs directory.

Sources: [Grad-CAM](https://arxiv.org/abs/1610.02391),
[Integrated Gradients](https://arxiv.org/abs/1703.01365),
[Adebayo et al. (2018)](https://proceedings.neurips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html),
[NeuroKit2 delineation documentation](https://neuropsychology.github.io/NeuroKit/_modules/neurokit2/ecg/ecg_delineate.html).

## Reproduction and execution

Historical local checkpoints and development caches are required for real-data
execution; they are not supplied by this public code. The test suite uses only
invented signals and metadata. The CODE sampler's selected exam/patient list is
retained privately in `SAMPLING.json`; no identifiers enter public tables.

```bash
uv sync --frozen
uv pip install --python .venv/bin/python --target private/phase9_dependencies --no-deps -r src/dmvmat_ecg/phase9/requirements.txt
.venv/bin/python -m pytest -q tests/phase9
# Validation analysis only, with existing authenticated local inputs:
.venv/bin/python -u -m dmvmat_ecg.phase9.pipeline
```

Completed batches/model outputs are preserved. Do not start duplicate workers
for an active model. The active continuation waits for the three original M5
workers, then executes only incomplete stages. It also writes the complete
aggregate report, checks, public hashes and author-commit instructions. It never
executes a git add/commit/push/merge. Every test cohort remains outside its
read allowlist. Individual case SVGs remain local-only; they require a separate
review before any onward sharing.
