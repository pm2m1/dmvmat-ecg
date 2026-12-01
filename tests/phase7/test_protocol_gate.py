"""A layout file or passing synthetic test cannot finalize an empirical protocol."""

import itertools
import json
from types import SimpleNamespace

import pytest

from dmvmat_ecg.phase7 import protocol
from dmvmat_ecg.phase7.protocol import require_complete


def payload():
    return dict(
        sources=24,
        targets=3456,
        ssl=4,
        oracle=[dict(status="COMPLETE")] * 4,
        decision=dict(status="COMPLETE", selected="P-inst"),
    )


def test_complete_validation_roster_is_necessary_but_never_authorizes_test():
    assert require_complete(**payload()) is None


@pytest.mark.parametrize(
    "field,value",
    [
        ("sources", 23),
        ("targets", 3455),
        ("ssl", 3),
        ("oracle", [dict(status="INCOMPLETE")] * 4),
        ("decision", dict(status="UNRESOLVED", selected=None)),
    ],
)
def test_incomplete_empirical_evidence_fails_closed(field, value):
    x = payload()
    x[field] = value
    with pytest.raises(PermissionError):
        require_complete(**x)


def test_missing_runtime_is_unknown_not_zero_or_incomplete_scientific_evidence():
    result = protocol.replay_estimate([120.0, None, 240.0])
    assert result["target_fits"] == 3
    assert result["target_fits_with_recorded_runtime"] == 2
    assert result["target_fits_without_recorded_runtime"] == 1
    assert result["summed_recorded_target_seconds"] == 360.0
    assert result["recorded_subset_replay_hours_two_workers_with_50pct_margin"] == 0.075
    assert result["target_replay_hours_two_workers_with_50pct_margin"] is None
    assert result["missing_runtimes_imputed"] is False


@pytest.mark.parametrize("invalid", [-1, 0, float("nan"), float("inf"), "10", True])
def test_invalid_runtime_is_not_silently_discarded(invalid):
    with pytest.raises(ValueError, match="Invalid recorded"):
        protocol.replay_estimate([120, invalid])


def test_roster_recovery_requires_exact_equality_and_never_overwrites(tmp_path):
    path = tmp_path / "invented_roster.json"
    data = dict(targets=[{"seed": 7}], part_b_authorized=False)
    protocol.preserve_or_create(path, data)
    original, timestamp = path.read_bytes(), path.stat().st_mtime_ns
    protocol.preserve_or_create(path, data)
    assert path.read_bytes() == original and path.stat().st_mtime_ns == timestamp
    with pytest.raises(PermissionError, match="preserve and stop"):
        protocol.preserve_or_create(path, dict(data, part_b_authorized=True))
    assert path.read_bytes() == original and path.stat().st_mtime_ns == timestamp


def test_finalize_with_recovered_null_timings_and_a_preserved_partial_roster(tmp_path, monkeypatch):
    """Reproduce the full writer failure with invented validation metadata only."""
    run, dev, code = [tmp_path / "private" / n for n in ("run", "development", "code")]
    for p in (run / "sources", dev / "sources", code, tmp_path / "docs/phase7"):
        p.mkdir(parents=True)

    def write(path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data))

    monkeypatch.setattr(protocol, "ROOT", tmp_path)
    monkeypatch.setattr(protocol, "RUN", run)
    monkeypatch.setattr(protocol, "DEV", dev)
    monkeypatch.setattr(protocol, "CODE", code)
    monkeypatch.setattr(protocol, "sha", lambda _: "invented-sha")
    monkeypatch.setattr(protocol, "runtime_scope", lambda: SimpleNamespace(extra_files=set()))
    decision = dict(status="COMPLETE", selected="P-patient", means={"P-patient": 0.6})
    monkeypatch.setattr(protocol, "variant_decision", lambda _: decision)
    from tests.phase7.test_oracle_secondary import invented_oracle

    oracle = invented_oracle()
    monkeypatch.setattr(protocol, "oracle_analysis", lambda _: (oracle, []))
    write(
        code / "ADAPTATION_AND_SSL_READY.json",
        dict(summary=dict(locked_test=dict(assigned_exams=60, assigned_patients=40))),
    )
    for family, architecture, outputs in itertools.product(
        protocol.VARIANTS, ("M4", "flat"), (2, 5)
    ):
        seeds = protocol.SOURCE_SEEDS if outputs == 2 else (101, 202, 303)
        for seed in seeds:
            name = f"{architecture}_{outputs}_{seed}_{family}"
            write(
                run / "sources" / (name + ".json"),
                dict(
                    checkpoint=f"private/{name}.pt",
                    checkpoint_sha256="invented-sha",
                    predictions_sha256="invented-sha",
                    thresholds=[0.5] * outputs,
                ),
            )
    for architecture, seeds in (
        ("M4", (101, 202, 303)),
        ("flat", (101, 202)),
        ("xresnet", (101, 202)),
        ("M4", protocol.SOURCE_SEEDS),
    ):
        for seed in seeds:
            outputs = 2 if seed in protocol.SOURCE_SEEDS else 5
            mode = "original" if outputs == 2 else "classification"
            name = f"{architecture}_{outputs}_{seed}_{mode}"
            write(
                dev / "sources" / (name + ".json"),
                dict(
                    checkpoint=f"private/{name}.pt",
                    checkpoint_sha256="invented-sha",
                    predictions_sha256="invented-sha",
                    thresholds=[0.5] * outputs,
                ),
            )
    for i in range(4):
        write(run / "ssl" / f"ssl{i}.json", {})
    for family, domain, seed in itertools.product(
        ("scratch", "P-patient"),
        ("CPSC", "Georgia", "Chapman-Ningbo", "CODE-15%"),
        protocol.SOURCE_SEEDS,
    ):
        write(
            run / "decomposition" / f"{family}_s{seed}_{domain}.json",
            dict(predictions_sha256="invented-sha"),
        )
    reports = {}
    for domain, (family, architecture, method), budget, seed, draw in itertools.product(
        ("CODE-15%", "Chapman-Ningbo"),
        (
            ("scratch", "M4", "full"),
            ("P-patient", "M4", "full"),
            ("P-patient", "M4", "head"),
            ("P-patient", "flat", "full"),
        ),
        protocol.BUDGETS,
        protocol.SOURCE_SEEDS,
        protocol.DRAWS,
    ):
        r = dict(
            recipe=dict(
                family=family,
                architecture=architecture,
                domain=domain,
                source_seed=seed,
                draw_seed=draw,
                budget=budget,
                method=method,
                source_name=f"{architecture}_{seed}_{family}",
                source_sha256="invented-sha",
                target_binding={"invented": domain},
                normalization={"invented": True},
            ),
            predictions_sha256="invented-sha",
            runtime_seconds=10.0,
        )
        if family == "scratch" and domain == "Chapman-Ningbo":
            name = f"private/development/targets/{budget}_{seed}_{draw}.json"
            write(tmp_path / name, dict(runtime_seconds=None))
            r.update(reused=True, historical_report=name, runtime_seconds=0.0)
        reports[family, architecture, domain, seed, draw, budget, method] = r
    from dmvmat_ecg.phase4.runtime import mask_dict

    for domain, mask in (("CODE-15%", 30), ("Chapman-Ningbo", 122)):
        for seed in protocol.SOURCE_SEEDS:
            baseline = reports["P-patient", "M4", domain, seed, 16101, 128, "full"]
            recipe = dict(
                baseline["recipe"],
                method="oracle",
                mask_index=mask,
                mask={k: v == "ADAPT" for k, v in mask_dict(mask).items()},
            )
            reports["P-patient", "M4", domain, seed, 16101, 128, "oracle", mask] = dict(
                recipe=recipe, predictions_sha256="invented-oracle-sha", runtime_seconds=10.0
            )
    reports.update({f"invented-unneeded-{i}": {} for i in range(3456 - len(reports))})
    monkeypatch.setattr(protocol, "target_rows", lambda: ([], reports))

    protocol.finalize()
    complete = json.loads((run / "PART_A_COMPLETE.json").read_text())
    assert complete["decision"] == decision
    assert complete["test_data_accessed"] is False
    assert complete["estimates"]["target_fits_without_recorded_runtime"] == 27
    assert complete["estimates"]["target_fits_with_recorded_runtime"] == 195
    assert complete["estimates"]["target_fits"] == 222
    assert complete["estimates"]["target_replay_hours_two_workers_with_50pct_margin"] is None
    roster = run / "PART_B_ROSTER.json"
    original, timestamp = roster.read_bytes(), roster.stat().st_mtime_ns
    assert json.loads(original)["part_b_authorized"] is False
    assert len(json.loads(original)["targets"]) == 222
    assert len(json.loads(original)["secondary_contrasts"]) == 2
    destination = tmp_path / "docs/phase7/PHASE7_PROTOCOL.md"
    assert "27 historical per-fit runtimes are unavailable" in destination.read_text()
    # Simulate the old crash's roster-only partial write in this invented directory.
    destination.unlink()
    (run / "PART_A_COMPLETE.json").unlink()
    protocol.finalize()
    assert roster.read_bytes() == original and roster.stat().st_mtime_ns == timestamp
    assert destination.exists()

    # Explicit pre-test amendment preserves a prior 216-fit roster and protocol.
    current = json.loads(roster.read_text())
    old = {
        k: v
        for k, v in current.items()
        if k not in ("secondary_contrasts", "oracle_selection_evidence")
    }
    old["targets"] = old["targets"][:216]
    roster.write_text(json.dumps(old))
    old_roster, old_complete, old_protocol = (
        roster.read_bytes(),
        (run / "PART_A_COMPLETE.json").read_bytes(),
        destination.read_bytes(),
    )
    protocol.finalize(amend_oracle_secondaries=True)
    assert roster.read_bytes() == old_roster
    assert (run / "PART_A_COMPLETE.json").read_bytes() == old_complete
    assert (
        run / "protocol_revisions/before_oracle_secondaries/PHASE7_PROTOCOL.md"
    ).read_bytes() == old_protocol
    amended = json.loads((run / "PART_B_ROSTER_ORACLE_SECONDARIES.json").read_text())
    assert len(amended["targets"]) == 222
    assert amended["part_b_authorized"] is False
    assert "secondary, descriptive" in destination.read_text()
    assert "PART_B_ROSTER_ORACLE_SECONDARIES.json" in destination.read_text()
