# Phase 6 — prospective validation-only development plan

Status: DEVELOPMENT ONLY. This file precedes Phase 6 real-data computation. No test access is authorized. The final test protocol is not ready for adoption until every required validation fit, source binding and Proposed decision is complete.

## Fixed scope

Branch `phase6-final`, created from `phase5-replication` at `e941711`. Earlier code, models, results, ledgers and protocols remain unchanged. New code lives under `src/dmvmat_ecg/phase6`, new aggregate reports under `docs/phase6`; all inputs, labels, memberships, fitted weights and per-record predictions remain gitignored. Never open PTB-XL fold 10 or any CPSC/Georgia/Chapman test signal, label, prediction or derived metric during development. Existing training/validation inputs and source checkpoints may be read only through explicit allowlists. Test ID hashes are exclusion metadata only.

## Architecture and source schedules

Five-class PTB-XL: folds 1–8 train, fold 9 validation; seeds 101/202 reused where exactly identical, with fixed third seed 303 for the three-seed ablations. Source schedules remain 50 epochs, batch 128, AdamW lr 0.01, betas (0.9,0.99), eps 1e-8, weight decay 0.01, OneCycle pct_start .3/div25/final_div10000 and earliest maximum fold-9 macro AUROC checkpoint selection. The historical report model and baselines must be hash authenticated rather than fitted again. Five-class tasks use BCE/sigmoid instead of the original mutually exclusive EEG classification task; this necessary task change is explicit.

Transfer: sources 15101/15102/15103, draws 16101/16102/16103, original nested 64/128/256 budgets and source-only normalization. Use 200 target updates, replacement batch 32, AdamW 3e-4 constant, weight decay .01, betas (.9,.99), eps 1e-8. Head always trainable; frozen modules retain parameters AND BN statistics. Target A/B stay disjoint from all optimization draws; unlabelled target pretraining excludes A/B and ignores labels. Save validation A/B predictions and final-state hashes/200-update traces for future bitwise replay; no new test operation is implemented in development code.

Architecture ladder: Base = user-specified shallow/deep MI branches on 12x1000 and concatenated linear head; M1 replaces these branches with three existing compact lead-group encoders (6/3/3 leads, 64 embeddings), M2 adds the existing temporal representation/encoder, M3 adds the existing frequency representation/encoder, M4 adds the existing 128/64 fusion modules (exact report model). M5 replaces compact view encoders with two stride-2 k7 stages, each with a 1x1 bottleneck and parallel k3/k9/k21 residual paths; fixed capacity matching is by parameter count, never validation performance. Publish exact counts after construction.

M5 capacity fixed before real training: 42 channels, a 13-channel bottleneck and three 14-channel branches in each residual stage; 214,771 five-class /214,576 two-class parameters, versus 212,261 /212,066 for M4. This is approximately 1.2% overhead, chosen by parameter arithmetic only. The two task label definitions remain distinct: five-class PTB uses the official broad diagnostic superclasses, whereas transfer uses the preserved restricted CD/STTC SCP/SNOMED proxy unions. The latter are not obtained by slicing the broad five-class label array. Preserve each original task's labels and report this semantic limitation.

The original released MI scripts import architecture/MMD/GMM implementations that are not supplied in that MI directory. The released MI selector uses ratio decisions and Jensen–Shannon scoring; the seizure branch references GMM. Do not falsely describe a new ECG/MMD/GMM implementation as a verified unchanged execution of that release. Confirm Fig. 2 and Algorithm 1 against an accessible primary paper before certifying Base fidelity. Any necessary padding, pooling, dropout, multilabel geometry, score scaling, GMM cluster orientation or missing-class behavior must be explicit before its real fits.

## M6 clarification adopted from the user's amendment

Exact label: **M6: replace source–target MMD with target-free MMD regulariser**. Lambda 0.1; the Phase 4C two-independent-PTB-batch recipe. This is a replacement, not an additive loss. All other settings in that row are unchanged. M7 replaces MAT/GMM module selection with full fine-tuning. M6 sources are hospital-independent; hash-identical existing Phase 4–5 sources must be reused. Sources trained with target-domain MMD cannot be relabeled as target-free.

## Proposed selection, before any test access

Start with M1–M4 + M7. Add M5 only if the paired three-seed fold-9 mean macro AUROC AND AP improve and the 10,000-replicate paired patient bootstrap lower bound exceeds zero for at least one metric. Fixed bootstrap seed 80201; equal seed means, shared patient resamples, percentile 95% bounds; unsupported replicates reported, minimum 9,500 finite replicates, no redrawing. This chooses architecture only on fold 9.

Then assess M6 against the same chosen architecture's source–target-MMD pretraining/full-FT row. Add it only if mean macro AP improves on **both A and B in all three targets**. This conservative explicit interpretation prevents choosing a favorable split after inspection; no significance gate is added to the user's mean-improvement rule. Incomplete/undefined evidence means UNRESOLVED, never an automatic acceptance or rejection. Record every candidate result, including unsuccessful variants.

## Target bundles

Reuse the adaptation-only CPSC and Georgia bundles and exact A/B/draw memberships, with record-ID exclusion guards. Build a new Chapman–Ningbo adaptation-only bundle: preserve Experiment 3 canonical native-duplicate groups and physical preprocessing; all previous survey records go to the pool. Split the remainder label-blind using the Phase 5 deterministic group assignment seed 79101. Decode labels only after pool membership is fixed and only for pool files. Test counts, not prevalence, may be reported before commitment. Use the Phase 5 draw seeds/nesting and validation-allocation seed 79102, 500 records each A/B excluding the union of every draw. Fail on unknown training labels, overlaps or changed historical physical eligibility; do not redraw or silently drop.

## Outputs and hard stop

Development tables include per-label and macro AUROC/AP/accuracy/precision/recall/specificity/F1/balanced accuracy/NPV and per-label counts. PTB uses historical fold-9 F1 threshold grid .05–.95 step .01, tie nearest .5 then smaller; transfer uses fixed .5. These are validation results, never test tables. Unknown outcomes stay masked and undefined denominators are N/A. Counts sum to the observed denominator; no fabricated negatives.

Write `PHASE6_VALIDATION_RESULTS.md` and, only after all evidence is complete, the final Proposed definition and `PHASE6_PROTOCOL.md` with Tables 1–6 layouts, multiplicity, shared 10,000 paired bootstrap rules, replay authentication, prediction sealing before labels and single-evaluation rules. Historical test use must be acknowledged (PTB once, CPSC twice, Georgia once; new Chapman split). STOP for author commit and explicit continuation. Do not commit, push or merge.
