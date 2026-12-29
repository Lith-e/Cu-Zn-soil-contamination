"""cuzn: estimate soil copper (Cu) and zinc (Zn) from PRISMA + Sentinel-2 spectra (HYPERVIEW2), with "model B".

Modules
  data.py     read the HYPERVIEW2 image files -> one PRISMA and one Sentinel-2 spectrum per plot
  folds.py    leak-free grouped cross-validation folds (5 folds x 3 repeats)
  model_b.py  model B: per-element ExtraTrees on PCA(PRISMA) + PCA(S2) + chosen PRISMA bands
  metrics.py  nMSE (the HYPERVIEW2 challenge metric), RMSE, MAE, R2, RPIQ
"""
TARGETS = ["B", "Cu", "Zn", "Fe", "S", "Mn"]   # column order of the labels in train_gt.csv
ELEMENTS = ("Cu", "Zn")                         # the two elements this code estimates
__version__ = "1.0.0"
