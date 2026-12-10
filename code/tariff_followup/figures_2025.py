"""Figures 3-5: retaliation across episodes, 2025 chronology, Models A/B/C vs observed."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import fu_common as F  # noqa: E402
from figures_2018 import BLUE, GREEN, GREY, ORANGE, RED  # noqa: E402,F401

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left"})


def fig_retaliation():
    r = pd.read_csv(os.path.join(F.RESULTS, "retaliation_events.csv"))
    r = r[r["window"] == "h10"]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax, ycol, ttl in ((axes[0], "e_bar", "a. Average USD move (equal weights)"),
                          (axes[1], "diff_retaliator", "b. USD vs the retaliator, minus vs the others")):
        for ep, col in (("2018-20", BLUE), ("2025", RED)):
            g = r[r["episode"] == ep]
            iso = g["isolated"] == 1
            ax.scatter(g.loc[iso, "s"], g.loc[iso, ycol], s=46, color=col, label=ep + ", isolated (no U.S. tariff or other major news in window)", zorder=3)
            ax.scatter(g.loc[~iso, "s"], g.loc[~iso, ycol], s=46, facecolors="white", edgecolors=col, lw=1.5,
                       label=ep + ", coincides with U.S. tariff or other major news", zorder=3)
            for _, x in g.iterrows():
                if abs(x[ycol]) > 0.3 or (ep == "2025" and x.get("ccy", "") == "CNY"):
                    lab = pd.Timestamp(x["date"]).strftime("%d %b %y")
                    ax.annotate(lab, (x["s"], x[ycol]), fontsize=7.5, xytext=(4, 3), textcoords="offset points", color=GREY)
        ax.axhline(0, color="black", lw=0.8)
        ax.set_xscale("log")
        ax.set_xlabel("retaliation s, pp of retaliator's imports from the U.S. (log scale)")
        ax.set_title(ttl)
    axes[0].set_ylabel("% (increase = USD appreciation)")
    h_, l_ = axes[0].get_legend_handles_labels()
    fig.legend(h_, l_, frameon=False, fontsize=8.5, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.1))
    fig.text(0.01, -0.14, "Common window: the Fed H.10 noon-to-noon change that first reflects the announcement. "
             "CNY: onshore in 2018-20, offshore CNH in 2025 (onshore closed 4 Feb, 4 Apr). 2025 China: 4 Feb, 4 Mar, 4 Apr (34%), 9 Apr (84%), 11 Apr (125%).", fontsize=8.5, color=GREY)
    fig.tight_layout()
    fig.savefig(os.path.join(F.FIGURES, "fig3_retaliation_episodes.png"), dpi=170, bbox_inches="tight")
    plt.close(fig)


def fig_chronology(window="short"):
    ev = pd.read_csv(os.path.join(F.INTER, "events_2025.csv"))
    e = ev[ev["window"] == window].sort_values("time_et", ascending=False).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(10.5, 0.36 * len(e) + 1.6))
    y = np.arange(len(e))
    ax.axvline(0, color="black", lw=0.8)
    for i, r in e.iterrows():
        ax.plot([r["e_majors"], r["e_em_commodity"]], [i, i], color="#cccccc", lw=1, zorder=1)
    ax.scatter(e["e_majors"], y, color=BLUE, s=30, label="vs majors (EUR, JPY, CHF, GBP)", zorder=3)
    ax.scatter(e["e_em_commodity"], y, color=ORANGE, s=30, label="vs EM/commodity currencies", zorder=3)
    ax.scatter(e["e_bar"], y, color="black", marker="D", s=34, label="equal-weighted average (14)", zorder=4)
    kindc = {"us_escalation": RED, "us_deescalation": GREEN, "foreign_retaliation": "#7a3fbf",
             "foreign_deescalation": GREEN, "mixed": GREY, "deal": GREEN, "threat": RED, "court": GREY}
    labels = []
    for _, r in e.iterrows():
        t = pd.Timestamp(r["time_et"]).strftime("%d %b %H:%M")
        content = []
        if abs(r["tau_bar"]) > 0.01:
            content.append("τ̄ %+.1f" % r["tau_bar"])
        if abs(r["s_bar"]) > 0.01:
            content.append("s̄ %+.1f" % r["s_bar"])
        desc = str(r["description"]).replace("$", r"\$")[:52]
        labels.append("%s  %s%s" % (t, desc, ("  [%s]" % ", ".join(content)) if content else ""))
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.6)
    for tl, (_, r) in zip(ax.get_yticklabels(), e.iterrows()):
        tl.set_color(kindc.get(r["kind"], "black"))
    ax.set_xlabel("% change over the announcement window (increase = USD appreciation)")
    ax.legend(frameon=False, fontsize=8.5, loc="lower right")
    ax.set_title("2025 announcements: dollar moves in a 3-hour window after each announcement")
    fig.text(0.01, -0.01, "Labels: red = U.S. escalation, green = de-escalation, purple = foreign retaliation, grey = mixed. "
             "τ̄, s̄: average U.S. / foreign tariff change (pp). Hourly quotes; CNH for CNY.",
             fontsize=8, color=GREY)
    fig.tight_layout()
    fig.savefig(os.path.join(F.FIGURES, "fig4_2025_chronology.png"), dpi=170, bbox_inches="tight")
    plt.close(fig)


def fig_models():
    c = pd.read_csv(os.path.join(F.RESULTS, "cf_cumulative_april.csv"))
    c = c[c["label"] == "baseline"]
    specs = [("A", 0.0, 0.0, "A: announced"), ("B", 0.5, 0.0, "B: γ=0.5"), ("B", 1.0, 0.0, "B: γ=1"),
             ("C", 0.0, 1.0, "C: θ=1"), ("C", 0.0, 2.0, "C: θ=2"), ("C", 0.0, 5.0, "C: θ=5"),
             ("C'", 0.0, 2.0, "C': θ=2")]
    sets = [("unrestricted", "2018-20 unrestricted (λ, κ estimated)"),
            ("restricted", "2018-20 theory-restricted model"),
            ("theory kappa from lambda", "λ estimated, κ imposed by theory")]
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6), sharey=True)
    obs_tot = c["obs_total_apr2_to_apr11"].iloc[0]
    obs_win = c["obs_windows_short"].iloc[0]
    for ax, (cs, ttl) in zip(axes, sets):
        for j, (h, col) in enumerate(((0, BLUE), (5, ORANGE))):
            for i, (m, g, t, lab) in enumerate(specs):
                x = c[(c.coefs == cs) & (c.h == h) & (c.model == m) & (c.gamma == g) & (c.theta == t)]
                if not len(x):
                    continue
                yy = i + (j - 0.5) * 0.34
                ax.errorbar(x["pred"], [yy], xerr=[[x["pred"].iloc[0] - x["pred_lo"].iloc[0]], [x["pred_hi"].iloc[0] - x["pred"].iloc[0]]],
                            fmt="o", color=col, ms=5, capsize=2, label=("h = %d coefficients" % h) if i == 0 else None)
        ax.axvline(obs_tot, color=RED, lw=1.6, label="observed, 2 Apr 16:00 → 11 Apr (%.1f%%)" % obs_tot)
        ax.axvline(obs_win, color=RED, lw=1.2, ls="--", label="observed, sum of announcement windows (%.1f%%)" % obs_win)
        ax.axvline(0, color="black", lw=0.6)
        ax.set_yticks(range(len(specs)))
        ax.set_yticklabels([s[3] for s in specs])
        ax.invert_yaxis()
        ax.set_title(ttl, fontsize=9.5)
        ax.set_xlabel("cumulative average USD move, % (+ = appreciation)")
    h_, l_ = axes[0].get_legend_handles_labels()
    fig.legend(h_, l_, frameon=False, fontsize=8.5, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.08))
    fig.suptitle("April escalation (2-11 Apr 2025): predicted vs observed equal-weighted dollar", x=0.01, ha="left",
                 fontweight="bold", fontsize=11)
    fig.text(0.01, -0.13, "Predictions sum the implied responses to the announcement units from Liberation Day (2 Apr) to China's 125%% "
             "(11 Apr); bars = 90%% intervals from the 2018-20 event jackknife. Panels have different x-scales." % (), fontsize=8.5, color=GREY)
    fig.tight_layout()
    fig.savefig(os.path.join(F.FIGURES, "fig5_models_april.png"), dpi=170, bbox_inches="tight")
    plt.close(fig)


def main():
    fig_retaliation()
    fig_chronology()
    fig_models()


if __name__ == "__main__":
    main()
