# Phase 7 — pretraining and label/signal investigation

Part A is **validation only**. The final test protocol is generated only after
the complete fixed empirical roster and SSL-variant gate finish. Passing a
synthetic test, acquiring the public dataset or writing a table layout does not
authorize test access. No commit, push or merge is performed by this workflow.

- [Data licence, provenance and guarded acquisition](DATA_CODE15.md).
- [Fixed development design](PHASE7_VALIDATION_PLAN.md).
- [Author's Tables1–7 and seven-primary-contrast addendum](OUTPUT_TABLE_CONTRACT.md).
- [Official release checksums](ZENODO_RELEASE.json).

## Software checks without cohort access

The existing locked environment plus `src/dmvmat_ecg/phase7/requirements.txt`
(h5py3.15.1) supports the guarded HDF reader. Install that extension without
changing the locked base dependency versions. From the project root:

```sh
uv pip install --python .venv/bin/python --no-deps -r src/dmvmat_ecg/phase7/requirements.txt
.venv/bin/python -m pytest -q
.venv/bin/ruff check src tests
.venv/bin/ruff format --check src tests
.venv/bin/python -m dmvmat_ecg.phase7.hashes verify
```

The tests use invented records and waveforms. They verify patient grouping,
reserved-cell projection, locked-row rejection, physical padding, all-feature
SSL gradients, paired positives, deterministic adaptation with frozen BN,
seven-contrast multiplicity, cluster-bootstrap arithmetic and exact aggregate
CSV/LaTeX export. They do not establish empirical pretraining benefit.

## Finite local Part A execution

`phase7.acquire` transfers publisher files opaquely with MD5 verification. The
private assignment is label-blind; signal preparation checks each permitted row
before access. A separate worker must never prepare an HDF before its extraction
has finished. The handoff checks its exact member length, then CRC/SHA, before
opening the role-guarded dataset. Reserved mortality cells and SSL/test diagnostic
cells are never decoded.

`phase7.pipeline` waits for verified allowed-role caches, enforces the paired
physical-unit calibration, then runs the fixed four SSL fits,24 source fits,
1944 regular target jobs and1536 oracle jobs (24 aliases,3456 unique target
fits). It reuses completed authenticated fits, retains partial operations and
fails closed. Two four-thread workers are used for supervised/adaptation jobs;
SSL uses four threads in one process. Input/code hashes bind every job. Do not
start duplicate download, cache-preparation or fitting operations.

Intermediate per-record arrays, checkpoints, linkage and operation receipts
stay gitignored. Aggregate report snapshots are also local until the complete
evidence is ready. Completion produces the requested validation reports,
CSV/LaTeX tables, final protocol and public hashes, then **stops for the author**.
There is no Part B/test command in the Part A runner.

Only the author's exact `CONTINUE <40-character hash>` after their protocol
commit can authorize later replay and locked prediction/scoring. Existing
Phase6 frozen test predictions are not opened in Part A. The addendum's P7
raises the fixed family to seven comparisons; the exact Bonferroni confidence
level is1−0.05/7. Historical exposures and oracle episode-count limitations are
spelled out in the output contract.
