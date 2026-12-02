# Phase 9e illustrative prognosis figures: verification

Validation only; specified after Phase 9/9b/9c results. Three original first cases, E2 P-patient seed 101, plus a combined three-case figure. All four figures are saved as SVG and 300-dpi PNG and were visually reviewed. Individual PNGs are 4320 × 2220 pixels; the combined PNG is 4320 × 6240 pixels. No patient identifiers, dates, age or sex appear in the artwork.

All 472 recorded M5/E2 seed 101 array hashes, both original checkpoint hashes, the original development-wave and spectrum hashes, selected validation-cohort binding, saved Phase 8 validation-prediction hash and clinical heart-rate cache hash were checked before use. M5 outputs only advance the exact original seed 99103 case-selection RNG. No checkpoint was instantiated as a model; no forward pass, attribution, training, fitting or test access occurred. Inputs and earlier scientific outputs remain unchanged.

Title probabilities are original saved Phase 8 validation 3-year probabilities, not sigmoid-transformed Cox scores. The original saved Phase 8 and Phase 9 log-risk paths differ by at most 2.384185791015625e-7 across these three cases; no probabilities were regenerated or replaced. Case grouping remains the original Phase 9 log-risk tertile grouping. The selected high-risk death occurred within 3 years; the other two selected cases were alive at 3 years. Censored-before-3-years would be labelled unknown, not a confirmed survivor.

Time panels use physical-mV V5, first 4 seconds, with the saved V4–V6-view CAM. The first high-risk-death time map is identically zero and retained. Frequency panels use the saved full 10-second source-normalised log-spectrum averaged over 12 leads, not a recomputed 4-second spectrum or raw power spectral density. The saved NeuroKit2 heart rate supplies the HR/60 marker. Independent per-case/per-row min-max scaling is illustrative; colours are not comparable magnitudes.

The published E2 time-CAM overall sanity gate passes. Frequency-map final-stage correlations have only 67.1875% defined record/seed values; among the defined values, median absolute correlation is 0.1602245619 [0.1389735639,0.2044529095]. Frequency panels visibly state incomplete randomisation support and are not independently validated explanations. Aggregate frequency-view ablation importance is a separate finding. A pre-render check initially conflated the time gate with frequency support; its refusal occurred before clinical-input access and is recorded privately. No original gate or scientific result was changed.

Checks:
- Full pytest: 829 passed, 8 warnings; no failures on the final run.
- The initial full collection found a duplicate test-module basename. Only the new Phase 9e test was renamed; the failed log is preserved. No scientific settings changed.
- Ruff lint and format checks passed (346 files).
- Historical Phase 6/7/8 verifiers passed (242/299/330 pinned hashes).
- Four SVGs parse; four PNGs have 300-dpi metadata; all local Markdown links resolve.
- Earlier public files remain byte-identical except the appended Phase 9e note and refreshed public hash index.
- No protected inputs, arrays, checkpoints or private receipts are staged or unignored. Nothing was committed, pushed or merged.

## Label-only correction

All four figures were refreshed as SVG and 300-dpi PNG. Titles now use top/bottom predicted-risk thirds; cut-offs are 0.03309251490949816 and0.00593348051375675, respectively. The original log-risk and corresponding saved probability quantiles give exactly identical memberships. The reference is the same death-enriched validation sample: all 1,326 deaths plus 4,000 survivors. No cases were reselected and no new inference, attribution, fitting or outcome access occurred.

The footer mortality proportion is 4.32536774562548% = 4,840/111,898 with known 3-year status across published Phase 8 development train and validation counts. The 69,695 early-censored participants are excluded; this is not a Kaplan–Meier or population-risk estimate. The displayed predicted-risk ratios are 12.40× (death case), 1.00× (bottom-third survivor reference) and 11.70× (normal-ECG case), using unrounded saved probabilities. The null time-map explanation is explicit in the death-case footer. Frequency-randomisation caveats remain unchanged.

For this label correction, 335 saved E2 arrays and both checkpoint hashes were reverified. Prior case bindings and the source input hashes were reused unchanged. The existing displayed outcomes were read from the hash-verified archived SVGs; the development outcome cache was not reopened. The earlier figures, notes, source and receipts are preserved privately. The original Phase9e INPUT_VERIFICATION and COMPLETE receipts remain unchanged; separate LABEL_FIX receipts bind the revised artwork.

Final label-fix checks: 829 pytest tests passed with 8 warnings; Ruff lint/format passed; historical Phase 6/7/8 hashes passed. Eight assets were checked for SVG/PNG integrity, 300 dpi, labels and identifiers, and all four figures were visually reviewed. The public hash index was refreshed; no protected files are staged or unignored. No commits, pushes or merges.
