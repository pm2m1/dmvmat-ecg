# Phase 6 — Protocol Amendment 2: Chapman physical eligibility, label-blind

**PROPOSED / AWAITING AUTHOR COMMIT / NO PREDICTION RESUMPTION OR SCORING.**
This amendment follows the author-authorized label-blind physical diagnosis of
B3's failure under commit `cbb2ed0ec1d35288e5479f540effb8098db1dbba` and
[Amendment 1](PROTOCOL_AMENDMENT_1.md). It changes no model, fit, label mapping,
threshold, bootstrap, contrast, training setting or statistical analysis.

## 1. Preserved failure and authentication

The original private `phase6_confirm_run/FAILED_NO_RETRY.json` records
`B3_PREDICTION`, `PermissionError`, **“Physical test eligibility differs; no
filtering”**, at `2026-11-28T14:05:14.581198+00:00`, with `labels_read: false`.
It has not been deleted, edited, reset or reused as an authorization. Its SHA-256
and all 229 frozen prediction-file hashes were checked before and after diagnosis
and are unchanged. Those arrays comprise PTB-XL 13, CPSC 108 and Georgia 108;
none were regenerated. There are no Chapman prediction arrays, global prediction
seal, consumed-outcomes marker or scored Phase 6 results.

B1 had passed against the original author commit. B2 had authenticated 31/31
source states and all 324 target fits bitwise on both A and B, with 108 fits
labelled “arrays replayed, traces unavailable”. The receipts and replay states
remain private and unchanged. No clinical training or inference occurred in this amendment; tests use invented fixtures.

## 2. Label-blind diagnosis

All 18,026 locked Chapman IDs were audited in their frozen order. Each original
header was opened unbuffered and read only through the record line and twelve
signal lines. No original complete header hash, comment/diagnosis fields,
SNOMED codes, label arrays, outcomes, old evaluation metrics or prevalence were
read or computed. MAT payloads were accepted only as an exclusive `val` signal
matrix; no arbitrary array variables were loaded. Signal inspection was read-only.

| Physical issue | Record count | Interpretation |
|---|---:|---|
| Missing canonical MAT | 1 | Same record as the path mismatch |
| Header/canonical MAT path mismatch | 1 | Header names a different local MAT basename |
| Wrong length / fewer than ten seconds | 0 | No padding or duration rounding |
| Invalid sampling frequency | 0 | Positive integer native rates are resampled to 100 Hz |
| NaN / infinity | 0 | Among the 18,025 readable, path-consistent waveforms |
| At least one flat lead (including all-zero leads) | 591 | Diagnostic only; retain these records |
| Signal read error | 0 | Among path-consistent signals |
| Other physical failure | 0 | No additional failure identified |

The two file/path flags refer to **one** unique record, not two exclusions.
The stopped record's physical header specifies 12 leads, 500 Hz and 5,000
samples: it is not short. The canonical `<record>.mat` is absent; the declared
alternative basename exists. It was **not** substituted, loaded or renamed.
Thus the immediate cause was a file-identity discrepancy, not sampling duration.
The unavailable canonical signal cannot be certified finite/nonflat; the zero
NaN/read-error counts do not assert otherwise.

Record-ID-only lists for every category, including all 591 flat-lead records,
are in the gitignored private audit `PHYSICAL_ISSUE_RECORD_IDS.txt`; no participant
or dataset record IDs are added to public source/docs. The complete physical
rows and proposed ordered cohort are in
`private/phase6_amendment2_physical_audit_v2/FINAL_PHYSICAL_ELIGIBILITY.json`.
Earlier provisional audit files are preserved; their unresolved/zero-retained
placeholder is **not** the cohort decision. This final evidence explicitly
supersedes that provisional summary without overwriting it.

## 3. Existing rule and exact scope of the change

At the original commit:

- `src/dmvmat_ecg/phase3/prepare.py:100–125` checks physical signals, identifies
  exact native duplicates and retains recordings of at least ten seconds before
  the historical split. Lines 110–113 **count** flat leads without rejecting them.
  Its signal reader follows the header-declared basename; it does not impose
  equality to the record-ID basename.
- `src/dmvmat_ecg/phase6/chapman.py:44–76` puts the historical survey subset into
  the pool and allocates remaining canonical IDs label-blind, with duplicate
  representatives retained. Lines 88–98 enforce the pool's canonical file hashes,
  at least ten seconds, exact header-to-canonical MAT path, signal-only MAT and
  first-ten-second conversion. A mismatch aborts; it does not silently filter.
- `src/dmvmat_ecg/phase6/chapman.py:105–108` draws A/B and training memberships
  from that already-validated pool. Survey records have no alternate physical
  rule. All completed pool/A/B fits therefore used the same physical acceptance
  predicate as the B3 check. No pool membership, label draw or A/B array changes.
- `src/dmvmat_ecg/phase3/signals.py:75–85,101–114` requires twelve numeric finite
  leads, header/sample agreement, positive integer sampling, at least ten seconds,
  existing gain/unit conversion, first ten seconds and finite 12×1000 output.
- `src/dmvmat_ecg/phase3b_eval/signals.py:15–65` implements the diagnosis-free,
  exactly-13-line physical parser, canonical leads and gain/unit validation.

**An existing physical eligibility predicate exists; an automatic test-cohort
repair does not.** This is a documented pre-label operational/cohort amendment,
not a claim that the committed builder already authorized silent exclusions.
The changed handling is to omit a proven physically unresolvable canonical row
rather than abort the entire test cohort. The physical acceptance criterion is
identical to the successful pool/validation path. No approximate filename match,
alias substitution, sample padding, lead imputation or newly chosen signal-quality
cutoff is introduced. Flat leads remain eligible exactly as before.

The minimal implementation is
`src/dmvmat_ecg/phase6/physical_eligibility.py`: it audits without diagnoses and
returns the original ordered IDs minus verified short recordings or the joint
missing-canonical-MAT/header-path-mismatch case. Other unresolved physical failures
still stop. It rejects incomplete audit coverage, invalid ID/group rosters and
any exclusion that would split a known group. Every method, budget, seed and draw
must receive **the same retained ordered IDs**, never a model-specific filter.
The synthetic regression tests cover this rule and explicitly refuse alias reads.

## 4. Proposed Chapman cohort and duplicate integrity

- Original locked Chapman N: **18,026**.
- Excluded: **1**, missing canonical MAT **and** header path mismatch.
- Proposed test N for all Chapman methods/budgets/episodes: **18,025**.
- Short-record exclusions: **0**. Flat-lead exclusions: **0**.
- Original ordering is preserved; no replacement participant or pool transfer.
- Pool/test overlap remains zero. Original canonical native-duplicate
  representatives are the frozen singleton groups. The exclusion removes a whole
  known group, so known-group integrity is preserved. No new duplicate search or
  unsupported patient-linkage claim is made.

All Chapman count tables and prediction shapes must use 18,025 after adoption.
Unknown outcomes must still be masked, never made negative, and observed-label
count totals must reflect the existing observation mask. No prevalence or outcome
support is estimated by this audit. PTB-XL, CPSC and Georgia cohorts are unchanged.

## 5. Later continuation safeguards — not executed now

The failed B3 operation remains failed. An author commit and explicit continuation
are required before a **separate, linked continuation operation** can generate the
108 missing Chapman arrays. Do not remove or edit its failure marker or rerun its
controller. Verify and reference the existing 229 files and hashes without
regenerating them; recheck existing source/replay states and bindings without new
training. Bind the new commit, this amendment, physical audit, ordered retained
IDs and known groups into the new continuation manifest.

Before any labels are read, freeze and verify the **complete 337-array roster**:
229 unchanged original arrays plus 108 Chapman arrays with the identical
18,025-row ordering. A partial roster still cannot unlock scoring. No labels,
scoring or automatic continuation are authorized by this amendment file or by
passing tests. Preserve every prior artifact and failure. The eight primary
contrasts, seed80211, 10,000 paired group replicates, 95%/99.375% intervals,
exposure disclosures, single evaluation and no-tuning rules remain unchanged.

**No labels or outcomes informed this fix.** No test prevalence, threshold metric,
ranking metric or contrast was computed. No commit, push or merge was performed.

## 6. Verification

Verification commands and final outcomes are recorded in
[AMENDMENT_2_VERIFICATION.md](AMENDMENT_2_VERIFICATION.md). Public protocol hashes
are regenerated for author review; the old committed manifest remains in Git
history and its bytes are also retained privately. This does not adopt the
amendment or grant test/scoring authorization.
