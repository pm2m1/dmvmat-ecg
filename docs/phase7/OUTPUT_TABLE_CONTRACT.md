# Phase 7 output-table addendum

This is the fixed output contract, not a completed test report or authorization
to open a locked cohort. Part A remains validation only. The adopted protocol
will bind the actual completed fits and SSL decision after validation finishes.
`phase7/output_contract.py` encodes the layouts, seven primary contrasts and
two secondary, descriptive oracle contrasts;
`phase7/tables.py` exports CSV and LaTeX booktabs without per-record fields.

## Results 1: PTB-XL fold10, previously exposed

Table1: TP/TN/FP/FN/N per class, model and seed. Table2: per-class and macro
AUROC, AP, accuracy, precision, recall/sensitivity, specificity, F1, balanced
accuracy and NPV; 95% CIs for mean fitted-model macro AUROC/AP.

Rows: scratch Flat CNN, XResNet101, scratch Five-view, chosen-SSL pretrained
Flat CNN and chosen-SSL pretrained Five-view. Five classes: NORM, MI, STTC, CD,
HYP. Use the Phase6 fold9 F1 grid/tie rule for each fit:0.05–0.95 by0.01,
ties closest to0.5 then lower threshold. Do not choose thresholds on fold10.

Existing scratch source fits are reused. Existing Phase6 frozen test predictions
may be reused only in authorized Part B after exact fit, normalization, threshold,
record-order and group-order binding checks; none is opened in Part A. Missing
historical seeds are declared, not retrained or counted as present. In particular,
the historical Flat five-class scratch collection has two seeds, not three.
P7 compares three Five-view source seeds in both arms.

Exposure: the original benchmark and Phase6 already scored fold10. Phase7 adds
predictive scoring of new pretrained models. Thus 'previously exposed' is the
correct label; calling Phase7 only the second historical evaluation would omit
the documented original evaluation. Reused scratch scores are not a fresh draw
from an untouched cohort.

## Results 2: validation, not test

Tables3a/4a: fold9 Five-view scratch, +P-inst, +P-patient, and Flat scratch,
+P-inst, +P-patient. Counts and the full metric set, per class and macro,
per seed and seed means. Fold9 threshold metrics describe the same sample that
selected their thresholds; they are not independent threshold validation.

Tables3b/4b: CODE pool A/B and Chapman A/B at128 labels. Rows: scratch Five-view
full FT, chosen-pretrained Five-view full FT, head-only, fixed random mask, and
A-selected oracle-best mask. Counts and all metrics per episode, per label and
macro, plus exact means. Report A and B separately; no pooled A/B confusion
matrix. Full/head/random use nine episodes. The oracle retains A3's explicitly
specified three sources × **one** draw, hence three episodes. Report the full-FT
rank (ordinal and tied rank) among128 masks on both splits. Do not fabricate six
extra oracle episodes to populate a nine-episode mean. Oracle masks are selected
on A. The later SSL-variant gate uses both A and B, so conditional B comparisons
are descriptive and B is not an untouched sample for variant selection.

## Results 3: other datasets, test

Tables5/6: CODE CD_strict (one label) and Chapman CD/STTC (two labels). Rows:
scratch Five-view full FT; chosen-pretrained Five-view full FT; chosen-pretrained
Five-view head-only; chosen-pretrained Flat full FT. Three source seeds × three
draws at64/128/256 labels;128 is primary and64/256 descriptive. Transfer cutoff
is fixed0.5. Counts per label and episode, exact nine-episode means, full metrics
per label/macro and95% CIs for mean macro AUROC/AP. Never invent a CODE STTC
negative column: CODE ST is sinus tachycardia.

Exposure labels: CODE **unexposed, in-network pretraining (different patients)**;
Chapman **previously exposed once, out-of-pretraining-domain**. CODE's physical
test N is determined only during authorized signal-only preparation, before
labels; Part A reports assigned membership, not unseen physical eligibility or
prevalence. Chapman locked N18025 is the adopted Phase6 physical cohort.

## Experiment4b: Table7, validation and descriptive

For each target and scratch/chosen-pretrained Five-view source family: source-
only gap in AP/AUROC, strict-code comparison, label-only and supported age/sex
case-mix reweighting, source-drop and target-recovery signal matching. Show the
associated shares and their exact denominators. Strict-code analysis is CD-only
on supported annotations; it cannot be relabelled a decomposition of a two-label
macro gap. Generic block codes remain unknown when their complete subtype is
unresolved. Report unsupported strata and subtype comparability limits. Parts
are non-additive, non-causal; a near-zero original gap has N/A share.

## Seven primary contrasts

| Contrast | Cohort | Metric/budget | Difference |
|---|---|---|---|
| P1 | CODE | AP128 | Pretrained Five-view full − scratch Five-view full |
| P2 | CODE | AP128 | Pretrained Five-view head − pretrained Five-view full |
| P3 | CODE | AP128 | Pretrained Five-view full − pretrained Flat full |
| P4 | Chapman | Macro AP128 | Pretrained Five-view full − scratch Five-view full |
| P5 | Chapman | Macro AP128 | Pretrained Five-view head − pretrained Five-view full |
| P6 | Chapman | Macro AP128 | Pretrained Five-view full − pretrained Flat full |
| P7 | PTB-XL | Macro AUROC | Pretrained Five-view − scratch Five-view |

Each row: point difference, paired95% interval, Bonferroni interval and a plain-
language verdict. Exact family confidence level:1−0.05/7=0.992857142857,
approximately99.2857%.10000 fixed bootstrap replicates, seed97211; same resample
across arms/labels/fixed fits, patients for CODE/PTB and known duplicate groups
for Chapman. No bootstrap redrawing or source-seed resampling. At least9500
finite replicates are required for an interval. Report nominal and family-wise
support separately; do not call a nominal-only contrast family-wise confirmed.

## Disclosed validation-informed pre-test amendment: S1/S2

Added after the author reviewed the validation oracle ranks/AP, before any
Phase7 test access. The seven primary contrasts and their Bonferroni family
are unchanged. The chosen SSL variant remains P-patient.

Append these rows to the **same primary-contrast output table**, including its
CSV and LaTeX exports, with `analysis_role = secondary, descriptive`:

| Contrast | Cohort | Metric/budget | Difference | Episodes |
|---|---|---|---|---|
| S1 | CODE | AP128 | P-patient A-selected Five-view oracle mask − P-patient full FT | 3 sources × draw16101 |
| S2 | Chapman | Macro AP128 | P-patient A-selected Five-view oracle mask − P-patient full FT | 3 sources × draw16101 |

Select one mask per target by mean **split-A** AP across the same three sources;
ties favor the lower index, as in the completed oracle. The split-B-best mask
is a descriptive validation ceiling only and is not selected for test.
Do not substitute nine-episode full-FT averages, per-source oracle winners,
another draw or another SSL variant. The exact mask indices and frozen modules
are generated into PHASE7_PROTOCOL.md and the amended private replay roster.

Each secondary row reports its difference and paired grouped-bootstrap 95% CI:
10000 replicates, seed97211, patient groups for CODE and existing duplicate
groups for Chapman; same resample for both arms, fixed three episodes, and the
existing finite-replicate rule. Mark Bonferroni fields **N/A** and the verdict
as descriptive, with no confirmatory success claim. Include contrast ID,
analysis role, episode count and draw seed so secondary and primary rows cannot
be conflated. The six added mask fits require the same bitwise A/B replay and
signals-only prediction sealing before labels. No fitting or test access is
authorized by this amendment.

Every per-label count row must sum exactly to N. Fractional counts are exact
means over fits, not one cohort. There is no invented macro confusion matrix;
macro rows contain metric means only. Undefined denominators are N/A, including
precision with no positive predictions. Final filenames after authorized Part B:
`FINAL_RESULTS_TABLES.md`, `tables/*.csv`, `tables_latex/*.tex` (one export pair
per table, plus per-episode appendices and primary contrasts).

The author-commit gate is unchanged. Only `CONTINUE <40-character hash>` starts
Part B; replay authentication, prediction sealing before labels and single
scoring remain mandatory. No locked data is accessed to prepare these layouts.
