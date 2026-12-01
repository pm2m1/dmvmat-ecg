# Amendment 2 — label-blind verification

Author protocol baseline: `cbb2ed0ec1d35288e5479f540effb8098db1dbba`,
branch `phase6-final`. Amendment 2 is a proposed pre-label change, not an adopted
scientific decision or authorization to resume predictions/scoring.

## Physical audit and preservation

- 18,026 locked Chapman IDs checked using only physical header prefixes, signal
  payloads, file existence and ID/group metadata; no diagnoses or outcome arrays.
- One joint missing-canonical-MAT/header-path discrepancy; proposed retained N
  18,025, original order and complete known singleton groups preserved.
- 591 flat-lead records retained under the original rule; no invented quality
  threshold, alternative file substitution, signal padding or pool changes.
- All 229 existing prediction-file SHA-256 hashes and the original failure
  receipt SHA-256 match their pre-audit snapshot. Original controllers, receipts,
  source states, replay states and existing predictions were not edited.
- No global prediction manifest/seal, consumed-outcome marker or final scored
  report exists. No labels, prevalence or test metrics were read/computed.
- Physical rows, complete issue-ID lists, preservation snapshot and proposed ID
  order remain gitignored under `private/phase6_amendment2_physical_audit_v2/`.
  The final evidence is `FINAL_PHYSICAL_ELIGIBILITY.json`; provisional unresolved
  audit summaries are preserved, not used as the cohort decision.
- The initial audit stopped before persisting all rows when its narrow short-only
  proposal refused the unexpected file/path case. A fresh signal-only audit
  persisted every row before selecting any cohort. One additional diagnosis-free
  header/path check resolved the overlapping missing-file/mismatch classification.
  There were no prediction or outcome-analysis reruns.

## Executed checks

| Command/check | Actual outcome |
|---|---|
| `.venv/bin/python -m pytest tests/phase6/test_physical_eligibility.py -q` | 24 passed, 2 dependency warnings, exit 0 |
| `.venv/bin/python -m pytest -q` (final source/tests) | 647 passed, 8 warnings, 57.37 seconds, exit 0 |
| `.venv/bin/ruff check src tests` | passed, exit 0 |
| `.venv/bin/ruff format --check src/dmvmat_ecg/phase6/physical_eligibility.py tests/phase6/test_physical_eligibility.py` | passed, exit 0 |
| `git diff --check` | passed |
| Regenerated public hashes, followed by `python -m dmvmat_ecg.phase6.amendment verify` | passed |
| Frozen array/failure preservation hashes and absence of outcome/seal markers | passed |
| Staged paths | empty; no `git add` performed |
| Unignored modified/new paths | only Phase 6 public docs, Python module, synthetic test and protocol hashes |
| Private/data/checkpoint/array/PDF paths in the index or unignored changes | none |
| Agent commit/push/merge | none; HEAD remains the author baseline |

The eight warnings are existing WFDB/Pandas deprecations, the joblib physical-core
fallback, the deliberately no-positive synthetic metric fixture, and a synthetic
training tensor-conversion warning. There were no test failures. Tests use
invented fixtures; no clinical source/target training or prediction was run.

## New regression coverage

Tests cover exact-ten-second and longer signals at multiple valid sampling
rates, one-sample-short refusal, invalid rates, shape/path/nonfinite distinctions,
flat-lead retention, identical ordered filtering for all four methods, no alias
substitution/read, exact audit coverage, whole duplicate-group handling, unsafe
paths, missing inputs, diagnosis-free prefix bounds and real parser/MAT loading
on invented files. Undefined or additional physical failures still stop rather
than silently expanding the exclusion policy.

## Changed public files and next gate

1. `docs/phase6/PROTOCOL_AMENDMENT_2.md` — diagnosis, existing-rule evidence,
   proposed physical exclusion, preservation and continuation safeguards.
2. `docs/phase6/PHASE6_PROTOCOL.md` — explicit Amendment 2 scope and exposure
   update; models, statistical family and training settings unchanged.
3. `docs/phase6/AMENDMENT_2_VERIFICATION.md` — this report.
4. `src/dmvmat_ecg/phase6/physical_eligibility.py` — physical-only audit and common
   ordered cohort selection; no training, prediction, label or scoring entrypoint.
5. `tests/phase6/test_physical_eligibility.py` — synthetic regression tests.
6. `docs/phase6/PROTOCOL_HASHES.json` — regenerated current public bindings;
   original committed manifest retained in history and privately.

STOP for author review and commitment. A later explicit continuation must use a
fresh linked operation, retain the failed operation unchanged, verify the 229
frozen arrays and replay states, generate only 108 missing Chapman arrays and
seal all 337 before any label access. No automatic retry or scoring is performed.
