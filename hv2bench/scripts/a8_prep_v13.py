#!/usr/bin/env python
"""v0.13: preparation block for a possible amendment A8 (block of 21 Nov 2026). POST-HOC, DESCRIPTIVE. No refit, no new
prediction, no rule. NOTHING here computes an applicability flag or a coverage on a flagged / unflagged split, on any set.

    python a8_prep_v13.py --stage condcov_detail|drift|feasibility --out results/v0.13/<stage> [--smoke]

condcov_detail  Reads the saved tables of run 20261121_140944_v12_condcov; nothing is recomputed. "CI" = the saved cp95_lo and
                cp95_hi: the mean over the 12 repeat x held-out-soil cells of the per-cell Clopper-Pearson 95% bounds. A bin
                is listed as below 0.90 if cp95_hi < 0.90. Small bins: mean n < 20 or smallest n < 20. Bins with no plot do
                not appear in the saved table and are listed separately.

drift           Readings fixed before the first run:
  albedo        mean over the 12 S2 bands of the soil-masked plot mean, clipped at 0 as the wet-copy code does. B takes all
                12 S2 bands (models_classical.py:390-391, :415).
  (a)           Spearman rho(observed label, as-observed albedo), training plots, per element x S2 group. 95% percentile
                bootstrap over plots within the group (2,000 resamples, default_rng(130000), the A3 lobboot settings; one
                draw matrix per group shared by Cu and Zn). s_label = sign of rho; "determined" = the CI excludes 0.
  (b)           d = log pred(wet) - log pred(as observed), floor 1e-12, as analysis_v08_a3b.py:705 and :717. The four A3.5 (b)
                models, repeat 0, each plot once (its held-out fold model). Sets: MARMIT m1-m7, K-M k1-k4, Lobell transfer (16
                levels). Check: the mean d must equal the saved A3.5 (b) table to 1e-12, else STOP.
                Lobell measured lab spectra: D = log pred - log pred of the same soil's driest spectrum, per fold model,
                reported per model x soil x SMC (mean, median over the 5 fold models, fraction > 0); no S2 group exists.
  (c)           Within set x level x element x group x model: Spearman rho(d, loss) as asked, and rho(|d|, loss), because the
                expectation is about the size of d. loss = 1 - albedo_wet / albedo_dry.
  (d)           Per model x set x level: is |median d| of Zn full-mask the largest of the 4 cells? Also on d pooled over levels.
  Expectation   E1: sign(median d) = -s_label. Per model x set x cell: "holds" = at every level, "partly" = at some,
                "no" = at none, "undetermined" = the CI of rho includes 0.
                E2: |d| grows with albedo loss. Two parts: across levels, Spearman of |median d| with median loss; within
                levels, the median of rho(|d|, loss). "holds" = both > 0, "mixed" = one, "no" = neither. No test, no threshold.
  --smoke       permutes the labels (default_rng(12345)): code check for part (a), no real result.

feasibility     File lists, key names and array shapes (npy headers only; no prediction array is read). Also reads the saved V3
                row for the direction of I_S2 and the saved reference K-M fold coverage (whole copy set, no flag) to test
                whether the 4 "fold calibration sets" differ for the reference method.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analysis_v08_a3 as A  # noqa: E402
import analysis_v08_a3b as AB  # noqa: E402
from hv2bench import TARGETS  # noqa: E402
from hv2bench.cv import make_groups, repeated_folds  # noqa: E402
from hv2bench.data import load_bundle  # noqa: E402
from paper_v11 import MARKERS, SERIES, mpl, save_fig  # noqa: E402
from run_conformal import git_info  # noqa: E402

ROOT = A.ROOT
DATA, CACHE = ROOT / "data/HYPERVIEW2", ROOT / "data/features/hv2bench"
A3 = ROOT / "results/v0.8/a3"
A7 = ROOT / "results/v0.10/a7"
A7_RULE = A7 / "analysis/rule/20261119_103025"
CONDCOV = ROOT / "results/v0.12/condcov/20261121_140946"
TEST_UNITS = ROOT / "results/v0.12/testpred/units"
LOBELL = A3 / "analysis/lobell/20261113_095915"
V3 = A3 / "analysis/lobfit/20261113_094438/v3_indices.csv"
EL, JJ = A.EL, A.JJ
GROUPS = ("s2_full", "s2_1px")
G_NAME = {"s2_full": "S2 full-mask", "s2_1px": "S2 one-pixel"}
MODELS = list(AB.MODELS)
BOOT_N, BOOT_SEED = AB.BOOT_N, AB.BOOT_SEED
TOL = 1e-12
NOTE = ("Post-hoc descriptive analysis (A8 preparation, 21 Nov 2026). No refit, no rule, no flag and no coverage on a "
        "flagged or unflagged split.")


def rel(p):
    return Path(p).resolve().relative_to(ROOT).as_posix()


def stop(msg):
    raise SystemExit(f"STOP: {msg}")


def md(df, digits=3):
    d = df.copy()
    for c in d.columns:
        if pd.api.types.is_float_dtype(d[c]):
            d[c] = d[c].map(lambda x: "" if pd.isna(x) else f"{x:.{digits}f}")
    return A.md_table(d)


# ============================================================================ step 2
def stage_condcov_detail(an, args):
    S = pd.read_csv(CONDCOV / "condcov_summary.csv")
    P = pd.read_csv(CONDCOV / "condcov_per_repeat_fold.csv")
    keys = ["by", "element", "g_s2", "method", "quintile"]
    cnt = P.assign(b=P.cp_hi < 0.90).groupby(keys).b.agg(["sum", "size"]).reset_index()
    cnt = cnt.rename(columns={"sum": "cells_below_of", "size": "cells"})
    S = S.merge(cnt, on=keys, how="left")
    cols = keys + ["n_plots_mean", "n_min", "n_max", "coverage", "cp95_lo", "cp95_hi", "cells_below_of", "cells"]
    below = S[S.cp95_hi < 0.90][cols]
    small = S[(S.n_plots_mean < 20) | (S.n_min < 20)][cols]
    grid = pd.MultiIndex.from_product([sorted(S.by.unique()), EL, GROUPS, sorted(S.method.unique()), range(1, 6)], names=keys)
    empty = grid.difference(pd.MultiIndex.from_frame(S[keys])).to_frame(index=False)
    below.to_csv(an / "bins_ci_below_090.csv", index=False)
    small.to_csv(an / "bins_n_below_20.csv", index=False)
    empty.to_csv(an / "bins_empty.csv", index=False)
    (an / "report.md").write_text(
        f"# Conditional coverage detail\n\n{NOTE}\n\nSource: {rel(CONDCOV)} (nothing recomputed). CI = mean of the per-cell "
        "Clopper-Pearson 95% bounds over 3 repeats x 4 held-out-soil cells. cells_below_of = cells whose own upper bound is "
        f"below 0.90.\n\n## CI entirely below 0.90 ({len(below)} of {len(S)} bins)\n\n{md(below)}\n\n"
        f"## n < 20 ({len(small)} bins)\n\n{md(small)}\n\n## Empty bins ({len(empty)})\n\n{md(empty)}\n", encoding="utf-8")
    return {"sources": [rel(CONDCOV)], "summary": f"condcov detail: {len(below)} of {len(S)} bins with CI below 0.90; "
            f"{len(small)} bins with n < 20; {len(empty)} empty bins"}


# ============================================================================ step 3
def albedo(M):
    if M.shape[1] != 12:
        stop(f"S2 input has {M.shape[1]} bands, expected 12")
    return np.clip(M, 0, None).mean(1)


def lg(P):
    return np.log(np.maximum(P, 1e-12))


def rho(x, y):
    if len(x) < 3 or np.ptp(x) == 0 or np.ptp(y) == 0:
        return np.nan
    return float(stats.spearmanr(x, y).statistic)


def boot_rho(x, y, draws):
    rx, ry = stats.rankdata(x[draws], axis=1), stats.rankdata(y[draws], axis=1)
    rx, ry = rx - rx.mean(1, keepdims=True), ry - ry.mean(1, keepdims=True)
    den = np.sqrt((rx ** 2).sum(1) * (ry ** 2).sum(1))
    return (rx * ry).sum(1) / np.where(den > 0, den, np.nan)


def load_preds(folds, levels):
    n = len(folds[0])
    P, lab = {}, {m: [] for m in MODELS}

    def put(key, te, v):
        P.setdefault(key, np.full((n, 2), np.nan))[te] = v
    for m in MODELS:
        for f in range(5):
            te = np.where(folds[0] == f)[0]
            name = f"B__r0f{f}__full" if m == "B" else f"{m}__r0f{f}"
            u = np.load(A3 / "units" / f"{name}.npz", allow_pickle=False)
            lo = np.load(A3 / "lob_units" / f"{name}.npz", allow_pickle=False)
            if not (np.array_equal(u["te"], te) and np.array_equal(lo["te"], te)):
                stop(f"{name}: held-out rows differ from the folds")
            if m == "B":
                get = lambda s: np.stack([u[f"{t}__raw_te{s}"] for t in EL], 1)  # noqa: E731
                getl = lambda l: np.stack([lo[f"{t}__raw_te@lob@{l}"] for t in EL], 1)  # noqa: E731
                lab[m].append(np.stack([lo[f"{t}__raw_lab"] for t in EL], 1))
            else:
                get = lambda s: u["P@clean@-" if not s else "P" + s][:, JJ]  # noqa: E731
                getl = lambda l: lo[f"P@lob@{l}"]  # noqa: E731
                lab[m].append(lo["P_lab"])
            put((m, "obs", "-"), te, get(""))
            for x in A.M_ALL:
                put((m, "marmit", x), te, get(f"@moisture@{x}"))
            for x in A.K_ALL:
                put((m, "km", x), te, get(f"@km@{x}"))
            for x in levels:
                put((m, "lobell", x), te, getl(x))
    if any(np.isnan(v).any() for v in P.values()):
        stop("missing predictions")
    return P, {m: np.stack(v) for m, v in lab.items()}


def stage_drift(an, args):
    b = load_bundle(DATA, "train", cache_dir=CACHE)
    folds = repeated_folds(make_groups(b.y, b.patch["prisma"]), 5, 3, 0)
    g = np.where(b.s2_single_pixel(), "s2_1px", "s2_full")
    Y = b.y.copy()
    if args.smoke:
        Y = Y[np.random.default_rng(12345).permutation(len(Y))]
    Lb = AB.lob_setup(b)
    levels = list(Lb["factors"])
    a0 = albedo(b.masked["s2"])
    if not (a0 > 0).all():
        stop(f"{int((a0 <= 0).sum())} plots with albedo <= 0")
    n_neg = int((b.masked["s2"] < 0).sum())

    # ---- (a)
    rng = np.random.default_rng(BOOT_SEED)
    lab_rows, sl = [], {}
    for grp in GROUPS:
        ix = np.where(g == grp)[0]
        draws = rng.integers(0, len(ix), size=(BOOT_N, len(ix)))
        for t in EL:
            y = Y[ix, TARGETS.index(t)]
            r = rho(y, a0[ix])
            lo, hi = np.nanpercentile(boot_rho(y, a0[ix], draws), [2.5, 97.5])
            det = bool(lo > 0 or hi < 0)
            sl[(t, grp)] = (int(np.sign(r)), det)
            lab_rows.append(dict(element=t, g_s2=grp, n=len(ix), rho=r, ci_lo=lo, ci_hi=hi, s_label=int(np.sign(r)), determined=det))
    La = pd.DataFrame(lab_rows)
    La.to_csv(an / "a_label_albedo.csv", index=False)

    # ---- wet albedo and predictions
    conds = [("marmit", "moisture", x) for x in A.M_ALL] + [("km", "km", x) for x in A.K_ALL] + [("lobell", "lob", x) for x in levels]
    loss = {}
    for st, fam, x in conds:
        nb = AB.transfer_bundle(b, *Lb["factors"][x]) if fam == "lob" else A.cond_bundle(b, fam, x)
        loss[(st, x)] = 1 - albedo(nb.masked["s2"]) / a0
    P, lab = load_preds(folds, levels)
    dd = {(m, st, x): lg(P[(m, st, x)]) - lg(P[(m, "obs", "-")]) for m in MODELS for st, _, x in conds}

    # ---- check against the saved A3.5 (b) tables
    worst = 0.0
    T = pd.read_csv(LOBELL / "b_drift_transfer.csv")
    for q in T.itertuples():
        msk = np.ones(len(g), bool) if q.subset == "all" else g == q.subset
        worst = max(worst, abs(float(dd[(q.model, "lobell", q.level)][msk, EL.index(q.element)].mean()) - q.D))
    Dd = pd.read_csv(LOBELL / "b_drift_direct.csv")
    Dd = Dd[Dd.s2_response == "S2A"]
    Dlab = {m: lg(v) - lg(v)[:, Lb["dry_of"]] for m, v in lab.items()}
    for q in Dd.itertuples():
        worst = max(worst, abs(float(Dlab[q.model][:, q.row, EL.index(q.element)].mean()) - q.D))
    if worst > TOL:
        stop(f"drift differs from the saved A3.5 (b) tables by {worst:.3e}")

    # ---- (b), (c)
    rows = []
    for (m, st, x), d in dd.items():
        for j, t in enumerate(EL):
            for grp in GROUPS:
                k = g == grp
                v, l = d[k, j], loss[(st, x)][k]
                rows.append(dict(model=m, set=st, level=x, element=t, g_s2=grp, n=int(k.sum()), mean_d=float(v.mean()),
                                 median_d=float(np.median(v)), frac_d_pos=float((v > 0).mean()), median_loss=float(np.median(l)),
                                 rho_d_loss=rho(v, l), rho_absd_loss=rho(np.abs(v), l)))
    R = pd.DataFrame(rows)
    R.to_csv(an / "b_c_drift_by_level.csv", index=False)

    # ---- lab spectra
    meta = Lb["meta"]
    aL = albedo(Lb["Rs"]["S2A"])
    lL = 1 - aL / aL[Lb["dry_of"]]
    dry = set(Lb["dry"].values())
    lr = []
    for m in MODELS:
        for j, t in enumerate(EL):
            for i in range(len(meta)):
                if i in dry:
                    continue
                v = Dlab[m][:, i, j]
                lr.append(dict(model=m, element=t, soil=int(meta.soil[i]), smc=float(meta.smc[i]), albedo_loss=float(lL[i]),
                               mean_D=float(v.mean()), median_D=float(np.median(v)), frac_D_pos=float((v > 0).mean())))
    Lr = pd.DataFrame(lr)
    Lr.to_csv(an / "b_lab_spectra_drift.csv", index=False)
    Lc = Lr.groupby(["model", "element", "soil"]).apply(
        lambda q: pd.Series(dict(n_spectra=len(q), rho_D_loss=rho(q.mean_D.values, q.albedo_loss.values),
                                 rho_absD_loss=rho(q.mean_D.abs().values, q.albedo_loss.values),
                                 frac_spectra_D_pos=float((q.mean_D > 0).mean()))), include_groups=False).reset_index()
    Lc.to_csv(an / "c_lab_spectra_rho.csv", index=False)

    # ---- (d)
    dr = []
    for (m, st), q in R.groupby(["model", "set"], sort=False):
        lv = list(dict.fromkeys(q.level))
        top = 0
        for x in lv:
            c = q[q.level == x].assign(a=lambda z: z.median_d.abs())
            w = c.loc[c.a.idxmax()]
            top += (w.element == "Zn") and (w.g_s2 == "s2_full")
        pooled = {}
        for j, t in enumerate(EL):
            for grp in GROUPS:
                pooled[f"{t}_{grp}"] = abs(float(np.median(np.concatenate([dd[(m, st, x)][g == grp, j] for x in lv]))))
        dr.append(dict(model=m, set=st, levels=len(lv), levels_ZnFull_largest=int(top), **{f"pooled_absmedian_{k}": v for k, v in pooled.items()},
                       pooled_ZnFull_largest=max(pooled, key=pooled.get) == "Zn_s2_full"))
    Dt = pd.DataFrame(dr)
    Dt.to_csv(an / "d_zn_full_largest.csv", index=False)

    # ---- expectation
    ex = []
    for (m, st, t, grp), q in R.groupby(["model", "set", "element", "g_s2"], sort=False):
        s, det = sl[(t, grp)]
        match = int((np.sign(q.median_d) == -s).sum())
        e1 = "undetermined" if not det else "holds" if match == len(q) else "no" if match == 0 else "partly"
        across, within = rho(q.median_loss.values, q.median_d.abs().values), float(q.rho_absd_loss.median())
        npos = int(np.nan_to_num(across) > 0) + int(np.nan_to_num(within) > 0)
        ex.append(dict(model=m, set=st, element=t, g_s2=grp, s_label=s, s_label_determined=det, levels=len(q), levels_sign_match=match,
                       E1=e1, rho_across_levels=across, median_within_level_rho=within, E2={2: "holds", 1: "mixed", 0: "no"}[npos]))
    E = pd.DataFrame(ex)
    E.to_csv(an / "expectation.csv", index=False)

    # ---- figure (model B)
    plt = mpl()
    style = {"marmit": (SERIES[0], MARKERS[0], "MARMIT copies"), "km": (SERIES[1], MARKERS[1], "K-M copies"),
             "lobell": (SERIES[2], MARKERS[2], "Lobell transfer copies")}
    fig, axes = plt.subplots(2, 2, figsize=(7.16, 4.8), sharex=True)
    for i, t in enumerate(EL):
        for j, grp in enumerate(GROUPS):
            ax = axes[i, j]
            ax.axhline(0, color="#8a8984", lw=0.7, zorder=1)
            for st, (c, mk, _) in style.items():
                q = R[(R.model == "B") & (R.set == st) & (R.element == t) & (R.g_s2 == grp)].sort_values("median_loss")
                ax.plot(q.median_loss, q.median_d, ls="-" if st != "lobell" else "", color=c, marker=mk, ms=3.5, lw=1.0, zorder=3)
            ax.text(0.02, 0.96, f"({'abcd'[2 * i + j]}) {t}, {G_NAME[grp]}", transform=ax.transAxes, va="top", fontsize=7.5)
            if i == 1:
                ax.set_xlabel("Median albedo loss (1 - wet / dry)")
            if j == 0:
                ax.set_ylabel("Median d (log prediction change)")
    h = [plt.Line2D([], [], color=c, marker=mk, ls="-" if k != "lobell" else "", ms=4, label=l) for k, (c, mk, l) in style.items()]
    fig.legend(handles=h, frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.03))
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    files = save_fig(fig, an, "fig_supp_drift_vs_albedo_loss")
    plt.close(fig)

    B = E[E.model == "B"].drop(columns="model")
    head = "PERMUTED LABELS: code check, no real result.\n\n" if args.smoke else ""
    (an / "report.md").write_text(
        f"# Drift direction check\n\n{head}{NOTE}\n\nReadings: docstring of hv2bench/scripts/a8_prep_v13.py. Check against the saved "
        f"A3.5 (b) tables: largest difference {worst:.1e}. Negative S2 values clipped: {n_neg}.\n\n## (a) label vs albedo\n\n{md(La)}\n\n"
        f"## Expectation, model B\n\n{md(B)}\n\n## (d) Zn full-mask largest?\n\n{md(Dt[Dt.model == 'B'].drop(columns='model'))}\n",
        encoding="utf-8")
    return {"sources": [rel(A3 / "units"), rel(A3 / "lob_units"), rel(LOBELL)], "smoke": bool(args.smoke), "check_vs_a35b_max_abs_diff": worst,
            "negative_s2_values_clipped": n_neg, "figure": files, "bootstrap": [BOOT_N, BOOT_SEED, [2.5, 97.5]],
            "summary": f"drift{' (PERMUTED LABELS)' if args.smoke else ''}: 4 models x 27 wet levels x 4 cells, lab spectra separately; "
                       f"check vs A3.5 (b) {worst:.1e}"}


# ============================================================================ step 4
def npz_shapes(p):
    out = {}
    with zipfile.ZipFile(p) as z:
        for n in z.namelist():
            with z.open(n) as f:
                v = np.lib.format.read_magic(f)
                rd = np.lib.format.read_array_header_1_0 if v == (1, 0) else np.lib.format.read_array_header_2_0
                out[n[:-4]] = rd(f)[0]
    return out


def max_flagged(n, limit=0.05):
    """Largest x whose two-sided 95% Clopper-Pearson upper bound is <= limit."""
    x = -1
    while x + 1 < n and stats.beta.ppf(0.975, x + 2, n - x - 1) <= limit:
        x += 1
    return x


def stage_feasibility(an, args):
    rows = []

    def add(inp, item, found, need, path, how="exists"):
        rows.append(dict(input_set=inp, item=item, found=found, needed=need, status=how if found == need else "MISSING", path=path))
    b, bt = load_bundle(DATA, "train", cache_dir=CACHE), load_bundle(DATA, "test", cache_dir=CACHE)
    pair = A.s2_pair(b.wl["s2"])
    RF = [(r, f) for r in range(3) for f in range(5)]
    INN = [(r, f, k) for r, f in RF for k in range(A.INNER_K)]
    mdir = A3 / "models"
    add("models", "outer B models", sum((mdir / f"B__r{r}f{f}__full.joblib").exists() for r, f in RF), 15, rel(mdir))
    add("models", "inner B models", sum((mdir / f"B__r{r}f{f}__inner{k}.joblib").exists() for r, f, k in INN), 75, rel(mdir))
    lv = json.loads(str(np.load(A3 / "lob_units/B__r0f0__inner0.npz", allow_pickle=False)["levels"]))
    inner = {u: npz_shapes(A3 / "units" / f"B__r{u[0]}f{u[1]}__inner{u[2]}.npz") for u in INN}
    lobin = {u: npz_shapes(A3 / "lob_units" / f"B__r{u[0]}f{u[1]}__inner{u[2]}.npz") for u in INN}
    full = {u: npz_shapes(A3 / "units" / f"B__r{u[0]}f{u[1]}__full.npz") for u in RF}
    ok_cal = sum(all(f"{t}__sd_cal" in inner[u] for t in EL) for u in INN)
    sizes = {(r, f): sum(inner[(r, f, k)]["cal"][0] for k in range(A.INNER_K)) + inner[(r, f, 0)]["te"][0] for r, f in RF}
    add("calibration as-observed", "inner units with sd_cal (Cu, Zn)", ok_cal, 75, rel(A3 / "units"))
    add("calibration as-observed", "folds where calibration + held-out = 1,876 plots", sum(v == 1876 for v in sizes.values()), 15, rel(A3 / "units"))
    add("calibration as-observed", "train S2 bands for I_S2 (1610, 2190 nm)", int(b.masked["s2"].shape[1] > max(pair)), 1, "analysis_v08_a3.py:465-473", "computable from inputs")
    add("held-out Lobell copies", "transfer levels", len(lv), 16, rel(A3 / "lob_units"))
    add("held-out Lobell copies", "inner units with sd_te at all levels (Cu, Zn)", sum(all(f"{t}__sd_te@lob@{l}" in lobin[u] for t in EL for l in lv) for u in INN), 75, rel(A3 / "lob_units"))
    add("held-out Lobell copies", "I_S2 of the copies", 1, 1, "analysis_v08_a3b.py:624-632", "computable from inputs")
    add("K-M copies", "inner units with sd_te at k1-k4 (Cu, Zn)", sum(all(f"{t}__sd_te@km@{k}" in inner[u] for t in EL for k in A.K_ALL) for u in INN), 75, rel(A3 / "units"))
    add("K-M copies", "I_S2 of the copies", 1, 1, "analysis_v08_a3.py:476-493", "computable from inputs")
    tu = sorted(TEST_UNITS.glob("B__r*f*__test.npz"))
    ok_t = sum(all(npz_shapes(p).get(f"{t}__sd") == (1888,) for t in EL) for p in tu)
    add("1,888 test plots", "sigma-hat from the 15 OUTER models", ok_t, 15, rel(TEST_UNITS))
    n_inner_test = len(list(TEST_UNITS.glob("*inner*")))
    add("1,888 test plots", "sigma-hat from the 75 INNER models (reference method's test-side source)", n_inner_test, 75, rel(TEST_UNITS), "exists")
    add("1,888 test plots", "test S2 bands for I_S2", int(bt.masked["s2"].shape == (1888, 12)), 1, "descriptive_v12.py:189", "computable from inputs")
    add("training OOF", "outer units with sd_te (Cu, Zn)", sum(all(f"{t}__sd_te" in full[u] for t in EL) for u in RF), 15, rel(A3 / "units"))
    add("training OOF", "inner units with sd_te (Cu, Zn)", sum(all(f"{t}__sd_te" in inner[u] for t in EL) for u in INN), 75, rel(A3 / "units"))
    add("training OOF", "repeats whose held-out rows cover 1,876 plots", sum(sum(full[(r, f)]["te"][0] for f in range(5)) == 1876 for r in range(3)), 3, rel(A3 / "units"))
    F = pd.DataFrame(rows)
    F.to_csv(an / "feasibility.csv", index=False)

    v3 = pd.read_csv(V3).set_index("Index").loc["I_S2"]
    direction = dict(sign_o=int(v3["Sign o (simulation)"]), rho_by_soil=[float(v3[f"ρ soil {s}"]) for s in (1, 2, 3, 4)],
                     rho_pooled=float(v3["ρ pooled (need |ρ| ≥ 0.5, sign o)"]), source=rel(V3))
    fc = pd.read_csv(A7_RULE / "fold_coverage.csv")
    km = fc[(fc.method == "ref") & (fc.set == "km")]
    spread = km.groupby(["element", "g_s2"]).coverage.agg(lambda x: float(x.max() - x.min()))
    limits = {str(k): {"n": n, "max_flagged_for_upper_le_005": max_flagged(n)} for k, n in (("s2_full", 1507), ("s2_1px", 381))}
    missing = F[F.status == "MISSING"]
    models_ok = not missing.input_set.eq("models").any()
    only_inf = set(missing.item) <= {"sigma-hat from the 75 INNER models (reference method's test-side source)"}
    case = "A" if missing.empty else "B" if (models_ok and only_inf) else "C"
    res = dict(case=case, direction=direction, ref_km_max_minus_min_over_4_folds=spread.to_dict().__repr__(), ref_km_folds_identical=bool(spread.max() == 0),
               false_alarm_limits=limits)
    (an / "feasibility.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    (an / "report.md").write_text(
        f"# A8 feasibility (read-only)\n\n{NOTE}\n\n**CASE {case}.**\n\n{md(F)}\n\nI_S2 direction: {json.dumps(direction, ensure_ascii=False)}\n\n"
        f"Reference K-M coverage, max - min over the 4 folds: {spread.to_dict()}\n\nLargest flagged count with CP upper bound <= 0.05: {limits}\n",
        encoding="utf-8")
    return {"sources": [rel(A3), rel(TEST_UNITS), rel(V3), rel(A7_RULE / "fold_coverage.csv")], **res,
            "summary": f"A8 feasibility: CASE {case}; {len(F) - len(missing)} of {len(F)} items available; missing: {list(missing.item)}"}


STAGES = {"condcov_detail": stage_condcov_detail, "drift": stage_drift, "feasibility": stage_feasibility}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stage", choices=list(STAGES), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    an = Path(args.out) / time.strftime("%Y%m%d_%H%M%S")
    an.mkdir(parents=True, exist_ok=False)
    res = STAGES[args.stage](an, args)
    meta = {"stage": args.stage, "args": vars(args), **git_info(ROOT), "note": NOTE, "seconds": round(time.time() - t0, 1), **res}
    (an / "meta.json").write_text(json.dumps(meta, indent=2, default=str), encoding="utf-8")
    (Path(args.out) / "run_summary.txt").write_text(res["summary"] + f" | {rel(an)}", encoding="utf-8")
    print(res["summary"], "|", rel(an), f"| {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
