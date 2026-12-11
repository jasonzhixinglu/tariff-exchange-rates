"""Figures for the 2025 addendum (reads data/tariff_retint/{results,intermediate}/y25_*)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import ri_common as R  # noqa: E402
from ri_figures import BLUE, ORANGE, GREY, RED, GREEN, save  # noqa: E402,F401


def res(n):
    return pd.read_csv(R.p_res(n))


def fig_gamma():
    """gamma by announcement, each episode; marker area = identifying weight taubar^2 (share within the row)."""
    import ri_common as RC
    from ri_common import F
    rows = []
    ev18 = pd.read_csv(RC.p_int("gamma_narr.csv"))
    D18 = F.data()
    tb18 = pd.Series(np.nanmean(D18.tau, axis=1), index=D18.dates)
    e = ev18[ev18.gamma.notna()]
    rows.append(("2018–20 daily\n(36 events)", e.gamma.values, tb18.reindex(pd.to_datetime(e.date)).values))
    ev25 = res("y25_gamma_events.csv")
    rows.append(("2025 daily, narr\n(12 events)", ev25.gamma.values, ev25.tau_bar.values))
    rows.append(("2025 daily, news\n(12 events)", ev25.gamma_news.values, ev25.tau_bar.values))
    ut = res("y25_units_gamma.csv")
    rows.append(("2025 intraday units\n(31 U.S. units)", ut.gamma.fillna(0).values, ut.tau_bar.values))
    fig, ax = plt.subplots(figsize=(8.6, 3.9))
    for k, (lab, g, tb) in enumerate(rows[::-1]):
        w = tb ** 2 / np.nansum(tb ** 2)
        y = k + np.random.default_rng(k).uniform(-0.12, 0.12, len(g))
        ax.scatter(g, y, s=20 + 900 * w, color=BLUE if "2018" in lab else ORANGE, alpha=0.55, edgecolor="white", lw=0.6)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows[::-1]], fontsize=9)
    ax.axvline(1, color=GREY, lw=0.7, ls=":")
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlabel("retaliation intensity γ = matched s̄ / τ̄ (effective-rate units)")
    ax.set_title("Retaliation intensity by U.S. announcement: 2018–20 vs 2025")
    ax.annotate("Liberation Day (γ=0.12)", (0.121, 1.0), (0.45, 1.35), fontsize=8, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.6))
    ax.annotate("China +50% (8 Apr)", (2.68, 2.0), (2.0, 2.4), fontsize=8, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.6))
    ax.annotate("China's 2018 matching rounds", (3.2, 3.0), (1.9, 3.45), fontsize=8, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.6))
    ax.set_ylim(-0.6, 3.7)
    save(fig, "y25_fig1_gamma.png",
         "Each dot is one U.S. announcement with γ defined; marker area is proportional to τ̄², the event's weight in the aggregate "
         "interaction regressor (within the row). 'narr' counts China's 10 Apr implementation of its 84% as matched retaliation "
         "(as the 2018–20 baseline does for implementations); 'news' excludes implementations. Units: hand-matched intraday units (Table 2).")


def fig_daily():
    p = res("y25_daily_paths.csv")
    p18 = pd.read_csv(R.p_res("paths.csv"))
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.6))
    for ax, side, ttl in ((axs[0], "avg", "λavg: average dollar (NEER) per pp of τ̄"), (axs[1], "rel", "λrel: bilateral, per pp of τ̃")):
        for src_df, lab, col, off in ((p18, "2018–20", BLUE, -0.12), (p[p.conv == "narr"], "2025 (Jan–Apr 11)", ORANGE, 0.12)):
            x = src_df[(src_df.model == "M1") & (src_df.src == "sep") & (src_df.side == side) & (src_df.stat == "lam")
                       & src_df.horizon.str.match(r"^h\d+$")].copy()
            x["h"] = x.horizon.str[1:].astype(int)
            x = x[x.h <= 20].sort_values("h")
            ax.plot(x.h + off, x.est, color=col, lw=2, label=lab)
            ax.fill_between(x.h + off, x.lo90, x.hi90, color=col, alpha=0.15, lw=0)
        ax.axhline(0, color="black", lw=0.8)
        ax.set_title(ttl)
        ax.set_xlabel("business days after the announcement (h)")
        ax.set_xticks([0, 5, 10, 15, 20])
    axs[0].legend(frameon=False, fontsize=8.5, loc="lower left")
    save(fig, "y25_fig2_daily.png",
         "M1 (no interaction), separate aggregate and relative regressions; 90% jackknife bands (2018–20: G = 49, t(48); 2025: G = 15, t(14)). "
         "The 2025 sample is the panel's 2 Jan – 11 Apr window; outcomes run to h = 20 (9 May), before Geneva.")


def fig_units():
    pr = res("y25_oos_predictions.csv")
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.9), sharey=False)
    for ax, w, ttl in ((axs[0], "short", "3-hour window"), (axs[1], "h10", "H.10 daily window")):
        x = pr[(pr.window == w) & (pr.model == "M1")]
        cat = np.where(x.gamma >= 0.5, 2, np.where(x.gamma > 0, 1, 0))
        for c, col, lab in ((0, GREY, "γ = 0"), (1, ORANGE, "0 < γ < 0.5"), (2, RED, "γ ≥ 0.5")):
            m = cat == c
            ax.scatter(x.tau_bar[m], x.e_bar[m], color=col, s=28, label=lab, edgecolor="white", lw=0.5, zorder=3)
        t = np.linspace(-8, 21, 50)
        ax.plot(t, x.pred_avg.values[0] / x.tau_bar.values[0] * t, color=BLUE, lw=1.4, ls="--", label="2018–20 λavg(0) = 0.15")
        for _, r in x.iterrows():
            if r.unit_id in ("U21_apr2_liberation", "U34_may12_geneva", "U28_apr9_pause", "U25_apr8_china_104"):
                nm = {"U21_apr2_liberation": "Liberation Day", "U34_may12_geneva": "Geneva", "U28_apr9_pause": "9 Apr pause",
                      "U25_apr8_china_104": "China 104%"}[r.unit_id]
                ax.annotate(nm, (r.tau_bar, r.e_bar), (6, -10 if r.e_bar > 0 else 6), textcoords="offset points", fontsize=8)
        ax.axhline(0, color="black", lw=0.8)
        ax.axvline(0, color="black", lw=0.5)
        ax.set_title(ttl)
        ax.set_xlabel("τ̄ (pp, equal-weighted)")
        ax.set_ylim(-2.2, 3.4)
    axs[0].set_ylabel("ē: average dollar change (%)")
    axs[0].legend(frameon=False, fontsize=8, loc="upper left")
    save(fig, "y25_fig3_units.png",
         "Each dot is a 2025 U.S. announcement unit (31). The dashed line is the 2018–20 impact coefficient (M1 joint, h = 0) "
         "applied to τ̄. Colour gives the unit's matched retaliation intensity.")


def fig_deltas():
    """delta estimates across samples, with 90% CI."""
    p18 = pd.read_csv(R.p_res("paths.csv"))
    p25 = res("y25_daily_paths.csv")
    u = res("y25_units_estimates.csv")
    rows = []
    for side in ("avg", "rel"):
        for hz in ("impact", "6-10"):
            x = p18[(p18.model == "M3") & (p18.src == "sep") & (p18.side == side) & (p18.stat == "del") & (p18.horizon == hz)].iloc[0]
            rows.append((side, "2018–20 daily, %s" % ("impact" if hz == "impact" else "h 6–10"), x.est, x.lo90, x.hi90, BLUE))
        for conv in ("narr", "news"):
            for hz in ("impact", "1-5"):
                x = p25[(p25.conv == conv) & (p25.model == "M3") & (p25.src == "sep") & (p25.side == side) & (p25.stat == "del")
                        & (p25.horizon == hz)].iloc[0]
                rows.append((side, "2025 daily %s, %s" % (conv, "impact" if hz == "impact" else "h 1–5"), x.est, x.lo90, x.hi90, ORANGE))
        for w, wl in (("short", "3h"), ("24h", "24h"), ("h10", "H.10")):
            x = u[(u.window == w) & (u["sample"] == "all U.S. units") & (u.model == "M3") & (u.stat == "del_" + side)].iloc[0]
            rows.append((side, "2025 units, %s" % wl, x.est, x.lo90, x.hi90, RED))
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 4.2))
    for ax, side, ttl in ((axs[0], "avg", "δavg (aggregate interaction)"), (axs[1], "rel", "δrel (relative interaction)")):
        rr = [r for r in rows if r[0] == side]
        for k, (_, lab, est, lo, hi, col) in enumerate(rr[::-1]):
            ax.plot([lo, hi], [k, k], color=col, lw=2, alpha=0.6)
            ax.plot(est, k, "o", color=col, ms=5)
        ax.set_yticks(range(len(rr)))
        ax.set_yticklabels([r[1] for r in rr[::-1]], fontsize=8.5)
        ax.axvline(0, color="black", lw=0.8)
        ax.set_title(ttl)
        if side == "rel":
            ax.set_yticklabels([])
        lim = max(abs(min(r[3] for r in rr)), abs(max(r[4] for r in rr)))
        ax.set_xlim(-min(lim, 2.2) * 1.05, min(lim, 2.2) * 1.05)
        for k, (_, lab, est, lo, hi, col) in enumerate(rr[::-1]):
            if hi > 2.2 or lo < -2.2:
                ax.annotate("→ [%.1f, %.1f]" % (lo, hi), (0.98, k), xycoords=("axes fraction", "data"), ha="right", va="center", fontsize=7, color=GREY)
    save(fig, "y25_fig4_deltas.png",
         "M3 (continuous γ), separate aggregate and relative regressions. Points: estimates; bars: 90% jackknife intervals "
         "(2018–20 G = 49; 2025 daily G = 15; 2025 units G = 31). Theory (symmetric proportional retaliation) implies δavg < 0.")


def main():
    fig_gamma()
    fig_daily()
    fig_units()
    fig_deltas()


if __name__ == "__main__":
    main()
