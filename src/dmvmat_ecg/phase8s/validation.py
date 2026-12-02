"""Saved validation frequency-ablation predictions only; no inference."""

import numpy as np

from dmvmat_ecg.phase8.bootstrap import WeightedC, interval


def frequency_bootstrap(rows, predictions, padded, *, draws=10000, seed=98211, progress=None):
    event = np.array([r["event"] for r in rows], bool)
    time = np.array([r["time"] for r in rows], float)
    n = len(rows)
    functions, point, sample = {}, {}, {}
    for group, use in (("padded", padded), ("unpadded", ~padded)):
        ix = np.flatnonzero(use)
        functions[group] = (
            ix,
            {
                name: [
                    WeightedC(event[ix], time[ix], item["eta"][ix]) if len(ix) else None
                    for item in items
                ]
                for name, items in predictions.items()
            },
        )
        point[group] = {
            name: np.array([f(np.ones(len(ix))) if f else np.nan for f in fs])
            for name, fs in functions[group][1].items()
        }
        sample[group] = np.empty(draws)
    rng = np.random.default_rng(seed)
    for b in range(draws):
        w = rng.multinomial(n, np.full(n, 1 / n)).astype(float)
        for group, (ix, fs) in functions.items():
            values = {
                name: np.mean([f(w[ix]) if f else np.nan for f in fns]) for name, fns in fs.items()
            }
            sample[group][b] = values["baseline"] - values["frequency_ablated"]
        if progress and (b + 1) % 1000 == 0:
            progress(b + 1)
    result = []
    for group, (ix, _) in functions.items():
        for j, seed_value in enumerate([v["seed"] for v in predictions["baseline"]]):
            result.append(
                dict(
                    group=group,
                    seed=seed_value,
                    N=len(ix),
                    deaths=int(event[ix].sum()),
                    baseline_C=float(point[group]["baseline"][j]),
                    frequency_ablated_C=float(point[group]["frequency_ablated"][j]),
                    delta_C=float(
                        point[group]["baseline"][j] - point[group]["frequency_ablated"][j]
                    ),
                )
            )
        ci = interval(sample[group])
        result.append(
            dict(
                group=group,
                seed="mean over seeds",
                N=len(ix),
                deaths=int(event[ix].sum()),
                baseline_C=float(point[group]["baseline"].mean()),
                frequency_ablated_C=float(point[group]["frequency_ablated"].mean()),
                delta_C=float(
                    point[group]["baseline"].mean() - point[group]["frequency_ablated"].mean()
                ),
                lower95=None if ci["CI95"] is None else ci["CI95"][0],
                upper95=None if ci["CI95"] is None else ci["CI95"][1],
                valid=ci["valid"],
            )
        )
    return result
