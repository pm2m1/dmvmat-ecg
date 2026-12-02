# Phase 9 — final engineering verification

Pytest: **800 passed**, zero failures. No research fitting or test scoring.

| Check | Exit status |
|---|---:|
| `python -m pytest -q` | 0 |
| `ruff check src scripts tests` | 0 |
| `ruff format --check src scripts tests` | 0 |
| `python scripts/verify_frozen_protocols.py` | 0 |

No protected files are tracked/staged. New private arrays, case figures, dependency files and receipts remain ignored. Original public bindings are unchanged. No commit, push or merge was performed. Individual case traces are excluded from the public docs tree. Source checkpoints were read-only and hash-verified.

The first final verification attempt stopped during pytest collection because the new reporting test shared a module basename with a Phase 5 test. Renaming only the new test resolved collection; the failed log is preserved. No model explanations were rerun for this correction. Visual QA subsequently moved an overlapping legend and displayed the existing confidence intervals; numerical CSV hashes were checked unchanged during that plotting-only refresh.

Packaging verification: CSV output uses LF line endings so working-tree and committed hashes agree. All nine parsed tables were checked unchanged; the 14 Phase 9 tests and Ruff passed after the writer regression check.
