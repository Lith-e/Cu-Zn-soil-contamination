#!/usr/bin/env python
"""STEP 2 - how accurate is model B? Grouped cross-validation on the 1,876 labelled training plots.

    python step2_evaluate.py --data-dir path/to/HYPERVIEW2                      # full: 5 folds x 3 repeats (paper)
    python step2_evaluate.py --data-dir path/to/HYPERVIEW2 --repeats 1          # 5 folds only (about 1/3 of the time)
    python step2_evaluate.py --data-dir path/to/HYPERVIEW2 --max-folds 1        # one fold, for a live demo
    python step2_evaluate.py --data-dir path/to/HYPERVIEW2 --quick --repeats 1  # small forests: fast, approximate

What happens: the training plots are split into 5 parts (folds) so that near-duplicate plots stay together. Model B is
trained on 4 parts and predicts Cu and Zn for the 5th, which it has never seen; this is repeated for every part and,
by default, for 3 different random splits (15 fits). Every plot is therefore predicted by a model that did not see it.

Outputs (folder --out, default outputs/evaluate_<date_time>/):
    predictions/r<repeat>f<fold>.csv   true and predicted Cu, Zn (mg/kg) of the held-out plots, one file per fit
    fold_metrics.csv                   nMSE, RMSE, MAE, R2, RPIQ per fit and element
    summary.md                         mean +- SD over the fits (the paper reports this), and pooled values
    folds.csv, config.json, env.json, log.txt
Interrupted? Run the same command with --out <that folder>: finished fits are skipped.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import parallel_config

from cuzn import ELEMENTS, TARGETS, record
from cuzn.data import load
from cuzn.folds import make_groups, repeated_folds
from cuzn.metrics import scores
from cuzn.model_b import ModelB

QUICK = dict(n_estimators=500, rfe_trees=200, k_trees=100, grid_trees=100)   # --quick only; the paper used the defaults


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--cache-dir", default="cache")
    ap.add_argument("--out", default=None)
    ap.add_argument("--folds", type=int, default=5)
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--seed", type=int, default=0, help="seed of the fold split (paper: 0)")
    ap.add_argument("--max-folds", type=int, default=0, help="stop after this many fits (0 = all)")
    ap.add_argument("--quick", action="store_true", help="smaller forests (approximate numbers, NOT the paper's)")
    ap.add_argument("--n-jobs", type=int, default=-1, help="CPU cores to use (-1 = all)")
    a = ap.parse_args()
    out = Path(a.out or f"outputs/evaluate_{time.strftime('%Y%m%d_%H%M%S')}{'_quick' if a.quick else ''}")
    rec = record.start(out, a)

    d = load(a.data_dir, "train", a.cache_dir)
    groups = make_groups(d["y"], d["prisma"])
    folds = repeated_folds(groups, a.folds, a.repeats, a.seed)
    pd.DataFrame({"sample_index": np.arange(d["n"]), "group": groups,
                  **{f"fold_r{r}": folds[r] for r in range(a.repeats)}}).to_csv(out / "folds.csv", index=False)
    print(f"{d['n']} plots, {len(np.unique(groups))} groups, {a.folds} folds x {a.repeats} repeats"
          f"{'  [QUICK MODE: approximate]' if a.quick else ''}")

    (out / "predictions").mkdir(exist_ok=True)
    jobs = [(r, f) for r in range(a.repeats) for f in range(a.folds)]
    if a.max_folds:
        jobs = jobs[:a.max_folds]
    rows = []
    for i, (r, f) in enumerate(jobs, 1):
        te, tr = np.where(folds[r] == f)[0], np.where(folds[r] != f)[0]
        pfile = out / "predictions" / f"r{r}f{f}.csv"
        if pfile.exists():
            print(f"[{i}/{len(jobs)}] repeat {r} fold {f}: already done, skipped")
            P = pd.read_csv(pfile)
        else:
            t0 = time.time()
            with parallel_config(backend="threading"):
                m = ModelB(n_jobs=a.n_jobs, **(QUICK if a.quick else {}))
                m.fit(d["prisma"][tr], d["s2"][tr], d["y"][tr], groups[tr])
                pred = m.predict(d["prisma"][te], d["s2"][te])
            P = pd.DataFrame({"sample_index": te, "repeat": r, "fold": f})
            for el in ELEMENTS:
                P[f"{el}_true"], P[f"{el}_pred"] = d["y"][te, TARGETS.index(el)], pred[el]
            P.to_csv(pfile.with_suffix(".tmp"), index=False)
            pfile.with_suffix(".tmp").replace(pfile)          # written in one step: never a half-written file
            (out / "predictions" / f"r{r}f{f}_model_info.json").write_text(json.dumps(m.info, indent=1, default=str))
            print(f"[{i}/{len(jobs)}] repeat {r} fold {f}: trained on {len(tr)}, tested on {len(te)} plots "
                  f"in {time.time() - t0:.0f} s")
        for el in ELEMENTS:
            s = scores(P[f"{el}_true"], P[f"{el}_pred"], d["y"][tr, TARGETS.index(el)].mean())
            rows.append({"repeat": r, "fold": f, "element": el, **s})
            print(f"      {el}: nMSE {s['nmse']:.3f}  RMSE {s['rmse']:.3f} mg/kg  MAE {s['mae']:.3f}  R2 {s['r2']:.3f}")

    fm = pd.DataFrame(rows)
    fm.to_csv(out / "fold_metrics.csv", index=False)
    allp = pd.concat([pd.read_csv(out / "predictions" / f"r{r}f{f}.csv") for r, f in jobs])
    lines = [f"# Model B, grouped cross-validation ({len(jobs)} fits{', QUICK MODE: approximate' if a.quick else ''})",
             "", "Mean ± SD over the fits (nMSE: 1 = no better than the average, lower is better).", "",
             "| Element | nMSE | RMSE (mg/kg) | MAE (mg/kg) | R² | RPIQ |", "|---|---|---|---|---|---|"]
    for el in ELEMENTS:
        g = fm[fm.element == el]
        cell = lambda c: f"{g[c].mean():.3f} ± {g[c].std(ddof=1):.3f}" if len(g) > 1 else f"{g[c].mean():.3f}"
        lines.append(f"| {el} | {cell('nmse')} | {cell('rmse')} | {cell('mae')} | {cell('r2')} | {cell('rpiq')} |")
    lines += ["", "Pooled over all held-out predictions (each plot counted once per repeat):", "",
              "| Element | RMSE (mg/kg) | MAE (mg/kg) | R² | n |", "|---|---|---|---|---|"]
    for el in ELEMENTS:
        s = scores(allp[f"{el}_true"], allp[f"{el}_pred"], d["y"][:, TARGETS.index(el)].mean())
        lines.append(f"| {el} | {s['rmse']:.3f} | {s['mae']:.3f} | {s['r2']:.3f} | {s['n']} |")
    lines += ["", "Paper (research repository, 15 fits): Cu nMSE 0.534 ± 0.032, Zn nMSE 0.372 ± 0.029."]
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n" + "\n".join(lines))
    record.finish(out, rec)


if __name__ == "__main__":
    main()
