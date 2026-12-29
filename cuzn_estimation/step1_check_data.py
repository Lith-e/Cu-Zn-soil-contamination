#!/usr/bin/env python
"""STEP 1 - check the dataset and build the spectrum cache (about 1-3 minutes the first time, then seconds).

    python step1_check_data.py --data-dir path/to/HYPERVIEW2

Reads every training and test image once, reduces each plot to one PRISMA and one Sentinel-2 spectrum, saves them in
cache/, and prints what it found. Nothing is trained.
"""
import argparse
from pathlib import Path

import numpy as np

from cuzn import TARGETS
from cuzn.data import load
from cuzn.folds import make_groups


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", required=True, help="the HYPERVIEW2 folder (contains train/, test/, train_gt.csv)")
    ap.add_argument("--cache-dir", default="cache")
    a = ap.parse_args()
    root = Path(a.data_dir)
    for p in ("train/hsi_satellite", "train/msi_satellite", "test/hsi_satellite", "test/msi_satellite", "train_gt.csv"):
        print(f"{'found  ' if (root / p).exists() else 'MISSING'} {root / p}")
    tr, te = load(root, "train", a.cache_dir), load(root, "test", a.cache_dir)
    print(f"\ntraining plots: {tr['n']}   PRISMA {tr['prisma'].shape[1]} bands, Sentinel-2 {tr['s2'].shape[1]} bands")
    print(f"test plots:     {te['n']}   (no public labels)")
    for el in ("Cu", "Zn"):
        y = tr["y"][:, TARGETS.index(el)]
        print(f"{el} (mg/kg): min {y.min():.1f}  median {np.median(y):.1f}  mean {y.mean():.2f}  max {y.max():.1f}")
    g = make_groups(tr["y"], tr["prisma"])
    print(f"leak-free groups: {len(np.unique(g))} (plots with identical labels or identical PRISMA spectra share one)")
    print("\nOK - next: python step2_evaluate.py --data-dir", a.data_dir)


if __name__ == "__main__":
    main()
