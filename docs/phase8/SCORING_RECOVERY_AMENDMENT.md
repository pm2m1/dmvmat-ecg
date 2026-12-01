# Phase 8 — scoring recovery amendment (author commit and new CONTINUE required)

## Status and author decision

Original protocol commit: `99af645b8719c25c199451585c6ea8ab5bca573f`.
The author permits preparation of **one disclosed scoring recovery** and states:
"No results have been viewed." That is the author's statement; the filesystem
cannot independently establish whether someone viewed process memory.

No scoring recovery has been run. Execution is blocked until this amendment,
corrected code, tests and public hashes are committed and the author replies
exactly `CONTINUE <new 40-character hash>`. The original CONTINUE does not pass
the new code's gate. Nothing here authorizes training, inference, resealing,
new thresholds, tuning, changed analyses, commits, pushes or merges by the agent.

## What happened (1 December 2026, IST)

| Event | Time |
|---|---|
| Complete prediction manifest sealed |20:47:25.638|
| Original scoring started |20:47:25.874|
| Existing `MORTALITY_COHORT.json` created |20:47:29.001|
| Scoring failure recorded |20:47:29.866|

Test death/timey **were decoded after the prediction seal**. The first model
(E1 P-patient, seed101) completed its metric calculation in memory before the
probability-consistency assertion failed. This was not a pre-outcome stop.
No primary bootstrap or contrast was reached. No metric values from that call
were exported or found in the configured stdout/stderr capture, receipts or
result files. The author states that no results were viewed. Earlier validation
metrics in fit receipts are distinct from the transient test metrics.

The original failure receipts, log, cohort cache, checkpoints and all prediction
files remain unchanged. The private preservation binding includes their exact
hashes; those private source/cohort fingerprints are not published here.

## Non-persistence audit before preparing this amendment

Read-only inspection found exactly five files modified from scoring start onward:
SCORING_STARTED.json, MORTALITY_COHORT.json, SCORING_FAILED_NO_RETRY.json,
FAILED_NO_RETRY.json, and PART_B_OPERATION.log. The first/failure receipts contain
control metadata/errors, not test metrics. The cohort file contains cached
outcomes/eligibility, not the transient metric dictionary. After sealing, the
stdout/stderr capture contains only seal/hash messages and the traceback.
PRIMARY_BOOTSTRAP.json and SCORING_COMPLETE.json do not exist; no final report,
final CSV/LaTeX export or test KM figure exists. The reached evaluator has no
metric writer/print statement; aggregation/export starts after the failed check.
The audit covers this operation's tree, configured output capture, public output
locations and reached writer paths; it is not a claim about arbitrary unrelated
personal storage. No metric values from the transient call were found.

## Root cause and preserved seal

Prediction generation passed float32 neural log-risk scores directly to the
Breslow transform. Subtraction and its inner exponential therefore used float32
arithmetic. The old evaluator first promoted scores to float64. Both resulting
probability arrays had float64 storage, but differed in their intermediate
precision. The float64 Cox comparators did not have this mismatch.

The maximum absolute difference was approximately **3.2e-8**. Generating-dtype
recalculation reproduces the sealed probabilities bitwise, with the same stored
training Breslow baselines; this is not a baseline refit, ordering issue or
validation/test-array mix-up. The sealed log-risk vectors are unchanged.

The 14 original prediction files and their hashes still match this manifest:

`7aaf1af07cd5640ea4a76ed44d78591fcb5d2f4fde73b9e63f266ac353ab7af3`

No prediction bytes or manifest bytes will be rewritten. No model inference or
model replay is required: the original 12/12 neural and2/2 deterministic replay
matches are reused and checked against their preserved artifacts/source hashes.
The cached first-exam cohort must match its privately bound original hash; no
cohort reselection, exclusions change or raw mortality CSV re-decoding is allowed.

## Exact correction and scope

1. Validate the complete14-array roster, source baselines, thresholds, file hashes
   and exam/patient order **before any test outcome-cache open, including hashing
   that cache**. Reproduce probabilities with the stored eta dtype and require
   exact dtype/value equality. A single-ULP alteration fails. No tolerance hack.
2. Use sealed eta for Harrell/Uno concordance and dynamic AUROC, with the same
   lossless float64 promotion already used by the estimators.
3. Use the sealed3year probabilities for classification (including ordinary
   horizon AUROC/AP), calibration slope, KM risk grouping and the3year point of
   the unchanged IBS grid. Other IBS points retain the original baseline and
   float64 calculation; the101-point0–5year grid and integration formula do not
   change. The fixed validation thresholds are never reselected.
4. Reuse the exact existing cohort cache only after probability validation. The
   recovery cannot read raw data/CSV or write predictions/checkpoints. It gets a
   fresh exclusive private operation directory; failure or existing operation
   means STOP, without retry, reset or deletion of earlier evidence.
5. Preserve the roster, P1–P4, all metrics/estimators, tau/horizons, patient pairing,
  10000 bootstrap replicates, seed98211,95%/98.75% intervals and decision rules.
   The final report and completion receipt are labelled **scoring recovery 1
   (disclosed)** and distinguish this recovery from the first failed attempt.

Corrected orchestration, scoring and probability handling live in committed-path
modules `recovery.py`, `recovery_inputs.py`, `recovery_scoring.py` and
`sealed_evaluation.py`. The old training/evaluation functions and private failed
adapter are preserved. New modules are not retroactively added to the old fit's
numerical binding: the recovery verifies that old closed binding unchanged.
The public preparation manifest now truthfully records prior test-outcome
access, while leaving recovery execution unauthorized pending the new gate.

### Exact scoring-path diff

This unified diff compares the unchanged failed adapter with the committed-path
recovery scorer. The complete helper/driver/hash diff is also included in
[SCORING_RECOVERY_CODE_DIFF.patch](SCORING_RECOVERY_CODE_DIFF.patch).

```diff
--- failed-adapter/score.py
+++ src/dmvmat_ecg/phase8/recovery_scoring.py
@@ -1,4 +1,4 @@
-"""One-shot mortality scoring, fixed contrasts, and aggregate exports."""
+"""Committed scoring recovery 1: original contrasts and exports, sealed inputs."""
 
 import csv
 import json
@@ -7,24 +7,25 @@
 from fractions import Fraction
 
 import numpy as np
-from finish import CODE, COMMIT, DEV, OP, RAW, project_test
-
-from dmvmat_ecg.phase4.safety import digest, new_json, sha
+
+from dmvmat_ecg.phase4.safety import new_json, sha
 from dmvmat_ecg.phase6.metrics import strict
 from dmvmat_ecg.phase7.tables import export
 from dmvmat_ecg.phase8.bootstrap import WeightedAUC, WeightedC, interval
-from dmvmat_ecg.phase8.cohort import first_exams
 from dmvmat_ecg.phase8.data import Development
 from dmvmat_ecg.phase8.report import BINARY, SURVIVAL, mean_counts
 from dmvmat_ecg.phase8.safety import DOCS, dependencies
 from dmvmat_ecg.phase8.survival import (
     censor_model,
-    evaluate,
     horizon_status,
     ipcw_weights,
     structured,
 )
 from dmvmat_ecg.phase8.train import train_indices
+
+from .recovery_inputs import ORIGINAL_COMMIT
+from .safety import RUN as DEV
+from .sealed_evaluation import evaluate_sealed
 
 PRIMARY = {
     "P1": ("M4 E2 P-patient", "B0"),
@@ -197,56 +198,13 @@
     plt.close(figure)
 
 
-def score(scope):
-    seal = json.loads((OP / "SEALED_NO_LABELS_READ.json").read_text())
-    manifest_path = OP / "PREDICTION_MANIFEST.json"
-    manifest = json.loads(manifest_path.read_text())
-    manifest_hash = sha(manifest_path)
-    if (
-        manifest_hash != seal["manifest_sha256"]
-        or manifest["commit"] != COMMIT
-        or manifest["unique_prediction_arrays"] != 14
-    ):
-        raise PermissionError("Complete prediction seal required before scoring")
-    if sha(OP / "TEST_SIGNAL_INDEX.json") != manifest["signal_index_sha256"]:
-        raise PermissionError("Frozen signal row order changed")
-    signal = json.loads((OP / "TEST_SIGNAL_INDEX.json").read_text())
-    signal_rows = signal["rows"]
-    if (
-        digest([r["exam_id"] for r in signal_rows]) != manifest["row_order_sha256"]
-        or digest([r["patient_id"] for r in signal_rows]) != manifest["patient_order_sha256"]
-    ):
-        raise PermissionError("Prediction row/patient identity differs")
-    for entry in manifest["entries"]:
-        if sha(OP / entry["file"]) != entry["sha256"]:
-            raise PermissionError("Frozen prediction array changed")
-    if sha(RAW / "exams.csv") != manifest["csv_sha256"]:
-        raise PermissionError("Frozen outcome/covariate source changed")
-    if (DOCS / "FINAL_RESULTS_TABLES.md").exists():
-        raise FileExistsError("Test report already exists")
-    new_json(
-        OP / "SCORING_STARTED.json",
-        dict(
-            commit=COMMIT,
-            manifest_sha256=manifest_hash,
-            started_unix=time.time(),
-            draws=10000,
-            seed=98211,
-            one_shot=True,
-        ),
-    )
-    scope.allow_outcomes()
-    assignment = json.loads((CODE / "ASSIGNMENT.json").read_text())
-    # Only invocation that decodes test mortality. No diagnostic columns are selected.
-    selected, exclusions = first_exams(
-        project_test(RAW / "exams.csv", assignment, scope, outcomes=True),
-        sorted(assignment["patients"]["test"]),
-        {r["exam_id"] for r in signal_rows},
-    )
-    new_json(
-        OP / "MORTALITY_COHORT.json",
-        dict(rows=selected, exclusions=exclusions, labels_read_once=True),
-    )
+def run(validated, cohort, development, recovery, protocol_commit, manifest_hash, replay):
+    """Only the driver may call this after whole-roster probability validation."""
+    global DEV
+    DEV = development
+    selected, exclusions = cohort["rows"], cohort["exclusions"]
+    signal_rows = validated.signal_rows
+    manifest = validated.manifest
     if not selected:
         raise ValueError("Empty fixed mortality cohort")
     lookup = {r["exam_id"]: i for i, r in enumerate(signal_rows)}
@@ -260,33 +218,27 @@
     training = train_indices(data, benchmark)
     train_y = structured(data.event[training], data.time[training])
     predicted = defaultdict(list)
-    cp_bases = json.loads((DEV / "BASELINES.json").read_text())
     for entry in manifest["entries"]:
         name = entry["model"]
         seed = entry["seed"]
-        with np.load(OP / entry["file"], allow_pickle=False) as a:
-            eta, risk3 = a["eta"][ix], a["risk3"][ix]
+        all_eta, all_risk3 = validated.vectors[(name, seed)]
+        eta, risk3 = all_eta[ix], all_risk3[ix]
         use = np.ones(len(ix), bool)
         if name == "external_age_gap":
             use = np.array([r["age_gap"] is not None for r in selected])
         if not np.isfinite(eta[use]).all() or not np.isfinite(risk3[use]).all():
             raise ArithmeticError("Nonfinite prediction in fixed scored cohort")
-        if name in cp_bases:
-            base = cp_bases[name]["baseline"]
-        else:
-            import torch
-
-            arch, mode, init = name.split()
-            base = torch.load(
-                DEV / "fits" / f"{arch}_{mode}_{init}_{seed}.pt",
-                map_location="cpu",
-                weights_only=True,
-            )["baseline"]
-        metrics, verified_risk = evaluate(
-            train_y, event[use], durations[use], eta[use], base, data.horizons, entry["threshold"]
-        )
-        if not np.array_equal(risk3[use], verified_risk):
-            raise ArithmeticError("Frozen 3-year probabilities differ from authenticated baseline")
+        base = validated.baselines[(name, seed)]
+        metrics, _ = evaluate_sealed(
+            train_y,
+            event[use],
+            durations[use],
+            eta[use],
+            base,
+            data.horizons,
+            entry["threshold"],
+            risk3[use],
+        )
         predicted[name].append(
             dict(
                 seed=seed,
@@ -308,7 +260,7 @@
     }
     intervals, contrasts = bootstrap_primary(event, durations, bootstrap_models, train_y)
     new_json(
-        OP / "PRIMARY_BOOTSTRAP.json",
+        recovery / "PRIMARY_BOOTSTRAP.json",
         dict(marginal=intervals, contrasts=contrasts, draws=10000, seed=98211),
     )
     count_rows, metric_rows = [], []
@@ -332,7 +284,7 @@
                     continue
                 subevent = event[item["use"]][local]
                 subtime = durations[item["use"]][local]
-                metrics, _ = evaluate(
+                metrics, _ = evaluate_sealed(
                     train_y,
                     subevent,
                     subtime,
@@ -340,6 +292,7 @@
                     item["base"],
                     data.horizons,
                     item["threshold"],
+                    item["risk3"][local],
                 )
                 subitems.append(
                     dict(
@@ -377,9 +330,9 @@
                 verdict=verdict,
             )
         )
-    text = "# Phase 8 — single pre-registered mortality test evaluation\n\n"
-    text += f"Protocol commit: `{COMMIT}`. Prediction manifest SHA-256: `{manifest_hash}`.\n\n"
-    text += "CODE patients were previously scored for CD in Phase7; mortality was unread until this sealed operation. "
+    text = "# Phase 8 — scoring recovery 1 (disclosed)\n\n"
+    text += f"Recovery amendment commit: `{protocol_commit}`. Original protocol commit: `{ORIGINAL_COMMIT}`. Prediction manifest SHA-256: `{manifest_hash}`.\n\n"
+    text += "CODE patients were previously scored for CD in Phase7. Mortality was first decoded after the original prediction seal in the failed scoring attempt. "
     text += "The pretrained encoder had unlabelled development-validation ECG exposure; test patients were excluded from SSL. "
     text += "Three downstream seeds do not estimate independent SSL-seed variability. No tuning or changed thresholds after outcomes.\n\n"
     text += f"Fixed first-exam mortality cohort: **N={len(selected)}**, observed deaths={int(event.sum())}. "
@@ -478,9 +431,14 @@
     text += "![TEST KM curves](figures/test_risk_tertiles.svg)\n\n"
     text += "Validation risk-tertile cutpoints are unchanged; grouping uses descriptive mean-seed3year risk. "
     text += "IPCW dynamic AUC differs from ordinary known-status3year AUC/AP; training-only censoring estimates and tau5years retained.\n\n"
-    replay = json.loads((OP / "REPLAY_COMPLETE.json").read_text())
     text += f"Replay authentication: {replay['neural_matches']}/12 neural,2/2 deterministic Cox. "
-    text += "This was the single authorized mortality test-scoring operation. No scientific fit or setting was changed; only exact replay was performed.\n"
+    text += (
+        "The original failed attempt decoded outcomes and computed one model's metrics in memory, "
+        "but no metric values were exported; the author reports that no results were viewed. "
+        "This is scoring recovery 1 (disclosed), using the unchanged cached cohort and sealed predictions. "
+        "No raw mortality CSV re-decoding, model fitting, inference, threshold selection, or replay was performed in this recovery. "
+        "Earlier bitwise replay evidence was reverified.\n"
+    )
     km_figure(
         event,
         durations,
@@ -489,9 +447,10 @@
     with (DOCS / "FINAL_RESULTS_TABLES.md").open("x") as f:
         f.write(text)
     new_json(
-        OP / "SCORING_COMPLETE.json",
+        recovery / "SCORING_COMPLETE.json",
         dict(
-            commit=COMMIT,
+            commit=protocol_commit,
+            label="scoring recovery 1 (disclosed)",
             manifest_sha256=manifest_hash,
             cohort_N=len(selected),
             deaths=int(event.sum()),
@@ -502,7 +461,7 @@
             one_shot=True,
         ),
     )
-    print("PHASE8_SINGLE_SCORING_COMPLETE", flush=True)
+    print("PHASE8_SCORING_RECOVERY_1_COMPLETE", flush=True)
     for row in contrast_rows:
         print(
             row["contrast"],
```

## Verification and next gate

Regression tests use invented arrays/outcomes only. They cover float32 versus
float64 intermediate arithmetic, bitwise corruption rejection, authoritative
sealed3year inputs, unchanged concordance/ranking results, pre-outcome ordering,
cohort hash/identity checks, refusal of the old commit, one-shot execution and
all-table export/report labelling. Full pytest and Ruff results accompany this
amendment's preparation; no real scoring is part of verification.

After author commit and exact new CONTINUE, the committed entry point is
`python -m dmvmat_ecg.phase8.recovery --commit <new hash> --execute-scoring-recovery-1`.
Do not run it during preparation. Existing failure receipts must never be removed
or modified. Any new failure stops recovery without automatic rescoring.

### Preparation verification (no real scoring)

- `.venv/bin/python -m pytest -q`: **781 passed**,8 warnings,62.81seconds.
- Ten new recovery regressions passed, including an invented-data all-table export.
- `.venv/bin/ruff check src tests`: passed.
- Ruff format check on all changed Python modules/tests: passed.
- Original replay evidence remains12/12 neural and2/2 Cox; old numerical fitting
  files, original cohort bytes and all14 prediction files are unchanged.
- No real recovery directory/STARTED receipt or final test report was created.
- No protected file is staged or unignored; no commit, push or merge was performed.
