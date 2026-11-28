# Phase 6 reporting repair — no retraining or test access

On 28 November 2026, the controller was found stopped after the target grid. The writer used explicit `source_seed`, `draw_seed` and `budget` keywords followed by `**info`, which repeated those names for the full-FT engine. Python raised `TypeError` before the final report was written. The executor had already submitted all jobs and waited for them during shutdown: 576 A/B prediction archives were present, with 252 complete JSON reports and 324 missing reports. All 61 source records (22 classification and 39 transfer) were complete.

## Correction and evidence

`serialization.validated_metadata` accepts repeated fields only if their values agree. Conflicting values stop execution. The numerical source-training functions and the target path through prediction generation, exclusive array writing and code-hash verification are AST-identical before and after the patch. Only the last report-writing expression and a side-effect-free helper import changed. The original source text, original failure record, array hashes, start-descriptor hashes and existing-report hashes were recorded in a fresh private recovery directory before the fix. No original attempt marker, array, checkpoint or successful report was deleted or overwritten.

`recover_reporting` checked the full fixed 576-fit roster, current adaptation bundles and exclusion guards, source checkpoint hashes, original numerical dependencies, each prediction's A/B schema, and every original snapshot hash. It then added the 324 missing JSON reports using the unchanged stored A/B arrays and the same fixed metric implementation. All original prediction hashes and 252 existing report hashes remained identical. No optimizer, model forward pass, threshold search or test-data access ran during this operation. Synthetic tests reproduce the duplicate-key failure, reject conflicting identities, detect numerical-code changes, and verify read-only summary reconstruction.

## Information that was not recoverable

For the 324 affected target fits, final fitted-state hashes, 200-update loss traces and exact per-fit runtimes were not persisted. They are explicitly null/unavailable. They were not inferred from timestamps or fabricated. Source checkpoint metadata remains available. Prediction hashes for this affected subset were first recorded during recovery; they were not present in a successful original completion receipt. The recovered reports are transparently marked as metadata recovery.

Before any later test access, the author must review this limitation and commit the final protocol. Every target fit must still reproduce the stored A AND B predictions bitwise under its unchanged recipe. Existing state/history metadata is additionally compared where available; absent traces cannot be claimed to match. Replayed state hashes must be recorded before test signals. Any prediction mismatch stops before test access. The original failed-controller record remains failed, while a separate recovery record establishes completion of validation reporting only.

This is not a new scientific experiment, an eligibility change, a favorable rerun, test authorization or a substitute for author review. No commit, push or merge was performed.
