"""Figures 5-7 of Section 4.2, in the paper's style, from data/tariff_final/results (code/tariff_final/fn_build.py).

Figure 5  fig5_transmission.pdf  2018-20 bloc-level lambda_avg,h(R) and lambda_rel,h(R), 90% intervals
Figure 6  fig6_tariffs2025.pdf   announced changes in U.S. tariffs by bloc for the three 2025 announcements
Figure 7  fig7_fx2025.pdf        observed and predicted 2025 movements at the fixed news shares
Exchange rates are foreign currency per dollar: positive = dollar appreciation (the reverse of nu in Sections 2-3).
"""
import os

import numpy as np
import pandas as pd

import style
from style import AQUA, BLUE, GREY, INK, MUTED, ORANGE, plt

RES = os.path.join(style.ROOT, "data", "tariff_final", "results")
EVENTS = [("apr2", "April 2"), ("apr9", "April 9"), ("may12", "May 12")]
DARK_AQUA = "#12805a"          # label ink for the selective scenario (AQUA is too light for text)
GENEVA = -115.0                # China's simultaneous cut in its tariff on the United States, May 12


def rd(n):
    return pd.read_csv(os.path.join(RES, n + ".csv"))


def mn(x, f="%+.2f"):
    t = f % x
    return "$%s$" % (t[1:] if float(t) == 0 else t)        # math text: a true minus sign in Computer Modern


def fig5():
    d = rd("paths_2018")
    fig = plt.figure(figsize=(6.5, 2.75))
    gs = fig.add_gridspec(1, 5, width_ratios=[2.5, 1.25, 0.42, 2.5, 1.25], wspace=0.32)
    S, L = list(range(11)), [15, 20, 30, 40, 60]
    title = {"avg": r"(a) Average protection, $\lambda_{\mathrm{avg},h}(R)$", "rel": r"(b) Relative treatment, $\lambda_{\mathrm{rel},h}(R)$"}
    for c0, side in ((0, "avg"), (3, "rel")):
        for j, hs in enumerate((S, L)):
            ax = fig.add_subplot(gs[0, c0 + j])
            for R, c, ls, mk, off, lab in ((0, BLUE, "-", "o", -0.12, "Without retaliation ($R=0$)"), (1, ORANGE, (0, (4, 1.6)), "s", 0.12, "With retaliation ($R=1$)")):
                z = d[d["stat"] == "lam_%s(%d)" % (side, R)].set_index("h").loc[hs]
                x = np.arange(len(hs)) + (off if j else 0)
                if j == 0:
                    ax.fill_between(x, z["lo90"], z["hi90"], color=c, alpha=0.13, lw=0)
                else:
                    ax.vlines(x, z["lo90"], z["hi90"], color=c, lw=1.0, alpha=0.75)
                ax.plot(x, z["est"], color=c, ls=ls, marker=mk, ms=2.6, lw=1.3, label=lab)
            style.zero_line(ax)
            ax.set_xticks(range(len(hs)))
            ax.set_xticklabels(hs, fontsize=7 if j else 8)
            ax.set_xlabel("horizon $h$ (days)" if j == 0 else "$h$ (own scale)", fontsize=8)
            ax.tick_params(axis="y", labelsize=7.5)
            if j == 0:
                ax.set_title(title[side], loc="left")
                if side == "avg":
                    ax.set_ylabel("% dollar appreciation per pp")
            else:
                ax.set_facecolor("#f7f7f7")
    fig.legend(*fig.axes[0].get_legend_handles_labels(), ncol=2, loc="lower center", bbox_to_anchor=(0.5, -0.17), fontsize=8)
    style.save(fig, "fig5_transmission.pdf")


def fig6():
    d = rd("tariffs_bloc").set_index("event")
    fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.2))
    lims = {"apr2": (0, 42), "apr9": (-18, 50), "may12": (-140, 22)}
    for ax, (k, name), let in zip(axs, EVENTS, "abc"):
        v = [d.loc[k, b] for b in "MCE"]
        lo, hi = lims[k]
        ax.bar(range(3), v, color=GREY, width=0.55)
        for i, x in enumerate(v):
            ax.text(i, x + 0.02 * (hi - lo) * (1 if x >= 0 else -1), mn(x, "%+.1f") if x else "0", ha="center", va="bottom" if x >= 0 else "top", fontsize=7.5)
        if k == "may12":
            ax.bar(1.47, GENEVA, width=0.28, facecolor="none", edgecolor=MUTED, hatch="////", lw=0.8)
            ax.text(1.72, GENEVA * 0.55, "China's tariff\non the US:\n$-115$", fontsize=7, va="center", color=INK)
        style.zero_line(ax)
        ax.axhline(d.loc[k, "mean"], color=INK, lw=0.8, ls=(0, (3, 2)))
        ax.set_ylim(lo, hi)
        ax.set_xlim(-0.5, 2.5)
        ax.set_xticks(range(3))
        ax.set_xticklabels(["Majors", "China", "EM/comm."], fontsize=7.5)
        ax.tick_params(axis="y", labelsize=7.5)
        ax.set_title("(%s) %s" % (let, name), loc="left")
    axs[0].set_ylabel("pp")
    fig.tight_layout(w_pad=1.0)
    style.save(fig, "fig6_tariffs2025.pdf")


SC = [("none", BLUE, "o", "No retaliation"), ("broad", ORANGE, "s", "Broad retaliation"), ("selective", AQUA, "^", "Selective retaliation")]
MEAS = [("eff", "(a) Effective dollar", (-5, 4)), ("ME", "(b) Majors $-$ EM/commodity", (-1.0, 1.75)),
        ("MC", "(c) Majors $-$ China", (-7.2, 5.4)), ("CE", "(d) China $-$ EM/commodity", (-5.4, 6.4))]


def fig7():
    """Observed labels left of the line, selective labels right of it; a selective label close to the observed or the
    zero line moves above or below its marker, whichever keeps it farther from both lines."""
    p = rd("predictions").set_index(["event", "scenario", "outcome"])
    q = rd("news_share").set_index("event")["q"]
    fig, axs = plt.subplots(2, 2, figsize=(6.5, 5.3))
    for ax, (m, title, (lo, hi)) in zip(axs.flat, MEAS):
        for e, (k, _) in enumerate(EVENTS):
            y = p.loc[(k, "none", m), "observed"]
            ax.plot([e - 0.15, e + 0.15], [y, y], color=INK, lw=1.8, zorder=3, label="Observed, financially adjusted" if e == 0 else None)
            ax.annotate(mn(y), (e - 0.15, y), (-2, 0), textcoords="offset points", ha="right", va="center", fontsize=6.5, color=INK)
            for j, (n, c, mk, lab) in enumerate(SC):
                z, u = p.loc[(k, n, m)], e + 0.1 * (j - 1)
                if z["se"] > 1e-9:
                    ax.vlines(u, z["lo90"], z["hi90"], color=c, lw=1.4, alpha=0.55)
                    assert lo <= z["lo90"] and z["hi90"] <= hi, (k, n, m)
                ax.plot(u, z["model"], marker=mk, color=c, ms=4, ls="", zorder=5, label=lab if e == 0 else None)
                if n == "selective":
                    dd = 0.045 * (hi - lo)
                    dy = max((0, dd, -dd), key=lambda v: (min(abs(z["model"] + v - y), abs(z["model"] + v)), v == 0))
                    ax.annotate(mn(z["model"]), (e + 0.15, z["model"]), (2, 7 * np.sign(dy)), textcoords="offset points", ha="left",
                                va="center", fontsize=6.5, color=DARK_AQUA)
        style.zero_line(ax)
        ax.set_ylim(lo, hi)
        ax.set_xlim(-0.58, 2.58)
        ax.set_xticks(range(3))
        ax.set_xticklabels(["%s\n($q=%.2f$)" % (nm, q[k]) for k, nm in EVENTS], fontsize=7.5)
        ax.tick_params(axis="y", labelsize=7.5)
        ax.set_title(title, loc="left")
    for ax in axs[:, 0]:
        ax.set_ylabel("% dollar appreciation")
    fig.tight_layout(h_pad=1.0, w_pad=1.2)
    fig.legend(*axs[0, 0].get_legend_handles_labels(), ncol=4, loc="lower center", bbox_to_anchor=(0.5, -0.045), fontsize=7.5)
    style.save(fig, "fig7_fx2025.pdf")


if __name__ == "__main__":
    fig5()
    fig6()
    fig7()
