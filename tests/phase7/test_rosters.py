"""Finite validation roster arithmetic, no execution of clinical fits."""

import pytest

from dmvmat_ecg.phase7.contract import DOMAINS, VARIANTS
from dmvmat_ecg.phase7.run import oracle_roster, target_roster


def test_all_regular_and_oracle_jobs_are_validation_scoped():
    regular = target_roster(("scratch", *VARIANTS), DOMAINS)
    oracle = oracle_roster()
    assert len(regular) == len(set(regular)) == 1944
    assert len(oracle) == len(set(oracle)) == 1536
    assert {r[4] for r in oracle} == {16101}
    assert {r[5] for r in oracle} == {128}
    assert {r[2] for r in oracle} == {"CODE-15%", "Chapman-Ningbo"}
    # 24 oracle aliases per family/domain/source are existing head/full jobs.
    assert sum(r[-1] in (0, 127) for r in oracle) == 24
    assert len(regular) + len(oracle) - 24 == 3456


@pytest.mark.parametrize(
    "families,domains",
    [
        (("invented",), ("CPSC",)),
        (("scratch",), ("test",)),
    ],
)
def test_unregistered_families_or_test_domains_have_no_runner_capability(families, domains):
    with pytest.raises(PermissionError):
        target_roster(families, domains)
