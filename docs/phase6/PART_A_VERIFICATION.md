# Phase 6 Amendment 1 — Part A verification

Status: **PART A COMPLETE; STOP FOR AUTHOR COMMITMENT**. No Part B authorization, test access, test-prevalence calculation, study training, inference or authentication replay occurred. Synthetic unit-test optimization/inference is invented-data verification only.

## Evidence and roster

- The 128-label AP/AUROC table was recomputed from existing A/B arrays for all seven requested methods and three target datasets. Each comparison requires all nine fixed source×draw episodes; metric reconciliation tolerance is1e-12.
- All27 aligned source records were examined;10 meet best-epoch≤3 or macroAUROC<.85. None was removed or replaced.
- The original M5 INCLUDE and M6 DO_NOT_INCLUDE decisions, original validation report, arrays, checkpoints and failed/repaired-operation records remain unchanged. Author Amendment1 changes the transfer-model definition prospectively before this Phase6 test evaluation and explicitly discloses prior cohort exposure.
- TEST_ROSTER contains31 existing source states (13 classification,18 transfer) and324 target replays, not the entire576-fit validation grid. Source training count is0. Ablations remain validation-only.108 roster fits require the post-success label “arrays replayed, traces unavailable”; no replay has yet occurred.
- Recorded target timing covers243 fits;81 missing runtimes use explicitly labeled matched donor estimates. Nominal replay wall time is1.18h at3 workers×4 threads, with overhead excluded and no guarantee.

## Tests and lint

Final full-suite command: `.venv/bin/python -m dmvmat_ecg.phase6.synthetic_checks -q` — **623 passed,0 failed**,60.73s. The runner denies real project private/data/results storage. An initial standard-input launch passed622 tests but failed the multiprocessing test because spawn could not reopen `<stdin>`; the module-based rerun resolved that harness failure without changing the stage-lock implementation.

Ruff: `.venv/bin/ruff check src tests` — PASS. Formatting check of Phase6 code/tests and the modified Phase5 fixture — PASS. Nonfatal warnings: existing WFDB/pandas deprecations, CPU-count fallback, invented one-class metric and tensor-conversion warnings, and pytest temporary-directory cleanup warnings. No scientific calculation was modified to silence a warning.

The older Phase5 confirmation test fixture now points its contract/provider operation directory at a temporary invented location, preventing checks of the real consumed-operation marker. Production Phase5 evaluation code is unchanged.

## Git, privacy and preservation

Read-only git/index inspection: index empty; no commit, push or merge. Only public Phase6 development files and the test-isolation fixture are changed. No new private/data/checkpoint/prediction/array/PDF file is staged or listed as an unignored change.358 explicit protected paths—including all31 roster checkpoints,324 validation prediction files, the paper PDF, private binding and raw-data root—pass git-ignore checks.

The original validation report, archived pre-amendment protocol, all324 selected prediction files and their existing reports were hash-checked unchanged after amendment construction. New private bindings remain under the ignored validation-operation directory. Public hashes contain public code/docs/configuration/dependency paths only; source/data fingerprints, participant rows and checkpoint contents are excluded.

## Hard gate

The author commits the frozen PartA files. Only an exact message `CONTINUE <40-character commit hash>` authorizes PartB consideration. Other replies do not authorize it. Committed protocol/amendment/code/hash checks and all bitwise validation replays must pass before any test signals, and the complete prediction manifest must exist before any test labels. No automatic commit or evaluation is performed here.
