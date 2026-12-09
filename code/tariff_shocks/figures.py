"""Reproduce the four panels of Figure 2 (Ostry, Lloyd and Corsetti, BoE SWP 1139).

Reconstructed values (event_tariff_shocks.csv) are drawn with the paper's encoding:
U.S. actions vs China = orange circles, vs the world = black squares; China's actions
= red circles, other economies' actions = blue squares. Filled marker = retaliated
(U.S. panels, reconstructed 7-day window rule) or a retaliatory action (RoW panels,
the action falls in the window of an earlier U.S. event). The authors' digitized
values are overlaid as grey crosses so the two can be compared, never merged.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import OUT, OUT_DIGITIZED, OUT_FIG  # noqa: E402

STYLE = {"US_vs_China": ("o", "#E8871E"), "US_vs_World": ("s", "#000000"),
         "China_on_US": ("o", "#C0392B"), "RoW_on_US": ("s", "#1F4E9A")}
PANELS = [("a", "US", "2018-2020", "(a) U.S. tariff actions, 2018-20"),
          ("b", "RoW", "2018-2020", "(b) Foreign tariff actions on the U.S., 2018-20"),
          ("c", "US", "2025", "(c) U.S. tariff actions, 2025"),
          ("d", "RoW", "2025", "(d) Foreign tariff actions on the U.S., 2025")]


def plotted_markers():
    """One marker per (date, side), mirroring the paper: U.S. events by scope; RoW events
    as China when China acts alone that day, otherwise one combined RoW marker."""
    ev = pd.read_csv(os.path.join(OUT, "event_tariff_shocks.csv"))
    acts = pd.read_csv(os.path.join(OUT, "event_actions.csv"))
    ev = ev[ev["in_sample"]]
    rows = []
    for (date, side), g in ev.groupby(["event_date", "side"]):
        if side == "US":
            r = g.iloc[0]
            series = "US_vs_China" if r["us_scope"] == "China" else "US_vs_World"
            filled = bool(r["retaliation_window"] == 1)
            status = r["magnitude_status"]
        else:
            series = "China_on_US" if set(g["imposing"]) == {"CN"} else "RoW_on_US"
            a = acts[(acts["event_date"] == date) & (acts["side"] == "RoW") & (acts["in_baseline"] == 1)]
            filled = bool(a["is_retaliation_window"].fillna(False).astype(bool).any())
            status = max(g["magnitude_status"], key=lambda s: ["reconstructed", "approximate", "unresolved"].index(s)
                         if s in ("reconstructed", "approximate", "unresolved") else 0)
        val = g["shock_pp"].sum(min_count=len(g))   # NaN if any responder unresolved
        rows.append(dict(date=date, side=side, series=series, value_pp=val, filled=filled,
                         sample=g["sample"].iloc[0], responders=";".join(sorted(g["imposing"])),
                         magnitude_status=status))
    return pd.DataFrame(rows)


def main():
    m = plotted_markers()
    d = pd.read_csv(os.path.join(OUT_DIGITIZED, "figure2_digitized.csv"))
    os.makedirs(OUT_FIG, exist_ok=True)
    m.to_csv(os.path.join(OUT_FIG, "figure2_reconstructed_markers.csv"), index=False)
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
            ax.scatter(x[s["filled"]], s.loc[s["filled"], "value_pp"], marker=shape, s=46,
                       facecolor=col, edgecolor=col, lw=1.2, label=series.replace("_", " ") + " (retaliated)", zorder=3)
            ax.scatter(x[~s["filled"]], s.loc[~s["filled"], "value_pp"], marker=shape, s=46,
                       facecolor="white", edgecolor=col, lw=1.2, label=series.replace("_", " "), zorder=3)
        ax.scatter(pd.to_datetime(dd["date"]), dd["value_pp"], marker="+", s=60, color="#7F7F7F",
                   lw=1.0, label="authors' value (digitized)", zorder=4)
        unres = mm[mm["value_pp"].isna()]
        if len(unres):
            ax.text(0.01, 0.02, "unresolved, not plotted: " + ", ".join(unres["date"]),
                    transform=ax.transAxes, fontsize=7, color="#555555", va="bottom")
        ax.set_title(title, fontsize=10, loc="left")
        ax.set_ylabel("percentage points")
        ax.grid(axis="y", color="#E5E5E5", lw=0.6)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        if sample == "2025":
            ax.set_xlim(pd.Timestamp("2025-01-25"), pd.Timestamp("2025-04-16"))
            ax.xaxis.set_major_locator(mdates.MonthLocator())
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
        else:
            ax.set_xlim(pd.Timestamp("2017-12-01"), pd.Timestamp("2020-12-31"))
            ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    fig.suptitle("Figure 2 reconstruction: tariff shocks as % of the imposing economy's imports "
                 "(markers = reconstruction; + = authors' published values)", fontsize=10)
    handles, labels = {}, []
    for ax in axes.ravel():
        for h, l in zip(*ax.get_legend_handles_labels()):
            handles.setdefault(l, h)
    fig.legend(list(handles.values()), list(handles.keys()), loc="lower center", ncol=5,
               fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0.06, 1, 0.96))
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT_FIG, "figure2_reconstructed." + ext), dpi=200)
    plt.close(fig)
    print("figures written to", OUT_FIG)
    return m


if __name__ == "__main__":
    main()
