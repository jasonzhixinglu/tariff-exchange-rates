"""Figures for the consolidated report (reads data/tariff_consolidated/results). 90% bands: event jackknife plus the
variance of the estimated financial loadings."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.dates as mdates  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import cs_common as C  # noqa: E402

BLUE, ORANGE, GREY, RED, GREEN, PURPLE = "#1f5fbf", "#d9822b", "#6b6b6b", "#c23b3b", "#2e8b57", "#7b4fa0"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
NOTE = 8.3
POS = {h: i for i, h in enumerate(C.SHOW)}       # sparse long end: equally spaced display positions


def save(fig, name, note):
    if not fig.legends:
        fig.tight_layout()
    fig.text(0.01, -0.01, note, fontsize=NOTE, color=GREY, wrap=True, va="top")
    fig.savefig(C.p_fig(name), dpi=170, bbox_inches="tight")
    plt.close(fig)


def xaxis(ax):
    ax.set_xticks(list(POS.values()))
    ax.set_xticklabels([str(h) for h in C.SHOW])
    ax.set_xlim(-0.4, len(C.SHOW) - 0.6)
    ax.axvline(10.5, color=GREY, lw=0.8, ls=":")
    ax.text(10.55, 1.0, " sparse grid ->", transform=ax.get_xaxis_transform(), fontsize=7.5, color=GREY, va="top")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlabel("business days after the announcement (h)")


def path(df, stat, extra=None):
    x = df[(df["stat"] == stat) & df["horizon"].str.match(r"^h\d+$")].copy()
    if extra:
        for k, v in extra.items():
            x = x[x[k] == v]
    x["h"] = x["horizon"].str[1:].astype(int)
    x = x[x["h"].isin(C.SHOW)].sort_values("h")
    x["x"] = x["h"].map(POS)
    return x


def band(ax, x, color, label, ls="-", fill=True, off=0.0, marker="o"):
    if fill:
        ax.fill_between(x["x"] + off, x["lo90"], x["hi90"], color=color, alpha=0.16, lw=0)
    else:
        ax.vlines(x["x"] + off, x["lo90"], x["hi90"], color=color, lw=1.1, alpha=0.8)
    ax.plot(x["x"] + off, x["est"], color=color, lw=2, ls=ls, marker=marker, ms=4, label=label)


OUT = ("Outcome: financially adjusted e_{t+h}-e_{t-1}, e = 100 log(foreign currency per USD), i.e. net of normal comovement with yields, "
       "VIX and equities. 90% intervals: delete-one-event jackknife plus estimated loadings. ")


# ----------------------------------------------------------------------------- Figure 1
def fig1():
    p = pd.read_csv(C.p_res("finadj.csv"))
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.1))
    for ax, side, ttl in ((axs[0], "avg", "A. Average protection, λavg,h"), (axs[1], "rel", "B. Relative treatment, λrel,h")):
        band(ax, path(p, "M1 lam_%s" % side, {"outcome": "adjusted", "dating": "calendar"}), BLUE, "dated by announcement day (baseline)")
        band(ax, path(p, "M1 lam_%s" % side, {"outcome": "adjusted", "dating": "fixing"}), ORANGE, "dated at the first noon fixing after the news", ls="--", fill=False, off=0.18, marker="s")
        ax.set_title(ttl)
        ax.set_ylabel("% USD appreciation per pp of tariff")
        xaxis(ax)
    axs[0].legend(frameon=False, fontsize=8.5, loc="lower left")
    save(fig, "fig1_channels.png",
         "U.S. tariff announcements 2018-20, no retaliation interaction (M1): 37 resolved event days, 14 currencies, equal weights. " + OUT +
         "Two ways of dating the news: 21 announcements came after the noon fixing of their calendar day, so for them h = 0 of the blue "
         "line ends before the news. Horizons beyond 10 are on a sparse grid.")


# ----------------------------------------------------------------------------- Figure 2 and S1
def fig2():
    p = pd.read_csv(C.p_res("paths.csv"))
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.1))
    for ax, side, ttl in ((axs[0], "avg", "A. Average protection"), (axs[1], "rel", "B. Relative treatment")):
        band(ax, path(p, "M2 lam_%s(0)" % side), BLUE, "unretaliated, λ(0)")
        band(ax, path(p, "M2 lam_%s(1)" % side), RED, "retaliated, λ(1) = λ + δ", ls="--", marker="s")
        ax.set_title(ttl)
        ax.set_ylabel("% USD appreciation per pp of tariff")
        xaxis(ax)
    axs[0].legend(frameon=False, fontsize=8.5, loc="lower left")
    save(fig, "fig2_retaliation.png",
         "Binary interaction model (M2), 2018-20, dated by announcement day. R = BoE original classification: 15 retaliated and 22 "
         "unretaliated resolved event days. " + OUT + "Panel A shows slopes per pp; the retaliated-day intercept d_R is not shown. "
         "The indicator describes the retaliation environment; it does not identify a causal effect.")

    fig, axs = plt.subplots(1, 2, figsize=(11, 3.7))
    for ax, side, ttl in ((axs[0], "avg", "A. δavg,h = λavg(1) − λavg(0)"), (axs[1], "rel", "B. δrel,h = λrel(1) − λrel(0)")):
        band(ax, path(p, "M2 del_%s" % side), PURPLE, "difference")
        ax.set_title(ttl)
        ax.set_ylabel("difference, % per pp")
        xaxis(ax)
    save(fig, "figS1_differences.png", "Differences between retaliated and unretaliated response paths (M2, dated by announcement day). " + OUT)


# ----------------------------------------------------------------------------- Figure 3: timing
def fig3():
    p = pd.read_csv(C.p_res("tm_paths.csv"))
    p = p[p["set"] == "fix"]
    g = pd.read_csv(C.p_res("tm_gap.csv"))
    g = g[(g["set"] == "fix") & (g["tau"] == "typical") & g["horizon"].str.match(r"^h\d+$")].copy()
    g["h"] = g["horizon"].str[1:].astype(int)
    lg = pd.read_csv(C.p_res("tm_lags.csv"))
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.3))

    def ln(ax, x, c, lab, ls="-"):
        ax.fill_between(x["h"], x["lo90"], x["hi90"], color=c, alpha=0.15, lw=0)
        ax.plot(x["h"], x["est"], color=c, lw=2, ls=ls, marker="o", ms=3, label=lab)
    ln(axs[0], p[p["stat"] == "M2 lam_avg(0)"], BLUE, "unretaliated")
    ln(axs[0], p[p["stat"] == "M2 lam_avg(1)"], RED, "retaliated", "--")
    ln(axs[1], p[p["stat"] == "M2 del_avg"], PURPLE, "difference")
    ln(axs[2], g, GREEN, "gap")
    tv = g["tau_value"].iloc[0]
    for ax, t, yl in ((axs[0], "A. Response per pp of average tariff", "% per pp"), (axs[1], "B. Difference in slopes, δavg,h", "% per pp"),
                      (axs[2], "C. Gap for a typical announcement (%.2f pp)" % tv, "%, retaliated minus unretaliated")):
        ax.axvspan(-0.5, 5.5, color="#f1ece0", lw=0, zorder=0)
        ax.axhline(0, color="black", lw=0.8)
        ax.set_xlim(-0.5, 20.4)
        ax.set_xticks([0, 5, 10, 15, 20])
        ax.set_title(t)
        ax.set_ylabel(yl)
        ax.set_xlabel("fixings after the announcement (0 = first after the news)")
    axs[0].legend(frameon=False, fontsize=8.5, loc="lower left")
    ax = axs[1]
    lo, hi = ax.get_ylim()
    sp = hi - lo
    ax.set_ylim(lo - 0.2 * sp, hi)
    for lag, n in lg[lg["response_to_event"] == "yes"]["lag_fixings"].value_counts().items():
        ax.bar(lag, n * 0.016 * sp, bottom=lo - 0.19 * sp, width=0.7, color=GREY)
        ax.text(lag, lo - 0.18 * sp + n * 0.016 * sp, str(n), ha="center", fontsize=7.5, color=GREY)
    ax.text(7, lo - 0.15 * sp, "number of foreign responses by lag", fontsize=7.5, color=GREY)
    save(fig, "fig3_timing.png",
         "M2, 2018-20, U.S. announcements dated at the first noon fixing after the news. " + OUT + "Shaded: fixings 0-5, by which every "
         "foreign announcement had been made. Grey bars: lags of the 12 foreign responses to the U.S. announcement itself. Panel C adds "
         "the retaliated-day intercept: d_R + τ̄ δavg at the mean τ̄ of escalations above 0.1 pp.")


# ----------------------------------------------------------------------------- Figure 4: event time around retaliation
def fig4r():
    d = pd.read_csv(C.p_res("tm_realigned.csv"))
    d = d[(d["outcome"] == "adjusted") & d["in_window"].astype(bool)]
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.5))
    sty = [("2018-03-01", "2018-03-07", "EU, 7 Mar 2018 (U.S. metals, 1 Mar)", RED, "-"), ("2018-08-01", "2018-08-03", "China, 3 Aug 2018 (U.S. 25% threat, 1 Aug)", ORANGE, "-"),
           ("2019-05-06", "2019-05-13", "China, 13 May 2019 (U.S. threat 5 May, in force 10 May)", PURPLE, "-"),
           ("2018-06-15", "2018-06-18", "China, 15 Jun 2018 (same-day U.S. list; BoE: unretaliated)", BLUE, "--"),
           ("2019-08-13", "2019-08-23", "China, 23 Aug 2019 (U.S. lists of 1 and 13 Aug; BoE: unretaliated)", GREEN, "--")]
    for ax, v, t, yl in ((axs[0], "eq", "A. Broad dollar", "% relative to the last fixing before retaliation"),
                         (axs[1], "rel", "B. Relative response", "% per pp of relative tariff, same base")):
        for us, fo, lab, c, ls in sty:
            z = d[(d["us"] == us) & (d["foreign"] == fo)].sort_values("k")
            ax.plot(z["k"], z[v], color=c, ls=ls, lw=1.7, marker="o", ms=2.8, label=lab)
        m = d[(d["boe"] == 1) & (d["us"] != "2019-05-10") & (d["k"] >= -1)].groupby("k")[v].mean()
        ax.plot(m.index, m.values, color="black", lw=2.6, label="mean of the three classified as retaliated")
        ax.axvline(-0.5, color=GREY, ls=":", lw=1.2)
        ax.axhline(0, color="black", lw=0.7)
        ax.set_title(t)
        ax.set_ylabel(yl)
        ax.set_xlabel("fixings relative to the foreign announcement (0 = first fixing after it)")
        ax.set_xticks([-10, -5, 0, 5, 10, 15, 20])
    hd, lb = axs[0].get_legend_handles_labels()
    fig.tight_layout(rect=(0, 0.17, 1, 1))
    fig.legend(hd, lb, frameon=False, fontsize=8, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.0))
    save(fig, "fig4_realigned.png",
         "Financially adjusted changes around the five announcements of new foreign measures that fall in a later fixing window than the "
         "U.S. announcement they answer. Each line starts at the last fixing before the U.S. announcement. No controls. Broad dollar: "
         "equal-weighted, + = USD appreciation. Relative response: cross-currency slope of the change on τ̃.")


# ----------------------------------------------------------------------------- Figure 5: theory, sign of the relative-treatment interaction
def fig_theory():
    d = pd.read_csv(C.p_res("th_signs.csv"))
    d = d[d["horizon"].str.match(r"^h\d+$")].copy()
    d["h"] = d["horizon"].str[1:].astype(int)
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
    for ax, v, t in ((axs[0], "gap", "A. Predicted sign of δrel: sign of λrel(0) − λavg(0)"), (axs[1], "dr", "B. Estimated interaction δrel")):
        ax.axvspan(-0.5, 5.5, color="#f1ece0", lw=0, zorder=0)
        for s, c, ls, lab in (("fix", BLUE, "-", "dated at the first fixing after the news"), ("base", ORANGE, "--", "dated by announcement day (baseline)")):
            z = d[d["set"] == s].sort_values("h")
            if s == "fix":
                ax.fill_between(z["h"], z[v + "_lo"], z[v + "_hi"], color=c, alpha=0.15, lw=0)
            else:
                ax.vlines(z["h"] + 0.15, z[v + "_lo"], z[v + "_hi"], color=c, lw=1, alpha=0.6)
            ax.plot(z["h"] + (0.15 if s == "base" else 0), z[v], color=c, ls=ls, lw=2, marker="o", ms=3, label=lab)
        ax.axhline(0, color="black", lw=0.9)
        ax.set_xlim(-0.5, 20.6)
        ax.set_xticks([0, 5, 10, 15, 20])
        ax.set_title(t)
        ax.set_ylabel("% per pp")
        ax.set_xlabel("fixings after the announcement")
    for y, va, t in ((0.98, "top", "above 0: retaliation should raise relative treatment"), (0.03, "bottom", "below 0: retaliation should reduce relative treatment")):
        axs[0].text(0.98, y, t, transform=axs[0].transAxes, ha="right", va=va, fontsize=8, color=GREY)
    axs[1].legend(frameon=False, fontsize=8.5, loc="upper left")
    save(fig, "fig_theory.png",
         "M2, 2018-20. " + OUT + "Panel A: unretaliated announcements. Shaded: fixings 0-5, by which every foreign announcement had been made. "
         "The theory links the signs of the two panels, not their sizes, and the vertical scales differ.")


# ----------------------------------------------------------------------------- Figure S2: adjusted vs unadjusted
def figS2():
    f = pd.read_csv(C.p_res("finadj.csv"))
    f = f[f["dating"] == "calendar"]
    fig, axs = plt.subplots(2, 2, figsize=(11, 7.6))
    for ax, st, ttl in ((axs[0, 0], "M1 lam_avg", "A. λavg (M1)"), (axs[0, 1], "M1 lam_rel", "B. λrel (M1)"),
                        (axs[1, 0], "M2 lam_avg(0)", "C. λavg(0), unretaliated"), (axs[1, 1], "M2 del_avg", "D. δavg")):
        band(ax, path(f, st, {"outcome": "adjusted"}), BLUE, "financially adjusted (baseline)")
        band(ax, path(f, st, {"outcome": "unadjusted"}), GREY, "unadjusted", ls="--", fill=False, off=0.18, marker="s")
        ax.set_title(ttl)
        ax.set_ylabel("% per pp")
        xaxis(ax)
    axs[0, 0].legend(frameon=False, fontsize=8.5, loc="lower left")
    save(fig, "figS2_unadjusted.png", "2018-20, dated by announcement day. 90% intervals.")


# ----------------------------------------------------------------------------- Figure 4
EV4 = [("2025-01-31", "CA/MX/CN\nconfirmed", RED), ("2025-02-03", "CA/MX\npauses", GREEN), ("2025-03-04", "CA/MX 25%,\nCN 20% in force", RED),
       ("2025-03-12", "steel/alu; EU, CA retal.", RED), ("2025-03-26", "autos", RED), ("2025-04-02", "Liberation\nDay", RED),
       ("2025-04-09", "pause;\nCN 125%", GREEN), ("2025-05-12", "Geneva", GREEN), ("2025-07-07", "letters", RED),
       ("2025-07-27", "EU deal", GREEN)]
EV4H = [("2025-04-02 16:05", "Liberation Day", RED), ("2025-04-04 06:22", "China 34%", ORANGE), ("2025-04-08 13:09", "US: CN 104%", RED),
        ("2025-04-09 07:14", "China 84%", ORANGE), ("2025-04-09 13:18", "90-day pause", GREEN),
        ("2025-04-11 04:12", "China 125%", ORANGE), ("2025-04-11 23:00", "electronics exempt", GREEN)]
SER = [("eq", "equal-weighted (14)", "black", "-"), ("trade", "trade-weighted", GREY, "--"),
       ("maj", "majors (EUR, JPY, CHF, GBP)", BLUE, "-"), ("emc", "EM and commodity (9)", ORANGE, "-")]


def fig4():
    lv = pd.read_csv(C.p_res("y25_daily_levels.csv"), index_col=0, parse_dates=True)
    hh = pd.read_csv(C.p_res("y25_hourly_april.csv"), index_col=0, parse_dates=True)
    hh.index = hh.index.tz_convert("America/New_York").tz_localize(None)
    fig, axs = plt.subplots(2, 1, figsize=(11, 8.2), gridspec_kw=dict(height_ratios=[1, 1]))
    ax = axs[0]
    for a, b, lab in (("2025-04-02", "2025-04-08", "1"), ("2025-04-08", "2025-04-10", "2"), ("2025-04-10", "2025-04-21", "3")):
        ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color={"1": "#f6d5d5", "2": "#d7ecd9", "3": "#e3e3f3"}[lab], lw=0)
    for k, lab, c, ls in SER:
        ax.plot(lv.index, lv[k], color=c, ls=ls, lw=1.6 if k != "trade" else 1.2, label=lab)
    ymax = lv.max().max() + 0.6
    for i, (d, lab, c) in enumerate(EV4):
        ax.axvline(pd.Timestamp(d), color=c, lw=0.7, alpha=0.6)
        ax.text(pd.Timestamp(d), ymax + 1.05 * (i % 3), lab.replace("\n", " "), fontsize=6.8, color=c, ha="center", va="bottom",
                bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))
    ax.set_ylim(lv.min().min() - 0.6, ymax + 3.4)
    ax.axhline(0, color="black", lw=0.6)
    ax.set_ylabel("adjusted, cumulative % change since 2 Jan\n(+ = USD appreciation)")
    ax.set_title("A. Financially adjusted, daily noon fixings, January-July 2025", pad=22)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    ax.legend(frameon=False, fontsize=8, loc="lower left", ncol=2)
    ax = axs[1]
    for a, b, c in (("2025-04-02 16:05", "2025-04-08 13:09", "#f6d5d5"), ("2025-04-08 13:09", "2025-04-10 12:00", "#d7ecd9"),
                    ("2025-04-10 12:00", "2025-04-21 12:00", "#e3e3f3")):
        ax.axvspan(pd.Timestamp(a), pd.Timestamp(b), color=c, lw=0)
    for k, lab, c, ls in SER:
        ax.plot(hh.index, hh[k], color=c, ls=ls, lw=1.3 if k != "trade" else 1.0)
    ymax = hh.max().max() + 0.3
    for i, (d, lab, c) in enumerate(EV4H):
        ax.axvline(pd.Timestamp(d), color=c, lw=0.7, alpha=0.7)
        ax.text(pd.Timestamp(d), ymax + 0.38 * (i % 3), lab, fontsize=6.8, color=c, ha="center", va="bottom",
                bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))
    ax.set_ylim(hh.min().min() - 0.3, ymax + 1.3)
    ax.axhline(0, color="black", lw=0.6)
    ax.set_xlim(pd.Timestamp("2025-03-31"), pd.Timestamp("2025-04-25"))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.set_ylabel("unadjusted, % change since 2 Apr 16:00 ET")
    ax.set_title("B. Unadjusted, hourly, 31 March - 25 April 2025 (New York time)", pad=22)
    for x, t in ((pd.Timestamp("2025-04-05"), "1: escalation\n(2-8 Apr)"), (pd.Timestamp("2025-04-09 12:00"), "2: pause"),
                 (pd.Timestamp("2025-04-15 12:00"), "3: broad USD\ndepreciation")):
        ax.text(x, hh.min().min() - 0.2, t, fontsize=7.5, ha="center", va="bottom", color=GREY)
    save(fig, "fig5_2025_chronology.png",
         "Panel A subtracts normal comovement with yields, VIX and equities, using the 2018-20 loadings; panel B cannot be adjusted "
         "(no intraday partner yields or VIX). Exchange rates as 100 log(foreign currency per USD); indices are averages of log changes. Trade weights: U.S. imports from "
         "each partner (2024). Red: U.S. escalations; orange: Chinese retaliation; green: pauses, exemptions and deals. Shading: "
         "(1) Liberation Day to the U.S. 104% on China; (2) the 9 April pause, which raised China to 125%; (3) the broad depreciation "
         "to 21 April. Hourly quotes: Yahoo Finance bars, as in the follow-up report; flat segments are weekends and Good Friday.")


# ----------------------------------------------------------------------------- Figure 6: episodes
GCOL = {"2018-20 unretaliated": BLUE, "2018-20 retaliated": RED, "2025 U.S. escalations": "black"}


def fig6():
    import cs_events as EV
    e18 = pd.read_csv(C.p_res("ev2018_dollar.csv"))
    e25 = EV.merge_windows(pd.read_csv(C.p_res("ev2025_dollar.csv"))).dropna(subset=["eq_d5"])
    cmp_ = pd.read_csv(C.p_res("ev_compare.csv"))
    cmp_ = cmp_[(cmp_["outcome"] == "adjusted") & (cmp_["index"] == "eq")]
    e18 = e18[e18["tau_bar"] > 0]
    groups = [("2018-20 unretaliated", e18[e18["R_boe"] == 0]), ("2018-20 retaliated", e18[e18["R_boe"] == 1]),
              ("2025 U.S. escalations", e25)]
    fig, axs = plt.subplots(1, 3, figsize=(12.5, 4.4), gridspec_kw=dict(width_ratios=[1, 1, 1.35]))
    rng = np.random.default_rng(3)
    for ax, w, ttl in ((axs[0], "d0", "A. First fixing after the news"), (axs[1], "d5", "B. Through five more fixings")):
        for i, (g, d) in enumerate(groups):
            d = d.dropna(subset=["eq_%s" % w])
            y = d["eq_%s" % w].values
            ax.scatter(i + rng.uniform(-0.12, 0.12, len(y)), y, s=14 + 24 * np.sqrt(np.abs(d["tau_bar"].values)),
                       color=GCOL[g], alpha=0.55, edgecolor="white", lw=0.5)
            s = cmp_[(cmp_["group"] == g) & (cmp_["window"] == w)].iloc[0]
            ax.errorbar(i + 0.3, s["mean"], yerr=1.645 * s["se"], fmt="D", color=GCOL[g], ms=6, capsize=3)
        ax.set_xticks(range(3))
        ax.set_xticklabels(["2018-20\nunretaliated", "2018-20\nretaliated", "2025 U.S.\nescalations"], fontsize=8.5)
        ax.axhline(0, color="black", lw=0.8)
        ax.set_title(ttl)
        ax.set_ylabel("equal-weighted USD change, adjusted, %")
        ax.set_xlim(-0.5, 2.6)
    ax = axs[2]
    for g, d in groups:
        s = {w: cmp_[(cmp_["group"] == g) & (cmp_["window"] == w)].iloc[0] for w in ("d0", "d5")}
        ax.scatter(d["tau_bar"], d["eq_d5"], color=GCOL[g], s=22, alpha=0.75, edgecolor="white", lw=0.5,
                   label="%s: %.2f (%.2f) | %.2f (%.2f)" % (g, s["d0"]["slope"], s["d0"]["slope_se"], s["d5"]["slope"], s["d5"]["slope_se"]))
    ax.set_xscale("log")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlabel("average tariff change τ̄ (pp, log scale)")
    ax.set_ylabel("equal-weighted USD change, f−1 to f+5, %")
    ax.set_title("C. Change over f−1 to f+5 against tariff size")
    lo, hi = ax.get_ylim()
    ax.set_ylim(lo - 0.35 * (hi - lo), hi)
    ax.legend(frameon=False, fontsize=7.4, loc="lower left", title="slope through origin, % per pp (s.e.): first fixing | f−1 to f+5", title_fontsize=7.4)
    n = {g: len(d) for g, d in groups}
    save(fig, "fig6_episodes.png",
         "U.S. tariff escalations (τ̄ > 0), financially adjusted: 2018-20 by BoE classification (%d unretaliated, %d retaliated) and %d fixing "
         "windows with U.S. escalations in 2025 (announcements in the same window are combined; August 2025 is not covered). f = first noon "
         "fixing after the news. Marker area rises with τ̄; diamonds: group mean with 90%% interval. No controls. Slopes are descriptive and "
         "dominated by the largest announcements." % (n["2018-20 unretaliated"], n["2018-20 retaliated"], n["2025 U.S. escalations"]))


def main():
    fig1()
    fig2()
    fig3()
    fig4r()
    fig_theory()
    figS2()
    fig4()
    fig6()
    print("figures done")


if __name__ == "__main__":
    main()
