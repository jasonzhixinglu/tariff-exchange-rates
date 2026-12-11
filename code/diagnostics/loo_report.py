"""Leave-one-announcement-out diagnostic for the horizon 15-20 rise in the 2018-20 bloc transmission coefficients (Figure 4).

Baseline specification, sample and financially adjusted outcomes, unchanged. The delete-one-announcement replicates are the
stored ones (fn_bloc.py); the full-sample LP is re-fitted only to recover its weights, which are checked against the stored
coefficients. Because each lambda is a fixed linear combination of the outcome, the effect of removing the exchange-rate
move of a given calendar day from every window is exact.

Writes data/tariff_final/diagnostics/loo/: figures (PDF, PNG), CSV tables and REPORT.md.
"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "figures"))
import loo_core as L  # noqa: E402
import style  # noqa: E402
from style import BLUE, GREY, INK, ORANGE, plt  # noqa: E402

OUT = L.OUT
H0, H1 = 15, 20
BLOC = ["Majors", "China", "EM/commodity"]
HS = list(L.HS)

# Announcement descriptions (data/tariff_shocks/corrected/event_actions.csv, condensed).
DESC = {
    "2018-01-22": "Section 201 safeguards on washers and solar (implementation)",
    "2018-03-01": "Section 232 steel and aluminum tariffs announced",
    "2018-03-07": "EU threatens counter-tariffs (foreign only)",
    "2018-03-08": "Steel and aluminum: Canada and Mexico exempted",
    "2018-03-22": "Section 301 on up to $60bn of Chinese goods; 232 exemptions",
    "2018-03-23": "Steel and aluminum tariffs take effect",
    "2018-04-02": "China retaliates on 128 lines (foreign only)",
    "2018-04-03": "US lists 1,333 Chinese products",
    "2018-04-04": "China lists 106 US products (foreign only)",
    "2018-04-17": "China anti-dumping deposit on sorghum (foreign only)",
    "2018-04-30": "Steel and aluminum exemptions extended/quotas",
    "2018-05-18": "China removes sorghum deposit (foreign only)",
    "2018-05-23": "Section 232 investigation of autos",
    "2018-05-29": "US to proceed with $50bn of China tariffs",
    "2018-06-01": "Steel and aluminum exemptions for EU, Canada, Mexico end",
    "2018-06-15": "US $50bn list finalized; China matches",
    "2018-06-18": "US threatens 10% on additional $200bn",
    "2018-06-22": "EU counter-tariffs take effect (foreign only)",
    "2018-07-02": "Canada counter-tariffs take effect (foreign only)",
    "2018-07-06": "$34bn tranche takes effect; China matches",
    "2018-07-10": "US publishes $200bn list",
    "2018-07-20": "Threat on all remaining imports from China",
    "2018-08-01": "Proposed rate on $200bn raised to 25%",
    "2018-08-03": "China threatens $60bn (foreign only)",
    "2018-08-07": "$16bn tranche finalized",
    "2018-08-08": "China finalizes $16bn (foreign only)",
    "2018-08-10": "Steel and aluminum tariffs on Turkey doubled",
    "2018-08-23": "$16bn tranche takes effect; China matches",
    "2018-09-17": "$200bn list at 10%, 25% from January",
    "2018-09-24": "$200bn takes effect; China $60bn",
    "2018-09-18": "China announces $60bn (foreign only)",
    "2018-12-03": "G20 truce: January increase halted",
    "2019-02-25": "March 1 increase delayed",
    "2019-05-06": "Increase on $200bn to 25% announced",
    "2019-05-10": "Increase on $200bn to 25% takes effect",
    "2019-05-13": "China raises rates on $60bn (foreign only)",
    "2019-05-17": "Steel and aluminum tariffs on Canada and Mexico lifted",
    "2019-05-30": "Threat of tariffs on all imports from Mexico",
    "2019-06-03": "China's $60bn increase takes effect (foreign only)",
    "2019-06-07": "Mexico tariffs called off",
    "2019-08-01": "10% on remaining $300bn from China announced",
    "2019-08-13": "Part of the $300bn delayed to December",
    "2019-08-23": "China retaliates on $75bn; US raises all rates by 5 pp",
    "2019-09-11": "October 1 increase delayed to October 15",
    "2019-10-11": "October 15 increase cancelled (partial deal)",
    "2019-12-13": "Phase One: December tariffs cancelled, 15% halved",
    "2020-02-14": "Phase One cut to 7.5% takes effect",
    "2020-08-06": "Section 232 aluminum on Canada reimposed",
    "2020-09-15": "Canadian aluminum tariff removed",
}
# Well-documented non-tariff developments that fall in the relevant windows (dates are the market day).
OTHER = {
    "2018-06-13": "FOMC raises rates",
    "2018-06-14": "ECB announces end of asset purchases with dovish rate guidance; euro falls sharply",
    "2018-06-19": "China vows to retaliate against the $200bn threat; renminbi depreciation accelerates",
    "2018-08-10": "Turkish lira crisis",
    "2018-12-19": "FOMC raises rates",
    "2018-12-24": "US equity sell-off trough",
    "2018-12-26": "Sharp US equity rebound",
    "2019-03-20": "Dovish FOMC: no further hikes projected in 2019",
    "2019-08-05": "Renminbi passes 7 per dollar; US labels China a currency manipulator",
    "2019-08-26": "Renminbi at weakest since 2008 after the August 23 escalation",
    "2019-09-05": "US and China agree to resume talks in October",
    "2019-11-05": "Reports of a phase-one tariff rollback",
    "2020-01-03": "US strike kills Soleimani; Iran tensions until January 8",
    "2020-01-07": "Renminbi strengthens ahead of the Phase One signing (January 15)",
    "2020-01-15": "Phase One agreement signed",
}


# ----------------------------------------------------------------------------- data
def base_paths():
    p = pd.read_csv(os.path.join(L.B.HERE, "..", "..", "data", "tariff_final", "results", "paths_2018.csv"))
    return p[p.h <= 20]


def loo_table(ev):
    """Leave-one-out estimates and influence (full - LOO) for every unit and h."""
    rows = []
    for h in HS:
        for k in ("la0", "lr0", "la1", "lr1"):
            v = L.coef(k, h)
            for d in ev.date:
                rows.append(dict(h=h, coef=k, dropped=d.date().isoformat(), loo=v[d.date().isoformat()], full=v["none"]))
    t = pd.DataFrame(rows)
    t["influence"] = t.full - t.loo
    return t


def path_without(kind, mask):
    """lambda_h(0), h = 0..20, with the outcome move of cell (event row t, calendar day s) removed where mask(t, s)."""
    _, _, c, _ = L.B.setup("trade")
    alld = pd.DatetimeIndex(c.D.dates)
    ext = alld.append(pd.bdate_range(alld[-1] + pd.offsets.BDay(1), periods=25))
    out = []
    for h in HS:
        om, Dx = L.weights(kind, h)
        om = om.reindex(alld).fillna(0.0).values
        Y = [np.zeros_like(Dx.y(0))] + [Dx.y(k) for k in range(h + 1)]
        lam = float(np.nansum(om * np.nan_to_num(Y[-1])))
        for t in np.flatnonzero(np.abs(om).sum(1)):
            for k in range(h + 1):
                if mask(alld[t], ext[t + k]):
                    lam -= float(np.nansum(om[t] * (Y[k + 1][t] - Y[k][t])))
        out.append(lam)
    return np.array(out)


def daily_moves():
    _, _, c, Dy = L.B.setup("trade")
    return pd.DataFrame(Dy.y(0), index=pd.DatetimeIndex(c.D.dates), columns=BLOC)


# ----------------------------------------------------------------------------- figures
def fig_loo(t, ev, top):
    fig, axs = plt.subplots(2, 2, figsize=(7.0, 5.6), sharex=True)
    bp = base_paths()
    spec = [("la0", "lam_avg(0)", 0, "(a) Average protection, no retaliation: $\\lambda_{\\mathrm{avg}}(0)$"),
            ("la1", "lam_avg(1)", 1, "(b) Average protection, retaliation: $\\lambda_{\\mathrm{avg}}(1)$"),
            ("lr0", "lam_rel(0)", 0, "(c) Relative treatment, no retaliation: $\\lambda_{\\mathrm{rel}}(0)$"),
            ("lr1", "lam_rel(1)", 1, "(d) Relative treatment, retaliation: $\\lambda_{\\mathrm{rel}}(1)$")]
    colors = [BLUE, ORANGE, "#167D69", "#8E44AD", "#B8860B"]
    for ax, (k, stat, R, title) in zip(axs.flat, spec):
        b = bp[bp.stat == stat].sort_values("h")
        ax.fill_between(b.h, b.lo90, b.hi90, color="#e6e6e6", lw=0, zorder=0)
        dates = ev[(ev.us) & (ev.R == R)].date.dt.strftime("%Y-%m-%d")
        for d in dates:
            s = t[(t.coef == k) & (t.dropped == d)].sort_values("h")
            hl = d in top and R == 0
            ax.plot(s.h, s.loo, color=colors[top.index(d)] if hl else GREY, lw=1.1 if hl else 0.5, alpha=1 if hl else 0.6,
                    zorder=3 if hl else 1, label="Drop %s" % d if hl and k == "lr0" else None)
        ax.plot(b.h, b.est, color=INK, lw=1.6, zorder=4, label="Baseline" if k == "lr0" else None)
        ax.axvspan(H0, H1, color="#fbecc8", zorder=-1, lw=0)
        ax.axhline(0, color="#9a9a9a", lw=0.5, zorder=0)
        ax.set_title(title, loc="left", fontsize=8.5)
        n = len(dates)
        ax.text(0.98, 0.04, "%d announcements dropped one at a time" % n, transform=ax.transAxes, ha="right", fontsize=7, color=INK)
    for ax in axs[1]:
        ax.set_xlabel("horizon $h$ (business days)")
    for ax in axs[:, 0]:
        ax.set_ylabel("% dollar appreciation per pp")
    axs[1, 0].legend(fontsize=6.5, loc="upper left", ncol=2)
    fig.tight_layout()
    save(fig, "fig1_loo_paths")


def fig_days(dd, top_days):
    fig, axs = plt.subplots(2, 1, figsize=(7.0, 4.6))
    for ax, (kind, lab) in zip(axs, (("rel", "$\\lambda_{\\mathrm{rel}}(0)$"), ("avg", "$\\lambda_{\\mathrm{avg}}(0)$"))):
        s = dd[kind].groupby("s").v.sum()
        ax.vlines(s.index, 0, s.values, color=np.where(s.values > 0, BLUE, ORANGE), lw=0.9)
        ax.axhline(0, color="#9a9a9a", lw=0.5)
        done = []
        for d in s.abs().sort_values(ascending=False).index[:8]:
            if any(abs((d - x).days) < 21 and np.sign(s[d]) == np.sign(s[x]) for x in done) or len(done) == 5:
                continue
            done.append(d)
            ax.annotate(d.strftime("%Y-%m-%d"), (d, s[d]), (0, 4 if s[d] > 0 else -4), textcoords="offset points",
                        ha="center", va="bottom" if s[d] > 0 else "top", fontsize=6.5, color=INK)
        ax.set_title("Contribution of each calendar day's exchange-rate move to %s at $h=%d$ minus $h=%d$ (total %+.3f)"
                     % (lab, H1, H0, s.sum()), loc="left", fontsize=8.5)
        ax.set_ylabel("contribution")
        ax.margins(y=0.25)
    fig.tight_layout()
    save(fig, "fig2_calendar_days")


def fig_neutralized(paths):
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9))
    bp = base_paths()
    for ax, (kind, stat, lab) in zip(axs, (("avg", "lam_avg(0)", "(a) $\\lambda_{\\mathrm{avg}}(0)$"),
                                          ("rel", "lam_rel(0)", "(b) $\\lambda_{\\mathrm{rel}}(0)$"))):
        b = bp[bp.stat == stat].sort_values("h")
        ax.fill_between(b.h, b.lo90, b.hi90, color="#e6e6e6", lw=0)
        ax.plot(HS, paths[(kind, "base")], color=INK, lw=1.6, label="Baseline")
        ax.plot(HS, paths[(kind, "top5")], color=BLUE, lw=1.2, ls=(0, (5, 2)), label="Five most influential days removed")
        ax.plot(HS, paths[(kind, "later")], color=ORANGE, lw=1.2, ls=(0, (1, 1.2)),
                label="Later announcement days removed")
        ax.axvspan(H0, H1, color="#fbecc8", zorder=-1, lw=0)
        ax.axhline(0, color="#9a9a9a", lw=0.5)
        ax.set_title(lab, loc="left", fontsize=9)
        ax.set_xlabel("horizon $h$ (business days)")
    axs[0].set_ylabel("% dollar appreciation per pp")
    axs[1].legend(fontsize=6.5, loc="upper left")
    fig.tight_layout()
    save(fig, "fig3_neutralized")


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT, "%s.%s" % (name, ext)), dpi=200)
    plt.close(fig)


# ----------------------------------------------------------------------------- main
def md(df, fl="%.3f"):
    cols = list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(fl % v if isinstance(v, (float, np.floating)) else str(v) for v in r) + " |")
    return "\n".join(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    ev = L.events()
    ev["desc"] = ev.date.dt.strftime("%Y-%m-%d").map(DESC)
    t = loo_table(ev)
    t.to_csv(os.path.join(OUT, "loo_all.csv"), index=False)

    def at(k, h):
        return t[(t.coef == k) & (t.h == h)].set_index("dropped")

    full = {k: {h: L.coef(k, h)["none"] for h in (H0, H1)} for k in ("la0", "lr0")}
    inf = pd.DataFrame({"d_rel": at("lr0", H1).influence - at("lr0", H0).influence,
                        "d_avg": at("la0", H1).influence - at("la0", H0).influence,
                        "lr0_15": at("lr0", H0).loo, "lr0_20": at("lr0", H1).loo,
                        "la0_15": at("la0", H0).loo, "la0_20": at("la0", H1).loo})
    meta = ev.assign(dropped=ev.date.dt.strftime("%Y-%m-%d")).set_index("dropped")
    nr = meta[(meta.us) & (meta.R == 0)].index
    rank = inf.loc[nr].reindex(inf.loc[nr].d_rel.abs().sort_values(ascending=False).index)
    rank.to_csv(os.path.join(OUT, "rank_no_retaliation.csv"))
    top = list(rank.index[:5])

    # calendar-day decomposition and neutralized paths
    dd = {k: L.by_day(k, H0, H1) for k in ("rel", "avg")}
    jump = {k: L.by_day(k, 16, 17) for k in ("rel", "avg")}
    for k in dd:
        dd[k].to_csv(os.path.join(OUT, "cells_%s_%d_%d.csv" % (k, H0, H1)), index=False)
    srel = dd["rel"].groupby("s").v.sum()
    top_days = list(srel.abs().sort_values(ascending=False).index[:5])
    ann = set(pd.to_datetime(list(DESC)))
    annl = sorted(ann)

    def later(tt, s):
        """s is a strictly later announcement day than tt, or the business day after one."""
        return any(tt < a and (s == a or s == a + pd.offsets.BDay(1)) for a in annl if a <= s)
    paths = {}
    for kind in ("avg", "rel"):
        paths[(kind, "base")] = path_without(kind, lambda tt, s: False)
        paths[(kind, "top5")] = path_without(kind, lambda tt, s: s in top_days)
        paths[(kind, "later")] = path_without(kind, later)
    pd.DataFrame({"%s_%s" % k: v for k, v in paths.items()}, index=pd.Index(HS, name="h")).to_csv(os.path.join(OUT, "paths_neutralized.csv"))
    bp = base_paths()
    for kind, stat in (("avg", "lam_avg(0)"), ("rel", "lam_rel(0)")):
        assert np.allclose(paths[(kind, "base")], bp[bp.stat == stat].sort_values("h").est.values, atol=1e-9)

    fig_loo(t, ev, top)
    fig_days(dd, top_days)
    fig_neutralized(paths)

    # ------------------------------------------------------------------ tables for the report
    mv = daily_moves()
    sd = mv.std()
    T1 = pd.DataFrame([dict(Date=d, Announcement=meta.loc[d, "desc"],
                            **{"tau M/C/E (pp)": "%.2f / %.2f / %.2f" % tuple(meta.loc[d, ["tM", "tC", "tE"]])},
                            **{"Infl. on rel 20-15": rank.loc[d, "d_rel"], "Infl. on avg 20-15": rank.loc[d, "d_avg"],
                               "rel(0) h15 / h20 w/o": "%.3f / %.3f" % (rank.loc[d, "lr0_15"], rank.loc[d, "lr0_20"]),
                               "avg(0) h15 / h20 w/o": "%.3f / %.3f" % (rank.loc[d, "la0_15"], rank.loc[d, "la0_20"])})
                       for d in top])
    allann = sorted(ann)
    T2 = []
    for d in top:
        t0 = pd.Timestamp(d)
        w15, w20 = t0 + pd.offsets.BDay(H0), t0 + pd.offsets.BDay(H1)
        later_ann = ["%s (h=%d): %s" % (a.date(), len(pd.bdate_range(t0, a)) - 1, DESC[a.strftime("%Y-%m-%d")])
                     for a in allann if t0 < a <= w20]
        oth = ["%s (h=%d): %s" % (a, len(pd.bdate_range(t0, a)) - 1, x) for a, x in OTHER.items() if t0 < pd.Timestamp(a) <= w20]
        T2.append(dict(Date=d, window="%s to %s" % (w15.date(), w20.date()),
                       later="<br>".join(later_ann) or "none", other="<br>".join(oth) or "none"))
    T2 = pd.DataFrame(T2)
    evd = set(ev.date)
    T3 = []
    for s in top_days:
        cs = dd["rel"][dd["rel"].s == s]
        evs = cs[cs.t.isin(evd)].groupby("t").v.sum().sort_values(key=abs, ascending=False)
        T3.append({"Calendar day": s.date(), "Contribution to rel 20-15": srel[s],
                   "Contribution to rel 17-16": jump["rel"].groupby("s").v.sum().get(s, 0.0),
                   "Of which announcement rows": cs[cs.t.isin(evd)].v.sum(),
                   "Main announcement windows (h)": ", ".join("%s (h=%d)" % (e.date(), len(pd.bdate_range(e, s)) - 1)
                                                              for e in evs.index[:3]),
                   "Move M / C / E (z)": " / ".join("%+.2f (%.1f)" % (mv.loc[s, b], mv.loc[s, b] / sd[b]) for b in BLOC),
                   "Development": OTHER.get(s.strftime("%Y-%m-%d"), DESC.get(s.strftime("%Y-%m-%d"),
                                  DESC.get((s - pd.offsets.BDay(1)).strftime("%Y-%m-%d"), "-")))})
    T3 = pd.DataFrame(T3)
    for n, d in (("table1_top5", T1), ("table2_windows", T2), ("table3_calendar_days", T3)):
        d.to_csv(os.path.join(OUT, n + ".csv"), index=False)

    # summary statistics
    def rise(k, p=None):
        return (p[H1] - p[H0]) if p is not None else full[k][H1] - full[k][H0]
    r_rel, r_avg = rise("lr0"), rise("la0")
    maxloo = inf.loc[nr].d_rel.abs().max()
    fo = meta[~meta.us].index
    share_top5 = srel[top_days].sum() / srel.sum()
    s17 = jump["rel"].groupby("s").v.sum()
    n_half = int((s17.abs().sort_values(ascending=False).cumsum() >= 0.5 * s17.sum()).values.argmax()) + 1
    pr, pa = paths[("rel", "later")], paths[("avg", "later")]
    pr5 = paths[("rel", "top5")]
    jl = []
    for d in s17.abs().sort_values(ascending=False).index[:4]:
        c = jump["rel"][(jump["rel"].s == d) & jump["rel"].t.isin(evd)].groupby("t").v.sum()
        e = c.abs().idxmax()
        jl.append("%s (%+.3f; h=17 of %s)" % (d.date(), s17[d], e.date()))
    on_ev = {k: dd[k][dd[k].t.isin(evd)].v.sum() for k in dd}
    P = pd.DataFrame({"%s_%s" % k: v for k, v in paths.items()}, index=HS)
    d15 = (P.loc[1:5, "avg_later"].mean(), P.loc[1:5, "avg_base"].mean(), P.loc[1:5, "rel_later"].mean(), P.loc[1:5, "rel_base"].mean())
    stats = dict(d15=d15, jl=jl, ev_rel=on_ev["rel"], ev_avg=on_ev["avg"], r_rel=r_rel, r_avg=r_avg, maxloo=maxloo, share_top5=share_top5, n_half=n_half,
                 j_rel=s17.sum(), fo_max=inf.loc[fo].d_rel.abs().max(),
                 rel_later=(pr[H0], pr[H1], pr[16], pr[17]), avg_later=(pa[H0], pa[H1]), rel_top5=(pr5[H0], pr5[H1], pr5[16], pr5[17]))
    write_report(stats, T1, T2, T3, full, top)
    print(pd.Series({k: v for k, v in stats.items()}))


def write_report(s, T1, T2, T3, full, top):
    rl = s["rel_later"]
    r5 = s["rel_top5"]
    txt = f"""# Diagnostic: is the horizon 15-20 rise in Figure 4 driven by a few announcements?

Baseline specification, sample and financially adjusted bloc exchange rates (`fn_bloc.py`, trade weights). The
leave-one-out (LOO) estimates are the stored delete-one-announcement replicates; nothing in the baseline was changed.
Generated by `code/diagnostics/loo_report.py`.

## Summary

* **No single announcement drives the rise.** Between $h=15$ and $h=20$ the no-retaliation relative-treatment coefficient
  $\\lambda_{{rel}}(0)$ rises from {full['lr0'][15]:.3f} to {full['lr0'][20]:.3f} (+{s['r_rel']:.3f}), most of it in one step
  between $h=16$ and $h=17$ (+{s['j_rel']:.3f}). Dropping any single no-retaliation announcement changes the $h=20$ minus
  $h=15$ difference by at most {s['maxloo']:.3f}; dropping a foreign-only day, by at most {s['fo_max']:.4f}. Every LOO path
  (Figure 1) shows the step. $\\lambda_{{avg}}(0)$ is essentially flat between $h=15$ and $h=20$ ({full['la0'][15]:.3f} and
  {full['la0'][20]:.3f}), with a hump at $h=16$-18 that is also not due to any single announcement.
* **Nor by a single erratic exchange-rate day, but by a few large moves that happen to fall at $h=17$.** Each coefficient
  is a fixed linear combination of the outcome, so its change can be split exactly by the calendar day of the exchange-rate
  move (Figure 2). Announcement rows account for {s['ev_rel']:.3f} of the {s['r_rel']:.3f} rise. The {s['n_half']} largest days account for half
  of the $h=16$-17 step. The four largest are each the 17th business day of a *different* China announcement:
  {'; '.join(s['jl'])}. Two are large renminbi moves tied to later trade-war news (z-scores of 2.5 and 3.1; Table 3).
  Nothing suggests why responses to different announcements should arrive at the same horizon. The five largest days
  account for {100*s['share_top5']:.0f} percent of the $h=15$-20 rise; removing their moves from every window lowers
  $\\lambda_{{rel}}(0)$ to {r5[0]:.3f} at $h=15$ and {r5[1]:.3f} at $h=20$ (step {r5[3]-r5[2]:+.3f}; Figure 3).
* **Later tariff news enters the windows.** The LP does not control for subsequent announcements, and each influential
  announcement's 20-day window contains several (Table 2): the June 15, 2018 $50bn list and June 18 $200bn threat (in the
  windows of May 23 and May 29, 2018), the July 10, 2018 $200bn list (June 18, 2018) and the August 23, 2019 escalation
  (August 1 and 13, 2019). Removing, in each window, the moves on later announcement days and the day after gives
  $\\lambda_{{rel}}(0)$ = {rl[0]:.3f} at $h=15$ and {rl[1]:.3f} at $h=20$ (step {rl[3]-rl[2]:+.3f}), and
  $\\lambda_{{avg}}(0)$ = {s['avg_later'][0]:.3f} and {s['avg_later'][1]:.3f}. Part of the rise survives; it is driven by
  moves on other days with identifiable news (January 2020 Phase One run-up, March 2019 FOMC, late-December 2018 rebound).
* **Short horizons are not affected.** The same removal leaves the days 1-5 averages used in Section 4.3 close to the
  baseline ($\\lambda_{{avg}}(0)$ {s['d15'][0]:.3f} vs {s['d15'][1]:.3f}; $\\lambda_{{rel}}(0)$ {s['d15'][2]:.3f} vs
  {s['d15'][3]:.3f}).
* **Interpretation.** The late rise reflects a handful of sizeable, mostly renminbi, moves in tariff-dense overlapping
  windows and is more consistent with coincident later news than with a systematic delayed response. Coefficients beyond about two weeks mix the response to the
  announcement with later news and are fragile; the day 1-5 coefficients are robust to these checks.

## Figure 1. Leave-one-announcement-out paths

![](fig1_loo_paths.png)

Black: baseline with 90% band (grey). Thin grey lines: one announcement dropped. Panels (a) and (c) drop each
no-retaliation announcement; (b) and (d) each retaliation announcement. Colored lines: the five most influential
no-retaliation announcements (Table 1). Shaded: $h=15$-20.

## Table 1. Five most influential no-retaliation announcements

Ranked by |influence| on $\\lambda_{{rel}}(0)$ at $h=20$ minus $h=15$; influence = full-sample minus LOO estimate (positive:
the announcement contributes to the rise). Full sample: $\\lambda_{{rel}}(0)$ = {full['lr0'][15]:.3f} / {full['lr0'][20]:.3f},
$\\lambda_{{avg}}(0)$ = {full['la0'][15]:.3f} / {full['la0'][20]:.3f} at $h=15$ / $20$. "w/o" columns: estimates without the
announcement.

{md(T1)}

## Table 2. What else enters the response windows of these announcements

Window: the dates at which the $h=15$ and $h=20$ responses are measured. "Later announcements" are tariff announcements
between the event and $h=20$ (h = business days after the event).

{md(T2)}

## Figure 2. Contributions by calendar day

![](fig2_calendar_days.png)

## Table 3. Calendar days contributing most to the $h=15$-20 rise in $\\lambda_{{rel}}(0)$

Moves are financially adjusted daily changes of the bloc exchange rates (foreign currency per dollar, percent), with
z-scores relative to their 2018-20 standard deviations.

{md(T3)}

## Figure 3. Paths with selected exchange-rate moves removed

![](fig3_neutralized.png)

Exact recomputation with the LP weights fixed. Blue: moves on the five calendar days of Table 3 removed from every
window. Orange: in each announcement's window, moves on later announcement days and the day after removed.

## Caveats

* Influence is measured for $\\lambda(0)$; the retaliation coefficients $\\lambda(1)$ rest on 15 announcements and are noisier
  (Figure 1, panels b and d).
* The non-tariff developments listed are a documented selection, not an exhaustive news search; their attribution is
  indicative only.
* Removing moves from windows is a diagnostic, not an alternative estimator: it also removes any genuine delayed response
  to the original announcement that happens to fall on those days.
"""
    with open(os.path.join(OUT, "REPORT.md"), "w", encoding="utf-8") as fh:
        fh.write(txt)


if __name__ == "__main__":
    main()
