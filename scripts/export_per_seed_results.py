"""Export saved aggregate results only: never loads signals, labels or predictions.

Default rebuild uses public CSVs plus the three explicit Phase 6 aggregate-report
locations. --verify checks the committed exports using public CSVs only.
"""

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

from dmvmat_ecg.phase4.safety import project_json

ROOT = Path(__file__).resolve().parents[1]
THRESHOLD = ("accuracy", "precision", "recall", "specificity", "F1", "balanced_accuracy", "NPV")
METRICS = ("AUROC", "AP", *THRESHOLD)
COUNTS = ("TP", "TN", "FP", "FN")


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def value(x):
    return None if x in (None, "", "N/A") else float(x)


def mean(values):
    return sum(values) / len(values) if all(x is not None for x in values) else None


def threshold_metrics(row):
    tp, tn, fp, fn = (int(row[k]) for k in COUNTS)
    n = int(row["N"])
    if min(tp, tn, fp, fn) < 0 or tp + tn + fp + fn != n or n <= 0:
        raise ValueError("Invalid aggregate count row")

    def ratio(a, b):
        return a / b if b else None

    recall, specificity = ratio(tp, tp + fn), ratio(tn, tn + fp)
    return dict(
        zip(
            THRESHOLD,
            (
                (tp + tn) / n,
                ratio(tp, tp + fp),
                recall,
                specificity,
                ratio(2 * tp, 2 * tp + fp + fn),
                mean([recall, specificity]),
                ratio(tn, tn + fn),
            ),
            strict=True,
        )
    )


def threshold_rows(rows, identities):
    output, grouped = [], defaultdict(list)
    for r in rows:
        out = {k: r[k] for k in (*identities, "label")}
        out.update(threshold_metrics(r))
        output.append(out)
        grouped[tuple(r[k] for k in identities)].append(out)
    for key, group in grouped.items():
        output.append(
            dict(
                zip(identities, key, strict=True),
                label="macro",
                **{k: mean([r[k] for r in group]) for k in THRESHOLD},
            )
        )
    return output


def check_means(rows, published, keys, metrics):
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(str(row[k]) for k in keys)].append(row)
    checked = 0
    for row in published:
        key = tuple(row[k] for k in keys)
        if key not in groups:
            raise ValueError(f"Missing published group: {key}")
        for k in metrics:
            actual, expected = mean([value(r[k]) for r in groups[key]]), value(row[k])
            if (actual is None) != (expected is None) or (
                actual is not None and not math.isclose(actual, expected, rel_tol=0, abs_tol=1e-9)
            ):
                raise ValueError(f"Mean mismatch {key} {k}: {actual} != {expected}")
            checked += 1
    return checked


def tex_escape(x):
    s = str(x)
    return "".join(
        {"_": r"\_", "%": r"\%", "&": r"\&", "#": r"\#", "{": r"\{", "}": r"\}", "$": r"\$"}.get(
            c, c
        )
        for c in s
    )


def export(phase, name, rows):
    if not rows:
        raise ValueError("Empty export")
    columns = list(rows[0])
    if any(set(r) != set(columns) for r in rows):
        raise ValueError("Mixed export schema")
    rendered = [{k: "N/A" if r[k] is None else str(r[k]) for k in columns} for r in rows]
    csvpath = ROOT / f"docs/phase{phase}/tables/per_seed/{name}.csv"
    texpath = ROOT / f"docs/phase{phase}/tables_latex/per_seed/{name}.tex"
    for p in (csvpath, texpath):
        p.parent.mkdir(parents=True, exist_ok=True)
    with csvpath.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rendered)
    # Longtable is deliberately unscaled: callers may select columns or use
    # landscape for wide tables; no tiny-font resize of hundreds of fit rows.
    lines = [
        "% Aggregate fits only; requires booktabs and longtable.",
        r"\begin{longtable}{" + "l" * len(columns) + "}",
        r"\toprule",
        " & ".join(tex_escape(k) for k in columns) + r" \\",
        r"\midrule",
        r"\endhead",
    ]
    lines += [" & ".join(tex_escape(r[k]) for k in columns) + r" \\" for r in rendered]
    lines += [r"\bottomrule", r"\end{longtable}"]
    texpath.write_text("\n".join(lines) + "\n")
    print(f"EXPORT phase{phase}/{name}: {len(rows)} aggregate rows")


def phase6_saved():
    # This completed scoring file stores aggregate per-fit metrics, not arrays.
    path = ROOT / "private/phase6_amendment2_continuation_v2/ANALYSIS.json"
    scores = project_json(path, [("per_fit",)])[("per_fit",)]
    roster = json.loads((ROOT / "docs/phase6/TEST_ROSTER.json").read_text())
    result = {True: [], False: []}
    for ptb, items in ((True, roster["classification_sources"]), (False, roster["target_fits"])):
        for item in items:
            key = item["source_id"] if ptb else item["validation_fit_id"]
            identity = (
                dict(model=item["model"], seed=item["seed"])
                if ptb
                else dict(
                    dataset=item["domain"],
                    model=item["model"],
                    budget=item["budget"],
                    seed=item["source_seed"],
                    draw=item["draw_seed"],
                )
            )
            m = scores[key]
            for r in m["per_label"]:
                result[ptb].append(dict(identity, label=r["label"], AUROC=r["AUROC"], AP=r["AP"]))
            result[ptb].append(
                dict(identity, label="macro", **{k: m["macro"][k] for k in ("AUROC", "AP")})
            )
    for ptb, rows in result.items():
        export(6, ("table2_ptb" if ptb else "table6_transfer") + "_ranking_metrics", rows)


def phase6_validation():
    dev = ROOT / "private/phase6_validation_run_v2"
    sources = {}
    # No hashes, source states, member IDs or per-record arrays are exported.
    for p in sorted((dev / "sources").glob("*.json")):
        if p.name.endswith(".started.json"):
            continue
        selected = [("recipe", k) for k in ("variant", "mode", "outputs", "seed")]
        selected += [("metrics",)]
        d = project_json(p, selected)
        sources[p.stem] = d
    a, b = [], []
    variants = {
        "base": "Base",
        "M1": "+M1",
        "M2": "+M1-M2",
        "M3": "+M1-M3",
        "M4": "+M1-M4",
        "M5": "+M1-M5",
    }

    def append_rows(out, identity, metrics):
        for r in metrics["per_label"]:
            out.append(
                dict(identity, label=r["label"], **{k: r[k] for k in ("N", *COUNTS, *METRICS)})
            )
        # Macro metrics do not have a confusion matrix.
        out.append(
            dict(identity, label="macro", **{k: None for k in ("N", *COUNTS)}, **metrics["macro"])
        )

    for d in sources.values():
        v = d[("recipe", "variant")]
        if d[("recipe", "outputs")] == 5 and v in variants:
            append_rows(a, dict(variant=variants[v], seed=d[("recipe", "seed")]), d[("metrics",)])
    chain = {
        ("base", "aligned", "mat"): "Base/MAT",
        ("M4", "aligned", "mat"): "M1-M4/MAT",
        ("M4", "aligned", "full"): "+M7",
        ("M5", "aligned", "full"): "+M5",
        ("M5", "placebo", "full"): "M6 replacement",
    }
    for p in sorted((dev / "targets").glob("*.json")):
        if p.name.endswith(".started.json"):
            continue
        fields = ("source_name", "domain", "budget", "selection", "s", "d")
        d = project_json(p, [("recipe", k) for k in fields] + [("metrics",)])
        if d[("recipe", "domain")] != "CPSC" or d[("recipe", "budget")] != 128:
            continue
        s = sources[d[("recipe", "source_name")]]
        v = chain.get((s[("recipe", "variant")], s[("recipe", "mode")], d[("recipe", "selection")]))
        if v is None:
            continue
        for split in ("A", "B"):
            append_rows(
                b,
                dict(
                    dataset=f"CPSC {split}",
                    variant=v,
                    seed=d[("recipe", "s")],
                    draw=d[("recipe", "d")],
                ),
                d[("metrics",)][split],
            )
    if len(a) != 108 or len(b) != 270:
        raise ValueError(f"Incomplete validation roster: {len(a)}, {len(b)}")
    for name, rows in [("ptb", a), ("cpsc", b)]:
        identity = ("variant", "seed") if name == "ptb" else ("dataset", "variant", "seed", "draw")
        export(
            6,
            f"validation_{name}_counts",
            [
                {k: r[k] for k in (*identity, "label", "N", *COUNTS)}
                for r in rows
                if r["label"] != "macro"
            ],
        )
        export(
            6,
            f"validation_{name}_metrics",
            [{k: r[k] for k in (*identity, "label", *METRICS)} for r in rows],
        )


def generate():
    for phase, prefix, seed, draw in (
        (6, "table", "seed", "draw"),
        (7, "table_", "source_seed", "draw_seed"),
    ):
        folder = ROOT / f"docs/phase{phase}/tables"
        for ptb in (True, False):
            stem = (
                f"{prefix}1_ptb_test_counts"
                if ptb
                else (f"{prefix}5_transfer_test_per_episode_counts")
            )
            identities = ("model", seed) if ptb else ("dataset", "model", "budget", seed, draw)
            counts = read(folder / f"{stem}.csv")
            if phase == 7:
                counts = [r for r in counts if r["aggregation"] in ("per seed", "per episode")]
            export(
                phase,
                ("table2_ptb" if ptb else "table6_transfer") + "_threshold_metrics",
                threshold_rows(counts, identities),
            )
            if phase == 7:
                table = "table_2_ptb_test_metrics" if ptb else "table_6_transfer_test_metrics"
                saved = [
                    r
                    for r in read(folder / f"{table}.csv")
                    if r["aggregation"] in ("per seed", "per episode")
                ]
                export(
                    phase,
                    ("table2_ptb" if ptb else "table6_transfer") + "_ranking_metrics",
                    [{k: r[k] for k in (*identities, "label", "AUROC", "AP")} for r in saved],
                )
    phase6_saved()
    phase6_validation()


def verify():
    checked = 0
    for phase, prefix in ((6, "table"), (7, "table_")):
        folder = ROOT / f"docs/phase{phase}/tables"
        for ptb in (True, False):
            keys = ("model", "label") if ptb else ("dataset", "model", "budget", "label")
            name = f"{prefix}2_ptb_test_metrics" if ptb else f"{prefix}6_transfer_test_metrics"
            published = read(folder / f"{name}.csv")
            if phase == 7:
                published = [r for r in published if r["aggregation"] == "mean"]
            base = "table2_ptb" if ptb else "table6_transfer"
            for suffix, metrics in (
                ("threshold_metrics", THRESHOLD),
                ("ranking_metrics", ("AUROC", "AP")),
            ):
                rows = read(folder / f"per_seed/{base}_{suffix}.csv")
                checked += check_means(rows, published, keys, metrics)
        if phase == 6:
            for domain, letter in (("ptb", "a"), ("cpsc", "b")):
                for kind, number, metrics in (
                    ("metrics", 4, METRICS),
                    ("counts", 3, ("N", *COUNTS)),
                ):
                    pub = read(folder / f"table{number}{letter}_{domain}_validation_{kind}.csv")
                    rows = read(folder / f"per_seed/validation_{domain}_{kind}.csv")
                    keys = (
                        ("variant", "label") if domain == "ptb" else ("dataset", "variant", "label")
                    )
                    # Public mean counts use exact rational notation.
                    if kind == "counts":
                        from fractions import Fraction

                        pub = [
                            {
                                k: str(float(Fraction(v))) if k in metrics else v
                                for k, v in r.items()
                            }
                            for r in pub
                        ]
                        for r in rows:
                            threshold_metrics(r)
                    checked += check_means(rows, pub, keys, metrics)
    print(f"PER_SEED_MEANS_MATCH: {checked} comparisons; absolute tolerance 1e-9 (CSV rounding)")
    return checked


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Public CSVs only; no private reads")
    if not parser.parse_args().verify:
        generate()
    verify()
