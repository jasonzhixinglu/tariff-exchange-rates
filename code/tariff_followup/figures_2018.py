"""Figures for 2018-20 (reads results/est2018_stats.csv)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

import fu_common as F  # noqa: E402

BLUE, ORANGE, GREY, RED, GREEN = "#1f5fbf", "#d9822b", "#6b6b6b", "#c23b3b", "#2e8b57"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left"})


def _path(s, stat, variant="baseline", source="sep", group=None):
    x = s[(s.variant == variant) & (s.source == source) & (s.stat == stat) & s.h.between(0, 10)]
    if group:
        x = x[x.group == group]
    return x.sort_values("h")


def band(ax, x, color, label, ls="-"):
    ax.fill_between(x.h, x.lo90, x.hi90, color=color, alpha=0.15, lw=0)
    ax.plot(x.h, x.est, color=color, lw=2, ls=ls, marker="o", ms=3.5, label=label)


def fig_paths(s):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.0), sharey=True)
    for ax, stat, ttl, col in ((axes[0], "lam_avg", "a. Average protection, λ_avg (NEER regression)", BLUE),
                               (axes[1], "lam_rel", "b. Relative treatment, λ_rel (date fixed effects)", ORANGE)):
        band(ax, _path(s, stat, group="coef"), col, "baseline: own-date quantitative retaliation")
        b = s[(s.variant == "baseline") & (s.group == "binary") & (s.stat == stat + "(R=0)") & s.h.between(0, 10)]
        ax.plot(b.h, b.est, color=GREY, lw=1.3, ls="--", label="binary-R model, unretaliated events (R = 0)")
        ax.axhline(0, color="black", lw=0.8)
        ax.set_title(ttl)
        ax.set_xlabel("business days after the announcement (h)")
        ax.set_xticks(range(0, 11))
    axes[0].set_ylabel("% USD appreciation per 1pp tariff")
    axes[0].legend(frameon=False, fontsize=8.5, loc="lower left")
    fig.text(0.01, -0.02, "Bands: 90% event-jackknife confidence intervals (49 events, t with 48 df). Corrected database, "
             "equal weights, 2018-20.", fontsize=8.5, color=GREY)
    fig.tight_layout()
    fig.savefig(os.path.join(F.FIGURES, "fig1_2018_paths.png"), dpi=170, bbox_inches="tight")
    plt.close(fig)


def fig_implied(s):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.0))
    ax = axes[0]
    for nm, col, lab in (("target", RED, "vs the tariffed partner"), ("bystander", GREEN, "vs each untariffed bystander"),
                         ("neer", BLUE, "nominal effective (equal weights)")):
        band(ax, _path(s, "tariff10_" + nm, group="implied_tariff"), col, lab)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_title("a. USD response to a 10pp tariff on one partner")
    ax.set_ylabel("% USD appreciation")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax = axes[1]
    for nm, col, lab in (("retaliator", RED, "vs the retaliating partner"), ("neer", BLUE, "nominal effective")):
        band(ax, _path(s, "retal10_" + nm, group="implied_retal"), col, lab + ": estimated")
        x = _path(s, "retal10_theory_" + nm, group="implied_retal_theory")
        ax.plot(x.h, x.est, color=col, lw=1.4, ls=":", label=lab + ": implied by theory + λ estimates")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_title("b. USD response to 10pp retaliation by one partner")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    for a in axes:
        a.set_xlabel("business days after the announcement (h)")
        a.set_xticks(range(0, 11))
    fig.text(0.01, -0.02, "Bands: 90% event-jackknife intervals. Implied responses combine λ_avg, λ_rel (and "
             "κ_avg, κ_rel) with N-1 = 14 equally weighted partners. 2018-20, corrected database.",
             fontsize=8.5, color=GREY)
    fig.tight_layout()
    fig.savefig(os.path.join(F.FIGURES, "fig2_2018_implied.png"), dpi=170, bbox_inches="tight")
    plt.close(fig)


def main():
    s = pd.read_csv(os.path.join(F.RESULTS, "est2018_stats.csv"))
    fig_paths(s)
    fig_implied(s)


if __name__ == "__main__":
    main()
