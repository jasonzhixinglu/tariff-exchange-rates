"""Figures 1-3 of the final results document (reads data/tariff_final/results). + = USD appreciation everywhere."""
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
    fig = plt.figure(figsize=(11, 4.6))
    gs = fig.add_gridspec(1, 5, width_ratios=[2.5, 1.25, 0.3, 2.5, 1.25], wspace=0.3)
    S, L = list(range(11)), [15, 20, 30, 40, 60]
    for c0, side, t in ((0, "avg", "A. Average protection, $\\lambda_{avg,h}(R)$"), (3, "rel", "B. Relative treatment, $\\lambda_{rel,h}(R)$")):
        for j, hs in enumerate((S, L)):
            ax = fig.add_subplot(gs[0, c0 + j])
            for R, c, ls, mk, off, lab in ((0, BLUE, "-", "o", -0.1, "without retaliation, R = 0"), (1, RED, "--", "s", 0.1, "with retaliation, R = 1")):
                z = d[d["stat"] == "lam_%s(%d)" % (side, R)].set_index("h").loc[hs]
                x = np.arange(len(hs)) + (off if j else 0)
                if j == 0:
                    ax.fill_between(x, z["lo90"], z["hi90"], color=c, alpha=0.15, lw=0)
                else:
                    ax.vlines(x, z["lo90"], z["hi90"], color=c, lw=1.3, alpha=0.7)
                ax.plot(x, z["est"], color=c, ls=ls, marker=mk, ms=3.8, lw=1.8, label=lab)
            ax.axhline(0, color=BLACK, lw=0.8)
            ax.set_xticks(range(len(hs)))
            ax.set_xticklabels(hs)
            ax.set_xlabel("business days, h" if j == 0 else "h (own scale)")
            if j == 0:
                ax.set_title(t)
                ax.set_ylabel("% USD appreciation per pp")
            else:
                ax.set_facecolor("#fafafa")
    fig.legend(*fig.axes[0].get_legend_handles_labels(), frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, -0.07), fontsize=9.5)
    save(fig, "fig1_transmission.png")


def fig2():
    d = rd("tariffs_bloc").set_index("event")
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.5))
    for ax, k in zip(axs, EPI):
        v = [d.loc[k, b] for b in "MCE"]
        lo, hi = {"apr2": (0, 40), "apr9": (-18, 48), "may12": (-135, 18)}[k]
        ax.bar(range(3), v, color=[GC[b] for b in "MCE"], width=0.55)
        for i, x in enumerate(v):
            ax.text(i, x + 0.015 * (hi - lo) * (1 if x >= 0 else -1), mn(x, "%+.1f") if x else "0", ha="center", va="bottom" if x >= 0 else "top", fontsize=9)
        if k == "may12":
            ax.bar(1.48, GENEVA, width=0.3, facecolor="none", edgecolor=GOLD, hatch="////", lw=1.1)
            ax.text(1.7, GENEVA * 0.72, "China's tariff\non the U.S.:\n\u2212115", fontsize=8.5, va="center")
        ax.axhline(0, color=BLACK, lw=0.8)
        ax.axhline(d.loc[k, "mean"], color=GREY, lw=1.1, ls="--")
        ax.set_ylim(lo, hi)
        ax.set_xlim(-0.5, 2.5)
        ax.set_xticks(range(3))
        ax.set_xticklabels([GN[b] for b in "MCE"])
        ax.grid(axis="x", visible=False)
        ax.set_title("%s. %s" % (LET[k], EPI[k]["title"]), fontsize=9.5)
    axs[0].set_ylabel("pp")
    fig.tight_layout()
    save(fig, "fig2_tariffs.png")


# value labels of figure 3: side of the observed line (default above), and position of the selective label (default right of the marker)
OBS_BELOW = {("apr9", "MC")}
SEL_POS = {("apr2", "eff"): "below", ("apr9", "eff"): "below", ("may12", "eff"): "below", ("may12", "ME"): "below", ("may12", "CE"): "above"}


SC = [("none", BLUE, "o"), ("broad", ORANGE, "s"), ("selective", RED, "^")]


def fig3():
    p, q = rd("predictions").set_index(["event", "scenario", "outcome"]), rd("news_share").set_index(["event", "scenario"])
    lims = {"eff": (-2.5, 3.4), "ME": (-1.0, 1.75), "MC": (-7.2, 3), "CE": (-2.2, 6.4)}
    fig, axs = plt.subplots(2, 2, figsize=(11, 8.0))
    for i, (ax, m) in enumerate(zip(axs.flat, MEAS)):
        lo, hi = lims[m]
        for e, k in enumerate(EPI):
            y = p.loc[(k, "none", m), "observed"]
            ax.plot([e - 0.4, e + 0.4], [y, y], color=BLACK, lw=2.4, zorder=3, label="observed, financially adjusted" if e == 0 else None)
            b = (k, m) in OBS_BELOW
            ax.annotate(mn(y), (e - 0.4, y), (0, -4 if b else 3), textcoords="offset points", ha="left", va="top" if b else "bottom", fontsize=9, color=BLACK)
            for j, (n, c, mk) in enumerate(SC):
                z, u, st = p.loc[(k, n, m)], e + 0.24 * (j - 1), q.loc[(k, n), "status"]
                bad = "opposite" in st
                if z["se"] > 1e-9:
                    ax.vlines(u, z["lo90"], z["hi90"], color=c, lw=2, alpha=0.5)
                    assert lo <= z["lo90"] and z["hi90"] <= hi, (k, n, m)
                ax.plot(u, z["model"], marker="x" if bad else mk, color=c, ms=7, mew=1.8 if bad else 1, ls="", zorder=5,
                        label=(SCEN[n][0] + (": no admissible q" if bad else "")) if e == 0 else None)
                if n == "selective":
                    pos = SEL_POS.get((k, m), "right")
                    ax.annotate(mn(z["model"]), (u, z["model"]), (6, {"right": 0, "below": -5, "above": 4}[pos]), textcoords="offset points", ha="left",
                                va={"right": "center", "below": "top", "above": "bottom"}[pos], fontsize=9, color=c, zorder=6)
                if m == "eff":
                    t = "none" if bad else "%.2f" % q.loc[(k, n), "q"] + ("*" if "too small" in st else "")
                    ax.text(e + 0.29 * (j - 1), 2.72, t, color=c, ha="center", fontsize=9, fontweight="bold")
            if m == "eff":
                ax.text(e, 3.05, "news share q̂", ha="center", fontsize=8.5, color=GREY)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.set_ylim(lo, hi)
        ax.set_xlim(-0.5, 2.65)
        ax.set_xticks(range(3))
        ax.set_xticklabels(["April 2", "April 9", "May 12"])
        ax.grid(axis="x", visible=False)
        ax.set_title("%s. %s (%s)" % ("ABCD"[i], ON[m], "calibration target" if m == "eff" else "untargeted"))
        if i % 2 == 0:
            ax.set_ylabel("%, + = USD appreciation")
    fig.tight_layout(h_pad=1.2)
    fig.legend(*axs[0, 0].get_legend_handles_labels(), frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, -0.035), fontsize=9)
    save(fig, "fig3_fit.png")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
