"""Reproduce the four panels of Figure 2 (Ostry, Lloyd and Corsetti, BoE SWP 1139), per variant.

U.S. actions vs China = orange circles, vs the world = black squares; China's actions = red
circles, other economies' actions = blue squares. Filled = retaliated (U.S. panels) or a
retaliatory action (RoW panels), using each variant's retaliation rule. The authors' digitized
values are overlaid as grey crosses for comparison.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import OUT_DIGITIZED, VARIANTS, variant_dirs  # noqa: E402

STYLE = {"US_vs_China": ("o", "#E8871E"), "US_vs_World": ("s", "#000000"),
         "China_on_US": ("o", "#C0392B"), "RoW_on_US": ("s", "#1F4E9A")}
LABEL = {"US_vs_China": "U.S. vs China", "US_vs_World": "U.S. vs world",
         "China_on_US": "China on U.S.", "RoW_on_US": "Other economies on U.S."}
PANELS = [("a", "US", "2018-2020", "(a) U.S. tariff actions, 2018-20"),
          ("b", "RoW", "2018-2020", "(b) Foreign tariff actions on the U.S., 2018-20"),
          ("c", "US", "2025", "(c) U.S. tariff actions, 2025"),
          ("d", "RoW", "2025", "(d) Foreign tariff actions on the U.S., 2025")]
ORDER = ["reconstructed", "author-calibrated", "author-digitized", "approximate", "unresolved"]
TITLE = {"author": "Author-matched database", "corrected": "Corrected database"}


def plotted_markers(variant):
    """One marker per (date, side[, U.S. leg]): RoW days are China when China acts alone,
    otherwise one combined marker, as in the paper."""
    out, _, _ = variant_dirs(variant)
    ev = pd.read_csv(os.path.join(out, "event_tariff_shocks.csv"))
    acts = pd.read_csv(os.path.join(out, "event_actions.csv"))
    dig = pd.read_csv(os.path.join(OUT_DIGITIZED, "figure2_digitized.csv"))
    dig_row = dig[dig["side"] == "RoW"].set_index("date")["filled"]
    ev = ev[ev["in_sample"]]
    rows = []
    for (date, side), g in ev.groupby(["event_date", "side"]):
        if side == "US":
            for _, r in g.iterrows():
                rows.append(dict(date=date, side=side, leg=r["leg"] if isinstance(r["leg"], str) else "",
                                 series="US_vs_China" if r["us_scope"] == "China" else "US_vs_World",
                                 value_pp=r["shock_pp"], filled=bool(r["retaliation_baseline"] == 1),
                                 sample=r["sample"], responders="US", magnitude_status=r["magnitude_status"]))
            continue
        series = "China_on_US" if set(g["imposing"]) == {"CN"} else "RoW_on_US"
        if variant == "author" and date in dig_row.index:
            filled = str(dig_row[date]).lower() == "true"
        else:
            a = acts[(acts["event_date"] == date) & (acts["side"] == "RoW") & (acts["in_baseline"] == 1)]
            filled = bool(a["is_retaliation_window"].fillna(False).astype(bool).any())
        st = [s for s in g["magnitude_status"] if s in ORDER]
        rows.append(dict(date=date, side=side, leg="", series=series,
                         value_pp=g["shock_pp"].sum(min_count=1 if variant == "author" else len(g)), filled=filled, sample=g["sample"].iloc[0],
                         responders=";".join(sorted(g["imposing"])),
                         magnitude_status=max(st, key=ORDER.index) if st else ""))
    return pd.DataFrame(rows)


def draw(variant):
    m = plotted_markers(variant)
    d = pd.read_csv(os.path.join(OUT_DIGITIZED, "figure2_digitized.csv"))
    _, _, figdir = variant_dirs(variant)
    os.makedirs(figdir, exist_ok=True)
    m.to_csv(os.path.join(figdir, "figure2_markers.csv"), index=False)
    fig, axes = plt.subplots(2, 2, figsize=(12, 8.5))
    for ax, (pid, side, sample, title) in zip(axes.ravel(), PANELS):
        mm = m[(m["side"] == side) & (m["sample"] == sample)]
        dd = d[d["panel"] == pid]
        ax.axhline(0, color="#999999", lw=0.8, zorder=0)
        for series, (shape, col) in STYLE.items():
            s = mm[(mm["series"] == series) & mm["value_pp"].notna()]
            if s.empty:
                continue
            x = pd.to_datetime(s["date"])
            ax.scatter(x[s["filled"]], s.loc[s["filled"], "value_pp"], marker=shape, s=46, facecolor=col,
                       edgecolor=col, lw=1.2, label=LABEL[series] + " (retaliated)", zorder=3)
            ax.scatter(x[~s["filled"]], s.loc[~s["filled"], "value_pp"], marker=shape, s=46, facecolor="white",
                       edgecolor=col, lw=1.2, label=LABEL[series], zorder=3)
        ax.scatter(pd.to_datetime(dd["date"]), dd["value_pp"], marker="+", s=60, color="#7F7F7F", lw=1.0,
                   label="Authors' published value (digitized)", zorder=4)
        unres = mm[mm["value_pp"].isna()]
        if len(unres):
            ax.text(0.01, 0.02, "unresolved, not plotted: " + ", ".join(unres["date"]), transform=ax.transAxes,
                    fontsize=7, color="#555555", va="bottom")
        ax.set_title(title, fontsize=10, loc="left")
        ax.set_ylabel("percentage points")
        ax.grid(axis="y", color="#E5E5E5", lw=0.6)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        if sample == "2025":
            ax.set_xlim(pd.Timestamp("2025-01-25"), pd.Timestamp("2025-04-16"))
            ax.xaxis.set_major_locator(mdates.MonthLocator())
        else:
            ax.set_xlim(pd.Timestamp("2017-12-01"), pd.Timestamp("2020-12-31"))
            ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    handles = {}
    for ax in axes.ravel():
        for h, l in zip(*ax.get_legend_handles_labels()):
            handles.setdefault(l, h)
    fig.legend(list(handles.values()), list(handles.keys()), loc="lower center", ncol=5, fontsize=8, frameon=False)
    fig.suptitle("Figure 2, %s: tariff shocks as %% of the imposing economy's imports "
                 "(markers = this database; + = authors' published values)" % TITLE[variant], fontsize=10)
    fig.tight_layout(rect=(0, 0.06, 1, 0.96))
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(figdir, "figure2_%s.%s" % (variant, ext)), dpi=200)
    plt.close(fig)
    print("[%s] figure written to %s" % (variant, figdir))


def main(variants=VARIANTS):
    for v in variants:
        draw(v)


if __name__ == "__main__":
    main(sys.argv[1:] or VARIANTS)
