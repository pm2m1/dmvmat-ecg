# Label-blind CODE padding audit plan

Exploratory, specified after Phase9f results. No training, inference, scoring, pipeline changes, cache changes or recomputation of Phase7/8 results. SSL/pool only; locked test signals are never selected. Development train/validation are overlapping subsets of those roles, so their counts must not be added to SSL/pool totals.

Before signal decoding, verify historical identity/role hashes, per-part HDF hashes and cached waveform hashes. HDF whole-file hashes are opaque integrity checks; numerical signal reads are individually gated by existing SSL/pool record assignments and HDF identities. No entire signal dataset slice. Refuse multi-record compressed chunks if selecting a row would require decoding another patient's signal. Inspect only identity/schema metadata before gating.

Project only exam/patient IDs, role and train/validation split from the frozen Phase8 development cohort, structurally skipping all outcome, diagnosis and covariate fields. Do not open exams.csv, pool labels, mortality projection tools or test caches. Use fixed saved eligible-index mappings and valid cache prefixes; unused preallocated cache tails are not records.

Raw HDF is float32, 4096samples x12leads at400Hz. For every assigned SSL/pool record measure maximal joint all-12-lead leading/trailing margins:

- (a) exact zero: every lead equals0;
- (b) exactly constant nonzero: every lead remains equal to its own edge anchor; at least one anchor is nonzero. Ignore singleton nonzero margins. Also report the union of zero and nonzero constant margins for an implied native interval;
- (c) within one **float32 storage quantisation step (ULP)**: each lead's cumulative edge range is at most the spacing at its edge amplitude (absolute value, float32; at zero use the minimum subnormal spacing). Ignore singleton nonzero margins. This is not an instrument ADC LSB: no universal original ADC step is established for the preprocessed float32 HDF. Do not invent one.

The implied native interval is4096 minus leading and trailing margins, clamped at zero if they overlap. Report exact sample-length distributions and counts below4000samples, both for all assigned records and among records accepted by the historical detector. These are diagnostic counterfactual counts, not a validated replacement eligibility rule: genuine constant endpoint signal can be removed, and publisher lengths must not be inferred as clinical truth from a tolerance alone.

Metadata-only calibration refinement, before any raw signal audit: the three permitted, hash-verified, diagnosis-stripped publisher headers use gains200 and256.4102564102564 units/mV. Thus their nominal ADC steps differ. Also report explicitly labelled sensitivity bounds using each reference-derived stored-amplitude step (1/gain times1.953125 stored units/mV):0.0076171875 and0.009765625. These are NOT verified per-record ADC steps for the entire HDF release and do not resolve the unknown universal ADC-LSB criterion. No labels, outcomes or raw signal findings chose these bounds.

Compare the unchanged historical unpad implementation (centred2800 before4000, then joint exact-zero trim; require4000) against stored eligibility. No resampling or cache rebuilding. Save per-record audit vectors and identities only gitignored.

For saved100Hz inputs, count records with joint all-12-lead exact-flat edge margins of at least50samples (0.5s), edge-length histograms, and joint internal exact-flat runs of at least50samples. Also report any-lead internal runs for comparison with Phase9f. For SSL/pool use the historical saved physical cache and the unchanged source normalisation on a temporary copy, before stochastic SSL augmentation. For Phase8 development use its actual saved normalised wave arrays. Verify the normalised cache correspondence; do not alter values. Source normalisation must match the original SSL recipes.

Choose the first five historically eligible SSL/pool HDF records, in fixed part then HDF-row order, with a newly detected joint constant/one-storage-step/reference-step-sensitivity margin of at least200native samples and implied interval<4000. No labels, outcomes or predictions inform example choice. Publish opaque aliases only, raw first/last20 samples across all12leads with float32 round-trip precision; original IDs and mappings stay private. If fewer than five such cases exist, report that limit without substituting misleading examples. Identify which criterion qualifies each example.

Outputs: aggregate CSV tables and a short PADDING_AUDIT.md, five numeric examples where available, and DATA_AMENDMENT_PADDING_DRAFT.md. Preserve earlier data, caches, predictions and results. Amend Phase9f interpretation only as requested; retain its numerical estimates and original one-directional verdict. Run pytest/Ruff and stop for author review.
