# Phase 7 development plan — fixed before pretraining or model fitting

Parent: `f123ac8b3b3eb9dec0b9657040f6716e2bb85a66`; branch
`phase7-pretrain`. Part A is validation only. No agent commits, pushes or merges.
This plan incorporates the author's output-table addendum. It is not a test
protocol adoption or permission to score a locked cohort.

Pre-protocol override: the author's [units amendment](UNITS_AMENDMENT.md)
replaces the conditional CODE0.5 conversion with1024/2000 after its fixed
all36-lead physical gate passed. No split, physical eligibility, endpoint,
training or inferential setting is changed; failed evidence remains preserved.

## Boundaries

Never open PTB-XL fold10, CPSC/Georgia/Chapman locked outcomes, signals,
predictions, metrics or sealed evaluation folders in Part A. Historical Phase6
public aggregates may be cited; private frozen test predictions may only be
referenced by metadata in the later protocol, not opened now. CODE downloads
are opaque release files: checksum verification is not decoding clinical fields.
CSV projection decodes only exam_id/patient_id/trace_file for initial allocation.
Reserved mortality columns are never decoded or materialized; neither are SSL
or locked-test diagnosis columns. Pool labels alone are projected after the
label-blind patient assignment. Mixed HDF5 files require a guarded per-row
interface; never materialize their complete signal dataset. Record IDs and
patient linkage remain gitignored.

Patient split seed97101: sort unique patient IDs, seeded permutation; first
floor(.7*patients) SSL, next floor(.1*patients) pool, remainder locked test. All
exams of each patient stay together. No labels or signals determine assignment.
Physical eligibility uses the existing at-least-ten-real-seconds rule: remove
publisher zero padding, reject recordings with fewer than4000 observed nonpadding samples at400Hz (no padding to ten),
retain flat individual leads under the existing rule, convert to millivolts and
apply committed anti-aliased 100Hz/first10s/canonical-lead processing. Test physical
eligibility and prevalence are **not computable in Part A**: report assigned
exam/patient counts only; defer test physical audit to authorized signals-only
Part B. This resolves the conflict between partition-wide reporting and the
explicit prohibition on inspecting locked test signals.

Pool A/B:500 records each, with patient separation from each other and every
label draw; no patient's other exams leak into an optimization role. Three
label-blind nested draw families at64/128/256, seed97102 domain-separated by draw.
Use one exam per selected optimization patient; retain other same-patient exams
out of A/B. No outcome-dependent redraw when an assigned exam is physically
ineligible or a small label draw lacks class support: record unsupported fits.
CODE has one endpoint: CD_strict=1dAVb OR RBBB OR LBBB; ST is sinus tachycardia,
never STTC. Two-output source logits are projected to CD only for CODE loss and
metrics, leaving the unused STTC row outside the loss; no invented CODE STTC label.

## Fixed SSL recipe and compute decision

Four runs: Five-view M4/Flat CNN × P-inst/P-patient. SSL seed97104, CPU float32,
four threads; projection64->128(ReLU)->64 with L2 normalization; NT-Xent temperature.1.
Optimizer AdamW lr.0003,betas(.9,.99),weight_decay.01,eps1e-8, constant; batch128,
**4096 optimizer updates**, no validation selection, no SSL-variant shopping.
Two views: uniform amplitude.8–1.2, Gaussian SNR25–40dB, sinusoidal baseline
wander frequency uniform.05–.49Hz/amplitude0–.05mV/random phase, uniformly mask
0–3 leads and one contiguous time interval uniformly0–100 samples. Augment in
physical mV before the frozen PTB source-only normalization. All encoders/fusion
modules and projection head train; the supervised prediction head is excluded.
P-inst pairs two augmentations of the same exam. P-patient picks a different
eligible exam from the same SSL patient uniformly when available; otherwise
same-exam views. Batch patients are distinct to avoid same-patient false negatives.
One SSL seed is used: SSL initialization/sampling variance is not estimated.

Benchmark20 synthetic optimizer updates (discarded model, no real-data training)
after five warmup updates per architecture, plus allowed-record I/O once available.
Conservative per-run estimate is4096 × measured step seconds ×1.5 plus one signal
preparation pass. Freeze the measured estimate before actual SSL. If an estimate
exceeds24hours, choose a single random patient subsample seed97103 before SSL,
with fraction min(1,24h/estimated time); retain every eligible exam of selected
patients. Do not reduce steps or change any optimizer/augmentation after results.
A patient subsample cannot reduce a compute-bound fixed-step runtime: if the
estimate still exceeds24hours, report that constraint rather than claim the
subsample solves it. No real pretraining begins without verified release inputs,
unit/padding semantics and a persisted compute decision.

## Source and adaptation jobs

Supervised source starts from each SSL encoder, resets the classification head
with each required seed and uses the Phase6 source recipe:50 epochs, batch128,
AdamW/OneCycleLR exactly as adopted, folds1–8 train/fold9 stop; three two-output
seeds15101–15103 and three five-class seeds101/202/303 per SSL/architecture.
Reuse existing scratch M4/Flat sources without retraining. Missing historical
seeds must be disclosed, not manufactured or silently counted as three fits.

CPSC/Georgia/Chapman use their existing guarded adaptation-only bundles, A/B and
nested draws. For each source family, architecture, budget and nine episodes:
full FT, head-only and a fixed random mask;200 updates,batch32 replacement,
AdamW3e-4 with Phase6 seeds, head trainable, frozen weights AND BN buffers fixed.
Random Five-view control: one of seven internal modules adapted, deterministically
sampled from seed([97105,source_seed,draw,budget]); Flat control adapts one of its
three existing groups, chosen nearest the adapted Five-view internal parameter
count, deterministic tie break. Report exact module/parameter mismatch: never
call unequal masks exactly parameter matched. This control is fixed, not tuned.

Oracle: M4 only (seven selectable groups),both SSL variants,128 masks ×3 sources
×one fixed draw per target, at128 labels, CODE/Chapman A/B. Select masks on A,
report B; no B-based claim of an optimized policy. Report all128 ranks, full-FT
rank, and tied ranks. **Oracle has three episodes**, as A3 specifies; other
adaptation rows have nine. The addendum changes output tables, not A3's oracle
sampling; never invent six missing oracle episodes.

Choose P-inst/P-patient by equal-target mean full-FT Five-view macro AP at128
labels, averaging A and B then nine episodes then the four targets. CODE's
single-label AP is its macro AP. Ties go to P-inst. If any target is unsupported,
the gate remains unresolved; do not choose using an incomplete subset.

## Descriptive label/signal decomposition

Evaluate only PTBfold9 and permitted target pools. Separate the broad two-label
CD/STTC gaps from the single-label CD_strict harmonization comparison. Exact
source SCP positives are1AVB/CRBBB/CLBBB; target positives require exact specific
codes270492004/713427006/733534002. Unspecified RBBB/generic AVB/ambiguous LBBB
cannot be promoted to a complete subtype or treated as confirmed strict negatives.
Record support and unresolved semantic differences. CODE's advertised RBBB/LBBB
subtype specificity must be documented before asserting exact clinical equivalence.

Case-mix uses explicitly supported label and optional age/sex strata, density
ratios from target-pool/sourcefold9 frequencies, fixed pseudocount.5 and weight
cap20; report support, effective sample size and capped share. No reweighting on
test data. Signal matching uses physical-mV per-lead mean/SD and Welch PSD (100Hz,
nperseg256) estimated on allowed source/target pool signals, no outcome inputs;
fixed FFT gain sqrt(targetPSD/sourcePSD), floor1e-8, gain clipped.1–10, inverse
FFT then mean/SD match. Report both source-drop and target-recovery. These are
associations under selected transforms, neither additive nor causal. A gap near
zero (absolute<1e-8) has N/A fractional share; no fabricated attribution.

## Later test protocol and outputs — author gate remains mandatory

Addendum roster: original scratch Flat/XResNet/Five-view and chosen-SSL Flat/
Five-view five-class fits on PTBfold10 (previously exposed); CODE and Chapman
four adaptation methods at64/128/256 (128 primary). The addendum calls PTB
'second predictive scoring', but the public record documents original scoring
and Phase6 scoring already. Phase7 is additional predictive scoring; historical
scratch predictions may be reused only under the later authorization. Preserve
the actual exposure history instead of understating it.
Reuse historical scratch states/predictions only after later authorization and
binding verification. No locked prediction arrays are opened in Part A.
Seven primaries: CODE/Chapman each pretrained-full minus scratch-full,
pretrained-head minus pretrained-full, pretrained-Five-view minus pretrained-Flat,
and PTB macroAUROC pretrained-Five-view minus scratch-Five-view. All target
contrasts macroAP128;10000 paired bootstrap replicates,seed97211,95% and exact
Bonferroni level1-.05/7 (99.2857142857%). CODE resamples patients; Chapman frozen
known-duplicate groups; PTB original patients. No source-seed resampling added.
Require at least9500 finite replicates, no redraw. Label CODE 'unexposed,
in-network pretraining (different patients)', Chapman 'previously exposed once;
out-of-pretraining-domain', PTB 'previously exposed'.

Final protocol must bind actual successful fits/validation gate and runtime
estimates. Bitwise A/B (or sourcefold9 for classification) replay, prediction-only
seal before labels, single scoring, failure preservation, no tuning. Final outputs
follow the requested Phase6-style Tables1–7, primary contrasts, per-episode
appendices, CSV and LaTeX. No PartB outputs in PartA. No readiness/protocol-final
claim until required real validation has actually completed. STOP for author
commit; only exact CONTINUE <40-character hash> authorizes PartB.

## A0 physical-format discovery, before any clinical model fitting

The first checksum-verified archive was part17. Actual HDF keys are exam_id and
tracings, shape(5780,4096,12),float32;5779 CSV exams plus one unmapped ID0
storage row. No unassigned-row signal is read. The allowed SSL/pool physical
audit found centered4000, unpadded4096 and asymmetric zero margins, contrary
to assuming only two centered lengths. The first strict reader stopped; its
partial private cache is retained unchanged. A fresh shards_v2 cache uses:
centered2800 when its complete joint margins are zero (short); otherwise
centered4000 if its complete joint margins are zero; otherwise trim only exact
joint all-lead-zero edge margins. Require at least4000 remaining samples, then
apply the existing first10s/100Hz conversion. All-zero/no-duration and nonfinite
records are physically unusable exclusions with counts/reasons. Individual
flat leads and internal zero intervals are not new exclusion criteria. This is
a pre-model, label-blind format correction; no target/test labels or validation
performance influenced it. Natural all-lead-zero boundary segments can make
this detector conservative: native duration cannot be reconstructed perfectly
without original recording-length metadata. The identical rule is frozen for
the later CODE test. All assigned-patient memberships and seeds stay unchanged.
