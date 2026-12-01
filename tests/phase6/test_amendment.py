"""Synthetic-only tests of Amendment 1 evidence selection and hard gate."""

import json
from types import SimpleNamespace

import pytest

from dmvmat_ecg.phase4.safety import sha
from dmvmat_ecg.phase6 import amendment, report


def synthetic_roster():
    sources, fits = {}, {}
    for v in ("flat", "xresnet", "base", "M4", "M5"):
        for s in (101, 202) if v in ("flat", "xresnet") else (101, 202, 303):
            sources[f"class_{v}_{s}"] = dict(recipe=dict(outputs=5, variant=v, seed=s))
    for variant, mode, policy in amendment.TEST_METHODS:
        for h in amendment.DOMAINS:
            for s in amendment.SEEDS:
                source_id = f"{variant}_{mode}_{s}" + ("_" + h if mode == "aligned" else "")
                sources[source_id] = dict(
                    recipe=dict(
                        outputs=2,
                        variant=variant,
                        mode=mode,
                        seed=s,
                        domain=h if mode == "aligned" else None,
                    )
                )
                for d in amendment.DRAWS:
                    for b in amendment.BUDGETS:
                        fits[f"{source_id}_{h}_{d}_{b}"] = dict(
                            recipe=dict(
                                source_name=source_id,
                                domain=h,
                                s=s,
                                d=d,
                                budget=b,
                                selection=policy,
                            ),
                            state_hash="invented",
                            history=[1.0] * 200,
                        )
    return sources, fits


def test_reduced_roster_has_no_test_ablation_fits():
    sources, fits = synthetic_roster()
    r = amendment.test_roster(sources, fits)
    assert len(r["classification_sources"]) == 13 and len(r["transfer_sources"]) == 18
    assert len(r["target_fits"]) == 324 and r["counts"]["source_training_fits"] == 0
    assert all(v["model"] != "Five-view + M5" for v in r["target_fits"])
    assert all(v["replay_status"] == "NOT_RUN" for v in r["target_fits"])
    assert all(
        v["source_id"].startswith("M4_placebo")
        for v in r["target_fits"]
        if v["model"] == "Transfer Proposed"
    )


def test_roster_missing_episode_stops_and_missing_trace_is_not_success():
    sources, fits = synthetic_roster()
    name = next(iter(fits))
    fits[name]["history"] = None
    r = amendment.test_roster(sources, fits)
    assert r["counts"]["trace_less_target_replays"] == 1
    assert (
        next(v for v in r["target_fits"] if v["validation_fit_id"] == name)["replay_success_label"]
        == "arrays replayed, traces unavailable"
    )
    del fits[name]
    with pytest.raises(PermissionError):
        amendment.test_roster(sources, fits)


def test_collapse_flags_are_or_and_do_not_filter_sources():
    sources = {}
    for n, epoch, auc in (("early", 2, 0.9), ("low", 12, 0.84), ("stable", 9, 0.9)):
        sources[n] = dict(
            recipe=dict(outputs=2, mode="aligned", variant="M4", seed=15101, domain="CPSC"),
            selected_epoch=epoch,
            metrics=dict(macro=dict(AUROC=auc), per_label=[dict(AUROC=auc)] * 2),
        )
    assert len(amendment.collapse_rows(sources)) == 2 and len(sources) == 3


def test_exact_author_reply_only():
    assert amendment.continuation_hash("CONTINUE " + "a" * 40) == "a" * 40


@pytest.mark.parametrize(
    "reply",
    [
        "continue " + "a" * 40,
        "CONTINUE " + "a" * 39,
        "CONTINUE " + "g" * 40,
        "protocol committed, continue",
        "CONTINUE " + "a" * 40 + "\n",
        "yes",
    ],
)
def test_other_replies_are_not_authorization(reply):
    with pytest.raises(PermissionError):
        amendment.continuation_hash(reply)


def test_recorded_timing_uses_hash_bound_validation_reports_only(tmp_path, monkeypatch):
    monkeypatch.setattr(amendment, "ROOT", tmp_path)
    p = tmp_path / "private/phase4b_run/fits/invented.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps(dict(runtime_seconds=30.0)))
    descriptor = dict(
        runtime_seconds=0,
        historical_report=str(p.relative_to(tmp_path)),
        historical_report_sha256=sha(p),
    )
    assert amendment.recorded_runtime(descriptor, SimpleNamespace(extra_files=set())) == 30.0
    descriptor["historical_report"] = "private/phase4c_confirm_run/invented.json"
    with pytest.raises(PermissionError):
        amendment.recorded_runtime(descriptor, SimpleNamespace(extra_files=set()))


def test_original_generator_cannot_overwrite_author_amendment(tmp_path, monkeypatch):
    monkeypatch.setattr(report, "ROOT", tmp_path)
    p = tmp_path / "docs/phase6/PROTOCOL_AMENDMENT_1.md"
    p.parent.mkdir(parents=True)
    p.write_text("Invented amendment")
    with pytest.raises(PermissionError):
        report.write()


def test_public_hashes_detect_modified_file(tmp_path, monkeypatch):
    monkeypatch.setattr(amendment, "ROOT", tmp_path)
    source = tmp_path / "invented.py"
    source.write_text("x = 1\n")
    monkeypatch.setattr(amendment, "public_files", lambda: [source])
    amendment.write_hashes()
    source.write_text("x = 2\n")
    with pytest.raises(PermissionError):
        amendment.verify_hashes()


def test_public_hashes_detect_added_code(tmp_path, monkeypatch):
    monkeypatch.setattr(amendment, "ROOT", tmp_path)
    source = tmp_path / "invented.py"
    source.write_text("x = 1\n")
    files = [source]
    monkeypatch.setattr(amendment, "public_files", lambda: files)
    amendment.write_hashes()
    extra = tmp_path / "added.py"
    extra.write_text("x = 1\n")
    files.append(extra)
    with pytest.raises(PermissionError):
        amendment.verify_hashes()
