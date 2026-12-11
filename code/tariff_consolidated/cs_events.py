"""Descriptive event-level data: the 2018-20 retaliation classification, broad dollar moves around U.S. tariff
announcements in both episodes, the 2025 chronology and 2025 relative treatment.

Baseline exchange rates are financially adjusted (cs_adjust) in both episodes; the unadjusted versions are stored
with the suffix _un. 2025 uses the 2018-20 loadings; loadings trained on 2022-24 are a check (y25_fit.csv, _alt).
Dollar indices (all 100 log foreign per USD, so + = USD appreciation; changes in %):
  eq     equal-weighted mean of the 14 panel currencies
  trade  U.S.-import-weighted mean of the same currencies (tariff_panel trade weights, by episode)
  maj    EUR, JPY, CHF, GBP (equal weights)
  emc    CAD, MXN, KRW, TWD, INR, BRL, AUD, THB, MYR (emerging-market and commodity currencies)
Daily data are the H.10 noon New York fixings. Windows are aligned with the news: f is the first fixing after the
announcement, so every window starts at the last fixing before it.
  d0  f-1 -> f      d1  f-1 -> f+1      d5  f-1 -> f+5
Intraday (3-hour) moves of the 2025 unit database cannot be adjusted (no intraday VIX or partner yields).
Outputs: data/tariff_consolidated/results/{r_*,ev*,y25_*}.csv
"""
import os

import numpy as np
import pandas as pd

import cs_adjust as ADJ
import cs_common as C
import cs_results as S
from cs_common import F, A

WIN = {"d0": (-1, 0), "d1": (-1, 1), "d5": (-1, 5)}
IDX = ["eq", "trade", "maj", "emc"]
FU_INT = os.path.join(C.FOLLOWUP, "intermediate")


# ----------------------------------------------------------------------------- daily indices
def trade_w():
    ccy = [c[2:] for c in F.fx().columns if c.startswith("e_")]
    tw = A.trade_weights(ccy)
    return {ep: (s / s.sum()) for ep, s in tw.items()}


def daily_indices(episode, adj="base"):
    """adj: None (unadjusted), 'base' or, for 2025, 'y2224' (loadings)."""
    fx = F.fx()
    cols = [c for c in fx.columns if c.startswith("e_")]
    e = fx[cols].copy()
    if adj:
        assert [c[2:] for c in cols] == ADJ.AD.C.CCY
        e = e - (ADJ.phi25(adj) if episode == "2025" else ADJ.phi(adj))
        e = e[e.notna().all(axis=1)]
    e.columns = [c[2:] for c in cols]
    bd = pd.bdate_range(e.index.min(), e.index.max())
    e = e.reindex(bd).ffill(limit=5)
    w = trade_w()[episode].reindex(e.columns)
    out = pd.DataFrame({"eq": e.mean(axis=1, skipna=False), "trade": (e * w).sum(axis=1, min_count=len(w)),
                        "maj": e[C.MAJORS].mean(axis=1), "emc": e[C.EMCOM].mean(axis=1)})
    return out, e


def window_moves(lev, t, suffix=""):
    i = lev.index.get_indexer([t])[0]
    out = {}
    for w, (a, b) in WIN.items():
        d = lev.iloc[i + b] - lev.iloc[i + a]
        for k in lev.columns:
            out["%s_%s%s" % (k, w, suffix)] = float(d[k])
    return out


def roll(d):
    d = pd.Timestamp(d)
    return d if d.weekday() < 5 else d + pd.offsets.BDay(1)


# ----------------------------------------------------------------------------- 2018-20 classification
def classification():
    D = F.data()
    Dn = F.data("corrected_news")
    tb = pd.Series(D.avg(D.tau), index=D.dates)
    tbn = pd.Series(Dn.avg(Dn.tau), index=Dn.dates)
    u = C.us_events()
    g = pd.read_csv(os.path.join(C.RETINT, "intermediate", "gamma_narr.csv"), parse_dates=["date"]).set_index("date")
    act = pd.read_csv(os.path.join(C.SHOCKS, "corrected", "event_actions.csv"), parse_dates=["event_date"])
    act = act[act["side"] == "US"]
    fb = act.groupby("event_date").apply(lambda a: "Added U.S. event (corrected database): " + "; ".join(
        "%s, %s" % (r["action_type"], r["products"]) for _, r in a.iterrows()), include_groups=False)
    rows = []
    for d, x in u.groupby("event_date"):
        rows.append(dict(date=d, legs=";".join(map(str, x["leg"])), scope=";".join(sorted(set(map(str, x["us_scope"])))),
                         description=g["description"].get(d) if isinstance(g["description"].get(d), str) else fb.get(d, ""), tau_bar=tb.get(d, np.nan), tau_bar_news=tbn.get(d, np.nan),
                         implementation_only=bool(x["all_implementation"].all()),
                         R_boe=x["R_boe"].max(), R_boe_source=x["R_boe_source"].iloc[0],
                         author_marker=";".join(map(str, x["author_marker_filled"])),
                         R_targeted=x["retaliation_targeted"].max(), R_window=x["retaliation_window"].max(),
                         R_narrative=x["retaliation_narrative"].max(), R_gamma=float(g["gamma"].get(d, 0) > 0),
                         gamma=g["gamma"].get(d, np.nan),
                         responders=";".join(sorted(set(";".join(map(str, x["window_responders"].fillna(""))).split(";")) - {""}))))
    c = pd.DataFrame(rows)
    c["direction"] = np.where(c["tau_bar"] > 0, "escalation", np.where(c["tau_bar"] < 0, "de-escalation", "zero/unresolved"))
    c.loc[c["tau_bar"].isna(), "direction"] = "unresolved"
    c.to_csv(C.p_res("r_classification.csv"), index=False)

    ok = c[c["tau_bar"].notna()]
    summ = []
    for lab, s in (("all", ok), ("R=0", ok[ok["R_boe"] == 0]), ("R=1", ok[ok["R_boe"] == 1])):
        summ.append(dict(group=lab, n=len(s), escalations=int((s["tau_bar"] > 0).sum()),
                         deescalations=int((s["tau_bar"] < 0).sum()), china_only=int((s["scope"] == "China").sum()),
                         world=int(s["scope"].str.contains("World").sum()), implementation_only=int(s["implementation_only"].sum()),
                         mean_tau=s["tau_bar"].mean(), median_tau=s["tau_bar"].median(), mean_abs_tau=s["tau_bar"].abs().mean(),
                         sum_abs_tau=s["tau_bar"].abs().sum(), max_tau=s["tau_bar"].max(), min_tau=s["tau_bar"].min(),
                         sum_sq_tau=(s["tau_bar"] ** 2).sum(),
                         mean_abs_tau_rel=np.nan))
    # relative-treatment variation by group: sum over events and currencies of tau~^2
    tt = pd.DataFrame(D.dev(D.tau), index=D.dates)
    for r in summ:
        s = ok if r["group"] == "all" else ok[ok["R_boe"] == (1 if r["group"] == "R=1" else 0)]
        r["sum_sq_tau_rel"] = float((tt.loc[s["date"]] ** 2).sum().sum())
        r.pop("mean_abs_tau_rel")
    pd.DataFrame(summ).to_csv(C.p_res("r_summary.csv"), index=False)

    agr = []
    for k in ("R_targeted", "R_window", "R_narrative", "R_gamma"):
        agr.append(dict(alt=k, n_retaliated=int(ok[k].sum()), agree=int((ok[k] == ok["R_boe"]).sum()), n=len(ok),
                        boe1_alt0=";".join(ok.loc[(ok["R_boe"] == 1) & (ok[k] == 0), "date"].dt.strftime("%Y-%m-%d")),
                        boe0_alt1=";".join(ok.loc[(ok["R_boe"] == 0) & (ok[k] == 1), "date"].dt.strftime("%Y-%m-%d"))))
    pd.DataFrame(agr).to_csv(C.p_res("r_agreement.csv"), index=False)
    return c


# ----------------------------------------------------------------------------- event-level dollar moves
def ev2018(c):
    lev, lun = daily_indices("2018-2020")[0], daily_indices("2018-2020", None)[0]
    ff = C.us_times().set_index("date")["first_fixing"]
    rows = []
    for _, r in c[c["tau_bar"].notna()].iterrows():
        f = ff[r["date"]]
        rows.append(dict(date=r["date"], first_fixing=f, tau_bar=r["tau_bar"], R_boe=r["R_boe"], scope=r["scope"],
                         implementation_only=r["implementation_only"], **window_moves(lev, f), **window_moves(lun, f, "_un")))
    out = pd.DataFrame(rows)
    out["group"] = np.where(out["R_boe"] == 1, "2018-20 retaliated", "2018-20 unretaliated")
    out.to_csv(C.p_res("ev2018_dollar.csv"), index=False)
    return out


def ev2025():
    lev, e = daily_indices("2025")
    lun, _ = daily_indices("2025", None)
    lal, _ = daily_indices("2025", "y2224")
    ev = pd.read_csv(os.path.join(FU_INT, "events_2025.csv"))
    con = pd.read_csv(os.path.join(FU_INT, "units_2025_content.csv")).set_index("unit_id")
    w = trade_w()["2025"]
    base = ev.drop_duplicates("unit_id").set_index("unit_id")
    rows, bil = [], []
    for u, r in base.iterrows():
        a, f = pd.Timestamp(r["h10_from"]), pd.Timestamp(r["h10_to"])
        x = dict(unit_id=u, kind=r["kind"], phase=r["phase"], description=r["description"], time_et=r["time_et"],
                 calendar_date=r["calendar_date"], tau_bar=r["tau_bar"], s_bar=r["s_bar"], affected=r["affected"],
                 isolated_h10=r["isolated_h10"], h10_from=r["h10_from"], h10_to=r["h10_to"])
        for L_, suf in ((lev, ""), (lun, "_un"), (lal, "_alt")):
            if f + pd.offsets.BDay(5) <= L_.index[-1]:
                x.update(window_moves(L_, f, suf))
            if f in L_.index:
                d = L_.loc[f] - L_.loc[a]
                x.update({"%s_h10%s" % (k, suf): float(d[k]) for k in IDX})
        z = ev[(ev["unit_id"] == u) & (ev["window"] == "short")]
        if len(z):
            z = z.iloc[0]
            x.update(eq_short=z["e_bar"], maj_short=z["e_majors"], emc_short=z["e_em_commodity"], cny_short=z["e_CNY"],
                     tgt_minus_byst_short=z["diff_targets_minus_bystanders"])
        tau = pd.Series({c: con.loc[u, "tau_" + c] for c in e.columns})
        if f in e.index:
            de = e.loc[f] - e.loc[a]
            hit = tau.abs() > 0.05
            if hit.any() and not hit.all():
                x["tgt_minus_byst_h10"] = float(de[hit].mean() - de[~hit].mean())
            for c in e.columns:
                bil.append(dict(unit_id=u, h10_from=r["h10_from"], h10_to=r["h10_to"], ccy=c, tau=tau[c], e=de[c]))
        rows.append(x)
    out = pd.DataFrame(rows)
    out["group"] = np.where(out["kind"] == "us_escalation", "2025 U.S. escalations", "2025 other")
    out.to_csv(C.p_res("ev2025_dollar.csv"), index=False)
    pd.DataFrame(bil).to_csv(C.p_int("ev2025_bilateral_adj.csv"), index=False)
    return out, lev


def merge_windows(e25):
    """U.S. escalations sharing one fixing window are one observation (tariff changes added up)."""
    us = e25[(e25["tau_bar"].abs() > 0)].groupby("h10_to")["tau_bar"].sum()
    z = e25[(e25["kind"] == "us_escalation") & (e25["tau_bar"] > 0)].drop_duplicates("h10_to").copy()
    z["tau_bar"] = z["h10_to"].map(us)
    return z[z["tau_bar"] > 0]


def compare(e18, e25):
    """Group summaries of broad dollar moves: absolute and tariff-normalized (escalations only)."""
    G = [("2018-20 unretaliated", e18[(e18["R_boe"] == 0) & (e18["tau_bar"] > 0)]),
         ("2018-20 retaliated", e18[(e18["R_boe"] == 1) & (e18["tau_bar"] > 0)]),
         ("2025 U.S. escalations", merge_windows(e25))]
    rows = []
    for lab, g in G:
        for oc, suf in (("adjusted", ""), ("unadjusted", "_un"), ("adjusted, 2022-24 loadings", "_alt")):
            for idx in IDX:
                for w in ("d0", "d1", "d5"):
                    k = "%s_%s%s" % (idx, w, suf)
                    if k not in g:
                        continue
                    q = g.dropna(subset=[k])
                    y, x = q[k].values, q["tau_bar"].values
                    n = len(y)
                    slope = (x * y).sum() / (x ** 2).sum()
                    jk_s = np.array([np.delete(x * y, i).sum() / np.delete(x ** 2, i).sum() for i in range(n)])
                    rows.append(dict(outcome=oc, group=lab, index=idx, window=w, n=n, mean=y.mean(), se=y.std(ddof=1) / np.sqrt(n),
                                     median=np.median(y), share_up=(y > 0).mean(), mean_tau=x.mean(), median_tau=np.median(x),
                                     slope=slope, slope_se=np.sqrt((n - 1) / n * ((jk_s - jk_s.mean()) ** 2).sum()),
                                     slope_excl_max=np.delete(x * y, x.argmax()).sum() / np.delete(x ** 2, x.argmax()).sum()))
    out = pd.DataFrame(rows)
    out.to_csv(C.p_res("ev_compare.csv"), index=False)
    return out


# ----------------------------------------------------------------------------- 2025 chronology
PHASES = [("Jan 2 - Apr 2: escalation before Liberation Day", "2025-01-02", "2025-04-02"),
          ("Apr 2-8: Liberation Day to the eve of China 104%", "2025-04-02", "2025-04-08"),
          ("Apr 8-10: China 104%, then pause (China 125%)", "2025-04-08", "2025-04-10"),
          ("Apr 10-21: broad depreciation", "2025-04-10", "2025-04-21"),
          ("Apr 21-May 13: partial recovery, Geneva", "2025-04-21", "2025-05-13"),
          ("May 13-Jul 31: letters and deals", "2025-05-13", "2025-07-31")]


def chronology(lev):
    """Adjusted and unadjusted levels and phase changes. Ends 31 July 2025 (last Swiss yield)."""
    P = []
    for oc, adj in (("adjusted", "base"), ("unadjusted", None), ("adjusted, 2022-24 loadings", "y2224")):
        lv, e = daily_indices("2025", adj)
        z = lv.loc["2025-01-02":"2025-07-31"]
        (z - z.iloc[0]).to_csv(C.p_res({"adjusted": "y25_daily_levels.csv", "unadjusted": "y25_daily_levels_un.csv"}.get(oc, "y25_daily_levels_alt.csv")))
        for lab, a, b in PHASES:
            d, de = lv.loc[b] - lv.loc[a], e.loc[b] - e.loc[a]
            P.append(dict(outcome=oc, phase=lab, start=a, end=b, **{k: float(d[k]) for k in IDX}, **{c: float(de[c]) for c in ("CNY", "EUR", "JPY", "CAD", "MXN")},
                          n_up=int((de > 0).sum()), n_ccy=int(de.notna().sum())))
    pd.DataFrame(P).to_csv(C.p_res("y25_phases.csv"), index=False)
    _, e = daily_indices("2025", None)
    # hourly April zoom
    import fx_hourly as FH
    hh = FH.load()
    cols = ["e_" + c for c in [c for c in e.columns]]
    hh = hh[[c for c in cols if c in hh.columns]].loc["2025-03-28":"2025-04-25"].ffill().dropna()
    w = trade_w()["2025"]
    z = pd.DataFrame({"eq": hh.mean(axis=1), "trade": (hh * w.reindex([c[2:] for c in hh.columns]).values).sum(axis=1, min_count=hh.shape[1]),
                      "maj": hh[["e_" + c for c in C.MAJORS]].mean(axis=1), "emc": hh[["e_" + c for c in C.EMCOM]].mean(axis=1)})
    z = z.dropna()
    z = z - z.loc[:"2025-04-02 20:00"].iloc[-1]
    z.to_csv(C.p_res("y25_hourly_april.csv"))


def table2(e25):
    inp = pd.read_csv(os.path.join(C.INPUTS, "cs_2025_major_events.csv"))
    t = inp.merge(e25, on="unit_id", how="left")
    t.to_csv(C.p_res("y25_table2.csv"), index=False)
    return t


# ----------------------------------------------------------------------------- 2025 relative treatment
def rel2025(e25):
    """(a) Daily panel LP (M1, database event days, h = 0..20), adjusted and unadjusted. (b) Fixing windows: relative
    change on relative tariff change over the U.S. announcements, one observation per window x currency, jackknife by window."""
    import ri_models as M
    D = F.data(sample="2025")
    c = M.Ctx(D)
    out = []
    for oc, adj in (("adjusted", "base"), ("unadjusted", None), ("adjusted, 2022-24 loadings", "y2224")):
        Dy = ADJ.AD.outcome_data(D, D.L - ADJ.phi25(adj)) if adj else None
        rep = M.replicates(c, "M1", ("avg", "rel"), list(range(21)), Dy)
        R = S.Rep(rep)
        for lab in ("impact", "1-5", "6-10", "11-20"):
            for side in ("avg", "rel"):
                out.append(dict(outcome=oc, horizon=lab, side=side, **S.jkv(R, S.avg_fn("M1", side, "lam_" + side, C.RANGES[lab]))))
    pd.DataFrame(out).to_csv(C.p_res("y25_daily_paths.csv"), index=False)

    con = pd.read_csv(os.path.join(FU_INT, "units_2025_content.csv")).set_index("unit_id")
    rows = []
    for oc, adj in (("adjusted", "base"), ("unadjusted", None)):
        _, e = daily_indices("2025", adj)
        u = e25[e25["h10_to"].map(pd.Timestamp) <= pd.Timestamp("2025-07-31")]
        T = {}
        for r in u.itertuples():
            tau = np.array([con.loc[r.unit_id, "tau_" + x] for x in e.columns])
            if np.abs(tau).max() > 0.05:
                T.setdefault((r.h10_from, r.h10_to), []).append((r.unit_id, tau))
        W = []
        for (a, b), g in T.items():
            t = sum(x[1] for x in g)
            de = (e.loc[b] - e.loc[a]).values
            W.append((b, t - t.mean(), de - de.mean(), [x[0] for x in g], (np.abs(t) > 0.05)))
        cn = list(e.columns).index("CNY")
        for lab, keep in (("all windows with a U.S. tariff change", lambda w: True),
                          ("without Liberation Day", lambda w: "U21_apr2_liberation" not in w[3]),
                          ("without China-only changes", lambda w: not (w[4].sum() == 1 and w[4][cn]))):
            K = [w for w in W if keep(w)]
            num, den = np.array([(w[1] * w[2]).sum() for w in K]), np.array([(w[1] ** 2).sum() for w in K])
            v = np.r_[num.sum() / den.sum(), [(num.sum() - num[i]) / (den.sum() - den[i]) for i in range(len(K))]]
            rows.append(dict(outcome=oc, sample=lab, n_windows=len(K), **S.jk_vec(v)))
    pd.DataFrame(rows).to_csv(C.p_res("y25_windows_rel.csv"), index=False)


def main():
    c = classification()
    e18 = ev2018(c)
    e25, lev = ev2025()
    compare(e18, e25)
    chronology(lev)
    table2(e25)
    ADJ.fit25().to_csv(C.p_res("y25_fit.csv"), index=False)
    rel2025(e25)
    print("events done")


if __name__ == "__main__":
    main()
