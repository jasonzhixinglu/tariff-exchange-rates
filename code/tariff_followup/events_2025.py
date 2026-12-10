"""2025 event anatomy: announcement units, tariff content, and exchange-rate responses.

Input: inputs/units_2025.csv (one row per announcement unit; editable and documented):
  unit_id, time_et ('YYYY-MM-DD HH:MM', US Eastern; the sourced release time or its upper bound),
  pre_time_et (optional: where the release time is only an upper bound, or the news came in stages,
  the pre-announcement quote is taken here instead), time_basis (key in announcement_times.csv,
  'approx' or 'provisional'),
  phase, kind (us_escalation / us_deescalation / foreign_retaliation / foreign_deescalation / mixed / threat /
  court / deal), description, actions (database action ids whose NEWS content the unit carries),
  manual (extra coded content 'side:CCY:pp;...', side = tau or s, for events outside the database),
  separable (notes on what cannot be separated), retaliation (1 if the unit is a foreign retaliation
  announcement), isolated (1 if no U.S. tariff news or other major tariff news within the window).

Windows (hourly quotes stamped at bar end; pre = last quote at or before the announcement):
  short (baseline): pre -> 3 hours after the first market quote following the announcement
  1h, 8h, 24h: alternatives; h10: the first Fed H.10 noon fixing at/after the announcement minus the
  last fixing before it (the daily window the panel uses, correctly aligned).
Weekend announcements are measured from the Friday close to the Sunday-evening reopening + window.

Outputs: intermediate/events_2025.csv (tariff content, decomposition, responses, by window) and
intermediate/events_2025_bilateral.csv (every currency's response).
"""
import os

import numpy as np
import pandas as pd

import actions as AC
import fu_common as F
import fx_hourly as FH

CCY = AC.CCY
WINDOWS = {"1h": 1, "short": 3, "8h": 8, "24h": 24}
MAJORS = ["EUR", "JPY", "CHF", "GBP"]
EMCOM = ["CAD", "MXN", "KRW", "TWD", "INR", "BRL", "AUD", "THB", "MYR"]
ET = "America/New_York"


def parse_manual(txt):
    tau, s = dict.fromkeys(CCY, 0.0), dict.fromkeys(CCY, 0.0)
    if isinstance(txt, str) and txt.strip():
        for part in txt.split(";"):
            side, c, v = part.strip().split(":")
            (tau if side == "tau" else s)[c] += float(v)
    return tau, s


def unit_content(units, at):
    """tau (U.S. news) and s (foreign news) vectors for each unit."""
    at = at.set_index("action_id")
    T, S, partial = [], [], []
    for u in units.itertuples():
        tau, s = parse_manual(u.manual)
        p = False
        for aid in [a for a in str(u.actions).split(";") if a and a != "nan"]:
            r = at.loc[aid]
            p |= bool(r["partial"])
            tgt = tau if r["side"] == "US" else s
            for c in CCY:
                v = r[c]
                if pd.isna(v):
                    p = True
                    continue
                tgt[c] += float(v)
        T.append([tau[c] for c in CCY])
        S.append([s[c] for c in CCY])
        partial.append(p)
    return np.array(T), np.array(S), partial


def first_quote_after(h, t):
    """Time of the first EUR quote strictly after t (market clock)."""
    idx = h["e_EUR"].dropna().index
    k = idx.searchsorted(t, side="right")
    return idx[k] if k < len(idx) else pd.NaT


def asof(series, t):
    s = series.dropna()
    k = s.index.searchsorted(t, side="right") - 1
    return (s.iloc[k], s.index[k]) if k >= 0 else (np.nan, pd.NaT)


def window_end(h, t0, hours, cap=None):
    open_t = first_quote_after(h, t0)
    if pd.isna(open_t):
        return pd.NaT, False
    end = open_t - pd.Timedelta(hours=1) + pd.Timedelta(hours=hours)
    if cap is not None and pd.notna(cap) and end >= cap:
        return cap - pd.Timedelta(minutes=1), True
    return end, False


def window_change(h, col, t0, hours, cap=None, t_pre=None):
    """Change from the last quote at/before t_pre (default t0) to the last quote at/before
    (market reopen after t0) + hours, capped just before the next announcement unit.
    NaN if no quote between t0 and the window end."""
    v0, _ = asof(h[col], t0 if t_pre is None else t_pre)
    end, _ = window_end(h, t0, hours, cap)
    if pd.isna(end):
        return np.nan
    v1, t1 = asof(h[col], end)
    if pd.isna(t1) or t1 <= t0:
        return np.nan
    return v1 - v0


def h10_window(fx, t0_et):
    """First H.10 noon fixing at/after the announcement, minus the last fixing before it."""
    cal = fx.index
    d = pd.Timestamp(t0_et.date())
    before_noon = t0_et.hour * 60 + t0_et.minute < 12 * 60
    k = cal.searchsorted(d, side="left" if before_noon else "right")
    return cal[k - 1], cal[k]


def responses(units, T, S):
    h = FH.load()
    fx = F.fx()
    rows, bil = [], []
    starts = [pd.Timestamp(p if p else x).tz_localize(ET).tz_convert("UTC")
              for x, p in zip(units["time_et"], units["pre_time_et"])]
    for i, u in enumerate(units.itertuples()):
        t_et = pd.Timestamp(u.time_et).tz_localize(ET)
        t0 = t_et.tz_convert("UTC")
        tp = starts[i]
        cap = starts[i + 1] if i + 1 < len(starts) else None
        tau, s = T[i], S[i]
        affected = (np.abs(tau) > 0.05) | (np.abs(s) > 0.05)
        tb, sb = tau.mean(), s.mean()
        base = dict(unit_id=u.unit_id, time_et=u.time_et, pre_time_et=u.pre_time_et, time_basis=u.time_basis, phase=u.phase, kind=u.kind, description=u.description,
                    retaliation=int(u.retaliation), isolated=int(u.isolated), separable=u.separable,
                    affected=";".join(np.array(CCY)[affected]), tau_bar=tb, s_bar=sb,
                    tau_max=float(tau[np.argmax(np.abs(tau))]), s_max=float(s[np.argmax(np.abs(s))]),
                    weekend=int(t_et.weekday() >= 5 or (t_et.weekday() == 4 and t_et.hour >= 17)))
        # daily window: last fixing before the pre-time -> first fixing at/after the (upper-bound) release time
        d0, d1 = h10_window(fx, tp.tz_convert(ET).tz_localize(None))[0], h10_window(fx, t_et)[1]
        # isolation in the daily window: no U.S. tariff news (other units) between the two noon fixings
        lo_ = pd.Timestamp(d0) + pd.Timedelta(hours=12)
        hi_ = pd.Timestamp(d1) + pd.Timedelta(hours=12)
        us_k = units["kind"].str.startswith("us_") | units["kind"].isin(["mixed", "threat", "court", "deal"])
        others = [pd.Timestamp(x) for j, x in enumerate(units["time_et"]) if j != i and us_k.iloc[j]]
        iso_h10 = int(bool(u.isolated) and not any(lo_ < x <= hi_ for x in others)) if u.retaliation else 0
        base.update(h10_from=d0.date().isoformat(), h10_to=d1.date().isoformat(), calendar_date=t_et.date().isoformat(),
                    isolated_h10=iso_h10)
        for wname, hrs in list(WINDOWS.items()) + [("h10", None)]:
            capped = False
            if hrs is None:
                e = np.array([fx.loc[d1, "e_" + c] - fx.loc[d0, "e_" + c] for c in CCY])
                # onshore CNY is stale on Chinese holidays (4 Feb, 4 Apr 2025): use CNH between the two noon fixings
                n0 = (pd.Timestamp(d0) + pd.Timedelta(hours=12)).tz_localize(ET).tz_convert("UTC")
                n1 = (pd.Timestamp(d1) + pd.Timedelta(hours=12)).tz_localize(ET).tz_convert("UTC")
                cnh = asof(h["e_CNH"], n1)[0] - asof(h["e_CNH"], n0)[0]
                onshore = e[CCY.index("CNY")]
                if pd.notna(cnh):
                    e[CCY.index("CNY")] = cnh
                mk = dict(ES=np.nan, TNX=np.nan, CNH=onshore, DXY=np.nan)
                capped = any((s_ > t0) and (s_.tz_convert(ET).tz_localize(None) <= pd.Timestamp(d1) + pd.Timedelta(hours=12))
                             for s_ in starts[i + 1:i + 6])
            else:
                # hourly: offshore CNH stands in for the CNY (onshore quotes are sparse outside Beijing hours)
                e = np.array([window_change(h, "e_" + ("CNH" if c == "CNY" else c), t0, hrs, cap, tp) for c in CCY])
                mk = {k: window_change(h, col, t0, hrs, cap, tp)
                      for k, col in (("ES", "ES"), ("TNX", "TNX"), ("CNH", "e_CNY"), ("DXY", "DXY"))}
                capped = window_end(h, t0, hrs, cap)[1]
            ok = ~np.isnan(e)
            ebar = np.nanmean(e)
            tgt = e[affected & ok]
            oth = e[~affected & ok]
            rows.append(dict(base, window=wname, contaminated_by_next_unit=int(capped), n_ccy=int(ok.sum()), e_bar=ebar,
                             e_targets=np.mean(tgt) if len(tgt) else np.nan,
                             e_bystanders=np.mean(oth) if len(oth) else np.nan,
                             diff_targets_minus_bystanders=(np.mean(tgt) - np.mean(oth)) if len(tgt) and len(oth) else np.nan,
                             e_CNY=e[CCY.index("CNY")], e_EUR=e[CCY.index("EUR")], e_CAD=e[CCY.index("CAD")],
                             e_MXN=e[CCY.index("MXN")], e_JPY=e[CCY.index("JPY")],
                             e_majors=np.nanmean([e[CCY.index(c)] for c in MAJORS]),
                             e_em_commodity=np.nanmean([e[CCY.index(c)] for c in EMCOM]), DXY_pct=mk["DXY"],
                             e_CNY_onshore=mk["CNH"], ES_pct=mk["ES"], TNX_bp=mk["TNX"] * 100 if pd.notna(mk["TNX"]) else np.nan))
            for c, v, a, tt, ss in zip(CCY, e, affected, tau, s):
                bil.append(dict(unit_id=u.unit_id, window=wname, currency=c, e=v, affected=int(a), tau=tt, s=ss))
    return pd.DataFrame(rows), pd.DataFrame(bil)


def load_units():
    u = pd.read_csv(os.path.join(F.INPUTS, "units_2025.csv"))
    u["manual"] = u["manual"].fillna("")
    u["actions"] = u["actions"].fillna("")
    u["separable"] = u["separable"].fillna("")
    u["pre_time_et"] = u["pre_time_et"].fillna("") if "pre_time_et" in u else ""
    u["time_basis"] = u["time_basis"].fillna("provisional")
    return u.sort_values("time_et").reset_index(drop=True)


def main():
    at = pd.read_csv(os.path.join(F.INTER, "action_bilateral_corrected.csv"))
    units = load_units()
    T, S, partial = unit_content(units, at)
    resp, bil = responses(units, T, S)
    resp["partial_coding"] = np.repeat(partial, len(WINDOWS) + 1)
    resp.to_csv(os.path.join(F.INTER, "events_2025.csv"), index=False)
    bil.to_csv(os.path.join(F.INTER, "events_2025_bilateral.csv"), index=False)
    content = pd.DataFrame(np.c_[T, S], columns=["tau_" + c for c in CCY] + ["s_" + c for c in CCY])
    content.insert(0, "unit_id", units["unit_id"])
    content.to_csv(os.path.join(F.INTER, "units_2025_content.csv"), index=False)
    return units, T, S, resp


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    _, _, _, r = main()
    pd.set_option("display.width", 250)
    print(r[r.window == "short"][["unit_id", "time_et", "tau_bar", "s_bar", "e_bar", "e_targets", "e_bystanders",
                                  "e_CNY", "e_EUR", "ES_pct"]].round(2).to_string())
