"""Redraw Fig. S3 (fig_supp_flag_rate_vs_moisture) from the SAVED plot data of the v0.13 flags run. Plotting only.

    python replot_flag_fig_v16.py --src results/v0.13/flags/20261123_101123 --out <empty folder>

Reads fig_flag_rate_data.csv and fig_flag_rate_reference_lines.csv, which flags_v13.py wrote as the exact input of its
figure. The plotting code below is a verbatim copy of the figure block of flags_v13.py (stage flags, "---- figure"),
with one change: the legend label of the transfer copies reads "laboratory transfer" (was "Lobell transfer"). The
column x is recomputed as in flags_v13.py and must equal the saved x. Nothing is recomputed from spectra or models.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paper_v11 import MARKERS, SERIES, mpl, save_fig  # noqa: E402

from descriptive_v12 import EL, G_NAME, GROUPS  # noqa: E402  (the constants flags_v13.py uses: EL, GROUPS, G_NAME = D.*)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    src, an = Path(a.src), Path(a.out)
    an.mkdir(parents=True, exist_ok=True)
    if any(an.iterdir()):
        sys.exit(f"{an} is not empty")
    F = pd.read_csv(src / "fig_flag_rate_data.csv")
    FF = pd.read_csv(src / "fig_flag_rate_reference_lines.csv")
    x_saved = F["x"].to_numpy().copy()
    F["x"] = F.groupby(["copy_type", "g_s2", "element"]).cumcount() + 1
    if not np.array_equal(F["x"].to_numpy(), x_saved):
        sys.exit("STOP: recomputed x differs from the saved x")

    # ---- verbatim from flags_v13.py except the "lobell_pooled_soils" label
    plt = mpl()
    style = {"marmit": (SERIES[1], MARKERS[0], "MARMIT (m1-m7)"), "km": (SERIES[2], MARKERS[1], "K-M (k1-k4)"),
             "lobell_pooled_soils": (SERIES[4], MARKERS[2], "laboratory transfer (5, 9, 16, 23 vol%; 4 soils pooled)")}
    fig, axes = plt.subplots(2, 2, figsize=(7.16, 4.6), sharex=True, sharey=True)
    for i, t in enumerate(EL):
        for j, grp in enumerate(GROUPS):
            ax = axes[i, j]
            for ct, (c, mk, lab) in style.items():
                q = F[(F.copy_type == ct) & (F.g_s2 == grp) & (F.element == t)]
                ax.fill_between(q.x, q.flag_ci_lo, q.flag_ci_hi, color=c, alpha=0.18, lw=0)
                ax.plot(q.x, q.flag_rate, color=c, marker=mk, ms=4, lw=1.4, label=lab)
            te = FF[(FF.set == "test") & (FF.g_s2 == grp) & (FF.element == t)].flag_rate.iloc[0]
            ax.axhline(te, color="#1a1a19", ls="--", lw=1, label="Real test plots (as observed)")
            ax.set_ylim(-0.03, 1.03)
            ax.grid(axis="y", color="#d9d9d6", lw=0.5)
            ax.text(0.98, 0.05, f"({'abcd'[2 * i + j]}) {t}, {G_NAME[grp]}", transform=ax.transAxes, ha="right", va="bottom", fontsize=7)
            if i == 1:
                ax.set_xlabel("Moisture level within copy type (1 = driest)")
            if j == 0:
                ax.set_ylabel("Share of plots flagged")
    h, l = axes[0, 0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.02))
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    files = save_fig(fig, an, "fig_supp_flag_rate_vs_moisture")
    plt.close(fig)
    meta = {"src": str(src), "files": files, "rows_plotted": int(F.copy_type.isin(list(style)).sum()),
            "change": "legend label 'Lobell transfer' -> 'laboratory transfer'"}
    (an / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
