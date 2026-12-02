# Phase 9b analysis plan

**Exploratory, specified after Phase 9 results; validation only.** This plan is
written before computing Phase 9b summaries. No training, attribution reruns,
locked-test access, or changes to Phase 9 results are permitted.

## Inputs and authentication

Use M5 seeds 101/202/303, the existing fold-9 thresholds, and the saved Phase 9
IG, Grad-CAM and logits. Verify every recorded artifact SHA-256 in each M5
completion receipt before loading arrays. Verify the fold-9 signal/order bundle
and each source checkpoint before the deletion forward passes. Keep all original
artifacts unchanged. New per-record outputs belong only in gitignored storage.
Read only fold-9 labels and SCP codes via the existing field-projection guard.

## Lead shares and fixed territories

For each seed, record and class, sum absolute input IG over the 1,000 time points
and divide by total absolute IG across all twelve leads. Amplitude adjustment
divides this share by the corresponding share of absolute **physical mV signal**,
then renormalises across leads. Zero total attribution is undefined. A nonzero
attribution on a zero-amplitude lead makes the adjusted vector undefined; a
jointly zero numerator/denominator contributes zero. No epsilon is substituted.

Use seed-specific true positives under the frozen fold-9 thresholds. Average
available true-positive seeds within each record, then records within each
patient, then patients equally. Report eligible record, patient and seed-cell
counts and exclusions. Bootstrap patients, 1,000 replicates, seed 99102; intervals
are pointwise and conditional on the three fitted models.

Territories: inferior = II/III/aVF; high lateral = I/aVL; septal = V1/V2;
anterior = V3/V4; low lateral = V5/V6; aVR separately. Sum lead shares within
each territory. Uniform reference = number of leads / 12. Also report the
combined septal+anterior score (four leads), without double-counting it as a
seventh disjoint territory.

IMI-only excludes AMI/ASMI; AMI/ASMI-only excludes IMI. These two groups are
MI true positives; mixed-territory records are excluded only from these groups.

## Expectations fixed before Phase 9b calculation

Evaluate raw and adjusted shares separately:

- IMI-only: mean inferior share exceeds every other disjoint territory. Test
  mean inferior minus the largest other mean; lower CI > 0. Recompute the largest
  other mean in each paired patient bootstrap sample.
- AMI/ASMI-only: combined septal+anterior exceeds inferior, high lateral,
  low lateral and aVR. The same cohort-mean largest-other comparison and CI rule apply.
- CD: septal exceeds its uniform reference (2/12), lower CI > 0.
- HYP: low lateral and/or septal exceeds 2/12, lower CI > 0 for at least one.
  Report both components, including any negative result.
- NORM, all-MI and STTC: no directional territory expectation is asserted.

These are exploratory directional checks, with no multiplicity-adjusted or
confirmatory claims. A directional result is interpretable only if its class
passes the lead-deletion gate below; otherwise mark it "not faithful, do not
interpret", retaining its raw numbers and directional evidence.

## Lead deletion

Use raw IG lead ranking, with stable lead-order tie breaking. For each record and
class, zero the two highest-ranked **physical signal** leads and recompute the
unchanged source-normalised temporal/frequency inputs. Compare with two random
leads selected once per record with seed 99104; the same random pair is used for
every class and seed. Use saved baseline logits, never a new baseline inference.
Only deletion predictions may invoke the models; evaluation mode, no gradients,
unchanged parameters and BatchNorm state.

Report the probability drop among seed-specific true positives and the class
AUROC drop on **all 2,146 fold-9 records**, including negatives. AUROC is not
defined on a true-positive-only sample. Compare top deletion against random
deletion with paired patient-group 95% CIs (1,000, seed 99102). Accept faithfulness
only if both the probability-drop advantage and AUROC-drop advantage have lower
CI > 0. Otherwise flag every corresponding heart-map panel "not faithful, do not
interpret". Random-shuffle uncertainty is not separately estimated.

## Beat averages

Use NeuroKit2 0.2.13 at 100 Hz to detect and delineate lead II; additionally use
V1 for CD. Retain complete R-centred windows from -250 to +450 ms inclusive
(71 samples). Do not pad incomplete windows. Retain delineation failures and
boundary coverage counts. Use mean valid P/QRS/ST/T boundary locations relative
to R; missing boundaries remain absent.

Within each record, average absolute IG and positive view CAM across beats after
normalising each full-length lead/view map to unit total mass. Then average
available true-positive seeds, records within patient, and patients equally.
The signal curve is a patient-balanced median beat: median within each record,
then patient, then across patients. This is not an anatomical localisation.
Report participant/record/beat coverage for each class and lead.

Use the existing limb-view CAM for lead II and V1-V3-view CAM for CD/V1.
Label MI CAM "failed sanity — do not interpret". Other maps retain the existing
class-specific Phase 9 sanity status. Do not use lead-level IG to claim a
per-lead Grad-CAM explanation.

## Outputs and disclosures

T7: lead/territory shares, uniform references, intervals, sample sizes and
expectation/faithfulness status. T8: lead-deletion probabilities/AUROC and paired
advantages. Export CSV and LaTeX booktabs. Add a Phase 9b section to XAI_RESULTS.

Draw a frontal schematic with a shared colour scale, explicitly captioned:
"Lead-territory schematic of IG attribution; not anatomical localisation."
Produce beat-average panels, including CD/V1. Copy only the two explicitly
author-selected existing CD/HYP case SVGs, after checking their titles and
absence of identifiers. These two case files have no earlier recorded file hash;
record and compare their source/copy hashes now without claiming retrospective
authentication. No other individual ECG traces are published.

All new figures and tables carry the exploratory label. Preserve original
receipts and saved arrays; record a new private input/output manifest and public
source/aggregate hashes. No commit, push or merge.
