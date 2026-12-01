# Phase 6 — validation development

The baseline is **DMV-MAT base (re-implemented from the paper)**. The authorized reference PDF and reading artifacts stay in gitignored private storage. No paper figures are redistributed.

- [BASE_FIDELITY_REVIEW.md](BASE_FIDELITY_REVIEW.md): Fig. 2, MAT equations, Algorithm 1, every numerical/ECG/multilabel assumption, and differences from the released MI scripts.
- [PHASE6_VALIDATION_PLAN.md](PHASE6_VALIDATION_PLAN.md): prospective validation rules. Its original missing-paper condition is resolved by the fidelity review; the original file remains unchanged because live classification fits bind its hash.
- [PHASE6_VALIDATION_RESULTS.md](PHASE6_VALIDATION_RESULTS.md): completed validation results only. Pending fits have no invented results. Broad five-class benchmark labels and restricted two-proxy transfer labels are separate tasks.
- [PHASE6_PROTOCOL.md](PHASE6_PROTOCOL.md): Amendment 1 awaits author commitment. The exact continuation message, hash checks and bitwise replay authentication are required before test access.
- [PROTOCOL_AMENDMENT_1.md](PROTOCOL_AMENDMENT_1.md): the author's post-validation, pre-test override. Transfer Proposed is **M4/placebo λ.1/full FT**; **Five-view + M5** is the separate PTB-XL in-domain variant. The original gate outcomes and paper-faithful validation ablation remain unchanged.
- [TEST_ROSTER.json](TEST_ROSTER.json): only 31 existing source states and 324 target-authentication replays for Tables 1/2/5/6. All ablations remain validation-only. Fit identities are not participant identifiers.
- [PROTOCOL_HASHES.json](PROTOCOL_HASHES.json): public protocol, amendment, code, tests and dependency fingerprints, without private source/data fingerprints.

## Completed validation stages

All 22 classification source records, 39 transfer-source records and 576 target-validation arrays are complete. There is no remaining training queue. Do not launch duplicate grids. The final Proposed decision and validation tables are in the validation report; the test protocol is ready for author review, not test execution.

The validation report records the **original** gate decision (M5 aligned/full FT). Amendment 1 supersedes its transfer-model choice, not its recorded measurements. This is an explicit post-validation deviation; do not regenerate the original writer over the author-amended protocol. Its overwrite guard now refuses that operation. CPSC/Georgia are previously exposed test cohorts; Chapman is the only unexposed external predictive test and the main external claim rests there.

The original controller failed during report serialization after all arrays had been saved. A metadata-only repair completed 324 missing reports, left the 252 existing reports and all 576 arrays unchanged, and performed no fitting or inference. Some target state/loss/runtime metadata was lost; [REPORTING_RECOVERY.md](REPORTING_RECOVERY.md) documents the limitation and required future replay safeguards. The original failed operation remains failed and unchanged; the separate repair-completion evidence is private/gitignored.

The paper-based transfer stages are `python -m dmvmat_ecg.phase6.paper_pipeline transfer-sources --workers 3` and `python -m dmvmat_ecg.phase6.paper_pipeline targets --workers 3`, after the architecture gate. The provisional transfer entry points in `pipeline` are disabled. Real MAT uses `paper.py`, not the earlier synthetic prototype in `transfer.py`.

`python -m dmvmat_ecg.phase6.finish_validation` waits for all 22 classification completion records, then executes the finite paper-source and validation-target stages and refreshes the two reports. It preserves partial fits and stops on failure; it does not retry or reset. Its progress, checkpoints, bindings and prediction arrays stay gitignored. The source roster has 33 or 39 transfer sources and the target roster has 432 or 576 logical validation fits, depending only on the predeclared M5 gate. Matching existing source/validation fits are reused rather than trained again. Optimization seconds summed across fits are not elapsed wall time.

That command describes the original controller; **do not rerun it for this completed operation**. Its failure markers must remain. `recover_reporting` was a separate, one-time metadata repair, not a resumable training command. Source/target recipe hashes retain the original numerical code identity; the private before-fix source snapshot and AST comparison explain the serialization-only change. Fresh-source resumption must not silently accept a changed whole-file binding.

There is no test subcommand. Runtime scopes restrict data to folds 1–9 and adaptation-only bundles, with test-ID exclusion guards. No code here authorizes a test operation, commit, push or merge.

## Amendment-1 author gate

Part A has no training, inference, replay or test reader. Its table is recomputed only from stored validation arrays; synthetic unit tests are separate. Public hashes can be checked with `.venv/bin/python -m dmvmat_ecg.phase6.amendment verify`. Do not rerun `build-evidence` over existing outputs. Only an author message exactly `CONTINUE <40-character commit hash>` authorizes Part B. A hash alone, an informal acknowledgement or any other reply is not sufficient. The author commits; the agent never commits, pushes or merges. Hash checks and all bitwise validation replays must pass before any test signal is opened.

## Public checks

From the repository root, use `.venv/bin/pytest tests/phase6 -q` and `.venv/bin/ruff check src/dmvmat_ecg/phase6 tests/phase6`. These use invented fixtures and test safety, model construction, frozen BN/parameters, metric arithmetic, gates, paper equations, historical-array reuse and finite fit rosters. Passing them does not establish an empirical benefit.

For the full suite with a runtime guard against reading or writing real project `private/`, `data/` or `results/`, use `.venv/bin/python -m dmvmat_ecg.phase6.synthetic_checks -q`. This module entry point supports multiprocessing spawn; a standard-input launcher does not. The Phase5 confirmation unit-test fixture also isolates its operation directory in a temporary folder rather than consulting a live consumed marker. These are test-isolation changes only; earlier evaluation behavior is unchanged.
