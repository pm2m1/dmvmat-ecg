"""Fixed Phase7 development design and role separation; no test capability."""

from pathlib import Path

BUDGETS = (64, 128, 256)
SOURCE_SEEDS = (15101, 15102, 15103)
CLASSIFICATION_SEEDS = (101, 202, 303)
DRAWS = (16101, 16102, 16103)
DOMAINS = ("CPSC", "Georgia", "Chapman-Ningbo", "CODE-15%")
VARIANTS = ("P-inst", "P-patient")
SSL_STEPS = 4096
SSL_SEED = 97104
SSL_BATCH = 128
TEMPERATURE = 0.1
ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "private/phase7_run"
CODE = ROOT / "private/phase7_code15"
RAW = ROOT / "data/raw/code15_4916206"
RESERVED_COLUMNS = frozenset(("death", "timey"))
IDENTITY_COLUMNS = frozenset(("exam_id", "patient_id", "trace_file"))
POOL_COLUMNS = frozenset(("1dAVb", "RBBB", "LBBB", "age", "is_male"))


def require_role(role):
    if role not in ("ssl", "pool"):
        raise PermissionError("No CODE locked-test data capability in Part A")


def choose_ssl(values):
    """Equal weighting across targets, A/B, nine episodes; full FT128 only."""
    import numpy as np

    if set(values) != set(VARIANTS):
        raise ValueError("Both prespecified SSL variants required")
    means = {}
    for name, rows in values.items():
        if set(rows) != set(DOMAINS):
            raise ValueError("Incomplete target evidence; no variant selection")
        a = np.asarray([rows[h] for h in DOMAINS], float)
        if a.shape != (4, 9, 2) or not np.isfinite(a).all():
            raise ValueError("Unsupported/misaligned gate evidence")
        means[name] = float(a.mean())
    selected = "P-patient" if means["P-patient"] > means["P-inst"] else "P-inst"
    return dict(selected=selected, means=means, tie_rule="P-inst")
