"""Invented validation masks: A selects, B-best never enters the test roster."""

import copy

import pytest

from dmvmat_ecg.phase4.runtime import mask_dict
from dmvmat_ecg.phase7.contract import SOURCE_SEEDS
from dmvmat_ecg.phase7.oracle_secondary import markdown, secondary_fits, selection_evidence


def invented_oracle():
    rows = []
    for family in ("P-inst", "P-patient"):
        for domain, chosen in (("CODE-15%", 30), ("Chapman-Ningbo", 122)):
            means = [dict(mask=m, A_AP=0.1, B_AP=0.1) for m in range(128)]
            means[127] = dict(mask=127, A_AP=0.4, B_AP=0.3)
            means[chosen] = dict(mask=chosen, A_AP=0.8, B_AP=0.2)
            means[99] = dict(mask=99, A_AP=0.35, B_AP=0.95)
            rows.append(
                dict(
                    family=family,
                    domain=domain,
                    status="COMPLETE",
                    chosen_mask=chosen,
                    mask_means=means,
                )
            )
    return rows


def invented_fits():
    reports = {}
    for domain, mask in (("CODE-15%", 30), ("Chapman-Ningbo", 122)):
        for seed in SOURCE_SEEDS:
            for method, index in (("full", 127), ("oracle", mask)):
                key = ("P-patient", "M4", domain, seed, 16101, 128, method)
                if method == "oracle":
                    key += (index,)
                reports[key] = dict(
                    recipe=dict(
                        family="P-patient",
                        architecture="M4",
                        domain=domain,
                        source_seed=seed,
                        draw_seed=16101,
                        budget=128,
                        method=method,
                        mask_index=index,
                        mask={k: v == "ADAPT" for k, v in mask_dict(index).items()},
                        source_name=f"invented_source_{seed}",
                        source_sha256="invented-sha",
                        target_binding={"invented_pool": domain},
                        normalization={"mean": 0},
                    )
                )
    return reports


def test_selection_evidence_and_six_fits_use_A_not_the_B_best():
    evidence = selection_evidence(invented_oracle())
    assert all(e["best_B"]["mask"] == 99 for e in evidence)
    fits, contrasts = secondary_fits(invented_fits(), evidence, "P-patient")
    assert len(fits) == 6
    assert {r["recipe"]["mask_index"] for r in fits} == {30, 122}
    assert all(r["recipe"]["draw_seed"] == 16101 for r in fits)
    assert [c["id"] for c in contrasts] == ["S1", "S2"]
    assert all(c["episodes"] == 3 and c["CI_level"] == 0.95 for c in contrasts)
    assert all(
        not c["bonferroni_family_member"] and c["bitwise_replay_required"] for c in contrasts
    )
    assert contrasts[0]["frozen"] == ["view_1", "view_2", "fusion_2"]
    assert contrasts[1]["frozen"] == ["view_5", "fusion_2"]
    text = markdown(evidence)
    assert "before any Phase7 test access" in text
    assert "secondary, descriptive" in text


def test_equal_A_scores_use_lower_index_even_when_B_prefers_another():
    rows = invented_oracle()
    rows[0]["mask_means"][10]["A_AP"] = 0.8
    rows[0]["chosen_mask"] = 10
    assert selection_evidence(rows)[0]["selected_A"]["mask"] == 10


@pytest.mark.parametrize(
    "field,value",
    [
        ("draw_seed", 16102),
        ("budget", 64),
        ("source_seed", 999),
        ("method", "full"),
        ("source_sha256", "changed"),
        ("target_binding", {"different_pool": True}),
        ("normalization", {"mean": 1}),
        ("mask_index", 99),
        ("mask", {}),
    ],
)
def test_secondary_fit_identity_and_pairing_fail_closed(field, value):
    reports = invented_fits()
    next(r for r in reports.values() if r["recipe"]["method"] == "oracle")["recipe"][field] = value
    with pytest.raises(PermissionError):
        secondary_fits(reports, selection_evidence(invented_oracle()), "P-patient")


def test_unavailable_mask_or_wrong_variant_is_never_substituted():
    reports = invented_fits()
    del reports["P-patient", "M4", "CODE-15%", 15101, 16101, 128, "oracle", 30]
    with pytest.raises(KeyError):
        secondary_fits(reports, selection_evidence(invented_oracle()), "P-patient")
    with pytest.raises(PermissionError):
        secondary_fits(invented_fits(), selection_evidence(invented_oracle()), "P-inst")


def test_incomplete_or_stale_selection_evidence_is_refused():
    for bad in ("status", "chosen", "missing", "nonfinite", "duplicate"):
        rows = copy.deepcopy(invented_oracle())
        if bad == "status":
            rows[0]["status"] = "INCOMPLETE"
        elif bad == "chosen":
            rows[0]["chosen_mask"] = 99
        elif bad == "missing":
            rows[0]["mask_means"].pop()
        elif bad == "nonfinite":
            rows[0]["mask_means"][0]["B_AP"] = float("nan")
        else:
            rows[0] = rows[1]
        with pytest.raises(PermissionError):
            selection_evidence(rows)
