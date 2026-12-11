"""Figures 1-5 of the final results document (reads data/tariff_final/results). + = USD appreciation everywhere."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from fn_calib import EPI, FIG, GENEVA, MEAS, RES, SCEN  # noqa: E402

BLUE, LBLUE, RED, ORANGE, GREY, BLACK = "#1f5fbf", "#7fa8dd", "#c23b3b", "#d9822b", "#6b6b6b", "#111111"
TEAL, PURPLE = "#2a8c82", "#7b4fa0"
plt.rcParams.update({"font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 10, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "axes.grid": True, "grid.color": "#e8e8e8", "grid.linewidth": 0.6, "axes.axisbelow": True})
GOLD = "#b98a00"
GC = {"M": TEAL, "C": GOLD, "E": PURPLE}
GN = {"M": "majors", "C": "China", "E": "EM/comm."}
ON = {"eff": "Effective dollar", "ME": "Majors − EM/commodity", "MC": "Majors − China", "CE": "China − EM/commodity"}
EV3 = ["April 2", "April 9", "May 12"]
LET = dict(zip(EPI, "ABC"))


def rd(n):
    return pd.read_csv(os.path.join(RES, n + ".csv"))


def save(fig, n):
    fig.savefig(os.path.join(FIG, n), dpi=200, bbox_inches="tight")
    plt.close(fig)


def mn(x, f="%+.2f"):
    t = f % x
    return (t[1:] if float(t) == 0 else t).replace("-", "\u2212")


def fig1():
    d = rd("paths_2018")
    fig = plt.figure(figsize=(11, 6.2))
    gs = fig.add_gridspec(2, 5, width_ratios=[2.5, 1.25, 0.3, 2.5, 1.25], wspace=0.3, hspace=0.28)
    S, L = list(range(11)), [15, 20, 30, 40, 60]
    ref = {}
    for r, (lv, nm) in enumerate((("country", "14 countries"), ("bloc", "3 blocs"))):
        for c0, side, t in ((0, "avg", "Average protection"), (3, "rel", "Relative treatment")):
            for j, hs in enumerate((S, L)):
                ax = fig.add_subplot(gs[r, c0 + j], sharey=ref.get((c0, j)))
                ref.setdefault((c0, j), ax)
                for R, c, ls, mk, off, lab in ((0, BLUE, "-", "o", -0.1, "without retaliation, R = 0"), (1, RED, "--", "s", 0.1, "with retaliation, R = 1")):
                    z = d[(d["level"] == lv) & (d["stat"] == "lam_%s(%d)" % (side, R))].set_index("h").loc[hs]
                    x = np.arange(len(hs)) + (off if j else 0)
                    if j == 0:
                        ax.fill_between(x, z["lo90"], z["hi90"], color=c, alpha=0.15, lw=0)
                    else:
                        ax.vlines(x, z["lo90"], z["hi90"], color=c, lw=1.3, alpha=0.7)
                    ax.plot(x, z["est"], color=c, ls=ls, marker=mk, ms=3.6, lw=1.7, label=lab)
                ax.axhline(0, color=BLACK, lw=0.8)
                ax.set_xticks(range(len(hs)))
                ax.set_xticklabels(hs)
                if r:
                    ax.set_xlabel("business days, h" if j == 0 else "h (own scale)")
                if j == 0:
                    ax.set_title("%s. %s: %s" % ("AB"[r] + ("1" if side == "avg" else "2"), t, nm))
                    ax.set_ylabel("% per pp")
                    if side == "avg" and r == 0:
                        ax.legend(frameon=False, fontsize=8.3, loc="lower left")
                else:
                    ax.set_facecolor("#fafafa")
    save(fig, "fig1_transmission.png")


def fig2():
    d = rd("tariffs_bloc").set_index(["event", "weights"])
    fig, axs = plt.subplots(1, 3, figsize=(11, 2.4))
    for ax, k in zip(axs, EPI):
        lo, hi = {"apr2": (0, 41), "apr9": (-20, 51), "may12": (-145, 24)}[k]
        for i, b in enumerate("MCE"):
            for x, w, a in ((i - 0.2, "trade", 1.0), (i + 0.2, "equal", 0.45)):
                v = d.loc[(k, w), b]
                ax.bar(x, v, color=GC[b], width=0.38, alpha=a)
                ax.text(x, v + 0.02 * (hi - lo) * (1 if v >= 0 else -1), "0" if v == 0 else mn(v, "%+.1f"), ha="center", va="bottom" if v >= 0 else "top", fontsize=8)
        if k == "may12":
            ax.bar(1.56, GENEVA, width=0.22, facecolor="none", edgecolor=GOLD, hatch="////", lw=1.1)
            ax.text(1.74, GENEVA * 0.7, "China's tariff\non the U.S.:\n\u2212115", fontsize=8, va="center")
        ax.axhline(0, color=BLACK, lw=0.8)
        ax.set_ylim(lo, hi)
        ax.set_xlim(-0.55, 2.55)
        ax.set_xticks(range(3))
        ax.set_xticklabels([GN[b] for b in "MCE"])
        ax.grid(axis="x", visible=False)
        ax.set_title("%s. %s" % (LET[k], EPI[k]["title"]), fontsize=9.5)
    axs[0].set_ylabel("pp")
    fig.tight_layout()
    save(fig, "fig2_tariffs.png")


def panel(ax, m, i):
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xticks(range(3))
    ax.set_xticklabels(EV3, fontsize=8.4)
    ax.set_xlim(-0.5, 2.5)
    ax.grid(axis="x", visible=False)
    ax.set_title("%s. %s" % ("ABCD"[i], ON[m]), fontsize=9.5)


def fig3():
    o = rd("observed").set_index(["event", "weights", "outcome"])
    fig, axs = plt.subplots(1, 4, figsize=(11, 2.7), sharey=True)
    for i, (ax, m) in enumerate(zip(axs, MEAS)):
        for e, k in enumerate(EPI):
            for x, w, a in ((e - 0.2, "trade", 1.0), (e + 0.2, "equal", 0.4)):
                v, u = o.loc[(k, w, "adjusted"), m], o.loc[(k, w, "unadjusted"), m]
                ax.bar(x, v, width=0.37, color=TEAL, alpha=a, label=("financially adjusted, %s-weighted blocs" % w) if e == 0 else None)
                ax.plot(x, u, marker="D", ms=5, mfc="white", mec=RED, mew=1.3, ls="", zorder=4, label="unadjusted" if e == 0 and w == "trade" else None)
        panel(ax, m, i)
    axs[0].set_ylabel("%, + = USD appreciation")
    fig.tight_layout()
    h, l = axs[0].get_legend_handles_labels()
    n = sorted(range(len(l)), key=lambda j: l[j] == "unadjusted")
    fig.legend([h[j] for j in n], [l[j] for j in n], frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, -0.09), fontsize=8.8)
    save(fig, "fig3_observed.png")


SC = [("none", BLUE, "o"), ("broad", ORANGE, "s"), ("selective", RED, "^")]


def fit_figure(kind, lims, name):
    """rows: trade- and equal-weighted blocs; columns: the four measures (common scale within a column)"""
    p = rd("predictions")
    p = p[(p["kind"] == kind) & (p["observed_data"] == "adjusted")].set_index(["weights", "event", "scenario", "outcome"])
    fig, axs = plt.subplots(2, 4, figsize=(11, 4.5), sharey="col", sharex=True)
    for r, w in enumerate(("trade", "equal")):
        for i, (ax, m) in enumerate(zip(axs[r], MEAS)):
            lo, hi = lims[m]
            for e, k in enumerate(EPI):
                y = p.loc[(w, k, "none", m), "observed"]
                ax.plot([e - 0.4, e + 0.4], [y, y], color=BLACK, lw=2.3, zorder=5, label="observed" if e == 0 else None)
                for j, (n, col, mk) in enumerate(SC):
                    z, u = p.loc[(w, k, n, m)], e + 0.24 * (j - 1)
                    if z["se"] > 1e-9:
                        ax.vlines(u, z["lo90"], z["hi90"], color=col, lw=1.8, alpha=0.5)
                        assert lo <= z["lo90"] and z["hi90"] <= hi, (kind, w, k, n, m, z["lo90"], z["hi90"])
                    ax.plot(u, z["model"], marker=mk, color=col, ms=5.5, ls="", zorder=4, label=SCEN[n][0] if e == 0 else None)
            panel(ax, m, i)
            if r:
                ax.set_title("")
            ax.set_ylim(lo, hi)
        axs[r, 0].set_ylabel("%s-weighted blocs\n%%, + = USD appreciation" % w.capitalize())
    fig.tight_layout(h_pad=0.6, w_pad=0.8)
    fig.legend(*axs[0, 0].get_legend_handles_labels(), frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, -0.045), fontsize=8.8)
    save(fig, name)


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fit_figure("full news", {"eff": (-11, 14), "ME": (-2.2, 3.4), "MC": (-10, 20.5), "CE": (-20.5, 10)}, "fig4_full_news.png")
    fit_figure("fitted q", {"eff": (-2.8, 2.8), "ME": (-1.2, 1.8), "MC": (-4, 4.1), "CE": (-4.1, 4)}, "fig5_fitted.png")
