"""Final public-only checks and descriptive findings; never test evaluation."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from dmvmat_ecg.phase4.safety import sha

from .inputs import DOCS, ROOT, RUN


def findings():
    target = DOCS / "XAI_RESULTS.md"
    text = target.read_text()
    marker = "### Phase 9c findings at a glance"
    if marker in text:
        return
    t9 = list(csv.DictReader((DOCS / "tables/T9_lead_and_beat_contrasts.csv").open()))
    t10 = list(csv.DictReader((DOCS / "tables/T10_method_comparison_and_signed_IG.csv").open()))
    t11 = list(csv.DictReader((DOCS / "tables/T11_prognosis_labels_and_HR_adjustment.csv").open()))
    lines = [
        marker,
        "",
        "**Exploratory, specified after Phase 9/9b results.**",
        "",
        "| Output | CAM gate | IG gate | Gradient gate | SmoothGrad gate |",
        "|---|---|---|---|---|",
    ]
    for label in ("NORM", "MI", "STTC", "CD", "HYP", "macro"):
        status = [
            next(
                r["status"]
                for r in t10
                if r["kind"] == "method_gate" and r["label"] == label and r["method"] == method
            )
            for method in ("CAM", "IG", "Gradient", "SmoothGrad")
        ]
        lines.append("| " + " | ".join([label, *status]) + " |")
    lines += [
        "",
        "All positive pointwise beat runs follow; no multiplicity adjustment is implied.",
        "",
        "| Class | Lead | Method | Positive-run interval (ms) | R-to-QRS-offset overlap | Interpretation |",
        "|---|---|---|---|---|---|",
    ]
    for r in t9:
        if r["kind"] == "positive_pointwise_beat_run":
            lines.append(
                f"| {r['group']} | {r['lead']} | {r['method']} | {r['start_ms']} to {r['end_ms']} | {r['overlaps_R_to_QRS_offset']} | {r['interpretation']} |"
            )
    lines += [
        "",
        "| CODE phenotype | Positives | Age/sex-adjusted risk association, mean rho [95% CI] |",
        "|---|---:|---|",
    ]
    for r in t11:
        if r["kind"] == "age_sex_adjusted_phenotype_association" and r["seed"] == "mean over seeds":
            lines.append(
                f"| {r['phenotype']} | {r['N_positive']} | {r['value']} [{r['CI95_low']}, {r['CI95_high']}] |"
            )
    lines += [
        "",
        "ST means sinus tachycardia. These are associations in a death-enriched validation sample, not mechanisms.",
        "",
        "| Descriptive Cox comparison | Seed summary | N | Apparent C / paired difference [95% CI] |",
        "|---|---|---:|---|",
    ]
    for r in t11:
        if r["kind"] in ("apparent_validation_refit_C", "paired_apparent_C_difference") and r[
            "seed"
        ] in ("mean over seeds", "shared deterministic fit"):
            lines.append(
                f"| {r['model']} | {r['seed']} | {r['N']} | {r['value']} [{r['CI95_low']}, {r['CI95_high']}] |"
            )
    row = next(
        r
        for r in t10
        if r["kind"] == "signed_IG_segment_mass"
        and r["component"] == "net"
        and r["label"] == "CD"
        and r["segment"] == "T"
    )
    lines += [
        "",
        f"CD T-wave net IG mass is {row['case']} [{row['within_class_CI95_low']}, {row['within_class_CI95_high']}] "
        f"relative to the zero baseline. Its class-minus-NORM contrast is {row['difference']} "
        f"[{row['CI95_low']}, {row['CI95_high']}]. Signs and null intervals are retained; "
        "negative attribution is not a causal protective effect.",
        "",
        "Raw enrichment is not an independent clinical explanation. Consider class-vs-NORM differences only "
        "alongside sanity checks, uncertainty and the correction above. Validation refit C-indices do not correct optimism.",
        "",
    ]
    target.write_text(text.rstrip() + "\n\n" + "\n".join(lines))


def main():
    complete = json.loads((RUN / "REPORT_COMPLETE.json").read_text())
    if not complete["no_test_access"] or complete["checkpoints"] != 6:
        raise PermissionError("Analysis incomplete")
    findings()
    logs = RUN / f"verification_{time.time_ns()}"
    logs.mkdir()
    commands = [
        [sys.executable, "-m", "pytest", "-q"],
        [str(ROOT / ".venv/bin/ruff"), "check", "src", "scripts", "tests"],
        [str(ROOT / ".venv/bin/ruff"), "format", "--check", "src", "scripts", "tests"],
        [sys.executable, "scripts/verify_frozen_protocols.py"],
    ]
    for i, cmd in enumerate(commands):
        with (logs / f"check_{i}.log").open("x") as f:
            r = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT)
        print("PHASE9C_FINAL_CHECK", i, r.returncode, flush=True)
        if r.returncode:
            raise RuntimeError("Final verification failed; evidence preserved")
    tests = int(re.search(r"(\d+) passed", (logs / "check_0.log").read_text()).group(1))
    prior = json.loads((RUN / "PRIOR_PUBLIC_HASHES.json").read_text())
    changed = {
        "docs/phase9/XAI_RESULTS.md",
        "docs/phase9/figures/beat_averaged_saliency.svg",
        "docs/phase9/figures/heart_territory_maps.svg",
    }
    for name, expected in prior["files"].items():
        if (
            name not in changed
            and hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected
        ):
            raise PermissionError("An unrelated Phase9/9b public artifact changed")
    for name in ("beat_averaged_saliency.svg", "heart_territory_maps.svg"):
        if (
            hashlib.sha256((RUN / "withdrawn_or_replaced" / name).read_bytes()).hexdigest()
            != prior["files"]["docs/phase9/figures/" + name]
        ):
            raise PermissionError("Earlier figure archive hash differs")
    archive = RUN / "withdrawn_or_replaced/XAI_RESULTS_BEFORE_PHASE9C.md"
    if (
        hashlib.sha256(archive.read_bytes()).hexdigest()
        != prior["files"]["docs/phase9/XAI_RESULTS.md"]
    ):
        raise PermissionError("Earlier report archive hash differs")
    from .report import corrected_earlier_report

    old = archive.read_text()
    expected_prefix = corrected_earlier_report(old).rstrip() + "\n\n## Phase 9c"
    if not (DOCS / "XAI_RESULTS.md").read_text().startswith(expected_prefix):
        raise PermissionError("Earlier results modified beyond disclosed link correction")
    if (DOCS / "figures/heart_territory_maps.svg").exists():
        raise RuntimeError("Withdrawn schematic still in public figures")
    allpaths = []
    for args in (["git", "ls-files"], ["git", "ls-files", "--others", "--exclude-standard"]):
        allpaths += subprocess.check_output(args, cwd=ROOT, text=True).splitlines()
    prohibited = {
        ".npy",
        ".npz",
        ".pt",
        ".pth",
        ".pkl",
        ".h5",
        ".parquet",
        ".pdf",
        ".mat",
        ".hea",
        ".dat",
    }
    bad = [
        p
        for p in allpaths
        if p.startswith("private/")
        or p.startswith("data/")
        and p != "data/README.md"
        or Path(p).suffix.lower() in prohibited
    ]
    if (
        bad
        or subprocess.check_output(
            ["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True
        ).strip()
    ):
        raise PermissionError("Protected or unexpected staged material")
    if subprocess.run(
        ["git", "check-ignore", "-q", str(RUN / "INPUT_VERIFICATION.json")], cwd=ROOT
    ).returncode:
        raise PermissionError("Private outputs unignored")
    for p in DOCS.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", p.read_text()):
            if (
                not link.startswith(("https:", "http:", "#"))
                and not (p.parent / link.split("#")[0]).exists()
            ):
                raise ValueError(f"Broken link in {p.name}")
    svg = list((DOCS / "figures").rglob("*.svg"))
    for p in svg:
        ET.parse(p)
    (DOCS / "PHASE9C_VALIDATION_REPORT.md").write_text(
        "# Phase 9c engineering verification\n\n**Exploratory, specified after Phase 9/9b results; validation only.**\n\n"
        f"{tests} tests passed. Ruff lint/format and historical Phase6/7/8 hashes passed. {len(svg)} SVGs parse; local links resolve.\n\n"
        f"All {complete['recorded_array_hashes']} original array hashes and six checkpoint hashes were verified before use. "
        "Original arrays, receipts and neural states remained unchanged. No locked tests, new prognosis inference or neural training. "
        "Classical Cox regressions are explicitly apparent validation-refit descriptions.\n\n"
        "The earlier heart and beat SVGs and pre-correction report are privately archived with matching hashes. T7/T8 remain unchanged. "
        "Only the requested schematic removal, beat replacement, interpretation banner and report link correction alter previous public outputs. "
        "All working arrays, labels, IDs and regression fits remain ignored. No protected file staged or unignored. "
        "No commit, push or merge.\n"
    )
    manifest = DOCS / "SOURCE_AND_AGGREGATE_HASHES.json"
    folders = [
        DOCS,
        *[ROOT / f"src/dmvmat_ecg/{p}" for p in ("phase9", "phase9b", "phase9c")],
        *[ROOT / f"tests/{p}" for p in ("phase9", "phase9b", "phase9c")],
    ]
    paths = [
        p
        for folder in folders
        for p in folder.rglob("*")
        if p.is_file()
        and p != manifest
        and "__pycache__" not in p.parts
        and p.suffix in {".py", ".md", ".txt", ".csv", ".tex", ".svg", ".json"}
    ]
    payload = dict(
        schema="phase9-through-9c-public-only-v3",
        author_commit_required=True,
        publication_approval_claimed=False,
        phase9_original_commit="11a1e8e33383c139c66df839d07665c95a5c9909",
        previous_public_manifest_sha256=sha(RUN / "PRIOR_PUBLIC_HASHES.json"),
        phase9c="exploratory, specified after Phase 9/9b results",
        files={
            str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths)
        },
    )
    manifest.write_text(json.dumps(payload, indent=2) + "\n")
    print("PHASE9C_CHECKS_COMPLETE", tests, "passed;", len(paths), "public hashes", flush=True)


if __name__ == "__main__":
    main()
