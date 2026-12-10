"""Figures for the retaliation-intensity report (reads data/tariff_retint/{results,intermediate})."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import ri_common as R  # noqa: E402
import ri_results as RS  # noqa: E402

BLUE, ORANGE, GREY, RED, GREEN, PURPLE = "#1f5fbf", "#d9822b", "#6b6b6b", "#c23b3b", "#2e8b57", "#7b4fa0"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.titlelocation": "left"})
NOTE = 8.3
TICKS = [0, 1, 2, 3, 5, 10, 15, 20, 30, 40, 60]
X = np.log1p


def xaxis(ax):
    ax.set_xticks(X(np.array(TICKS, float)))
    ax.set_xticklabels([str(t) for t in TICKS])
    ax.set_xlim(-0.08, X(62.0))
    ax.set_xlabel("business days after the announcement (h), log(1+h) scale")
    ax.axvline(X(10.0), color=GREY, lw=0.6, ls=":")
    ax.axhline(0, color="black", lw=0.8)


def save(fig, name, note):
    fig.tight_layout()
    fig.text(0.01, -0.01, note, fontsize=NOTE, color=GREY, wrap=True, va="top")
    fig.savefig(os.path.join(R.FIGURES, name), dpi=170, bbox_inches="tight")
    plt.close(fig)


_P = {}


def P():
    if "p" not in _P:
        _P["p"] = pd.read_csv(R.p_res("paths.csv"))
    return _P["p"]


def path(model, src, side, stat):
    p = P()
    x = p[(p.model == model) & (p.src == src) & (p.side == side) & (p.stat == stat) & p.horizon.str.match(r"^h\d+$")].copy()
    x["h"] = x.horizon.str[1:].astype(int)
    return x.sort_values("h")


def slp_path(outcome, kind, coef, gamma=0.0, axis="log", pen="cv"):
    rep = pd.read_csv(R.p_int("rep_SLP_%s_%s_%s.csv" % (outcome, axis, pen)), index_col=0)
    lam = "lam_" + kind
    rows = []
    for h in R.HS:
        fn = (lambda r, h=h: r[RS.col("M3", kind, h, lam)] + gamma * r[RS.col("M3", kind, h, "del_" + kind)]) if coef == "lam" \
            else (lambda r, h=h: r[RS.col("M3", kind, h, "del_" + kind)])
        rows.append(dict(h=h, **RS.jk(rep, fn)))
    return pd.DataFrame(rows)


def band(ax, x, color, label, ls="-", marker="o", ms=2.6, alpha=0.14, fill=True, lw=1.6, sparse=True):
    xx = x[x.h.isin(R.SHOW)] if sparse else x
    if fill:
        ax.fill_between(X(x.h.values.astype(float)), x.lo90, x.hi90, color=color, alpha=alpha, lw=0)
    ax.plot(X(xx.h.values.astype(float)), xx.est, color=color, lw=lw, ls=ls, marker=marker, ms=ms, label=label)


def line(ax, x, color, label, ls="-", lw=2.0, ci=False):
    ax.plot(X(x.h.values.astype(float)), x.est, color=color, lw=lw, ls=ls, label=label)
    if ci:
        ax.plot(X(x.h.values.astype(float)), x.lo90, color=color, lw=0.8, ls=":")
        ax.plot(X(x.h.values.astype(float)), x.hi90, color=color, lw=0.8, ls=":")


def fig1():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    for ax, side, ttl in ((axes[0], "avg", "a. Average protection without retaliation, λ_avg = λ_avg(γ=0)"),
                          (axes[1], "rel", "b. Relative treatment without retaliation, λ_rel = λ_rel(γ=0)")):
        band(ax, path("M3", "original (common sample)", side, "lam"), BLUE, "original outcome: LP, 90% CI")
        band(ax, path("M3", "adjusted", side, "lam"), GREEN, "financially adjusted: LP, 90% CI", alpha=0.10, marker="s")
        line(ax, slp_path("orig", side, "lam"), BLUE, "original: smooth LP (CV)", ls="--")
        line(ax, slp_path("adj", side, "lam"), GREEN, "adjusted: smooth LP (CV)", ls="--")
        ax.set_title(ttl, fontsize=9.6)
        xaxis(ax)
        ax.set_ylabel("% USD appreciation per 1pp")
    axes[0].legend(frameon=False, fontsize=7.8, loc="upper left")
    save(fig, "fig1_gamma0.png", "M3 (continuous γ): aggregate regression with VIX, 10y spread and 4 own lags; relative regression with date and "
         "currency FE and own lags. Unrestricted LP estimated at every h = 0..60 (markers at displayed horizons); bands 90% event "
         "jackknife (49 events, t(48)). Adjusted = outcome minus the fitted financial component (previous report's loadings); "
         "an accounting object, not a structural effect. Dotted vertical line: h = 10, the previous reports' horizon.")


def fig2():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    cols = {0.0: BLUE, 0.5: ORANGE, 1.0: RED, 3.2: PURPLE}
    for ax, side in zip(axes, ("avg", "rel")):
        for g, c in cols.items():
            st = "lam" if g == 0 else "lam(g=%g)" % g
            x = path("M3", "sep", side, st)
            lab = {0.0: "γ = 0 (no retaliation)", 0.5: "γ = 0.5 (partial; sparse support)", 1.0: "γ = 1 (matching; sparse support)",
                   3.2: "γ = 3.2 (observed: China 2018 rounds)"}[g]
            band(ax, x, c, lab, fill=g in (0.0, 1.0), alpha=0.10, marker="o" if g in (0.0, 1.0) else "")
        ax.set_title("a. Aggregate: λ_avg(γ) = λ_avg + γ δ_avg" if side == "avg" else "b. Relative: λ_rel(γ) = λ_rel + γ δ_rel")
        xaxis(ax)
        ax.set_ylabel("% USD appreciation per 1pp")
    axes[0].legend(frameon=False, fontsize=7.8, loc="upper left")
    save(fig, "fig2_lambda_gamma.png", "M3, unrestricted. Bands (90% event jackknife) for γ = 0 and γ = 1 only. Observed γ > 0 support: 0.10-1.31 "
         "(11 events) and 3.19-3.55 (5 China events, γ in effective-rate units: China imports ~3x less from the U.S. than it exports, so "
         "dollar-for-dollar matching is γ ≈ 3.2). No event lies in (1.31, 3.19); no plotted γ exceeds the observed maximum 3.55.")


def fig3():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    for ax, side in zip(axes, ("avg", "rel")):
        band(ax, path("M3", "joint", side, "del"), BLUE, "unrestricted δ (M3 joint panel), 90% CI")
        band(ax, path("M3", "joint", side, "del_theory"), RED, "theory-implied δ(λ̂) from the M3 λ's, 90% CI", alpha=0.10, marker="s")
        band(ax, path("M4", "joint", side, "del"), GREY, "theory-restricted estimate (M4)", fill=False, ls="--", marker="")
        ax.set_title("a. δ_avg: effect of γ on average protection" if side == "avg" else "b. δ_rel: effect of γ on relative treatment")
        xaxis(ax)
        ax.set_ylabel("% USD appreciation per 1pp τ × γ")
    axes[0].legend(frameon=False, fontsize=7.8, loc="lower left")
    save(fig, "fig3_deltas.png", "Theory (N−1 = 14): δ_avg = −14 λ_rel + (λ_rel − λ_avg)/14, δ_rel = (λ_rel − λ_avg)/14. The theory-implied bands are "
         "computed on every jackknife replicate from the estimated λ's, so they reflect the uncertainty of all coefficients. "
         "M4 estimates λ_avg, λ_rel with both restrictions imposed (joint panel).")


def lam_gamma_grid(rep, m, kind, hs, grid, theory=False, n1=R.N1):
    out = []
    for g in grid:
        if theory:
            def fn(r, g=g):
                la = np.mean([r[RS.col(m, "joint", h, "lam_avg")] for h in hs])
                lr = np.mean([r[RS.col(m, "joint", h, "lam_rel")] for h in hs])
                da, dr = R.theory_delta(la, lr, n1)
                return la + g * da if kind == "avg" else lr + g * dr
        else:
            fn = RS.rng_fn(m, kind, "lam_" + kind, hs, g, "del_" + kind) if g else RS.rng_fn(m, kind, "lam_" + kind, hs)
        out.append(dict(gamma=g, **RS.jk(rep, fn)))
    return pd.DataFrame(out)


def fig4():
    rep = RS.load("main")
    ev = pd.read_csv(R.p_int("gamma_narr.csv"))
    gobs = ev.loc[ev.gamma > 0, "gamma"].values
    grid = np.linspace(0, 3.6, 37)
    sel = [("impact", "impact"), ("1-5", "h 1-5"), ("6-10", "h 6-10"), ("11-20", "h 11-20"), ("41-60", "h 41-60")]
    fig, axes = plt.subplots(2, len(sel), figsize=(14, 6.2), sharex=True)
    for j, (k, lab) in enumerate(sel):
        hs = R.RANGES[k]
        for i, side in enumerate(("avg", "rel")):
            ax = axes[i, j]
            u = lam_gamma_grid(rep, "M3", side, hs, grid)
            t = lam_gamma_grid(rep, "M4", side, hs, grid, theory=True)
            ax.fill_between(u.gamma, u.lo90, u.hi90, color=BLUE, alpha=0.14, lw=0)
            ax.plot(u.gamma, u.est, color=BLUE, lw=1.8, label="unrestricted (M3)")
            ax.plot(t.gamma, t.est, color=RED, lw=1.6, ls="--", label="theory-restricted (M4)")
            ax.plot(t.gamma, t.lo90, color=RED, lw=0.6, ls=":")
            ax.plot(t.gamma, t.hi90, color=RED, lw=0.6, ls=":")
            ax.axvspan(1.31, 3.19, color=GREY, alpha=0.08, lw=0)
            ax.plot(gobs, np.full_like(gobs, ax.get_ylim()[0]), "|", color="black", ms=9)
            ax.axhline(0, color="black", lw=0.7)
            ax.set_title("%s, %s" % ("λ_avg(γ)" if side == "avg" else "λ_rel(γ)", lab), fontsize=9.5)
            if i == 1:
                ax.set_xlabel("γ (effective-rate units)")
    axes[0, 0].legend(frameon=False, fontsize=7.5, loc="best")
    save(fig, "fig4_lambda_vs_gamma.png", "Horizon averages of λ(γ) = λ + γδ against γ; 90% event-jackknife bands (dotted for M4). Ticks on the lower "
         "edge: observed γ of the 16 U.S. events with matched retaliation (20 events have γ = 0). Shaded: (1.31, 3.19), where no event "
         "is observed; values there are interpolations of the linear specification.")


def fig5():
    im = pd.read_csv(R.p_res("implied_single_partner.csv"))
    rngs = ["1-5", "6-10", "11-20", "21-40", "41-60"]
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.4), sharey=False)
    cols = {0.0: BLUE, 0.5: ORANGE, 1.0: RED}
    for ax, resp, ttl in zip(axes, ("target", "bystander", "effective"),
                             ("a. USD vs the targeted currency (a × 10)", "b. USD vs each bystander (b × 10)", "c. Effective USD (n × 10)")):
        for gi, (g, c) in enumerate(cols.items()):
            u = im[(im.model == "M3") & (im.weights == "equal") & (im.response == resp) & (im.gamma == g) & im.horizon.isin(rngs)].set_index("horizon").loc[rngs]
            t = im[(im.model == "M4") & (im.weights == "equal") & (im.response == resp) & (im.gamma == g) & im.horizon.isin(rngs)].set_index("horizon").loc[rngs]
            xx = np.arange(len(rngs)) + (gi - 1) * 0.26
            ax.bar(xx, u.est, width=0.24, color=c, alpha=0.75, label="γ = %g, unrestricted (M3)" % g)
            ax.errorbar(xx, u.est, yerr=[u.est - u.lo90, u.hi90 - u.est], fmt="none", ecolor="black", lw=0.8, capsize=2)
            ax.plot(xx, t.est, "D", color="black", mfc="white", ms=5, label="theory-restricted (M4)" if gi == 0 else None)
        ax.axhline(0, color="black", lw=0.8)
        ax.set_xticks(np.arange(len(rngs)))
        ax.set_xticklabels(["h " + r for r in rngs])
        ax.set_title(ttl)
        ax.set_ylabel("% USD appreciation (10pp tariff on one partner)")
    axes[0].legend(frameon=False, fontsize=7.5, loc="upper left")
    save(fig, "fig5_implied.png", "10pp tariff on one of 14 equally weighted partners, retaliation s = γ τ by that partner only: target a = (λ_avg(γ) + 13 λ_rel(γ))/14, "
         "bystander b = (λ_avg(γ) − λ_rel(γ))/14, effective n = λ_avg(γ)/14, each × 10. Bars: unrestricted M3 with 90% event-jackknife "
         "intervals. Diamonds: M4. Under the theory the target response is exactly zero at γ = 1 for any λ's (a property imposed by "
         "the restriction, not an estimate).")


def fig_gamma():
    ev = pd.read_csv(R.p_int("gamma_narr.csv"))
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.0))
    ax = axes[0]
    e = ev[ev.gamma.notna()]
    c = np.where(e.direction != "escalation", ORANGE, np.where(e.small_denominator, GREY, BLUE))
    ax.scatter(e.tau_bar, e.gamma, c=c, s=28, zorder=3)
    for _, r in e[e.gamma > 0].iterrows():
        ax.annotate(r.date[2:], (r.tau_bar, r.gamma), fontsize=6.5, xytext=(3, 2), textcoords="offset points", color=GREY)
    ax.set_xlabel("τ̄ (pp, equal-weight average effective tariff shock)")
    ax.set_ylabel("γ = s̄_matched / τ̄")
    ax.set_title("a. γ against tariff size (blue: escalation; orange: de-escalation; grey: small τ̄)")
    ax.axhline(1, color=GREY, lw=0.7, ls=":")
    ax = axes[1]
    bins = np.r_[-0.05, 0.05, 0.5, 0.9, 1.1, 1.5, 3.0, 3.7]
    ax.hist(e.gamma, bins=bins, color=BLUE, alpha=0.75, label="unweighted (events)")
    ax.set_xlabel("γ")
    ax.set_ylabel("number of U.S. events")
    ax.set_title("b. Distribution of γ (36 defined events)")
    save(fig, "fig6_gamma.png", "γ in effective-rate units (s in pp of partner imports from the U.S.; τ in pp of U.S. imports from the partner). Narrative "
         "matching, closest preceding U.S. announcement, each foreign action attributed once. 2018-08-10 (τ̄ = 0) undefined.")


def fig_slp():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    for ax, side in zip(axes, ("avg", "rel")):
        band(ax, path("M3", "original (common sample)", side, "del"), GREY, "unrestricted LP, 90% CI", alpha=0.12)
        for pen, c, ls in (("x0.1", ORANGE, ":"), ("cv", BLUE, "-"), ("x10", RED, "--")):
            line(ax, slp_path("orig", side, "del", pen=pen), c, "smooth LP, penalty %s" % ("CV" if pen == "cv" else pen + " CV"), ls=ls, ci=pen == "cv")
        line(ax, slp_path("orig", side, "del", axis="h"), GREEN, "smooth LP, h-axis penalty (CV)", ls="-.", lw=1.3)
        ax.set_title("a. δ_avg: smooth LP penalty sensitivity" if side == "avg" else "b. δ_rel: smooth LP penalty sensitivity")
        xaxis(ax)
    axes[0].legend(frameon=False, fontsize=7.5, loc="lower left")
    save(fig, "fig7_slp.png", "Smooth LP: cubic B-splines in log(1+h) with a knot at every horizon and an integrated squared second-derivative penalty; "
         "penalty chosen by leave-one-event-out CV; 0.1× and 10× the CV penalty shown. Dotted: 90% event-jackknife band of the CV smooth LP "
         "(penalty fixed, so the band understates uncertainty about the smoothing choice).")


def fig_rob():
    rb = pd.read_csv(R.p_res("robustness.csv"))
    sets = ["main", "noforeign", "narr_early", "narr_weak", "panel", "value", "mx", "news", "nolarge", "single", "escal", "trade",
            "major7", "future", "adj"]
    lab = {"main": "baseline (narrative)", "noforeign": "drop foreign-only dates", "narr_early": "earliest U.S. event", "narr_weak": "+ weak links",
           "panel": "database link rule", "value": "γ in revenue (value) units", "mx": "+ Mexico retaliation", "news": "news only",
           "nolarge": "drop γ>3, small τ̄", "single": "single-target events", "escal": "escalations only", "trade": "trade weights",
           "major7": "7 major currencies", "future": "+ later U.S. tariffs", "adj": "financially adjusted"}
    fig, axes = plt.subplots(1, 4, figsize=(14, 5.4), sharey=True)
    for ax, (coef, hr) in zip(axes, (("del_avg", "6-10"), ("del_avg", "11-20"), ("del_rel", "6-10"), ("del_rel", "11-20"))):
        x = rb[(rb.model == "M3") & (rb.coef == coef) & (rb.horizon == hr)].set_index("set").reindex(sets)
        y = np.arange(len(sets))[::-1]
        ax.errorbar(x.est, y, xerr=[x.est - x.lo90, x.hi90 - x.est], fmt="o", color=BLUE, ms=4, lw=1, capsize=2)
        ax.axvline(0, color="black", lw=0.8)
        ax.set_title("%s, h %s" % ("δ_avg" if coef == "del_avg" else "δ_rel", hr))
        ax.set_yticks(y)
        ax.set_yticklabels([lab[s] for s in sets], fontsize=8)
    save(fig, "fig8_robustness.png", "M3 interaction coefficients (horizon averages) with 90% event-jackknife intervals. γ-scale differs for the value "
         "convention (revenue ratio, ≈1 for China); the 7-major panel and trade weights change the meaning of τ̄ and τ̃ (compare Table A2 for "
         "the common single-partner experiment).")


def main():
    for f in (fig1, fig2, fig3, fig4, fig5, fig_gamma, fig_slp, fig_rob):
        f()
        print("figure", f.__name__, flush=True)


if __name__ == "__main__":
    main()
