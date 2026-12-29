#!/usr/bin/env python
"""STEP 3 - estimate Cu and Zn for the 1,888 test plots (whose true values are not public).

    python step3_predict_test.py --data-dir path/to/HYPERVIEW2

Model B is trained once on all 1,876 labelled training plots and then predicts every test plot.
Its accuracy cannot be measured on these plots (no labels); STEP 2 is the accuracy estimate.

Outputs (folder --out, default outputs/predict_test_<date_time>/):
    test_predictions.csv   sample_index, Cu_mgkg, Zn_mgkg  (one row per test plot)
    model_info.json        bands, number of features and tree settings chosen for each element
    model_b.joblib         the trained model (only with --save-model; about 1-2 GB)
    config.json, env.json, log.txt
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import dump, parallel_config

from cuzn import ELEMENTS, record
from cuzn.data import load
from cuzn.folds import make_groups
from cuzn.model_b import ModelB


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--cache-dir", default="cache")
    ap.add_argument("--out", default=None)
    ap.add_argument("--save-model", action="store_true")
    ap.add_argument("--n-jobs", type=int, default=-1)
    a = ap.parse_args()
    out = Path(a.out or f"outputs/predict_test_{time.strftime('%Y%m%d_%H%M%S')}")
    rec = record.start(out, a)

    tr, te = load(a.data_dir, "train", a.cache_dir), load(a.data_dir, "test", a.cache_dir)
    groups = make_groups(tr["y"], tr["prisma"])
    t0 = time.time()
    with parallel_config(backend="threading"):
        m = ModelB(n_jobs=a.n_jobs).fit(tr["prisma"], tr["s2"], tr["y"], groups)
        pred = m.predict(te["prisma"], te["s2"])
    print(f"trained on {tr['n']} plots, predicted {te['n']} test plots in {time.time() - t0:.0f} s")
    df = pd.DataFrame({"sample_index": np.arange(te["n"]), **{f"{el}_mgkg": pred[el] for el in ELEMENTS}})
    df.to_csv(out / "test_predictions.csv", index=False)
    (out / "model_info.json").write_text(json.dumps(m.info, indent=1, default=str))
    if a.save_model:
        dump(m, out / "model_b.joblib", compress=3)
    print(df.describe().loc[["mean", "min", "50%", "max"], [f"{el}_mgkg" for el in ELEMENTS]].round(2).to_string())
    record.finish(out, rec)


if __name__ == "__main__":
    main()
