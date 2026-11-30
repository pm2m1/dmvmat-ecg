"""Invented aggregate arithmetic and the author's fixed seven-contrast addendum."""

from fractions import Fraction

import pytest

from dmvmat_ecg.phase6.metrics import measure
from dmvmat_ecg.phase7.output_contract import (
    BONFERRONI_LEVEL,
    COUNTS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    TABLES,
    verify_aggregate_rows,
)
from dmvmat_ecg.phase7.tables import export, mean_rows


def test_seven_primaries_and_exact_bonferroni_level():
    assert [c.name for c in PRIMARY_CONTRASTS] == [f"P{i}" for i in range(1, 8)]
    assert BONFERRONI_LEVEL == 1 - 0.05 / 7
    assert PRIMARY_CONTRASTS[-1].metric == "AUROC"
    assert PRIMARY_CONTRASTS[-1].domain == "PTB-XL"
    assert all(c.metric == "AP" and c.budget == 128 for c in PRIMARY_CONTRASTS[:6])
    assert all(c.left != c.right for c in PRIMARY_CONTRASTS)


def test_descriptive_oracle_rows_do_not_expand_the_primary_family():
    assert [c.name for c in SECONDARY_CONTRASTS] == ["S1", "S2"]
    assert [c.domain for c in SECONDARY_CONTRASTS] == ["CODE-15%", "Chapman-Ningbo"]
    assert all(c.metric == "AP" and c.budget == 128 for c in SECONDARY_CONTRASTS)
    assert all(
        c.left == "pretrained_M4_oracle_A" and c.right == "pretrained_M4_full"
        for c in SECONDARY_CONTRASTS
    )
    table = TABLES["primary_contrasts"]
    assert table["secondary_descriptive_rows"] == ("S1", "S2")
    assert "analysis_role" in table["values"] and "episodes" in table["values"]
    assert table["secondary_bonferroni"].startswith("N/A")
    assert len(PRIMARY_CONTRASTS) == 7 and BONFERRONI_LEVEL == 1 - 0.05 / 7


def test_full_table_roster_excludes_macro_confusion_counts():
    assert set(TABLES) == {"1", "2", "3a", "4a", "3b", "4b", "5", "6", "7", "primary_contrasts"}
    assert TABLES["3a"]["role"] == TABLES["3b"]["role"] == "validation, not test"
    assert TABLES["5"]["values"] == COUNTS


def test_fractional_counts_and_na_roundtrip(tmp_path):
    import csv

    import numpy as np

    a = measure(
        np.array([[0], [1], [0], [1]]), np.array([[0.1], [0.4], [0.2], [0.3]]), [0.5], ["X"]
    )
    b = measure(
        np.array([[0], [1], [0], [1]]), np.array([[0.1], [0.8], [0.2], [0.9]]), [0.5], ["X"]
    )
    row = dict(
        mean_rows([a["per_label"][0], b["per_label"][0]]), label="X", aggregation="mean", fits=2
    )
    assert verify_aggregate_rows([row])
    assert row["precision"] is None
    assert isinstance(row["TP"], Fraction)
    export(
        tmp_path,
        "invented",
        [row],
        ["label", "fits", *COUNTS, "precision"],
        "Invented data; exact mean counts, not one cohort",
    )
    with (tmp_path / "tables/invented.csv").open() as f:
        saved = list(csv.DictReader(f))[0]
    assert saved["precision"] == "N/A"
    assert sum(Fraction(saved[k]) for k in COUNTS[:-1]) == Fraction(saved["N"])
    assert (tmp_path / "tables_latex/invented.tex").exists()
    with pytest.raises(FileExistsError):
        export(tmp_path, "invented", [row], ["label"], "Never overwrite")


@pytest.mark.parametrize(
    "row",
    [
        dict(TP=1, TN=2, FP=0, FN=1, N=5),
        dict(TP=0, TN=2, FP=0, FN=1, N=3, precision=0),
        dict(TP=0, TN=2, FP=0, FN=1, N=3, label="macro"),
        dict(TP=1, TN=2, FP=0, FN=1, N=4, aggregation="mean"),
    ],
)
def test_bad_table_rows_refused(row):
    with pytest.raises(ValueError):
        verify_aggregate_rows([row])
