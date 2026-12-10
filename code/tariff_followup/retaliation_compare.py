"""Foreign retaliation announcements, 2018-20 vs 2025 (section 3.2).

Common window for both episodes: the Fed H.10 noon-to-noon window that first reflects the announcement
(announcement time from inputs/announcement_times.csv where available; otherwise the database date with the
announcement assumed before noon ET, which holds for Beijing-daytime MOFCOM/SCTC notices). For 2025 the
hourly short window is reported as well.

For each announcement: s by the retaliator (pp of its imports from the U.S.), s_bar = s / 14, the
equal-weighted USD move e_bar, the USD move against the retaliator, against the other 13 currencies,
and the retaliator's differential (retaliator - others). 'isolated' = no U.S. tariff news (U.S. event day in
the database or a U.S. unit in units_2025.csv) in the same window.

Summary statistics avoid per-event ratios: episode means and medians of e_bar and of the differential, and
the cross-event slope of e_bar on s_bar (OLS through the origin) with an event-level (HC1) s.e.
"""
import os

import numpy as np
import pandas as pd

import actions as AC
import fu_common as F

CCY = AC.CCY
RESP = {"CN": "CNY", "EU": "EUR", "CA": "CAD", "MX": "MXN"}


# Other major news in the window (contemporaneous sources in announcement_times.csv), same definition as 2025
OTHER_NEWS_2018 = {"EU180307": "Cohn resignation (evening Mar 6) signals the steel tariffs will proceed",
                   "CN180803": "U.S. payrolls 08:30 ET",
                   "CN190513": "Trump tweets (06:40 ET) warning China not to retaliate"}


def times():
    p = os.path.join(F.INPUTS, "announcement_times.csv")
    return pd.read_csv(p) if os.path.exists(p) else pd.DataFrame()


def events_2018(at, tm):
    """Foreign retaliation announcements (news, s > 0) in 2018-20 from the corrected database."""
    fx = F.fx()
    P = F.panel("corrected")
    day = P["day"]
    us_days = set(day.index[day["us_event"]])
    a = at[(at["side"] != "US") & (at["event_date"] < "2021-01-01")].copy()
    rows = []
    for r in a.itertuples():
        c = RESP.get(r.imposing)
        if c is None:
            continue
        s = getattr(r, c)
        if not (s > 0) or r.is_implementation:
            continue
        d = pd.Timestamp(r.event_date)
        # timing from announcement_times.csv: exact time, or an upper bound '<=HH:MM' (an upper bound before
        # noon fixes the window; one after noon gives a two-fixing window that brackets both possibilities)
        t_note, mode = "database date; assumed before noon ET", "before"
        if len(tm):
            m = tm[(tm["side"].astype(str) == r.imposing) & pd.to_datetime(tm["date_et"]).between(d - pd.Timedelta(days=3), d + pd.Timedelta(days=1))]
            m = m[m["date_et"] < "2021-01-01"]
            if len(m):
                mm = m.iloc[(pd.to_datetime(m["date_et"]) - d).abs().argsort().iloc[0]]
                exact = mm["time_et"] if isinstance(mm["time_et"], str) and ":" in mm["time_et"] else None
                bound = str(mm["earliest_public_time_et"]).replace("<=", "") if str(mm["earliest_public_time_et"]).startswith("<=") else None
                d = pd.Timestamp(mm["date_et"])
                if exact:
                    t = pd.Timestamp(mm["date_et"] + " " + exact)
                    mode = "before" if t.hour < 12 else "after"
                    t_note = "%s %s ET" % (mm["date_et"], exact)
                elif bound:
                    t = pd.Timestamp(mm["date_et"] + " " + bound)
                    mode = "before" if t.hour < 12 else "straddle"
                    t_note = "%s by %s ET" % (mm["date_et"], bound)
                else:
                    t_note = "%s, time unknown; assumed before noon ET" % mm["date_et"]
        cal = fx.index
        k = cal.searchsorted(d, side="left" if mode == "before" else "right")
        d0, d1 = cal[k - 1], cal[k]
        if mode == "straddle":
            d0 = cal[cal.searchsorted(d, side="left") - 1]
        e = np.array([fx.loc[d1, "e_" + x] - fx.loc[d0, "e_" + x] for x in CCY])
        i = CCY.index(c)
        others = np.delete(e, i)
        us_in = any((u > d0) and (u <= d1) for u in us_days) or r.action_id in OTHER_NEWS_2018
        rows.append(dict(episode="2018-20", action_id=r.action_id, retaliator=r.imposing, ccy=c, date=r.event_date,
                         timing=t_note, h10_from=d0.date().isoformat(), h10_to=d1.date().isoformat(), s=s, s_bar=s / F.N1,
                         e_bar=e.mean(), e_retaliator=e[i], e_others=others.mean(), diff_retaliator=e[i] - others.mean(),
                         isolated=int(not us_in), other_news=OTHER_NEWS_2018.get(r.action_id, ""), products=r.products))
    return pd.DataFrame(rows)


def events_2025(ev, content):
    rows = []
    r = ev[(ev["retaliation"] == 1) & (ev["s_bar"] > 0)]
    for w in ("short", "h10", "24h"):
        for u in r[r["window"] == w].itertuples():
            cont = content.set_index("unit_id").loc[u.unit_id]
            svec = np.array([cont["s_" + c] for c in CCY])
            i = int(np.argmax(np.abs(svec)))
            bil = BIL[(BIL.unit_id == u.unit_id) & (BIL.window == w)].set_index("currency")["e"]
            e = bil.reindex(CCY).values
            others = np.delete(e, i)
            rows.append(dict(episode="2025", window=w, action_id=u.unit_id, retaliator=CCY[i], ccy=CCY[i], date=u.time_et,
                             s=svec[i], s_bar=svec.mean(), e_bar=np.nanmean(e), e_retaliator=e[i], e_others=np.nanmean(others),
                             diff_retaliator=e[i] - np.nanmean(others),
                             isolated=u.isolated_h10 if w == "h10" else u.isolated, products=u.description,
                             h10_from=u.h10_from, h10_to=u.h10_to, ES_pct=u.ES_pct, TNX_bp=u.TNX_bp))
    return pd.DataFrame(rows)


def slope(x, y):
    ok = ~np.isnan(x) & ~np.isnan(y)
    x, y = x[ok], y[ok]
    n = len(x)
    if n < 2:
        return np.nan, np.nan, n
    b = (x @ y) / (x @ x)
    u = y - b * x
    se = np.sqrt(n / (n - 1) * ((x ** 2) @ (u ** 2))) / (x @ x)
    return b, se, n


def summarize(df):
    out = []
    for (ep, w, iso), g in df.groupby(["episode", "window", "isolated_only"]):
        b, se, n = slope(g["s_bar"].values, g["e_bar"].values)
        bd, sed, _ = slope(g["s"].values, g["diff_retaliator"].values)
        out.append(dict(episode=ep, window=w, sample="isolated only" if iso else "all", n=len(g),
                        mean_s=g["s"].mean(), mean_e_bar=g["e_bar"].mean(), median_e_bar=g["e_bar"].median(),
                        share_e_bar_negative=(g["e_bar"] < 0).mean(),
                        mean_diff_retaliator=g["diff_retaliator"].mean(), median_diff_retaliator=g["diff_retaliator"].median(),
                        slope_e_bar_per_pp_sbar=b, se_slope=se, slope_diff_per_pp_s=bd, se_slope_diff=sed))
    return pd.DataFrame(out)


BIL = None


def main():
    global BIL
    at = pd.read_csv(os.path.join(F.INTER, "action_bilateral_corrected.csv"))
    tm = times()
    e18 = events_2018(at, tm)
    e18["window"] = "h10"
    ev = pd.read_csv(os.path.join(F.INTER, "events_2025.csv"))
    BIL = pd.read_csv(os.path.join(F.INTER, "events_2025_bilateral.csv"))
    content = pd.read_csv(os.path.join(F.INTER, "units_2025_content.csv"))
    e25 = events_2025(ev, content)
    allr = pd.concat([e18, e25], ignore_index=True)
    allr.to_csv(os.path.join(F.RESULTS, "retaliation_events.csv"), index=False)
    parts = []
    for iso in (False, True):
        g = allr if not iso else allr[allr["isolated"] == 1]
        parts.append(g.assign(isolated_only=iso))
    summ = summarize(pd.concat(parts))
    summ.to_csv(os.path.join(F.RESULTS, "retaliation_summary.csv"), index=False)
    return allr, summ


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    a, s = main()
    pd.set_option("display.width", 250)
    print(a[["episode", "window", "action_id", "date", "s", "s_bar", "e_bar", "e_retaliator", "e_others", "diff_retaliator", "isolated"]].round(3).to_string())
    print(s.round(3).to_string())
