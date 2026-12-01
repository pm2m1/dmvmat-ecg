"""Phase7 addendum: aggregate table/contrast specifications, no test reader."""

from dataclasses import dataclass

from dmvmat_ecg.phase6.metrics import METRICS

COUNTS = ("TP", "TN", "FP", "FN", "N")
FAMILY_SIZE = 7
BONFERRONI_LEVEL = 1 - 0.05 / FAMILY_SIZE
BOOTSTRAP_REPLICATES = 10000
BOOTSTRAP_SEED = 97211
CLASS_LABELS = ("NORM", "MI", "STTC", "CD", "HYP")
TARGET_METHODS = (
    "scratch_M4_full",
    "pretrained_M4_full",
    "pretrained_M4_head",
    "pretrained_flat_full",
)
EXPOSURES = {
    "PTB-XL": "previously exposed",
    "Chapman-Ningbo": "previously exposed once; out-of-pretraining-domain",
    "CODE-15%": "unexposed, in-network pretraining (different patients)",
}


@dataclass(frozen=True)
class Contrast:
    name: str
    domain: str
    left: str
    right: str
    metric: str
    budget: int | None
    unit: str


PRIMARY_CONTRASTS = tuple(
    Contrast(f"P{i + offset}", domain, left, right, "AP", 128, unit)
    for offset, domain, unit in (
        (0, "CODE-15%", "patient"),
        (3, "Chapman-Ningbo", "known duplicate group"),
    )
    for i, left, right in (
        (1, "pretrained_M4_full", "scratch_M4_full"),
        (2, "pretrained_M4_head", "pretrained_M4_full"),
        (3, "pretrained_M4_full", "pretrained_flat_full"),
    )
) + (Contrast("P7", "PTB-XL", "pretrained_M4", "scratch_M4", "AUROC", None, "patient"),)

SECONDARY_CONTRASTS = tuple(
    Contrast(name, domain, "pretrained_M4_oracle_A", "pretrained_M4_full", "AP", 128, unit)
    for name, domain, unit in (
        ("S1", "CODE-15%", "patient"),
        ("S2", "Chapman-Ningbo", "known duplicate group"),
    )
)
SECONDARY_VARIANT = "P-patient"
SECONDARY_DRAW = 16101
SECONDARY_EPISODES = 3


TABLES = {
    "1": dict(domain="PTB-XL", role="test", values=COUNTS, aggregation="per seed and class"),
    "2": dict(domain="PTB-XL", role="test", values=METRICS, aggregation="per class and macro"),
    "3a": dict(
        domain="PTB-XL",
        role="validation, not test",
        values=COUNTS,
        aggregation="per seed and class; seed means",
    ),
    "4a": dict(
        domain="PTB-XL",
        role="validation, not test",
        values=METRICS,
        aggregation="per seed, class and macro; seed means",
    ),
    "3b": dict(
        domain="CODE-15%/Chapman-Ningbo",
        role="validation, not test",
        values=COUNTS,
        aggregation="per episode and means; oracle three, others nine",
    ),
    "4b": dict(
        domain="CODE-15%/Chapman-Ningbo",
        role="validation, not test",
        values=METRICS,
        aggregation="per episode, class and macro; oracle three, others nine",
    ),
    "5": dict(
        domain="CODE-15%/Chapman-Ningbo",
        role="test",
        values=COUNTS,
        aggregation="per episode and nine-episode means",
    ),
    "6": dict(
        domain="CODE-15%/Chapman-Ningbo",
        role="test",
        values=METRICS,
        aggregation="per episode, class and macro; nine-episode means",
    ),
    "7": dict(
        domain="all target pools",
        role="validation, descriptive",
        values=("gap", "strict_codes", "case_mix", "signal_matching"),
        aggregation="source means; non-additive, non-causal",
    ),
    "primary_contrasts": dict(
        domain="test roster",
        role="test",
        values=(
            "contrast_id",
            "analysis_role",
            "episodes",
            "draw_seed",
            "difference",
            "CI95_low",
            "CI95_high",
            "Bonferroni_low",
            "Bonferroni_high",
            "verdict",
        ),
        aggregation="seven fixed primaries plus S1/S2 secondary, descriptive",
        primary_rows=tuple(c.name for c in PRIMARY_CONTRASTS),
        secondary_descriptive_rows=tuple(c.name for c in SECONDARY_CONTRASTS),
        secondary_bonferroni="N/A; outside the seven-primary family",
        secondary_confirmatory_verdict="N/A; secondary, descriptive",
    ),
}


def verify_aggregate_rows(rows):
    """Validate arithmetic without pooling labels or turning means into a cohort."""
    from fractions import Fraction

    for row in rows:
        if all(k in row for k in COUNTS):
            if any(Fraction(row[k]) < 0 for k in COUNTS):
                raise ValueError("Negative count")
            if sum(Fraction(row[k]) for k in COUNTS[:-1]) != Fraction(row["N"]):
                raise ValueError("Each label's confusion counts must sum to its N")
        if row.get("label") == "macro" and any(k in row for k in COUNTS):
            raise ValueError("Macro metrics have no fabricated macro confusion matrix")
        if row.get("aggregation") == "mean" and not row.get("fits"):
            raise ValueError("Mean rows must declare the number of fits")
        if row.get("TP") == 0 and row.get("FP") == 0 and row.get("precision") is not None:
            raise ValueError("Precision is undefined with no positive predictions")
    return True
