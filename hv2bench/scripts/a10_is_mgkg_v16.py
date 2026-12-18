"""v0.16-a10 follow-up (read-only): mean interval score and median width in mg/kg from the SAVED A10 tables.

No model is fitted, no copy is made, no interval is recomputed. Sources (results/v0.16/a10/<TS>/):
  r1_methods_vs_label_only.csv  mean_iscore_mgkg, median_width_mgkg, label_only_* and is_ratio_label_only per
                                element x S2 group x set (obs / heldout / km) x method, pooled over repeats, held-out-soil
                                folds, levels and plots (analysis_v16_a10.part_r1)
  r1_label_only_interval.csv    the label-only interval itself (as-observed rows; the same for every copy of a plot)
  r3_known_level.csv            part (a) = known level on the held-out-soil (Lobell) copies, per vol% level. Only the
                                ratios were saved. The ratio to label-only is sum(IS known) / sum(IS label-only) over
                                the same rows, and every plot has the same number of rows (repeats x soils), so
                                mean IS(known) = is_ratio_label_only x mean IS(label-only) of the cell (exact algebra,
                                analysis_v16_a10.py boot_ratio and part_r3).
Interval score = Winkler / Gneiting-Raftery (2007) with alpha = 0.1, bounds back-transformed to mg/kg
(analysis_v16_a10: C.winkler(ly, hy, y, ALPHA) on C.from_target bounds).

    python a10_is_mgkg_v16.py --an results/v0.16/a10/<TS> --out <empty folder> [--docs docs/a10/A10_IS_mgkg.md]
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd

CELLS = [("Cu", "s2_full", "Cu full-mask"), ("Cu", "s2_1px", "Cu one-pixel"),
         ("Zn", "s2_full", "Zn full-mask"), ("Zn", "s2_1px", "Zn one-pixel")]
METHODS = [("label-only", None), ("plain CV+", "cvplus"), ("reference", "ref"), ("M1", "M1_IS2_W"),
           ("A7a", "A7a"), ("A7b", "A7b"), ("M1, registered I_P form (extra row)", "M1_IP_reg")]
SETS = [("obs", "Delivered (unwetted) held-out plots"),
        ("heldout", "Held-out-soil copies (4 leave-one-soil-out soils x 4 levels x 3 repeats, pooled as in Table 6)"),
        ("km", "Kubelka-Munk copies k1-k4 (pooled over the 4 levels and 3 repeats)")]
LEVELS = (5, 9, 16, 23)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--an", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--docs", default=None)
    a = ap.parse_args()
    an, out = Path(a.an), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    f1, flo, f3 = an / "r1_methods_vs_label_only.csv", an / "r1_label_only_interval.csv", an / "r3_known_level.csv"
    T, LO, R3 = pd.read_csv(f1), pd.read_csv(flo), pd.read_csv(f3)
    line = lambda df, i: int(i) + 2          # CSV line of a DataFrame row (line 1 = header)
    src, chk1, notes = [], [], []

    # label-only mean IS / median width per cell: one value, identical in every R1 row of the cell
    lo = {}
    for t, g, cname in CELLS:
        q = T[(T.element == t) & (T.g_s2 == g)]
        r = LO[(LO.element == t) & (LO.g_s2 == g)]
        assert len(r) == 1
        i = r.index[0]
        spread = float(max(np.ptp(q.label_only_mean_iscore_mgkg), np.ptp(q.label_only_median_width_mgkg),
                           abs(q.label_only_mean_iscore_mgkg.iloc[0] - r.mean_iscore_mgkg.iloc[0]),
                           abs(q.label_only_median_width_mgkg.iloc[0] - r.median_width_mgkg.iloc[0])))
        notes.append(f"label-only {cname}: max difference between its {len(q)} R1 rows and r1_label_only_interval.csv = {spread:.2e}")
        if spread > 1e-12:
            sys.exit(f"STOP: label-only differs between sets in {cname}: {spread}")
        lo[(t, g)] = (float(r.mean_iscore_mgkg.iloc[0]), float(r.median_width_mgkg.iloc[0]), f"{flo.name}:{line(LO, i)}")

    tables = {}
    for st, title in SETS:
        rows = []
        for mname, mkey in METHODS:
            rec = {"method": mname}
            for t, g, cname in CELLS:
                if mkey is None:
                    isc, w, s = lo[(t, g)]
                    src.append(dict(set=st, method=mname, cell=cname, mean_IS_mgkg=isc, median_width_mgkg=w,
                                    source=f"{s} (mean_iscore_mgkg, median_width_mgkg)"))
                else:
                    q = T[(T.element == t) & (T.g_s2 == g) & (T.set == st) & (T.method == mkey)]
                    assert len(q) == 1, (st, mkey, t, g)
                    i = q.index[0]
                    isc, w = float(q.mean_iscore_mgkg.iloc[0]), float(q.median_width_mgkg.iloc[0])
                    mine = isc / lo[(t, g)][0]
                    saved = float(q.is_ratio_label_only.iloc[0])
                    chk1.append(dict(set=st, method=mname, cell=cname, ratio_from_mgkg=mine, saved_ratio=saved,
                                     abs_diff=abs(mine - saved), same_2dp=f"{mine:.2f}" == f"{saved:.2f}",
                                     kind="independent (IS / IS)"))
                    src.append(dict(set=st, method=mname, cell=cname, mean_IS_mgkg=isc, median_width_mgkg=w,
                                    source=f"{f1.name}:{line(T, i)} (mean_iscore_mgkg, median_width_mgkg)"))
                rec[cname] = f"{isc:.3f} / {w:.3f}"
            rows.append(rec)
        if st == "heldout":
            for v in LEVELS:
                rec = {"method": f"known level, {v} vol%"}
                for t, g, cname in CELLS:
                    q = R3[(R3.part == "a") & (R3.element == t) & (R3.g_s2 == g) & (R3.smc == v)]
                    assert len(q) == 1 and int(q.n_soils.iloc[0]) == 4, (t, g, v)
                    i = q.index[0]
                    ratio, w = float(q.is_ratio_label_only.iloc[0]), float(q.median_width_mgkg.iloc[0])
                    isc = ratio * lo[(t, g)][0]
                    chk1.append(dict(set=st, method=f"known level {v} vol%", cell=cname, ratio_from_mgkg=isc / lo[(t, g)][0],
                                     saved_ratio=ratio, abs_diff=abs(isc / lo[(t, g)][0] - ratio),
                                     same_2dp=f"{isc / lo[(t, g)][0]:.2f}" == f"{ratio:.2f}",
                                     kind="circular (IS derived from this ratio)"))
                    src.append(dict(set=st, method=f"known level {v} vol%", cell=cname, mean_IS_mgkg=isc, median_width_mgkg=w,
                                    source=f"{f3.name}:{line(R3, i)} (is_ratio_label_only x label-only mean IS {lo[(t, g)][2]}; "
                                           f"median_width_mgkg)"))
                    rec[cname] = f"{isc:.3f} / {w:.3f}"
                rows.append(rec)
        else:
            rows.append({"method": "known level", **{c: "not available" for _, _, c in CELLS}})
        tables[st] = pd.DataFrame(rows)

    C1 = pd.DataFrame(chk1)
    # check 2: reference / label-only on the delivered plots inside 0.56-0.79
    c2 = []
    for t, g, cname in CELLS:
        q = T[(T.element == t) & (T.g_s2 == g) & (T.set == "obs") & (T.method == "ref")]
        r = float(q.mean_iscore_mgkg.iloc[0]) / lo[(t, g)][0]
        c2.append(dict(cell=cname, ratio=r, ratio_2dp=f"{r:.2f}", inside_raw=bool(0.56 <= r <= 0.79),
                       inside_at_2dp=bool(0.56 <= round(r, 2) <= 0.79)))
    C2 = pd.DataFrame(c2)
    S = pd.DataFrame(src)
    for name, df in (("check1_ratios", C1), ("check2_reference_obs", C2), ("sources", S)):
        df.to_csv(out / f"{name}.csv", index=False)
        for k in tables:
            tables[k].to_csv(out / f"table_{k}.csv", index=False)

    pd.set_option("display.width", 250)
    pd.set_option("display.max_rows", 500)
    print("CHECK 1: IS(method) / IS(label-only) from the mg/kg values vs the saved ratio (2 decimals)")
    print(C1.to_string(index=False, float_format=lambda x: f"{x:.6g}"))
    ind = C1[C1.kind.str.startswith("independent")]
    print(f"\nCHECK 1 independent rows: {int(ind.same_2dp.sum())}/{len(ind)} equal at 2 decimals; max |diff| {ind.abs_diff.max():.2e}")
    print(f"CHECK 1 known-level rows (circular): {int((~C1.kind.str.startswith('independent')).sum())}, max |diff| "
          f"{C1[~C1.kind.str.startswith('independent')].abs_diff.max():.2e}")
    print("\nCHECK 2: reference / label-only on the delivered plots, range 0.56-0.79")
    print(C2.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print("\n" + "\n".join(notes))
    print("\nMEDIAN WIDTH (mg/kg), held-out-soil copies:")
    print(S[S.set == "heldout"].pivot_table(index="method", columns="cell", values="median_width_mgkg", sort=False)
          .to_string(float_format=lambda x: f"{x:.3f}"))

    md_tab = lambda df: df.to_markdown(index=False)
    L = ["# A10: interval scores in mg/kg", "",
         f"Read-only summary of the saved A10 outputs in `{an.as_posix()}` (tag prereg-v1-a10). No model was fitted, no "
         "moisture copy was made and no interval was recomputed.", "",
         "Each entry is **mean interval score (mg/kg) / median width (mg/kg)**. The interval score is Eq. 14 with "
         "alpha = 0.1 (Winkler score; Gneiting & Raftery 2007, doi:10.1198/016214506000001437), computed on bounds "
         "back-transformed to mg/kg. Rows are pooled over plots, repeats, held-out-soil folds and levels, as for the R1 "
         "ratios. The label-only interval is the same for every copy of a plot, so its row is identical in all three tables.", "",
         "Methods: M1 = `M1_IS2_W` (the M1 of the manuscript tables, `HERO` in analysis_v10_a7.py:77). The registered "
         "`M1_IP_reg` form is given as an extra row. A7a and A7b are the registered A7 methods (W = all states), not the "
         "MARMIT-only `_M` sensitivity forms.", ""]
    for st, title in SETS:
        L += [f"## {title}", "", md_tab(tables[st]), ""]
    L += ["**Known level** exists only for the held-out-soil (Lobell) copies: R3 part (a) (registration A10.3). "
          "A10 computed no known-level method for the delivered plots or the K-M copies, so those cells read "
          "\"not available\".", "",
          "**Known-level scores are derived.** A10 saved only their ratios. The ratio to label-only is the sum of the "
          "known-level scores divided by the sum of the label-only scores over the same rows, and every plot has the "
          "same number of rows (4 soils x 3 repeats). Therefore mean IS(known level) = `is_ratio_label_only` x mean "
          "IS(label-only) of the cell, exactly. The widths come straight from `r3_known_level.csv`.", "",
          "## Checks", "",
          "**Check 1.** IS(method) / IS(label-only) from the mg/kg values, against the saved ratio "
          "(`is_ratio_label_only`). The manuscript's Table 6 is not in this repository, so the comparison is with the "
          "saved A10 ratios that Table 6 reports. For the known-level rows the check is circular, because their score "
          "is derived from that ratio.", "",
          f"- Independent rows: {int(ind.same_2dp.sum())}/{len(ind)} equal at 2 decimals; largest difference "
          f"{ind.abs_diff.max():.1e}.", "", md_tab(C1.assign(ratio_from_mgkg=C1.ratio_from_mgkg.round(4),
                                                             saved_ratio=C1.saved_ratio.round(4),
                                                             abs_diff=C1.abs_diff.map(lambda x: f"{x:.1e}"))), "",
          "**Check 2.** Reference / label-only on the delivered plots must fall in 0.56-0.79.", "",
          md_tab(C2.assign(ratio=C2.ratio.round(4))), "",
          "## Sources", "",
          f"Files are in `{an.as_posix()}/`. A line number counts the CSV header as line 1.", "",
          md_tab(S.assign(mean_IS_mgkg=S.mean_IS_mgkg.round(4), median_width_mgkg=S.median_width_mgkg.round(4))), "",
          "Code that produced these files: hv2bench/scripts/analysis_v16_a10.py (`part_r1`, `part_r3`). Independent "
          "re-check of every number: runs/20261218_144324_v16_a10_recheck (19/19 checks). Summary written by "
          "hv2bench/scripts/a10_is_mgkg_v16.py.", ""]
    text = "\n".join(L)
    (out / "A10_IS_mgkg.md").write_text(text, encoding="utf-8")
    if a.docs:
        d = Path(a.docs)
        if d.exists():
            sys.exit(f"STOP: {d} exists; not overwritten")
        shutil.copyfile(out / "A10_IS_mgkg.md", d)
        print(f"\nwritten {d}")
    (out / "run_summary.txt").write_text(
        f"check1 independent {int(ind.same_2dp.sum())}/{len(ind)} at 2 dp; check2 inside raw "
        f"{int(C2.inside_raw.sum())}/4, at 2 dp {int(C2.inside_at_2dp.sum())}/4\n", encoding="utf-8")


if __name__ == "__main__":
    main()
