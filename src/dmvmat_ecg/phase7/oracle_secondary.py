"""Validation-derived fixed masks for a disclosed descriptive pre-test amendment."""

import math

from dmvmat_ecg.phase4.runtime import mask_dict

from .contract import SOURCE_SEEDS
from .output_contract import (
    BOOTSTRAP_REPLICATES,
    BOOTSTRAP_SEED,
    SECONDARY_CONTRASTS,
    SECONDARY_DRAW,
    SECONDARY_EPISODES,
    SECONDARY_VARIANT,
)


def selection_evidence(oracle):
    """B-best is displayed as post-selection description, never selected for test."""
    evidence = []
    for summary in oracle:
        if summary["status"] != "COMPLETE":
            raise PermissionError("Incomplete validation oracle")
        means = {row["mask"]: row for row in summary["mask_means"]}
        if len(means) != 128 or set(means) != set(range(128)):
            raise PermissionError("All 128 masks required")
        if not all(math.isfinite(row[k]) for row in means.values() for k in ("A_AP", "B_AP")):
            raise PermissionError("Unsupported validation oracle evidence")
        a = min(means, key=lambda m: (-means[m]["A_AP"], m))
        b = min(means, key=lambda m: (-means[m]["B_AP"], m))
        if a != summary["chosen_mask"]:
            raise PermissionError("Recorded A selection differs")
        mask = mask_dict(a)
        evidence.append(
            dict(
                family=summary["family"],
                domain=summary["domain"],
                episodes=SECONDARY_EPISODES,
                draw_seed=SECONDARY_DRAW,
                full=means[127],
                selected_A=means[a],
                best_B=means[b],
                selected_minus_full_A=means[a]["A_AP"] - means[127]["A_AP"],
                selected_minus_full_B=means[a]["B_AP"] - means[127]["B_AP"],
                frozen=[name for name, value in mask.items() if value == "SHARE"],
                adapted=[name for name, value in mask.items() if value == "ADAPT"],
            )
        )
    keys = [(r["family"], r["domain"]) for r in evidence]
    expected = {(f, c.domain) for f in ("P-inst", "P-patient") for c in SECONDARY_CONTRASTS}
    if len(keys) != 4 or set(keys) != expected:
        raise PermissionError("Both variants and both validation oracle domains required")
    return evidence


def secondary_fits(reports, evidence, selected):
    """Resolve exactly three recorded A-selected fits per target, same full-FT pairs."""
    if selected != SECONDARY_VARIANT:
        raise PermissionError("The disclosed secondary amendment specifies P-patient")
    fits, contrasts = [], []
    for c in SECONDARY_CONTRASTS:
        e = next(r for r in evidence if (r["family"], r["domain"]) == (selected, c.domain))
        index = e["selected_A"]["mask"]
        method = "head" if index == 0 else "full" if index == 127 else "oracle"
        for seed in SOURCE_SEEDS:
            key = (selected, "M4", c.domain, seed, SECONDARY_DRAW, 128, method)
            if method == "oracle":
                key += (index,)
            r = reports[key]
            full = reports[selected, "M4", c.domain, seed, SECONDARY_DRAW, 128, "full"]
            recipe, baseline = r["recipe"], full["recipe"]
            expected = dict(
                family=selected,
                architecture="M4",
                domain=c.domain,
                source_seed=seed,
                draw_seed=SECONDARY_DRAW,
                budget=128,
                method=method,
            )
            if any(recipe.get(k) != v for k, v in expected.items()):
                raise PermissionError("Secondary episode identity differs")
            if recipe.get("mask") != {k: v == "ADAPT" for k, v in mask_dict(index).items()}:
                raise PermissionError("Secondary fitted mask differs from split-A selection")
            if method == "oracle" and recipe.get("mask_index") != index:
                raise PermissionError("Secondary mask index differs")
            if any(
                k not in recipe or k not in baseline or recipe[k] != baseline[k]
                for k in ("source_name", "source_sha256", "target_binding", "normalization")
            ):
                raise PermissionError("Secondary arms have different source or cohort bindings")
            fits.append(r)
        contrasts.append(
            dict(
                id=c.name,
                analysis_role="secondary, descriptive",
                domain=c.domain,
                variant=selected,
                architecture="M4",
                metric="AP",
                budget=128,
                source_seeds=list(SOURCE_SEEDS),
                draw_seed=SECONDARY_DRAW,
                episodes=SECONDARY_EPISODES,
                selected_mask=index,
                frozen=e["frozen"],
                adapted=e["adapted"],
                selection_split="A",
                comparator="full FT on the same three episodes",
                CI_level=0.95,
                bootstrap_replicates=BOOTSTRAP_REPLICATES,
                bootstrap_seed=BOOTSTRAP_SEED,
                bootstrap_unit=c.unit,
                bonferroni_family_member=False,
                bitwise_replay_required=True,
            )
        )
    return fits, contrasts


def markdown(evidence):
    lines = [
        "## Validation-informed pre-test amendment: descriptive oracle contrasts",
        "",
        "S1/S2 were added at the author's request after seeing the validation oracle ranks and AP results, before any Phase7 test access. The seven primary contrasts, their Bonferroni family and all fitting settings remain unchanged.",
        "All values below average the same three source seeds15101–15103 and draw16101 at128 labels. The B-best mask is a retrospective validation description only; it is not used to select a test mask. Every prediction head remains trainable.",
        "",
        "| Variant | Target | Full A/B AP | A-selected mask | A-selected A/B AP | B-best mask | B-best A/B AP | Selected − full A/B | Frozen modules of A-selected mask |",
        "|---|---|---|---:|---|---:|---|---|---|",
    ]
    for e in evidence:

        def pair(row):
            return f"{row['A_AP']:.9f} / {row['B_AP']:.9f}"

        lines.append(
            f"| {e['family']} | {e['domain']} | {pair(e['full'])} | {e['selected_A']['mask']} | {pair(e['selected_A'])} | {e['best_B']['mask']} | {pair(e['best_B'])} | {e['selected_minus_full_A']:+.9f} / {e['selected_minus_full_B']:+.9f} | {', '.join(e['frozen']) or 'None'} |"
        )
    lines += [
        "",
        "S1 (CODE) and S2 (Chapman): chosen P-patient Five-view A-selected oracle mask minus P-patient Five-view full FT, macro AP at128 labels. Both arms use exactly the same three source × draw16101 episodes, not the nine-episode primary mean. Select one global mask per target by mean split-A AP across these three sources; ties favor the lower mask index as in the completed oracle. Do not choose per-source masks or the split-B optimum.",
        "Paired grouped-bootstrap95% CI,10000 replicates, seed97211; patients for CODE and known duplicate groups for Chapman, identical resamples across both arms and the same finite-replicate rule. S1/S2 are secondary, descriptive; no Bonferroni interval or confirmatory success claim is assigned. Add both rows to the primary-contrast output table with analysis_role='secondary, descriptive', Bonferroni fields N/A, and a descriptive interpretation.",
        "The six selected-mask fit references must pass the same bitwise A/B replay and prediction-before-label sealing requirements. The paired full-FT references are the draw16101 subset of the existing primary roster. No new fitting, test signals, test labels or test predictions were used to make this amendment.",
    ]
    return "\n".join(lines)
