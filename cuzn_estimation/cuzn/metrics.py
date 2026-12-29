"""Accuracy measures for one element (same definitions as hv2bench/hv2bench/metrics.py).

nMSE  = MSE of the model / MSE of always predicting the training-fold mean (HYPERVIEW2 challenge metric).
        1.0 = no better than guessing the average; lower is better; 0 = perfect.
RMSE, MAE in mg/kg; R2 = 1 - SSE/SST; RPIQ = interquartile range of the true values / RMSE.
"""
from __future__ import annotations

import numpy as np


def scores(y_true, y_pred, train_mean):
    y_true, y_pred = np.asarray(y_true, float), np.asarray(y_pred, float)
    err = y_pred - y_true
    mse = float((err ** 2).mean())
    mse_base = float(((y_true - train_mean) ** 2).mean())
    rmse = mse ** 0.5
    sst = float(((y_true - y_true.mean()) ** 2).sum())
    q75, q25 = np.percentile(y_true, [75, 25])
    return {"nmse": mse / mse_base if mse_base > 0 else np.nan,
            "rmse": rmse,
            "mae": float(np.abs(err).mean()),
            "r2": 1 - float((err ** 2).sum()) / sst if sst > 0 else np.nan,
            "rpiq": float(q75 - q25) / rmse if rmse > 0 else np.nan,
            "n": int(len(y_true))}
