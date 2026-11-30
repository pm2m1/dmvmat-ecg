"""Narrow, hash-bound reuse of native-domain fits unaffected by CODE units."""

import json

from dmvmat_ecg.phase4.safety import new_json, sha

from .contract import ROOT, RUN

NATIVE_DOMAINS = ("CPSC", "Georgia", "Chapman-Ningbo")
MANIFEST = RUN / "UNITS_AMENDMENT_UNAFFECTED_REUSE.json"
ALLOWED_CHANGED = {
    "src/dmvmat_ecg/phase7/" + n
    for n in (
        "code_signals.py",
        "prepare_shards.py",
        "datasets.py",
        "reference_units.py",
        "jobs.py",
        "units.py",
        "units_reuse.py",
    )
}


def register(current):
    """No recipes/results rewritten; retain original compute hashes verbatim."""
    started = RUN / "PART_A_OPERATION_STARTED.json"
    original = json.loads(started.read_text())["compute"]
    original = {
        k: v
        for k, v in original.items()
        if k not in {"src/dmvmat_ecg/phase7/pipeline.py", "src/dmvmat_ecg/phase7/run.py"}
    }
    changed = {k for k in original.keys() | current.keys() if original.get(k) != current.get(k)}
    if not changed <= ALLOWED_CHANGED:
        raise PermissionError("Change outside the CODE units/reuse amendment; no legacy reuse")
    evidence = {}
    for folder, key in ((RUN / "targets", "code"), (RUN / "decomposition", "compute")):
        for p in sorted(folder.glob("*.json")):
            if p.name.endswith(".started.json"):
                continue
            r = json.loads(p.read_text())
            c = r["recipe"]
            if c.get("family") != "scratch" or c.get("domain") not in NATIVE_DOMAINS:
                raise PermissionError("Only completed scratch/native fits are unit-independent")
            if c.get(key) != original or sha(p.with_suffix(".npz")) != r["predictions_sha256"]:
                raise PermissionError("Original validation evidence changed")
            evidence[str(p.relative_to(ROOT))] = dict(
                report_sha256=sha(p),
                predictions_sha256=r["predictions_sha256"],
                recipe_field=key,
                native_domain=c["domain"],
                original_recipe=c,
            )
    payload = dict(
        schema="phase7-code-units-unaffected-reuse-v1",
        original_compute=original,
        amended_compute=current,
        changed_files=sorted(changed),
        files=evidence,
        amendment_sha256=sha(ROOT / "docs/phase7/UNITS_AMENDMENT.md"),
        original_started_sha256=sha(started),
        original_failed_sha256=sha(RUN / "PART_A_OPERATION_FAILED.json"),
        statement="Native data, model, optimizer, RNG and numerical fit implementation unchanged; no replay claimed",
    )
    if MANIFEST.exists():
        if json.loads(MANIFEST.read_text()) != payload:
            raise PermissionError("Existing units reuse evidence differs; preserve it")
    else:
        new_json(MANIFEST, payload)
    return payload


def allowed(path, report, current):
    if not MANIFEST.exists():
        return False
    m = json.loads(MANIFEST.read_text())
    key = str(path.relative_to(ROOT))
    e = m["files"].get(key)
    if e is None or m["amended_compute"] != current:
        return False
    if m["amendment_sha256"] != sha(ROOT / "docs/phase7/UNITS_AMENDMENT.md"):
        return False
    return (
        report["recipe"] == e["original_recipe"]
        and sha(path) == e["report_sha256"]
        and sha(path.with_suffix(".npz")) == e["predictions_sha256"]
    )


def same_recipe(old, new):
    return {k: v for k, v in old.items() if k != "code"} == {
        k: v for k, v in new.items() if k != "code"
    }
