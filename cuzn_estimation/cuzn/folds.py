"""Leak-free grouped cross-validation (copied from hv2bench/hv2bench/cv.py, unchanged logic).

Two plots go into the same group, and so always into the same fold, if they have
  * identical 6-element label vectors (probably the same laboratory sample), or
  * identical PRISMA patch spectra (they share one 30 m PRISMA pixel).
Otherwise a model could be tested on a near-copy of a training plot and look better than it is.
HYPERVIEW2 training set: 1,876 plots -> 1,788 groups.
"""
from __future__ import annotations

import numpy as np


class _UnionFind:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        self.p[self.find(a)] = self.find(b)


def _join_identical(uf, rows, decimals):
    seen = {}
    for i, r in enumerate(np.round(rows, decimals)):
        k = r.tobytes()
        if k in seen:
            uf.union(i, seen[k])
        else:
            seen[k] = i


def make_groups(y, prisma_patch):
    """Group id per plot (0..G-1)."""
    uf = _UnionFind(len(y))
    _join_identical(uf, y, 6)
    _join_identical(uf, prisma_patch, 7)
    roots = np.array([uf.find(i) for i in range(len(y))])
    return np.unique(roots, return_inverse=True)[1]


def _assign(groups, n_splits, rng):
    ug, sizes = np.unique(groups, return_counts=True)
    order = rng.permutation(len(ug))
    order = order[np.argsort(-sizes[order], kind="stable")]   # largest groups first, then fill the smallest fold
    load = np.zeros(n_splits)
    gfold = np.empty(len(ug), int)
    for gi in order:
        f = int(np.argmin(load + rng.random(n_splits) * 1e-9))
        gfold[gi] = f
        load[f] += sizes[gi]
    return gfold[np.searchsorted(ug, groups)]


def repeated_folds(groups, n_splits=5, n_repeats=3, seed=0):
    """(n_repeats, N) fold id per plot; repeat r uses random seed `seed + 1000 r`."""
    return np.stack([_assign(groups, n_splits, np.random.default_rng(seed + 1000 * r)) for r in range(n_repeats)])
