# Per-seed and per-episode results

These are aggregate fit-level exports. No participant rows, signals, individual
labels, predictions or checkpoints are included. No model was fitted or scored
for this integration. In particular, no test labels or prediction arrays were
reopened. Seeds and draws identify fits, not participants. All historical tables,
protocols, sealed prediction manifests and numerical source code are unchanged.

## Export index

Each CSV has a same-named booktabs/longtable fragment under the corresponding
`tables_latex/per_seed/` directory. The fragments require `booktabs` and
`longtable`; select columns or use a landscape page for wide tables. They are
research table exports, not an academic report or Overleaf project.

| Phase | CSV in `tables/per_seed/` | Rows | Source and interpretation |
|---|---|---:|---|
| [6](phase6/tables/per_seed/) | `table2_ptb_threshold_metrics.csv` | 78 | Published Table 1 integer counts; per seed and class, plus macro metrics |
| 6 | `table6_transfer_threshold_metrics.csv` | 972 | Published Table 5 per-episode counts; per dataset, budget, seed, draw and class, plus macro |
| 6 | `table2_ptb_ranking_metrics.csv` | 78 | Previously saved single-scoring AUROC/AP, copied without recomputation |
| 6 | `table6_transfer_ranking_metrics.csv` | 972 | Previously saved single-scoring AUROC/AP, copied without recomputation |
| 6 | `validation_ptb_counts.csv` | 90 | Existing fold-9 source validation reports: six variants × three seeds × five classes |
| 6 | `validation_ptb_metrics.csv` | 108 | Same reports; all nine metrics, including AUROC/AP and macro |
| 6 | `validation_cpsc_counts.csv` | 180 | Existing CPSC A/B reports: five variants × nine episodes × two splits × two classes |
| 6 | `validation_cpsc_metrics.csv` | 270 | Same reports; all nine metrics, including AUROC/AP and macro |
| [7](phase7/tables/per_seed/) | `table2_ptb_threshold_metrics.csv` | 78 | Published per-seed Table 1 counts; macro derived per fit |
| 7 | `table6_transfer_threshold_metrics.csv` | 540 | Published per-episode Table 5 counts; macro derived per fit |
| 7 | `table2_ptb_ranking_metrics.csv` | 78 | Unchanged per-seed AUROC/AP already published in Table 2 |
| 7 | `table6_transfer_ranking_metrics.csv` | 540 | Unchanged per-episode AUROC/AP already published in Table 6 |

Total: **12 CSVs, 12 matching LaTeX fragments, 3,984 rows in each format**.
Phase 6 Flat CNN and XResNet101 have two historical test seeds (101/202);
Base, Five-view and Five-view + M5 have three. Missing seed 303 for those two
historical controls is not invented. Transfer cells contain nine fits, sharing
the same cohort. These are not nine independent test populations.

## Sources and arithmetic

- Phase 6 test counts: [Table 1](phase6/tables/table1_ptb_test_counts.csv) and
  [Table 5 appendix](phase6/tables/table5_transfer_test_per_episode_counts.csv).
  Ranking values existed in the completed scoring operation's aggregate
  `ANALYSIS.json` `per_fit` subtree. Only that aggregate subtree was projected;
  no outcome, prediction, membership or model file was opened. Public
  [TEST_ROSTER.json](phase6/TEST_ROSTER.json) maps each saved fit to its model,
  budget and seeds. The private aggregate file remains private.
- Phase 6 validation: existing source and target aggregate reports from the
  completed validation run, projected to recipe identities and metric fields.
  No arrays or refitting were needed. The exported chain exactly matches
  [Tables 3a/4a/3b/4b](phase6/FINAL_RESULTS_TABLES.md): Base through +M5 on
  fold 9; Base/MAT, M1–M4/MAT, +M7, +M5 and M6 replacement on CPSC A/B.
  M6 here is the paper-faithful M5 placebo row, not the amended M4 Transfer Proposed.
- Phase 7: [public tables](phase7/tables/) already contain per-fit ranking
  values. Only `per seed` / `per episode` rows are selected, excluding mean
  aliases. [Validation tables 3a–4b](phase7/tables/) already publish per-fit
  counts and full metrics; they remain in their existing locations.
- Phase 8: [final tables](phase8/FINAL_RESULTS_TABLES.md) already publish
  per-seed results, including three-year count denominators and censored
  patients. No duplicate export was added.

For each observed class, TP+TN+FP+FN=N. Derived metrics are
accuracy=(TP+TN)/N, precision=TP/(TP+FP), recall=TP/(TP+FN),
specificity=TN/(TN+FP), F1=2TP/(2TP+FP+FN), balanced accuracy=(recall+specificity)/2,
and NPV=TN/(TN+FN). Undefined denominators remain **N/A**.
Macro rows average class metrics within a fit; they are not confusion matrices.
Published means average fit metrics, not metrics calculated from mean counts.
A missing metric propagates to the mean, matching the frozen strict aggregation.

## Verification and reproduction

```bash
# Public CSV arithmetic and mean checks only; no protected inputs:
uv run python scripts/export_per_seed_results.py --verify
uv run python scripts/verify_frozen_protocols.py
uv run python -m pytest -q tests/test_final_integration_exports.py
```

All **2,896** comparisons to the published Tables 2/6 and Phase 6 validation
Tables 3/4 pass; there are **zero mismatches**. Absolute tolerance 1e-9 accounts
for Phase 7's nine-significant-digit public CSV rounding. It does not alter or
re-score any value. Both phases retained per-fit test AUROC/AP; none had to be
reconstructed from test labels or scores. The default exporter additionally
needs the existing local Phase 6 aggregate reports, so public visitors should
use `--verify`. Those reports are neither downloaded nor bundled.

The historical hash manifests pin 242 (Phase 6), 299 (Phase 7) and 330 (Phase 8)
public files. Every pinned byte still matches. The unchanged legacy verifiers
also demand exact development-time inventories: on the integrated checkout,
later phases/results cause their roster checks to fail even before these exports
were added. `verify_frozen_protocols.py` checks all pinned current-tree files,
then runs each original verifier on a temporary copy of exactly its recorded
public roster. All three pass. No historical manifest was regenerated and no
original verifier was relaxed. This verifies historical preservation, not a
new authorization to execute or disclose controlled data.
