"""Poisoned invented fold10 rows and exact-vs-ambiguous code semantics."""

from pathlib import Path

import numpy as np

from dmvmat_ecg.phase7.annotations import demographic_key, source_fold9, strict_cd


def test_strict_codes_do_not_make_unspecified_block_confirmed_negative():
    assert strict_cd(["713427006"]) == 1
    assert strict_cd(["59118001", "713427006"]) == 1
    assert np.isnan(strict_cd(["59118001"]))
    assert np.isnan(strict_cd(["164909002"]))
    assert strict_cd(["713426002"]) == 0  # Exact-code absence, not clinical absence.
    assert strict_cd(["CRBBB"], source=True) == 1
    assert np.isnan(strict_cd([]))


def test_fold10_annotation_cells_never_decoded(tmp_path):
    p = tmp_path / "invented.csv"
    p.write_bytes(
        b"ecg_id,strat_fold,scp_codes,age,sex\n"
        b"55,9,\"{'CRBBB': 100}\",50,1\n"
        b"\xff,10,\xff,\xff,\xff\n"
    )

    class Scope:
        extra_files: set[Path] = set()

    rows = source_fold9(p, ["55"], Scope())
    assert rows == [dict(strict=1, age=50, sex="M")]


def test_missing_demographics_remain_unknown():
    assert demographic_key("NaN", "?") == "unknown/unknown"
    assert demographic_key(60, "female") == "60-79/F"
