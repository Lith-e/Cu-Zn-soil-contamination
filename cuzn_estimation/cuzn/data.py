"""Read HYPERVIEW2 and reduce every plot to two spectra.

Dataset layout (folder given by --data-dir):
    train/hsi_satellite/<i>.npz   PRISMA image of plot i: "data" (230 bands, H, W) and "mask" (True = NOT soil)
    train/msi_satellite/<i>.npz   Sentinel-2 image of plot i: 12 bands, same keys
    test/...                      the same for the 1,888 test plots (no labels)
    train_gt.csv                  laboratory values: sample_index, B, Cu, Zn, Fe, S, Mn (mg/kg)

Per plot, model B uses
    PRISMA      the mean over ALL pixels of the patch (the competition winner ignores the PRISMA mask)
    Sentinel-2  the mean over the SOIL pixels only (mask == False); patch mean if a band has no soil pixel

Same arithmetic as hv2bench/hv2bench/data.py (_plot_features, _load_sensor, load_bundle) in the research repository.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from . import TARGETS

# PRISMA band indices (0..229). Model B removes both lists (50 bands; 180 kept for Cu and Zn).
PRISMA_DROP_AUDIT = list(range(99, 108)) + list(range(142, 159)) + list(range(226, 230))   # low-signal bands (30)
PRISMA_DROP_WINNER = list(range(97, 115)) + list(range(144, 170))                         # water-absorption bands (44)

FOLDERS = {"prisma": "hsi_satellite", "s2": "msi_satellite"}


def plot_means(path: Path):
    """(soil-pixel mean, patch mean) per band of one .npz image."""
    with np.load(path) as z:
        data = z["data"].astype(np.float64)
        mask = z["mask"].astype(bool)
    if mask.shape != data.shape:
        mask = np.broadcast_to(mask, data.shape)
    soil = ~mask
    patch_mean = data.mean(axis=(1, 2))
    cnt = soil.sum(axis=(1, 2))
    with np.errstate(invalid="ignore", divide="ignore"):
        soil_mean = np.where(soil, data, 0.0).sum(axis=(1, 2)) / cnt
    soil_mean = np.where(cnt > 0, soil_mean, patch_mean)
    return soil_mean, patch_mean


def _read_sensor(data_dir: Path, split: str, sensor: str):
    files = sorted((data_dir / split / FOLDERS[sensor]).glob("*.npz"), key=lambda f: int(f.stem))
    if not files:
        raise FileNotFoundError(f"no .npz files in {data_dir / split / FOLDERS[sensor]}")
    if [int(f.stem) for f in files] != list(range(len(files))):
        raise ValueError(f"{split}/{FOLDERS[sensor]}: file numbers are not 0..N-1")
    out = [plot_means(f) for f in files]
    return np.stack([o[0] for o in out]), np.stack([o[1] for o in out])


def load(data_dir, split="train", cache_dir="cache"):
    """Returns dict: prisma (N, 230) patch mean, s2 (N, 12) soil mean, y (N, 6) labels in TARGETS order
    (train only), n. The per-plot spectra are cached in <cache_dir>/<split>_spectra.npz after the first read."""
    data_dir = Path(data_dir)
    cache = Path(cache_dir) / f"{split}_spectra.npz" if cache_dir else None
    if cache is not None and cache.exists():
        with np.load(cache) as z:
            prisma, s2 = z["prisma"], z["s2"]
    else:
        print(f"reading {split} images from {data_dir} (first time only; then cached) ...", flush=True)
        prisma = _read_sensor(data_dir, split, "prisma")[1]   # patch mean
        s2 = _read_sensor(data_dir, split, "s2")[0]           # soil-pixel mean
        if cache is not None:
            cache.parent.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(cache, prisma=prisma, s2=s2)
    if len(prisma) != len(s2):
        raise ValueError(f"{split}: {len(prisma)} PRISMA files but {len(s2)} Sentinel-2 files")
    d = {"prisma": prisma, "s2": s2, "n": len(prisma), "y": None}
    if split == "train":
        gt = pd.read_csv(data_dir / "train_gt.csv").sort_values("sample_index")
        if not np.array_equal(gt["sample_index"].values, np.arange(len(prisma))):
            raise ValueError("train_gt.csv sample_index does not match the image files")
        d["y"] = gt[TARGETS].values.astype(float)   # columns matched by name
    return d
