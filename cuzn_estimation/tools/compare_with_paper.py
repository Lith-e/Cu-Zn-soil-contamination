#!/usr/bin/env python
"""PROOF (optional; needs the research repository's saved results) - is this code the same model B as in the paper?

    python tools/compare_with_paper.py --run outputs/evaluate_<date_time> \
        --saved "D:/hyperspectral imaging for Soil Estimation/results/v0.8/a3/units"

For every fit done by step2_evaluate.py, loads the prediction file the research code saved for the same repeat and
fold (B__r<r>f<f>__full.npz: keys te = held-out rows, Cu__raw_te / Zn__raw_te = predictions in mg/kg) and reports the
largest difference. Identical code gives 0 (or < 1e-9 mg/kg from floating-point order). Writes comparison.csv in --run.
Also prints the paper's nMSE recomputed from all 15 saved files.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cuzn import ELEMENTS, TARGETS  # noqa: E402
from cuzn.data import load  # noqa: E402
from cuzn.folds import make_groups, repeated_folds  # noqa: E402
from cuzn.metrics import scores  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True, help="output folder of step2_evaluate.py")
    ap.add_argument("--saved", required=True, help="results/v0.8/a3/units of the research repository")
    a = ap.parse_args()
    run, saved = Path(a.run), Path(a.saved)
    rows = []
    for pf in sorted((run / "predictions").glob("r*f*.csv")):
        if "_" in pf.stem:
            continue
        P = pd.read_csv(pf)
        r, f = int(P.repeat[0]), int(P.fold[0])
        with np.load(saved / f"B__r{r}f{f}__full.npz", allow_pickle=False) as z:
            same_rows = np.array_equal(z["te"], P.sample_index.values)
            for el in ELEMENTS:
                diff = float(np.abs(z[f"{el}__raw_te"] - P[f"{el}_pred"].values).max()) if same_rows else np.nan
                rows.append({"repeat": r, "fold": f, "element": el, "same_test_plots": same_rows,
                             "max_abs_diff_mgkg": diff, "identical": bool(same_rows and diff <= 1e-9)})
    df = pd.DataFrame(rows)
    df.to_csv(run / "comparison.csv", index=False)
    print(df.to_string(index=False))
    print(f"\nRESULT: {int(df.identical.sum())} of {len(df)} comparisons identical "
          f"(largest difference {df.max_abs_diff_mgkg.max():.2e} mg/kg)")

    cfg = run / "config.json"
    data_dir = __import__("json").loads(cfg.read_text())["settings"]["data_dir"]
    cache = __import__("json").loads(cfg.read_text())["settings"]["cache_dir"]
    d = load(data_dir, "train", cache)
    folds = repeated_folds(make_groups(d["y"], d["prisma"]), 5, 3, 0)
    res = {el: [] for el in ELEMENTS}
    for r in range(3):
        for f in range(5):
            tr = folds[r] != f
            with np.load(saved / f"B__r{r}f{f}__full.npz", allow_pickle=False) as z:
                for el in ELEMENTS:
                    j = TARGETS.index(el)
                    res[el].append(scores(d["y"][z["te"], j], z[f"{el}__raw_te"], d["y"][tr, j].mean())["nmse"])
    print("Paper's model B from the 15 saved files: " + ", ".join(
        f"{el} nMSE {np.mean(v):.3f} ± {np.std(v, ddof=1):.3f}" for el, v in res.items()))


if __name__ == "__main__":
    main()
