# DMV-MAT ECG: diagnosis, cross-hospital transfer and mortality prognosis

**Project:** Early Prediction of Cardiovascular Diseases using Deep Learning<br>
**Authors:** Parth Mishra and Mohammed Abdul Muqsith Siddique<br>
**Supervisor:** Prof. Pradeep Kumar Das, National Institute of Technology Warangal

We implemented and evaluated DMV-MAT-inspired multiview ECG networks, adaptation
controls, exhaustive freeze/adapt-mask studies and patient-linked self-supervised
pretraining. For **diagnosis and cross-hospital transfer**, the tested
DMV-MAT-style module-freezing policies did not establish an advantage over full
fine-tuning, including validation oracles over all 128 masks and experiments
with pretrained encoders. This is an empirical conclusion about these tasks and
budgets, not proof that every frozen mask is worse in every comparison. For
**prognosis**, one ECG plus age and sex improved all-cause mortality discrimination
on CODE-15%: test Harrell's C increased from **0.795** (age + sex) to **0.814**
(pretrained Five-view + age + sex; [pre-registered Phase 8 result](docs/phase8/FINAL_RESULTS_TABLES.md)).
A later-found preprocessing bug left zero padding in about 61% of CODE ECGs;
in a post-hoc sensitivity analysis the ECG's added value was in the same
direction but not statistically confirmed in correctly recorded ECGs, while the
benefit of pretraining held in both groups
([padding audit and split-specific scope](docs/phase7/PADDING_AUDIT.md),
[Phase 8-S results](docs/phase8/PADDING_SENSITIVITY_RESULTS.md)). Here
“correctly recorded” means unpadded under the audit's joint exact-zero rule,
not a comprehensive recording-quality assessment. These research results do
not establish clinical deployment readiness.

## Start here

- [Research summary](docs/FINAL_RESEARCH_SUMMARY.md) and [original project overview](docs/PROJECT_RESULTS_SUMMARY.md)
- [Architecture](docs/ECG_ARCHITECTURE.md) · [source code](src/dmvmat_ecg/) · [configurations](configs/)
- [Phase 6 complete comparison](docs/phase6/FINAL_RESULTS_TABLES.md)
- [Phase 7 pretraining and transfer](docs/phase7/FINAL_RESULTS_TABLES.md)
- [Phase 8 mortality prognosis](docs/phase8/FINAL_RESULTS_TABLES.md)
- [Phase 8-S padding sensitivity](docs/phase8/PADDING_SENSITIVITY_RESULTS.md) · [padding data amendment](docs/phase7/DATA_AMENDMENT_PADDING.md)
- [Phase 9 explainability (validation only)](docs/phase9/XAI_RESULTS.md)
- [Per-seed / per-episode exports and provenance](docs/PER_SEED_RESULTS.md)
- [Consolidated confusion counts](docs/CONFUSION_MATRICES.md)
- [Reproducibility](docs/REPRODUCIBILITY.md) · [synthetic tests](tests/)

Academic reports, Overleaf projects, participant data, predictions and fitted
checkpoints are excluded. Published CSVs and LaTeX fragments contain aggregate
research tables; LaTeX table fragments are not the academic submission source.

## Model and research question

The starting inspiration is **Cui et al., “Deep Multiview Module Adaption
Transfer Network for Subject-Specific EEG Recognition,” IEEE TNNLS, 2025**
([paper DOI](https://doi.org/10.1109/TNNLS.2024.3350085),
[upstream implementation](https://github.com/YangLibuaa/DMV-MAT)). We ask whether
selectively adapting representations can improve ECG transfer with few target
labels. The original five-view ECG model is an adaptation of the idea, not an
exact reproduction of the EEG network or a demonstrated novel algorithm.
Phase 6 separately implements **DMV-MAT base (re-implemented from the paper)**;
its assumptions and differences from released code are documented in the
[base fidelity review](docs/phase6/BASE_FIDELITY_REVIEW.md).

![Five-view ECG architecture](docs/images/architecture.png)

The report-model Five-view CNN has **212,261 parameters** for five outputs.
Each of five encoders produces a 64-dimensional embedding; concatenation is
followed by fusion layers of width 128 and 64 and a sigmoid prediction head.
The seven selectable modules are the five encoders and two fusion modules;
the prediction head remains trainable. Freezing includes BatchNorm running
statistics. The views are:

| View | ECG representation |
|---|---|
| Limb | I, II, III, aVR, aVL, aVF |
| Early precordial | V1–V3 |
| Late precordial | V4–V6 |
| Temporal | Lead II, across-lead RMS, mean absolute first difference |
| Frequency | Twelve Hann-window log spectra, 0.5–40 Hz |

These are overlapping representations of the same ECG, not independent clinical
measurements. Five-class PTB-XL outputs are NORM, MI, STTC, CD and HYP. Transfer
uses frozen CD/STTC annotation proxies; CODE's single diagnostic endpoint is
CD_strict = 1dAVb OR RBBB OR LBBB. CODE `ST` is sinus tachycardia, not STTC.
Phase 8 uses survival heads and **all-cause mortality**, a distinct outcome.

## Results by experiment and phase

Each linked report defines its population, denominators, seed counts,
comparators and uncertainty. AP is average precision, not accuracy. Numbers
below are rounded from the committed results; cohorts and endpoints differ.

| Study | Published finding | Results |
|---|---|---|
| Experiment 1: PTB-XL, five classes | Two-seed Five-view AUROC **0.921**, AP **0.814**; Flat **0.917 / 0.807**; larger XResNet **0.930 / 0.828** | [Report](docs/EXPERIMENT_RESULTS.md) |
| Experiment 2: internal age transfer | Pre-specified primary at 512 labels: selective A AP 0.798059 vs full fine-tuning (Full-cost) 0.804339; ΔAP −0.006279, 95% CI [−0.009009, −0.003350]: full fine-tuning better; no selective benefit. | [Locked pilot](docs/phase2/INTERNAL_PILOT_LOCKED_EVALUATION_RESULTS.md) |
| Experiment 3: zero-shot hospital shift | Threshold-free survey of **1,930 CPSC**, **9,013 Chapman–Ningbo**, **2,040 Georgia** ECGs; annotation and signal shifts limit interpretation | [Feasibility results](docs/phase3/CROSS_HOSPITAL_FEASIBILITY.md) |
| Experiment 4: CPSC adaptation | At 128 labels, full FT AP **0.651** versus selective **0.604**; selective − full **−0.047**, 95% CI **[−0.053, −0.041]** | [Verified V2 results](docs/phase3/PHASE3B_LOCKED_EVALUATION_RESULTS_V2.md) |
| Phase 4A: 128-label oracle | **1,152 fits**, all 128 masks; full FT ranked **1/128 on A and B**, B AP **0.645089** | [Oracle](docs/phase4/ORACLE_MASK_RESULTS.md) |
| Phase 4B: validation controls | 64-label A-selected oracle, AdaBN, LP-FT and L2-SP did not establish a benefit; aligned + full FT had exploratory ΔAP **+0.021584** at 128, pointwise 95% CI **[+0.004333, +0.038866]**, multiplicity-adjusted CI includes zero | [Validation](docs/phase4/PHASE4B_RESULTS.md) |
| Phase 4C: pre-registered CPSC | Aligned − plain retrain ΔAP **+0.010005**; placebo − plain **+0.010848**; aligned − placebo **−0.000843**, 95% CI **[−0.006432, +0.004959]** | [Confirmatory results](docs/phase4/PHASE4C_RESULTS.md) |
| Phase 5: ten-seed replication | Georgia placebo − plain ΔAP **+0.004347**, hierarchical 95% CI **[−0.013911, +0.021064]**; benefit **not replicated** | [Georgia results](docs/phase5/PHASE5_GEORGIA_RESULTS.md) |
| Phase 6: paper base, ablation, three hospitals | PTB Five-view+M5 AUROC **0.924171**; transfer Proposed − Five-view AP: CPSC **+0.031993**, Georgia **+0.013066**, Chapman **+0.002012** (Chapman 95% CI crosses zero) | [Tables and eight contrasts](docs/phase6/FINAL_RESULTS_TABLES.md) |
| Phase 7: CODE pretraining | P-patient full − scratch AP: CODE **−0.035640**, Chapman **−0.009666**; pretrained head-only was worse than pretrained full FT. PTB AUROC Δ **+0.001960**, adjusted CI crosses zero | [Tables and seven contrasts](docs/phase7/FINAL_RESULTS_TABLES.md) |
| Phase 8: mortality prognosis | Age+sex C **0.795312** → pretrained ECG+age+sex **0.814242**; Δ **+0.018930**, Bonferroni 98.75% CI **[+0.007282, +0.031160]** | [Survival and three-year tables](docs/phase8/FINAL_RESULTS_TABLES.md) |
| Phase 8-S: padding sensitivity (post-hoc) | Unpadded P1 ΔC **+0.0128316995**, 98.75% CI **[-0.00793039675, +0.0328176394]**: **not shown in unpadded ECGs**. P3: padded **+0.00809426129 [0.00144071638, 0.0146977676]**; unpadded **+0.0090127904 [0.000334442272, 0.0178344664]**, both 98.75% CIs above zero | [Results](docs/phase8/PADDING_SENSITIVITY_RESULTS.md) · [Exact contrasts](docs/phase8/tables/padding_sensitivity_contrasts.csv) |
| Phase 9: explainability (validation only) | Lead/view importance supported at the stated scope; beat timing remains method-dependent. MI lead-deletion faithfulness failed; prognosis associations and recording-quality checks are descriptive | [XAI results and corrections](docs/phase9/XAI_RESULTS.md) |

![Original PTB-XL comparison](docs/images/ptbxl_comparison.png)

*Original Experiment 1 two-seed comparison; it is not the later three-seed
Phase 6/7 table. Larger XResNet is not capacity-matched to the compact models.*

### What the comparisons support

- Freezing did not establish a reliable advantage over full FT. At 64 labels,
  one mask had a slightly higher descriptive B mean; this was not an
  independently selected winner. With pretraining, the A-selected oracle's
  Chapman test advantage was **+0.001295**, 95% CI **[−0.000634, +0.003224]**,
  descriptive only. The CODE oracle contrast was negative.
- Placebo source–source MMD supported a regularisation interpretation on CPSC;
  incremental target alignment was not established. The ten-seed Georgia
  replication was inconclusive. Phase 6 Transfer Proposed means **M4 +
  target-free placebo MMD + full FT**; the separate PTB in-domain variant is M5.
- P-patient SSL did not improve the registered diagnostic transfer comparisons.
  It helped mortality prognosis relative to scratch (C difference **+0.008363**,
  adjusted 98.75% CI **[+0.002992, +0.013836]**). ECG alone versus age+sex and
  Five-view versus Flat were inconclusive in Phase 8
  ([original contrasts](docs/phase8/FINAL_RESULTS_TABLES.md)). The P3 pretraining
  benefit also held in both padded and unpadded subgroups: both 98.75% lower
  bounds were above zero in the post-hoc sensitivity analysis
  ([subgroup contrasts](docs/phase8/tables/padding_sensitivity_contrasts.csv)).

## Explainability (Phase 9)

View-ablation tests supported clinically expected lead-group importance: limb
leads for inferior MI and precordial leads for anterior MI
([MI territory ablation](docs/phase9/tables/T3_MI_territory.csv)). Lead-share and
ablation/deletion evidence supported V1–V2 for conduction disturbances and
V4–V6 for ST/T changes
([view ablation](docs/phase9/tables/T1_view_importance.csv),
[lead shares](docs/phase9/tables/T7_lead_territory_shares.csv),
[deletion tests](docs/phase9/tables/T8_lead_deletion_faithfulness.csv)). MI's
lead-wise IG deletion check failed faithfulness, so its lead heatmaps are not
interpreted; MI view ablation and lead-wise saliency are distinct evidence.

Where in the beat the model looks could not be reliably established: Grad-CAM
and Integrated Gradients disagreed relative to normal ECGs, gradient alternatives
failed some class-specific sanity checks, and both attribution methods can
favour the QRS complex
([Wagner et al., 2024 and the Phase 9c correction](docs/phase9/XAI_RESULTS.md#correction-to-earlier-overlap-interpretations),
[method-bias controls](docs/phase9/tables/T10_method_comparison_and_signed_IG.csv)).
Lead/view importance does not establish anatomical localisation or causal
reasoning.

For mortality, the frequency view and age contributed most
([prognosis importance](docs/phase9/tables/T5_prognosis_importance.csv)). Predicted
risk was associated with sinus tachycardia, AF, AV block and bundle-branch blocks,
adjusted for age and sex. In a descriptive validation analysis, ECG risk added
discrimination beyond age, sex and heart rate; this was an apparent validation
refit, not independently evaluated performance
([label associations and HR-adjusted comparisons](docs/phase9/tables/T11_prognosis_labels_and_HR_adjustment.csv)).
Removing the frequency view hurt more in unpadded than padded validation ECGs
(ΔC **0.0489674035** versus **0.0151094299**;
[saved-ablation sensitivity](docs/phase8/tables/padding_sensitivity_validation_frequency.csv)).
Its importance was therefore not confined to padded inputs; this comparison
does not establish a causal explanation. Phase 9 was pre-specified but not
pre-registered; 9b–9f are exploratory
([fixed plan and execution disclosure](docs/phase9/XAI_RESULTS.md),
[exploratory corrections](docs/phase9/XAI_RESULTS.md#phase-9c--explanation-corrections)).

![Illustrative validation Grad-CAM triptychs for NORM, STTC, CD and HYP](docs/phase9/figures/triptych/diagnosis_four_class_triptych.png)

*Fixed validation examples; view-level maps with per-case colour scaling.
MI is omitted because its Grad-CAM sanity check failed. These panels illustrate
the saved maps; they do not validate within-beat timing
([figure scope](docs/phase9/XAI_RESULTS.md#phase-9d-illustrative-figures)).*

See the [lead-importance contrasts](docs/phase9/figures/lead_importance_heatmap.svg)
and [beat-averaged saliency with class-versus-NORM controls](docs/phase9/figures/beat_averaged_saliency.svg).

## Pre-registration, sealing and disclosed departures

For the original Phase 6–8 primary evaluations, protocols were committed before
each phase's authorized test operation. One registered primary scoring operation
**per study**, with the disclosed recovery below, does not mean a cohort was
used only once across the entire research history. Phase 8-S is an additional
post-hoc secondary analysis specified after the original mortality results were
known; Phase 9 is validation-only and does not claim committed pre-registration.
PTB-XL fold 10, CPSC, Georgia and later Chapman were reused; they are not all
pristine validations. For those primary evaluations, signals-only predictions
were hashed before the operation's outcome access, with bitwise validation
replay required for the registered roster. Phase 8-S reused the original sealed
predictions and sealed signal-only padding flags before opening the outcome
cache ([secondary protocol](docs/phase8/PADDING_SENSITIVITY_PROTOCOL.md)).

| Phase | Protocol / amendment commit | Sealed prediction-manifest SHA-256 |
|---|---|---|
| 6 | `33e5f96df2cd5da720566d9446642750bf33169a` | `da2f51f0f57df85680682e142d9f2eee9c1f6516a032a2db5d9c96b4dfeda0b1` |
| 7 | `72df474770d7d61e2f149226840bfbf6cb43f4ac` | `c51e89e9561db4daa3ed40709e9e9e6a3b49b9034f89c7f82cbf447eeddb5934` |
| 8 | Original `99af645b8719c25c199451585c6ea8ab5bca573f`; recovery `5cc4d649631a9574156982fa8e5f4636cbee9b0d` | `7aaf1af07cd5640ea4a76ed44d78591fcb5d2f4fde73b9e63f266ac353ab7af3` |

Disclosures are part of the results, not removed after completion:

- Phase 6 [Amendment 1](docs/phase6/PROTOCOL_AMENDMENT_1.md): author-selected
  transfer recipe after validation and earlier CPSC/Georgia test exposure;
  [Amendment 2](docs/phase6/PROTOCOL_AMENDMENT_2.md): label-blind Chapman
  physical eligibility correction, N=18,025. Failures and frozen arrays retained.
- Phase 7 [units amendment](docs/phase7/UNITS_AMENDMENT.md): publisher-reference
  evidence fixed conversion to **1024/2000 mV per stored unit**. Descriptive
  S1/S2 oracle contrasts were added after validation ranks were seen, before
  test access; they are outside the seven-primary Bonferroni family.
- Phase 8 [scoring recovery 1](docs/phase8/SCORING_RECOVERY_AMENDMENT.md): the
  initial attempt decoded outcomes and computed one model's metrics in memory
  before a float32/float64 probability-authentication failure. No metric was
  exported or viewed, as documented in the amendment. An author-committed fix
  preceded one disclosed scoring recovery using unchanged sealed predictions
  and the same cohort. This is **not** described as outcomes never having been
  read before the recovery.

- CODE [padding data amendment](docs/phase7/DATA_AMENDMENT_PADDING.md) and
  [label-blind audit](docs/phase7/PADDING_AUDIT.md): the centred 4,000-sample
  check returned before maximal joint exact-zero trimming and could retain
  padding inside the accepted window. Accepted model inputs are therefore not
  guaranteed to contain ten real seconds of ECG. All compared models shared
  identical original inputs. No historical primary result, pipeline, cache,
  model or prediction was recomputed or replaced; Phase 8-S adds explicitly
  labelled subgroup scoring of the original sealed predictions
  ([secondary results](docs/phase8/PADDING_SENSITIVITY_RESULTS.md)).

Scope under the maximal joint exact-zero rule (native interval below 4,000 samples):

| Split / unit | Flagged among originally eligible | Eligible denominator | Source |
|---|---:|---:|---|
| SSL / exams | 141417 | 233917 | [Audit](docs/phase7/PADDING_AUDIT_SUMMARY.csv) |
| Pool / exams | 19909 | 33327 | [Audit](docs/phase7/PADDING_AUDIT_SUMMARY.csv) |
| Development train / first exams | 89207 | 145299 | [Audit](docs/phase7/PADDING_AUDIT_SUMMARY.csv) |
| Development validation / first exams | 22277 | 36294 | [Audit](docs/phase7/PADDING_AUDIT_SUMMARY.csv) |
| Phase 8 test / first exams | 28024 | 45342 | [Sensitivity subgroups](docs/phase8/tables/padding_sensitivity_subgroups.csv) |

Development train/validation are overlapping first-exam subsets of the SSL/pool
partitions, not additional independent records. The audit covered SSL/pool and
development signals; the later Phase 8-S test flags were sealed signal-only
before outcome-cache access. “Unpadded” is this exact-zero criterion, not a
certificate of otherwise correct recording. The subgroup interaction was
inconclusive; the analysis does not establish that padding caused the overall
ECG benefit ([interpretation and limits](docs/phase8/PADDING_SENSITIVITY_RESULTS.md)).

All 242/299/330 historical public bindings remain unchanged. See
[hash verification semantics](docs/PER_SEED_RESULTS.md#verification-and-reproduction)
for checking those frozen inventories after later phases add files.

## Datasets and access

Obtain data independently from the publishers; follow each release's conditions,
attribution, patient-privacy and derivative-disclosure requirements. Data and
fitted models are not included in this repository.

| Dataset | Source | Role |
|---|---|---|
| PTB-XL v1.0.3 | [PhysioNet](https://physionet.org/content/ptb-xl/1.0.3/) | Official folds 1–8 training, 9 validation, 10 test |
| CPSC, Georgia, Chapman–Ningbo | [CinC 2021 v1.0.3](https://physionet.org/content/challenge-2021/1.0.3/) | Hospital transfer; frozen pool/test memberships and duplicate handling |
| CODE-15% | [Zenodo record 4916206](https://zenodo.org/records/4916206), CC BY 4.0 | Patient-partitioned SSL, diagnosis and mortality prognosis |

See [download instructions](data/README.md),
[CODE audit and citation](docs/phase7/DATA_CODE15.md), and
[mortality cohort](docs/phase8/DATA_AND_COHORT.md). No one-command public
reconstruction of the historical empirical study is promised: restricted inputs,
local membership records, authenticated checkpoints and consumed-operation
receipts are not distributed. Synthetic tests verify software behavior, not
clinical performance.

## Environment and checks

The recorded environment uses Python **3.12**, CPU float32 and the pinned
`pyproject.toml` / `uv.lock` dependencies. Numerical replay is environment-sensitive;
CPU/GPU or library changes need not be bitwise identical.

```bash
uv sync --frozen
uv run python -m pytest -q
uv run ruff check src scripts tests
uv run ruff format --check src scripts tests
uv run python scripts/export_per_seed_results.py --verify
uv run python scripts/verify_frozen_protocols.py
```

These checks require no clinical datasets or test scoring. Research execution
entry points are documented in [reproducibility](docs/REPRODUCIBILITY.md) and
each phase's protocol. Running historical locked evaluation scripts again is
not part of the verification instructions.

## Repository layout and branches

| Path | Contents |
|---|---|
| `src/dmvmat_ecg/` | ECG preprocessing, networks, transfer, SSL, survival, statistics and access guards |
| `scripts/` | Research entry points and aggregate-only integration verifiers |
| `configs/` | Versioned scientific settings |
| `tests/` | Invented-data tests of models, masking, metrics and execution safeguards |
| `docs/phase2/`, `docs/phase3/` | Internal transfer, hospital survey and CPSC adaptation |
| `docs/phase4/`, `docs/phase5/` | Mask oracles, matched pretraining controls and replication |
| `docs/phase6/`, `docs/phase7/`, `docs/phase8/` | Protocols, amendments, final aggregate CSV/LaTeX tables and figures |
| `docs/phase9/` | Validation-only explanations, exploratory corrections, aggregate tables and illustrative figures |
| `figures/`, `docs/images/` | Public research visualizations |

| Branch | Research record |
|---|---|
| `main` | Integrated public research history |
| `final-integration` | Aggregate per-fit exports and final README integration |
| `final-integration-2` | README integration of Phase 9 and Phase 8-S; author-controlled main integration |
| `phase3-cross-hospital` | Earlier hospital-transfer development |
| `phase4-oracle-masks`, `phase4b-adaptation`, `phase4c-confirm` | Oracle, validation controls and CPSC confirmation |
| `phase5-replication` | Multi-seed Georgia replication |
| `phase6-final` | Frozen full-comparison and ablation record |
| `phase7-pretrain` | Frozen pretraining, label/signal analysis and diagnostic test record |
| `phase8-prognosis` | Frozen mortality development, protocol, recovery and results record |
| `phase9-xai` | Phase 9 explainability, padding audit and Phase 8-S sensitivity |

Integration does not rewrite the frozen phase branches. Raw datasets,
per-record labels/scores, checkpoints, operational manifests and academic
submission files remain gitignored/local.

## Limitations, licence and citation

The Base is re-implemented from the paper; unspecified choices are disclosed.
Annotation proxies and automatic CODE labels are not adjudicated disease truth.
Repeated test-cohort exposure limits confirmatory interpretation. Three
supervised seeds do not estimate the variance of SSL, which used **one seed per
architecture/variant**. Shared target participants across episodes are not
independent cohorts. Phase 8 predicts **all-cause mortality**, not cardiovascular
cause-specific death; censoring, first-exam exclusions and observational
confounding remain. No model here is established as a clinical screening system.

Code is **GPL-3.0-only**, see [LICENSE](LICENSE). Adapted XResNet code retains its
upstream attribution ([benchmark source](https://github.com/helme/ecg_ptbxl_benchmarking),
revision `cdbf4e66d7e57d9b6a2657b6024716212b8d0afa`). Dataset and paper licences
are separate from the repository's software licence.

When referring to this project, cite **Parth Mishra and Mohammed Abdul Muqsith
Siddique, _Early Prediction of Cardiovascular Diseases using Deep Learning_,
NIT Warangal, 2026**, with the repository URL and the specific commit/phase used.
Also cite Cui et al.'s DMV-MAT paper, the dataset publications, and relevant
upstream software; CODE's publisher citation is recorded in the data audit.
