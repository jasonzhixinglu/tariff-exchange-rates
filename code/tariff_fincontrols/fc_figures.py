"""Figures for the financial-controls report (reads results/stats_all.csv, finresp_stats.csv)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

import fc_common as C  # noqa: E402

BLUE, ORANGE, GREY, RED, GREEN, PURPLE = "#1f5fbf", "#d9822b", "#6b6b6b", "#c23b3b", "#2e8b57", "#7b4fa0"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.titlelocation": "left"})
NOTE = 8.3


def path(st, spec, stat, sk="Q"):
    x = st[(st.spec == spec) & (st.sk == sk) & (st.stat == stat) & st.h.between(0, 10)]
    return x.sort_values("h")


def band(ax, x, color, label, ls="-", marker="o", alpha=0.14, fill=True, lw=2):
    if fill:
        ax.fill_between(x.h, x.lo90, x.hi90, color=color, alpha=alpha, lw=0)
    ax.plot(x.h, x.est, color=color, lw=lw, ls=ls, marker=marker, ms=3.2, label=label)


def finish(ax, ylabel=None):
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(range(0, 11))
    ax.set_xlabel("business days after the announcement (h)")
    if ylabel:
        ax.set_ylabel(ylabel)


def save(fig, name, note):
    fig.text(0.01, -0.015, note, fontsize=NOTE, color=GREY, wrap=True)
    fig.tight_layout()
    fig.savefig(os.path.join(C.FIGURES, name), dpi=170, bbox_inches="tight")
    plt.close(fig)


def fig_irfs(st):
    fig, axes = plt.subplots(2, 2, figsize=(11, 7.4))
    panels = (("lam_avg", "a. Average protection, λ_avg (per 1pp τ̄)"), ("lam_rel", "b. Relative treatment, λ_rel (per 1pp τ̃)"),
              ("kap_avg", "c. Retaliation, κ_avg (per 1pp s̄)"), ("kap_rel", "d. Retaliation, κ_rel (per 1pp s̃)"))
    for ax, (stat, ttl) in zip(axes.ravel(), panels):
        band(ax, path(st, "A", stat), BLUE, "A: existing baseline")
        band(ax, path(st, "B5", stat), GREY, "B5: + predetermined yields, VIX, equities", ls="--", marker="", fill=False, lw=1.4)
        band(ax, path(st, "C5", stat), ORANGE, "C5: + contemporaneous yields, VIX, equities", marker="s", fill=False, lw=1.6)
        band(ax, path(st, "D", stat), GREEN, "D: financially adjusted outcome")
        ax.set_title(ttl)
        finish(ax, "% USD appreciation" if stat in ("lam_avg", "kap_avg") else None)
    axes[0, 0].legend(frameon=False, fontsize=8, loc="upper left")
    save(fig, "fig1_irfs.png", "Bands: 90% event-jackknife intervals (49 events, t(48)) for A and D; D adds the bootstrap variance of "
         "the financial loadings. C5 controls are contemporaneous and may absorb transmission channels (see Section 3). "
         "2018-20, corrected database, equal weights, quantitative retaliation on its own announcement day.")


def fig_finresp(fr):
    vars_ = (("us2", "a. U.S. 2-year yield", "bp"), ("dbar2", "b. 2y differential, U.S. minus partner avg.", "bp"),
             ("us10", "c. U.S. 10-year yield", "bp"), ("dbar10", "d. 10y differential, U.S. minus partner avg.", "bp"),
             ("vix", "e. VIX", "index points"), ("spx", "f. S&P 500", "% (100 log)"))
    fig, axes = plt.subplots(3, 2, figsize=(11, 10))
    for ax, (v, ttl, unit) in zip(axes.ravel(), vars_):
        for coef, col, lab in (("lam_avg", BLUE, "U.S. tariff, per 1pp τ̄"), ("kap_avg", RED, "foreign retaliation, per 1pp s̄")):
            x = fr[(fr.block == "common") & (fr["var"] == v) & (fr.sk == "Q") & (fr.coef == coef) & fr.h.between(0, 10)].sort_values("h")
            band(ax, x, col, lab)
        ax.set_title(ttl)
        finish(ax, unit)
    axes[0, 0].legend(frameon=False, fontsize=8, loc="lower left")
    save(fig, "fig2_finresp.png", "Aggregate local projections of each financial variable (closes; change from t-1 to t+h) on τ̄ and s̄ with the "
         "controls of specification A (own lags, VIX_{t-1}, U.S.-euro-area 10y spread_{t-1}). Partner average over the yield-covered partners CNY, EUR, CAD, JPY, GBP, CHF, AUD. "
         "Bands: 90% event-jackknife intervals.")


def fig_decomp(st):
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 4.0))
    for ax, (stat, ttl) in zip(axes, (("lam_avg", "a. Average protection, λ_avg"), ("kap_avg", "b. Retaliation, κ_avg"),
                                      ("lam_rel", "c. Relative treatment, λ_rel"))):
        a = path(st, "A", stat)
        ax.plot(a.h, a.est, color="black", lw=2, marker="o", ms=3.2, label="original (A)")
        band(ax, path(st, "Dfin", stat), ORANGE, "normal financial comovement")
        band(ax, path(st, "D", stat), GREEN, "financially adjusted")
        ax.set_title(ttl)
        finish(ax)
    axes[0].set_ylabel("% USD appreciation per 1pp")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left")
    save(fig, "fig3_decomp.png", "The original IRF (black) equals the sum of the two components exactly (identical regressors and sample). "
         "Financial component: currency-specific loadings on yield differentials, VIX and the S&P 500 (same day and previous day), "
         "estimated on 2014-21 trading days outside the tariff-event windows. Bands: 90%, jackknife + loading bootstrap.")


def fig_slp(st):
    fig, axes = plt.subplots(2, 2, figsize=(11, 7.4))
    panels = (("A", "SLP_orig_r3", "lam_avg", "a. λ_avg, original"), ("D", "SLP_adj_r3", "lam_avg", "b. λ_avg, financially adjusted"),
              ("A", "SLP_orig_r3", "kap_avg", "c. κ_avg, original"), ("A", "SLP_orig_r3", "lam_rel", "d. λ_rel, original"))
    for ax, (lp, sl, stat, ttl) in zip(axes.ravel(), panels):
        x = path(st, lp, stat)
        ax.errorbar(x.h, x.est, yerr=[x.est - x.lo90, x.hi90 - x.est], fmt="o", color=BLUE, ms=3.5, lw=1, capsize=2,
                    label="unrestricted LP")
        band(ax, path(st, sl, stat), ORANGE, "smooth LP (CV-chosen penalty)", marker="")
        ax.set_title(ttl)
        finish(ax)
    axes[0, 0].legend(frameon=False, fontsize=8, loc="upper left")
    save(fig, "fig4_slp.png", "Smooth LP: cubic B-splines with a knot at every horizon and a third-difference penalty (shrinks towards a "
         "quadratic in h; no sign or shape restriction), penalty chosen by leave-one-event-out cross-validation. 90% event-jackknife "
         "intervals holding the penalty fixed. Smoothing reduces variance at the cost of possible bias.")


def fig_implied(st):
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 4.0), sharey=True)
    for ax, (nm, ttl) in zip(axes, (("target", "a. vs the tariffed partner"), ("bystander", "b. vs each untariffed bystander"),
                                    ("neer", "c. nominal effective (equal weights)"))):
        band(ax, path(st, "A", "tariff10_" + nm), BLUE, "A: existing baseline")
        band(ax, path(st, "C5", "tariff10_" + nm), ORANGE, "C5: contemporaneous controls", marker="s", fill=False, lw=1.5)
        band(ax, path(st, "D", "tariff10_" + nm), GREEN, "D: financially adjusted")
        ax.set_title(ttl)
        finish(ax)
    axes[0].set_ylabel("% USD appreciation, 10pp tariff on one partner")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left")
    save(fig, "fig5_implied.png", "Implied responses to a 10pp tariff on one of the 14 equally weighted partners, no retaliation: target = "
         "λ_avg τ̄ + λ_rel τ̃_k, bystander = λ_avg τ̄ - λ_rel τ̄, effective = λ_avg τ̄ with τ̄ = 10/14. 90% intervals for A and D.")


def fig_policy(pol, sub):
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    ax = axes[0]
    ax.plot(sub.h, sub.share_with_other, color=BLUE, marker="o", ms=3.5, lw=2)
    ax.set_ylim(0, 1)
    ax.set_title("a. Share of events followed by another event within h days")
    ax.set_xticks(range(1, 11))
    ax.set_xlabel("h (business days)")
    ax = axes[1]
    for nm, coef, col, lab in (("fut_tau_bar", "on_tau_bar", BLUE, "future τ̄ after 1pp τ̄"), ("fut_s_bar", "on_tau_bar", RED, "future s̄ after 1pp τ̄"),
                               ("fut_s_bar", "on_s_bar", PURPLE, "future s̄ after 1pp s̄"), ("fut_tau_bar", "on_s_bar", GREEN, "future τ̄ after 1pp s̄")):
        x = pol[(pol.outcome == nm) & (pol.coef == coef)].sort_values("h")
        band(ax, x, col, lab, alpha=0.08)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(range(1, 11))
    ax.set_xlabel("h (business days)")
    ax.set_title("b. Cumulative subsequent shocks, sum over t+1..t+h")
    ax.set_ylabel("pp")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    save(fig, "fig6_subsequent.png", "Panel b: local projections of the cumulative subsequent shocks on today's τ̄ and s̄ with the controls of A; "
         "90% event-jackknife intervals.")


def main():
    st = pd.read_csv(C.p_res("stats_all.csv"))
    fig_irfs(st)
    fig_decomp(st)
    fig_slp(st)
    fig_implied(st)
    fr = pd.read_csv(C.p_res("finresp_stats.csv"))
    fig_finresp(fr)
    fig_policy(pd.read_csv(C.p_res("sub_policy_irf.csv")), pd.read_csv(C.p_res("sub_summary.csv")))


if __name__ == "__main__":
    main()
