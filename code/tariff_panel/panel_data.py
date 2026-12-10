"""Bilateral tariff panel for the average-protection / relative-treatment local projections.

For a tariff-database configuration (build_shocks.CONFIGS or a variant), on each business day of the
two samples (2018-01-02..2020-12-31 and 2025-01-02..2025-04-11):

  tau_j   U.S. tariff shock on partner group j = 100 x (sum of tariff revenue of the day's U.S.
          baseline components allocated to j) / (U.S. imports from j, trailing 12 months), in pp:
          the change in the average U.S. tariff rate on goods from j. The EU group is the EU27
          (the UK is its own partner in both episodes); the EUR stands for it.
  s_j     foreign retaliation by j on the U.S. = 100 x revenue / (j's imports from the U.S., TTM),
          the change in j's average tariff on U.S. goods (CN -> CNY, EU -> EUR and, before the
          UK left the EU (Feb 2020), GBP, CA -> CAD; MX -> MXN with mx_tr).
          s_con: on the day of the foreign action. s_att: attributed to the U.S. event the action
          answers: among links that qualify under the database's retaliation rule, an explicit
          narrative link, else the closest preceding U.S. event; unlinked actions stay on their day.
          Unresolved parts of a foreign action count as zero (flagged as partial).
  R       the database's retaliation indicator on U.S. event days (retaliation_baseline).
  eps, eps_ret, ret   the aggregate (Ostry et al.) U.S. shock series of the same database.

A U.S. event day is unresolved for the panel if any baseline U.S. component on it has no partner
allocation or no magnitude (tau = NaN for every j on that day).
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panel_paths  # noqa: E402,F401
import build_shocks as B  # noqa: E402
import data_loaders as L  # noqa: E402
from fetch_fx import CURRENCIES, EXTRA  # noqa: E402

EU27 = [p for p in L.EU28 if p != "GBR"]
GROUP_MEMBERS = {"EU": EU27}
RESPONDER_CCY = {"CN": ["CNY"], "EU": ["EUR"], "CA": ["CAD"], "MX": ["MXN"], "TR": ["TRY"]}
BREXIT = pd.Timestamp("2020-02-01")


def members(group):
    return GROUP_MEMBERS.get(group, [group])


def ccy_groups(extra=False):
    g = {c: v[0] for c, v in CURRENCIES.items()}
    if extra:
        g.update({c: v[0] for c, v in EXTRA.items()})
    return g


_IMP = {}


def us_imports(group, d):
    key = (group, pd.Timestamp(d).strftime("%Y-%m"))
    if key not in _IMP:
        _IMP[key] = float(np.nansum([L.us_imports_ttm(p, d) for p in members(group)]))
    return _IMP[key]


def build(cfg, news=False, extra=False):
    """Returns dict: long panel DataFrame (date, ccy), day-level DataFrame, and diagnostics."""
    r = B.construct(cfg, full=False)
    comp, parts, ev, lk, dd = r["comp"], r["parts"], r["ev"], r["links"], r["daily"].copy()
    groups = ccy_groups(extra)
    dd["date"] = pd.to_datetime(dd["date"])
    days = dd[["date", "sample"]].copy()
    ins = ev[ev["in_sample"]]
    us_dates = set(pd.to_datetime(ins.loc[ins["side"] == "US", "event_date"]))
    row_dates = set(pd.to_datetime(ins.loc[ins["side"] == "RoW", "event_date"]))

    cb = comp[(comp["in_baseline"] == 1)].copy()
    if news:
        cb = cb[~cb["is_implementation"]]
    cb["date"] = pd.to_datetime(cb["event_date"])
    # unresolved U.S. days: a baseline component without partner allocation or magnitude
    usc = cb[(cb["side"] == "US") & cb["date"].isin(us_dates)]
    bad = usc[usc["shock_pp"].isna() | (usc["n_partners"] == 0)]
    unresolved = set(bad["date"])
    ok_ids = set(cb["action_id"])

    p = parts[(parts["in_baseline"] == 1) & parts["action_id"].isin(ok_ids)].copy()
    p["date"] = pd.to_datetime(p["event_date"])
    # --- U.S. tariffs by partner group
    pu = p[(p["side"] == "US") & p["date"].isin(us_dates)]
    tau = pd.DataFrame(0.0, index=days["date"], columns=list(groups))
    for c, g in groups.items():
        m = pu[pu["partner"].isin(members(g))]
        rev = m.groupby("date")["tariff_revenue_usd_bn"].sum(min_count=1)
        for d, v in rev.items():
            tau.loc[d, c] = 100.0 * v / us_imports(g, d)
    tau.loc[tau.index.isin(unresolved), :] = np.nan
    # --- foreign retaliation on the U.S.
    pr = p[(p["side"] == "RoW") & p["date"].isin(row_dates)]
    # unresolved parts of a foreign action count as zero (resolved parts are kept); flagged in `partial`
    fa = pr.groupby(["action_id", "date", "imposing"]).agg(
        bilateral_shock_pp=("bilateral_shock_pp", "sum"),
        partial=("bilateral_shock_pp", lambda x: bool(x.isna().any()))).reset_index()
    # attribution: among links qualifying under the database's retaliation rule, an explicit
    # narrative link first, otherwise the closest preceding U.S. event
    q = lk[lk[B.link_rule(r["cfg"])] & pd.to_datetime(lk["us_event_date"]).isin(us_dates)].copy()
    q = q.sort_values(["foreign_action_id", "narrative_link", "day_gap"], ascending=[True, False, True])
    prim = q.drop_duplicates("foreign_action_id").set_index("foreign_action_id")["us_event_date"]
    fa["att_date"] = [pd.Timestamp(prim[a]) if a in prim.index else d for a, d in zip(fa["action_id"], fa["date"])]
    s_con = pd.DataFrame(0.0, index=days["date"], columns=list(groups))
    s_att = s_con.copy()
    for _, f in fa.iterrows():
        cc = [c for c in RESPONDER_CCY.get(f["imposing"], []) if c in groups]
        if f["imposing"] == "EU" and f["date"] < BREXIT and "GBP" in groups:
            cc.append("GBP")
        for c in cc:
            for tab, d in ((s_con, f["date"]), (s_att, f["att_date"])):
                if d in tab.index:
                    tab.loc[d, c] = tab.loc[d, c] + f["bilateral_shock_pp"]
    # --- day level
    lpd = dd.set_index("date")
    day = days.set_index("date")
    day["us_event"] = day.index.isin(us_dates)
    day["row_event"] = day.index.isin(row_dates)
    day["unresolved"] = day.index.isin(unresolved)
    day["R"] = lpd["retaliation_baseline"].astype(float).fillna(0).where(day["us_event"], 0.0)
    suf = "_news" if news else ""
    day["eps"] = lpd["us_shock%s_pp" % suf]
    rc = lpd["retaliation_baseline_us_china"].astype(float).fillna(0)
    rw = lpd["retaliation_baseline_us_world"].astype(float).fillna(0)
    day["eps_ret"] = lpd["us_china_shock%s_pp" % suf].fillna(0) * rc + lpd["us_world_shock%s_pp" % suf].fillna(0) * rw
    day["ret"] = lpd["retaliation_baseline"].astype(float).fillna(0)
    day.loc[day["eps"].isna(), "eps_ret"] = np.nan
    long = pd.concat({"tau": tau, "s_con": s_con, "s_att": s_att}, axis=1)
    diag = dict(n_us_events=len([d for d in us_dates if d in day.index]), n_unresolved=len(unresolved),
                unresolved=";".join(sorted(d.date().isoformat() for d in unresolved)),
                n_row_events=len(row_dates), n_foreign_actions=len(fa),
                n_attributed=int((fa["att_date"] != fa["date"]).sum()),
                partial_foreign=";".join(fa.loc[fa["partial"], "action_id"]))
    return dict(tau=tau, s_con=s_con, s_att=s_att, day=day, foreign=fa, diag=diag, long=long)


def export(P, path):
    """Long CSV: one row per date x currency on event days (tau or s non-zero, or unresolved)."""
    rows = []
    day = P["day"]
    ev = day.index[day["us_event"] | day["row_event"]]
    for d in ev:
        for c in P["tau"].columns:
            rows.append(dict(date=d.date().isoformat(), sample=day.loc[d, "sample"], currency=c,
                             tau_pp=P["tau"].loc[d, c], s_con_pp=P["s_con"].loc[d, c], s_att_pp=P["s_att"].loc[d, c],
                             R=day.loc[d, "R"], us_event=bool(day.loc[d, "us_event"]),
                             row_event=bool(day.loc[d, "row_event"]), unresolved=bool(day.loc[d, "unresolved"]),
                             eps_pp=day.loc[d, "eps"]))
    pd.DataFrame(rows).to_csv(path, index=False)
