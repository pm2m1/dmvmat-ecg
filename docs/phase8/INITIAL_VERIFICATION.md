# Phase8 initial development verification

- `.venv/bin/python -m pytest -q`:771 passed,8 existing dependency warnings,93.17seconds (including end-to-end invented-data reporting/protocol checks).
- `.venv/bin/ruff check src tests`:passed.
- `.venv/bin/ruff format --check src/dmvmat_ecg/phase8 tests/test_phase8_survival.py tests/test_phase8_models.py`:passed.
-22 new synthetic tests passed, including first-exam nonreplacement, empty cells,
  guarded projection, deterministic scalar heads, Cox ties, weighted bootstrap
  equivalence to expanded samples, and IPCW Brier/AUROC reconciliation.
-Closed Phase7 manifest:299 unchanged files; no earlier source/result edits.
-Git index empty; no unignored protected data/array/checkpoint/PDF/native library.

The `pytest` console entry point initially exposed an existing Phase7 namespace
import issue (`No module named tests`); the repository-root invocation
`python -m pytest` passes without modifying historical tests.
The initial real development CSV audit also exposed an unquoted empty-cell
parser assumption; the Phase8-local decoder was corrected and regression-tested.
The private failure receipt is preserved; no historical code or data was changed.

This is a software verification result, not completion of the neural fits or
permission for mortality test evaluation. The PartA controller reruns checks
and regenerates final public hashes after the reports/protocol are complete.
