"""Timing of retaliation announcements and of the average-protection response, 2018-20.

Inputs (hand-coded, with sources): inputs/cs_us_times_2018.csv, inputs/cs_retaliation_times_2018.csv. An
announcement belongs to the first H.10 noon fixing after it; lags are counted in fixings. Outcomes are
financially adjusted unless stated. Broad dollar = equal-weighted mean of the 14 currencies.

Outputs (data/tariff_consolidated/results/):
  tm_lags.csv        U.S. announcement -> foreign announcement, calendar days and fixings, new / implementation
  tm_prenews.csv     how much of the calendar-day impact effect precedes the news
  tm_paths.csv       fixing-aligned paths h = 0..20 for lam_avg(0), lam_avg(1), del_avg, lam_rel(.), del_rel by set
  tm_change.csv      tests of changes in del_avg and del_rel across horizons (jackknife covariance + loadings)
  tm_gap.csv         fitted gap between retaliated and unretaliated announcements at given tariff sizes, d_R + tau del_avg
  tm_groupmeans.csv  mean event-level change after escalations, by retaliation status
  tm_phases.csv      event by event: before / at / after the foreign announcement, separable events
  tm_realigned.csv   broad dollar and relative response in event time around the foreign announcement
  tm_realigned_tests.csv  means over events with placebo p-values from non-announcement dates
  tm_overlap.csv     later U.S. tariff and foreign announcements inside the 20-fixing window of each event
  tm_influence.csv   leave-one-out influence for the change in del_avg
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import cs_adjust as ADJ  # noqa: E402
import cs_common as C  # noqa: E402
import cs_estimate as E  # noqa: E402
import cs_results as S  # noqa: E402
import ri_models as M  # noqa: E402
from cs_common import F, LP, A  # noqa: E402

# foreign announcements of new measures that fall in a later fixing window than the U.S. announcement they answer.
# boe = 1: the U.S. event is classified as retaliated; boe = 0: answered, but classified as unretaliated (supplementary).
SEP = [("2018-03-01", "2018-03-07", "EU", 1), ("2018-08-01", "2018-08-03", "China", 1),
       ("2019-05-06", "2019-05-13", "China", 1), ("2019-05-10", "2019-05-13", "China", 1),
       ("2018-06-15", "2018-06-18", "China", 0), ("2019-08-13", "2019-08-23", "China", 0)]
OTHER = {"2018-03-07": "Cohn resigns (evening of 6 March)", "2018-08-03": "U.S. payrolls, 08:30 ET",
         "2019-05-13": "Trump tweets at 06:40 ET", "2018-06-18": "",
         "2019-08-23": "Powell at Jackson Hole, 10:00 ET; Trump tweets from 09:01 ET"}


def levels(adj=True):
    """Daily (adjusted) log levels, calendar of F.fx(), 14 currencies."""
    D = F.data()
    L = D.L - (ADJ.phi("base") if adj else 0.0)
    return pd.DataFrame(L, index=F.fx().index, columns=D.ccy)


def lags():
    ut = C.us_times().set_index("date")
    rt = C.ret_times()
    cl = pd.read_csv(C.p_res("r_classification.csv"), parse_dates=["date"]).set_index("date")
    cal = F.fx().index
    hol = ~pd.Index(cal).isin(_fixing_days())
    work = cal[~hol]
    rt["us_time_et"] = rt["date"].map(ut["time_et"])
    rt["us_first_fixing"] = rt["date"].map(ut["first_fixing"])
    rt["tau_bar"] = rt["date"].map(cl["tau_bar"])
    pos = lambda d: work.get_indexer(pd.DatetimeIndex(d), method="bfill")  # noqa: E731
    rt["lag_fixings"] = pos(rt["foreign_first_fixing"]) - pos(rt["us_first_fixing"])
    rt["lag_calendar_days"] = (rt["foreign_date"] - rt["date"]).dt.days
    rt["genuine_new"] = (rt["kind"] == "new") & (rt["response_to_event"] == "yes")
    rt["separable"] = rt["genuine_new"] & (rt["lag_fixings"] > 0)
    rt.to_csv(C.p_res("tm_lags.csv"), index=False)
    return rt


def _fixing_days():
    raw = pd.read_csv(os.path.join(C.FINCTRL, "raw", "fred_DEXJPUS.csv"), na_values=".").dropna()
    return pd.DatetimeIndex(pd.to_datetime(raw.iloc[:, 0]))


def prenews():
    """Split of the calendar-day h = 0 response by whether the news came before or after the noon fixing of day t
    (for the latter the window t-1 -> t closes before the news), and lead coefficients in fixing-aligned time."""
    ut = C.us_times().set_index("date")
    D = C.with_r(F.data(), "boe")
    after = np.array([float(d in ut.index and ut.loc[d, "first_fixing"] > d) for d in D.dates])[:, None]
    out = []
    for lab, variant in (("adjusted", "base"), ("unadjusted", None)):
        Dy = ADJ.adjusted(D, variant) if variant else D
        o = E.context("base")
        c = o["ctx"]
        for grp, sel in (("all", np.ones_like(c.R)), ("R=0", 1 - c.R), ("R=1", c.R)):
            rg = [("after", c.tb * after * sel), ("before", c.tb * (1 - after) * sel)]
            if grp != "all":
                rg += [("oth", c.tb * (1 - sel)), ("d_R", c.R)]
            for h in (0, 1):
                v = np.array([LP.fit(A.AvgData(Dy), rg, h, "unit", rows=c.rows & (D.dates != g if g is not None else True))["b"][:2]
                              for g in [None] + c.events])
                for i, nm in enumerate(("news after the fixing", "news before the fixing")):
                    out.append(dict(outcome=lab, group=grp, h=h, regressor=nm, **S.jk_vec(v[:, i])))
        # leads in fixing-aligned time: change over the k fixings before the last one preceding the news
        o = E.context("fix")
        c, Da = o["ctx"], o["D"]
        Dya = ADJ.adjusted(Da, variant) if variant else Da
        for k in (1, 5):
            rep = M.replicates(c, "M2", ("avg",), [-1 - k], Dya)
            rep1 = M.replicates(c, "M1", ("avg",), [-1 - k], Dya)
            for nm, r in (("M1 lam_avg", rep1["M1_avg|%d|lam_avg" % (-1 - k)]), ("M2 lam_avg(0)", rep["M2_avg|%d|lam_avg" % (-1 - k)]),
                          ("M2 del_avg", rep["M2_avg|%d|del_avg" % (-1 - k)])):
                out.append(dict(outcome=lab, group=nm, h=-k, regressor="change over the %d fixings before the news" % k, **S.jk_vec(-r.values)))
    pd.DataFrame(out).to_csv(C.p_res("tm_prenews.csv"), index=False)


PSTATS = ["M2 lam_avg(0)", "M2 lam_avg(1)", "M2 del_avg", "M2 lam_rel(0)", "M2 lam_rel(1)", "M2 del_rel"]
SETLAB = {"fix": "fixing-aligned baseline", "base": "calendar-day dating", "fix_unadj": "fixing-aligned, unadjusted",
          "fix_ver": "re-dated only if the clock time is verified",
          "t_distinct": "retaliated: separable only", "t_same": "retaliated: non-separable only",
          "t_genuine": "retaliated: new foreign measures only", "t_noimpl": "without implementation dates",
          "t_future": "control for later U.S. tariffs", "t_no1908": "without August-September 2019",
          "t_noautos": "without 23 May 2018", "t_nomar1": "without 1 March 2018"}


def paths_changes():
    P, Ch = [], []
    for s, lab in SETLAB.items():
        R = S.load(s)
        for h in range(0, 21):
            f = S.stat_fns([h])
            for n in PSTATS:
                P.append(dict(set=s, label=lab, h=h, stat=n, **S.jkv(R, f[n])))
        for coef, kind in (("del_avg", "avg"), ("del_rel", "rel")):
            fn = {k: S.avg_fn("M2", kind, coef, hs) for k, hs in C.RANGES.items()}
            for k in ("impact", "1-5", "6-10", "11-20"):
                Ch.append(dict(set=s, label=lab, coef=coef, test=k, **S.jkv(R, fn[k])))
            for a, b in (("1-5", "impact"), ("6-10", "impact"), ("11-20", "impact"), ("11-20", "6-10")):
                Ch.append(dict(set=s, label=lab, coef=coef, test="%s minus %s" % (a, b),
                               **S.jkv(R, lambda r, a=a, b=b: fn[a](r) - fn[b](r))))
            fs = [lambda r, a=a, b=b: fn[a](r) - fn[b](r) for a, b in (("1-5", "impact"), ("6-10", "1-5"), ("11-20", "6-10"))]
            W, p, G = S.jk_wald(R, fs)
            Ch.append(dict(set=s, label=lab, coef=coef, test="constant over 0, 1-5, 6-10, 11-20 (F)", est=W, p=p, G=G))
    pd.DataFrame(P).to_csv(C.p_res("tm_paths.csv"), index=False)
    pd.DataFrame(Ch).to_csv(C.p_res("tm_change.csv"), index=False)


def gaps():
    """Level difference R = 1 minus R = 0 implied by M2 at a tariff size tau (includes the retaliated-day intercept)."""
    cl = pd.read_csv(C.p_res("r_classification.csv"), parse_dates=["date"])
    x = cl[(cl["tau_bar"] > 0.1)]
    typ = float(x["tau_bar"].mean())
    out = []
    for s in ("base", "fix", "fix_unadj"):
        R = S.load(s)
        for tl, tb in (("typical", typ), ("0.2", 0.2), ("0.7", 0.7)):
            for lab, hs in [("h%d" % h, [h]) for h in range(21)] + list(C.RANGES.items()):
                fn = lambda r, hs=hs, tb=tb: S.avg_fn("M2", "avg", "d_R", hs)(r) + tb * S.avg_fn("M2", "avg", "del_avg", hs)(r)  # noqa: E731
                out.append(dict(set=s, tau=tl, tau_value=tb, horizon=lab, **S.jkv(R, fn)))
    pd.DataFrame(out).to_csv(C.p_res("tm_gap.csv"), index=False)
    ut = C.us_times().set_index("date")["first_fixing"]
    rows = []
    for oc, adj in (("adjusted", True), ("unadjusted", False)):
        eq = levels(adj).mean(axis=1)
        for r in x.itertuples():
            q = eq.index.get_loc(ut[r.date])
            b = eq.iloc[q - 1]
            rows.append(dict(outcome=oc, date=r.date, R_boe=r.R_boe, tau_bar=r.tau_bar,
                             **{k: eq.iloc[[q + h for h in hs]].mean() - b for k, hs in C.RANGES.items()}))
    e = pd.DataFrame(rows)
    e.to_csv(C.p_res("tm_eventlevel.csv"), index=False)
    out = []
    for (oc, g), z in e.groupby(["outcome", "R_boe"]):
        for k in C.RANGES:
            out.append(dict(outcome=oc, R_boe=g, horizon=k, n=len(z), mean=z[k].mean(), se=z[k].std(ddof=1) / np.sqrt(len(z)),
                            mean_tau=z["tau_bar"].mean()))
    pd.DataFrame(out).to_csv(C.p_res("tm_groupmeans.csv"), index=False)


def _tau():
    D = F.data()
    t = pd.DataFrame(D.tau, index=D.dates, columns=D.ccy)
    return t


def rel_slope(de, tau):
    tt = tau - tau.mean()
    return float((tt * de).sum() / (tt ** 2).sum())


def realigned():
    """Event time k around the first fixing a after the foreign announcement; level at k = -1 is the last fixing before it."""
    ut = C.us_times().set_index("date")["first_fixing"]
    T = _tau()
    rows, ph = [], []
    P0 = pd.read_csv(C.p_res("tm_paths.csv"))
    lam0 = P0[(P0["set"] == "fix") & (P0["stat"] == "M2 lam_avg(0)")].set_index("h")["est"]
    for adj in (True, False):
        L = levels(adj)
        Lf = L[L.index.isin(_fixing_days())]
        eq = Lf.mean(axis=1)
        for us, fo, who, boe in SEP:
            f, a = ut[pd.Timestamp(us)], pd.Timestamp(fo)
            i, j = Lf.index.get_loc(f), Lf.index.get_loc(a)
            tau = T.loc[pd.Timestamp(us)]
            tb = float(tau.mean())
            for k in range(-10, 21):
                de = Lf.iloc[j + k] - Lf.iloc[j - 1]
                rows.append(dict(outcome="adjusted" if adj else "unadjusted", us=us, foreign=fo, who=who, boe=boe, k=k,
                                 in_window=(j + k) >= i - 1, eq=float(eq.iloc[j + k] - eq.iloc[j - 1]),
                                 rel=rel_slope(de, tau)))
            seg = {"pre": (i - 1, j - 1), "day": (j - 1, j), "post5": (j - 1, j + 4), "post10": (j - 1, j + 9), "post20": (j - 1, j + 19)}
            r = dict(outcome="adjusted" if adj else "unadjusted", us=us, foreign=fo, who=who, boe=boe, tau_bar=tb,
                     us_fix=f.date().isoformat(), lag=j - i, other_news=OTHER[fo])
            for nm, (x, y) in seg.items():
                de = Lf.iloc[y] - Lf.iloc[x]
                r["eq_" + nm] = float(eq.iloc[y] - eq.iloc[x])
                r["rel_" + nm] = rel_slope(de, tau)
                r["n_" + nm] = y - x
            r["bench_pre"] = float(lam0[j - i - 1]) * tb      # what an unretaliated announcement of that size implies
            ph.append(r)
    pd.DataFrame(rows).to_csv(C.p_res("tm_realigned.csv"), index=False)
    ph = pd.DataFrame(ph)
    ph.to_csv(C.p_res("tm_phases.csv"), index=False)

    # means with placebo p-values: random dates outside [g-1, g+10] of any announcement, same segment lengths
    rng = np.random.default_rng(7)
    out = []
    ev = F.events(F.data())
    for oc, adj in (("adjusted", True), ("unadjusted", False)):
        L = levels(adj)
        Lf = L[L.index.isin(_fixing_days())].loc["2017-07-01":"2021-03-31"]
        eq = Lf.mean(axis=1)
        bad = ADJ.AD.event_mask(Lf.index, [e for e in ev if e in Lf.index], 1, 10)
        ok = np.where(~bad)[0]
        for grp, sel in (("classified as retaliated (3 dates)", ph["boe"] == 1), ("all separable (5 dates)", ph["boe"] >= 0)):
            z = ph[(ph["outcome"] == oc) & sel].copy()
            # one observation per foreign announcement; the 6 and 10 May events share one
            zf = z.sort_values("us").groupby("foreign").last()
            for v, kk in (("day", 1), ("post5", 5), ("post10", 10), ("post20", 20)):
                x = zf["eq_" + v].values
                cand = ok[ok + kk < len(eq)]
                draws = np.array([[eq.iloc[s + kk] - eq.iloc[s] for s in rng.choice(cand, len(x))] for _ in range(4000)]).mean(axis=1)
                out.append(dict(outcome=oc, group=grp, segment=v, n=len(x), mean=x.mean(), min=x.min(), max=x.max(),
                                placebo_sd=draws.std(), p=float((np.abs(draws - draws.mean()) >= abs(x.mean() - draws.mean())).mean())))
                xr = zf["rel_" + v].values
                out.append(dict(outcome=oc, group=grp, segment="rel_" + v, n=len(x), mean=xr.mean(), min=xr.min(), max=xr.max()))
            pre = z.groupby("foreign").first()
            lens = pre["n_pre"].values
            draws = np.array([np.mean([eq.iloc[s + n] - eq.iloc[s] for s, n in zip(rng.choice(ok[ok + 10 < len(eq)], len(lens)), lens)]) for _ in range(4000)])
            m = pre["eq_pre"].mean()
            out.append(dict(outcome=oc, group=grp, segment="pre", n=len(pre), mean=m, min=pre["eq_pre"].min(), max=pre["eq_pre"].max(),
                            placebo_sd=draws.std(), p=float((np.abs(draws - draws.mean()) >= abs(m - draws.mean())).mean())))
            out.append(dict(outcome=oc, group=grp, segment="rel_pre", n=len(pre), mean=pre["rel_pre"].mean(), min=pre["rel_pre"].min(), max=pre["rel_pre"].max()))
            # per-day speed after minus before the announcement (5 fixings from the announcement on)
            d = (zf["eq_post5"] / 5).values - (pre["eq_pre"] / pre["n_pre"]).values
            out.append(dict(outcome=oc, group=grp, segment="daily change after minus before", n=len(d), mean=d.mean(), min=d.min(), max=d.max()))
    pd.DataFrame(out).to_csv(C.p_res("tm_realigned_tests.csv"), index=False)


def overlap():
    ut = C.us_times().set_index("date")["first_fixing"]
    cl = pd.read_csv(C.p_res("r_classification.csv"), parse_dates=["date"])
    cl = cl[cl["tau_bar"].notna()]
    act = pd.read_csv(os.path.join(C.SHOCKS, "corrected", "event_actions.csv"), parse_dates=["event_date"])
    fo = act[(act["side"] == "RoW")].groupby("event_date")["economy"].agg(lambda x: "/".join(sorted(set(x))))
    cal = F.fx().index
    rows = []
    for r in cl.itertuples():
        f = ut[r.date]
        p = cal.get_loc(f)
        row = dict(date=r.date, first_fixing=f, R_boe=r.R_boe, tau_bar=r.tau_bar)
        for H in (5, 10, 20):
            later = [x for x in cl.itertuples() if 0 < cal.get_loc(ut[x.date]) - p <= H]
            row["us_%d" % H] = ";".join(x.date.strftime("%d %b %y") for x in later)
            row["us_tau_%d" % H] = sum(x.tau_bar for x in later)
            row["n_us_%d" % H] = len(later)
        fl = [(d, e) for d, e in fo.items() if 0 <= cal.get_loc(d) - p <= 20]
        row["foreign_20"] = ";".join("%s %s" % (d.strftime("%d %b"), e) for d, e in fl)
        rows.append(row)
    pd.DataFrame(rows).to_csv(C.p_res("tm_overlap.csv"), index=False)


def influence():
    out = []
    for s in ("base", "fix"):
        R = S.load(s).rep
        f = {k: S.avg_fn("M2", "avg", "del_avg", hs) for k, hs in C.RANGES.items()}
        for nm, fn in (("impact", f["impact"]), ("11-20", f["11-20"]), ("11-20 minus impact", lambda r: f["11-20"](r) - f["impact"](r))):
            v = pd.Series(fn(R), index=R.index)
            d = (v["none"] - v.drop("none")).sort_values(key=np.abs, ascending=False)
            for k, (ev, x) in enumerate(d.head(5).items()):
                out.append(dict(set=s, stat=nm, full=v["none"], rank=k + 1, event=ev, influence=x, without=v[ev],
                                min_loo=v.drop("none").min(), max_loo=v.drop("none").max()))
    pd.DataFrame(out).to_csv(C.p_res("tm_influence.csv"), index=False)


def main():
    lags()
    prenews()
    paths_changes()
    gaps()
    realigned()
    overlap()
    influence()
    print("timing done")


if __name__ == "__main__":
    main()
