# Phase 9d illustrative-figure verification

Validation only; specified after Phase 9/9b/9c results. Five figures (four fixed cases plus a combined four-row figure), each saved as SVG and 300-dpi PNG. All five were visually inspected after resolving a combined-heading overlap. Individual PNGs are 4140 x 1110 pixels; the combined PNG is 4140 x 4080 pixels. No record or patient identifiers are present in the artwork.

Before rendering, all 137 recorded M5 seed101 array hashes, the original checkpoint hash, and the fold9 physical-wave/order hashes were verified. No checkpoint was loaded as a model; no forward pass, attribution computation, fitting or locked-test access occurred. Rendering-only layout corrections reused the same arrays; previous rendering receipts are retained privately.

The exact original stable confident_1 selection, fold9 thresholds and saved sigmoid probabilities were reused. MI was omitted because its Grad-CAM sanity gate failed. Heatmaps are min-max scaled over the displayed four seconds; colour magnitudes cannot be compared across cases. View maps are shared by their leads and do not establish individual-lead or anatomical localisation. Multilabel titles identify the illustrated output, not an exclusive class.

Verification:
- `.venv/bin/python -m pytest -q`: 823 passed, eight dependency/runtime warnings, no failures.
- `.venv/bin/ruff check src scripts tests`: passed.
- `.venv/bin/ruff format --check src scripts tests`: passed (340 files).
- `.venv/bin/python scripts/verify_frozen_protocols.py`: Phase6/7/8 passed (242/299/330 pinned hashes).
- Five SVGs parse; five PNGs have 300-dpi metadata; local links resolve.
- Earlier public outputs remain unchanged except the appended Phase9d report note and refreshed public hash index.
- Staging is empty. Private inputs, arrays, receipts and checkpoints remain ignored. No commit, push or merge.
