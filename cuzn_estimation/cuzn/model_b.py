"""Model B: the HYPERVIEW2 winning method ("Hype-Spectral", github.com/a-banze/hyperview2_hype-spectral), re-built so
that every choice is made inside the training data, with 50 unreliable PRISMA bands removed. One model per element.

For each element (Cu, Zn), fit on the training plots only:
  1. Inputs: PRISMA patch-mean spectrum (230 bands) and Sentinel-2 soil-mean spectrum (12 bands).
  2. Remove PRISMA bands: low-signal list (30) and water-absorption list (44); 180 bands are left.
  3. Features:  20 principal components of the 180 PRISMA bands
              + 12 principal components of the standardised Sentinel-2 bands
              + 7 single PRISMA bands most correlated with the element (at least 6 bands apart), plus band 191 (2214 nm)
  4. Rank all features by recursive feature elimination (ExtraTrees, 1,000 trees).
  5. Choose how many top features to keep (24, 28, 32 or 36) by 3-fold grouped CV inside the training data.
  6. Choose tree settings (max depth, min leaf size, max features; 27 combinations) by the same inner CV.
  7. Fit the final ExtraTrees forest (5,000 trees) on the chosen features, in mg/kg (no log).
Prediction = the forest's average over its trees, in mg/kg.

This is the computation of HypeSpectralInFold(drop_bands=PRISMA_DROP_AUDIT, elements=("Cu", "Zn")) in
hv2bench/hv2bench/models_classical.py (research repository), written out for these two elements only.
All random seeds are fixed (random_state=1), so the result is the same on every run.
"""
from __future__ import annotations

import numpy as np
from sklearn.decomposition import PCA
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.feature_selection import RFE
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.preprocessing import StandardScaler

from . import TARGETS
from .data import PRISMA_DROP_AUDIT, PRISMA_DROP_WINNER

DOMAIN_BAND = 191        # PRISMA band at 2214 nm (clay feature), always added by the winner
K_GRID = (24, 28, 32, 36)
TREE_GRID = {"max_depth": [None, 25, 30], "min_samples_leaf": [1, 2, 4], "max_features": [0.6, 0.75, None]}


def pick_bands(X, y, cand_idx, n_pick=7, min_gap=6):
    """The n_pick candidate bands with the largest |correlation| with y, at least min_gap band numbers apart."""
    Xc, yc = X - X.mean(0), y - y.mean()
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (Xc * yc[:, None]).sum(0) / np.sqrt((Xc ** 2).sum(0) * (yc ** 2).sum())
    r = np.nan_to_num(np.abs(r), nan=0.0)
    chosen = []
    for j in np.argsort(-r, kind="stable"):
        f = int(cand_idx[j])
        if all(abs(f - c) >= min_gap for c in chosen):
            chosen.append(f)
        if len(chosen) == n_pick:
            break
    return chosen


class ModelB:
    def __init__(self, elements=("Cu", "Zn"), n_estimators=5000, rfe_trees=1000, k_trees=300, grid_trees=500,
                 inner_folds=3, n_jobs=-1):
        self.elements = tuple(elements)
        self.n_estimators, self.rfe_trees, self.k_trees, self.grid_trees = n_estimators, rfe_trees, k_trees, grid_trees
        self.inner_folds, self.n_jobs = inner_folds, n_jobs

    # ---- features -------------------------------------------------------------------------------------------
    def _fit_transformers(self, prisma, s2):
        keep = np.ones(prisma.shape[1], bool)
        keep[PRISMA_DROP_AUDIT] = False
        keep[PRISMA_DROP_WINNER] = False
        self.keep = keep                                                     # 180 of 230 bands
        self.s2_scaler = StandardScaler().fit(s2)
        self.s2_pca = PCA(n_components=min(12, s2.shape[1])).fit(self.s2_scaler.transform(s2))
        self.prisma_pca = PCA(n_components=20, svd_solver="full").fit(prisma[:, keep])

    def _features(self, prisma, s2, el):
        return np.hstack([self.prisma_pca.transform(prisma[:, self.keep]),
                          self.s2_pca.transform(self.s2_scaler.transform(s2)),
                          prisma[:, self.bands[el]]])

    # ---- fit / predict ---------------------------------------------------------------------------------------
    def fit(self, prisma, s2, Y, groups):
        """prisma (n, 230), s2 (n, 12), Y (n, 6) labels in TARGETS order, groups (n,) from folds.make_groups."""
        inner_cv = list(GroupKFold(n_splits=self.inner_folds).split(prisma, groups=groups))
        self._fit_transformers(prisma, s2)
        self.bands, self.selected, self.forests, self.info = {}, {}, {}, {}
        cand = np.where(self.keep)[0]
        for el in self.elements:
            y = Y[:, TARGETS.index(el)]
            picks = pick_bands(prisma[:, cand], y, cand)                                       # step 3
            self.bands[el] = picks + ([DOMAIN_BAND] if DOMAIN_BAND not in picks else [])
            X = self._features(prisma, s2, el)
            rfe_est = ExtraTreesRegressor(n_estimators=self.rfe_trees, random_state=1, n_jobs=self.n_jobs,
                                          max_features=0.8)
            order = np.argsort(RFE(rfe_est, n_features_to_select=1, step=1).fit(X, y).ranking_, kind="stable")  # 4
            k_mse = {}
            for k in K_GRID:                                                                    # step 5
                cols, err = order[:min(k, X.shape[1])], []
                for itr, iva in inner_cv:
                    et = ExtraTreesRegressor(n_estimators=self.k_trees, random_state=1, n_jobs=self.n_jobs)
                    p = et.fit(X[itr][:, cols], y[itr]).predict(X[iva][:, cols])
                    err.append(((p - y[iva]) ** 2).mean())
                k_mse[k] = float(np.mean(err))
            k = min(k_mse, key=k_mse.get)
            self.selected[el] = np.sort(order[:min(k, X.shape[1])])
            gs = GridSearchCV(ExtraTreesRegressor(n_estimators=self.grid_trees, bootstrap=False, random_state=1,
                                                  n_jobs=1),
                              TREE_GRID, cv=inner_cv, scoring="neg_mean_squared_error",
                              n_jobs=self.n_jobs).fit(X[:, self.selected[el]], y)                   # step 6
            forest = ExtraTreesRegressor(n_estimators=self.n_estimators, bootstrap=False, min_samples_split=2,
                                         ccp_alpha=0.0, random_state=1, n_jobs=self.n_jobs, **gs.best_params_)
            self.forests[el] = forest.fit(X[:, self.selected[el]], y)                                # step 7
            self.info[el] = {"bands": [int(v) for v in self.bands[el]], "k": int(k), "inner_cv_mse": k_mse,
                             "tree_settings": gs.best_params_}
        return self

    def predict(self, prisma, s2):
        """{element: predictions in mg/kg}."""
        return {el: self.forests[el].predict(self._features(prisma, s2, el)[:, self.selected[el]])
                for el in self.elements}
