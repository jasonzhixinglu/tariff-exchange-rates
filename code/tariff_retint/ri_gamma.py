"""Retaliation intensity gamma_t for every 2018-20 U.S. tariff announcement in the panel.

Matching (baseline 'narr'): every foreign retaliation action in the database (CN, EU [incl. GBP before
Brexit], CA; MX only in the mx_tr variant) is assigned to exactly ONE U.S. event: among the database's
links with an explicit narrative link (narrative_strength != 'weak') to a U.S. event in the panel on or
before the foreign action, the closest preceding one. Unlinked foreign actions are not matched to anything.
Matched retaliation of a U.S. event, by currency: s_j^m = sum of the bilateral retaliation (pp of j's
imports from the U.S.) of the foreign actions assigned to it.

  gamma_t = sbar_t^m / taubar_t   (equal weights; = s_j^m / tau_j for a single-target event)

* genuine zero: no foreign action assigned (gamma = 0);
* unresolved: an assigned foreign action whose magnitude is unresolved in the database (flag);
* de-escalations (taubar < 0): gamma = matched foreign liberalization / U.S. liberalization when the
  signs agree (reciprocal de-escalation); a sign conflict is flagged and gamma set to 0;
* gamma is not truncated; small denominators are flagged (|taubar| < 0.06 pp).

Alternative conventions: 'narr_early' (earliest narrative-linked event), 'narr_weak' (weak links count),
'panel' (the panel's targeted-rule attribution used for s_att), 'value' (dollar-revenue ratio instead
of effective-rate units), 'mx' (Mexico's 2018 retaliation included; corrected+mx_tr database),
'news' (implementation actions excluded on both sides).

Outputs: intermediate/gamma_<conv>.csv (event table), results/gamma_events.csv (baseline listing),
results/gamma_distribution.csv, results/gamma_proportionality.csv
"""
import numpy as np
import pandas as pd

import ri_common as R
from ri_common import B, F, PD

SAMPLE = ("2018-01-01", "2020-12-31")
SMALL = 0.06
_CACHE = {}


def database(mx=False):
    key = "mx" if mx else "base"
    if key not in _CACHE:
        cfg = dict(B.CONFIGS["corrected"], mx_tr=True) if mx else B.CONFIGS["corrected"]
        r = B.construct(cfg, full=False)
        P = PD.build(cfg)
        _CACHE[key] = (r, P)
    return _CACHE[key]


def foreign_by_ccy(P, sample=SAMPLE):
    """Foreign actions in the sample (default 2018-20) with their bilateral retaliation by currency."""
    fa = P["foreign"].copy()
    fa = fa[(fa["date"] >= sample[0]) & (fa["date"] <= sample[1])]
    rows = []
    for _, f in fa.iterrows():
        cc = list(PD.RESPONDER_CCY.get(f["imposing"], []))
        if f["imposing"] == "EU" and f["date"] < PD.BREXIT:
            cc.append("GBP")
        rows.append(dict(action_id=f["action_id"], date=f["date"], imposing=f["imposing"],
                         s=f["bilateral_shock_pp"], partial=bool(f["partial"]), ccy=";".join(cc)))
    return pd.DataFrame(rows)


def assign(links, us_dates, conv):
    """foreign_action_id -> U.S. event date (one each)."""
    lk = links.copy()
    lk["us_date"] = pd.to_datetime(lk["us_event_date"])
    lk["f_date"] = pd.to_datetime(lk["foreign_event_date"])
    lk = lk[lk["us_date"].isin(us_dates) & (lk["us_date"] <= lk["f_date"])]
    if conv == "panel":
        rule = B.link_rule(B.CONFIGS["corrected"])
        q = lk[lk[rule]].sort_values(["foreign_action_id", "narrative_link", "day_gap"], ascending=[True, False, True])
        return q.drop_duplicates("foreign_action_id").set_index("foreign_action_id")["us_date"].to_dict()
    ok = lk["narrative_link"].astype(bool)
    if conv != "narr_weak":
        ok &= lk["narrative_strength"].fillna("") != "weak"
    q = lk[ok]
    asc = conv == "narr_early"
    q = q.sort_values(["foreign_action_id", "us_date"], ascending=[True, asc])
    return q.drop_duplicates("foreign_action_id").set_index("foreign_action_id")["us_date"].to_dict()


def build(conv="narr", sample=SAMPLE):
    mx = conv == "mx"
    r, P = database(mx)
    tau = P["tau"].loc[sample[0]:sample[1]]
    day = P["day"].loc[sample[0]:sample[1]]
    us = day.index[day["us_event"] & ~day["unresolved"]]
    ccy = list(tau.columns)
    fa = foreign_by_ccy(P, sample)
    acts = r["comp"]
    impl = acts.groupby("action_id")["is_implementation"].first().to_dict()
    if conv == "news":
        fa = fa[~fa["action_id"].map(impl).fillna(False).astype(bool)]
    amap = assign(r["links"], set(us), "narr" if conv in ("mx", "news", "value") else conv)
    fa["us_date"] = fa["action_id"].map(amap)
    # U.S. events: implementation flag, description
    usc = acts[(acts["side"] == "US") & (acts["in_baseline"] == 1)].copy()
    usc["date"] = pd.to_datetime(usc["event_date"])
    desc = pd.read_csv(R.os.path.join(R.ROOT, "data", "tariff_shocks", "events_as_published.csv"))
    desc = desc.groupby("date")["description"].apply(lambda x: " / ".join(x)).to_dict()
    rows, smat = [], pd.DataFrame(0.0, index=us, columns=ccy)
    for d in us:
        t = tau.loc[d].fillna(0.0)
        m = fa[fa["us_date"] == d]
        for _, f in m.iterrows():
            for c in f["ccy"].split(";"):
                if c in ccy:
                    smat.loc[d, c] += f["s"]
        tb, sb = t.mean(), smat.loc[d].mean()
        targets = [c for c in ccy if abs(t[c]) > 1e-9]
        u = usc[usc["date"] == d]
        is_impl = bool(len(u)) and bool(u["is_implementation"].all())
        unresolved = bool(m["partial"].any())
        sign_conflict = bool(len(m)) and np.sign(sb) != 0 and np.sign(sb) != np.sign(tb)
        if tb == 0:
            g = np.nan
        elif sign_conflict:
            g = 0.0
        else:
            g = sb / tb
        # dollar-value intensity: matched retaliation revenue / U.S. tariff revenue (panel partners)
        rev_us = sum(t[c] * PD.us_imports(PD.ccy_groups()[c], d) / 100 for c in targets)
        lk = r["links"]
        rev_f = 0.0
        for a in m["action_id"]:
            x = lk[lk["foreign_action_id"] == a]["foreign_tariff_revenue_usd_bn"]
            rev_f += float(x.iloc[0]) if len(x) and pd.notna(x.iloc[0]) else 0.0
        gv = rev_f / rev_us if rev_us != 0 and not sign_conflict else (0.0 if rev_us != 0 else np.nan)
        if rev_us < 0 and rev_f > 0:
            gv = 0.0
        rows.append(dict(date=d.date().isoformat(), description=str(desc.get(d.date().isoformat(), ""))[:140],
                         targets=";".join(targets), n_targets=len(targets), single_target=len(targets) == 1,
                         tau_bar=tb, tau_max=float(t.abs().max()), top_target=t.abs().idxmax() if targets else "",
                         direction="escalation" if tb > 0 else ("de-escalation" if tb < 0 else "zero"),
                         implementation=is_impl, matched_actions=";".join(m["action_id"]),
                         matched_dates=";".join(sorted({x.date().isoformat() for x in m["date"]})),
                         s_bar_matched=sb, gamma=g, gamma_value=gv, rev_us_bn=rev_us, rev_foreign_bn=rev_f,
                         unresolved=unresolved, sign_conflict=sign_conflict, small_denominator=abs(tb) < SMALL,
                         R_database=float(day.loc[d, "R"])))
    ev = pd.DataFrame(rows)
    ev["gamma_cat"] = pd.cut(ev["gamma"].fillna(-1), [-np.inf, -0.5, 1e-9, 0.9, 1.1, np.inf],
                             labels=["undefined", "zero", "partial (<0.9)", "matching (0.9-1.1)", "more than matching (>1.1)"])
    unmatched = fa[fa["us_date"].isna()][["action_id", "date", "imposing", "s"]]
    return ev, smat, unmatched


def gamma_series(conv, dates, kind="gamma"):
    """gamma on the panel's dates (0 on non-U.S.-event days and where undefined)."""
    ev = pd.read_csv(R.p_int("gamma_%s.csv" % conv))
    g = pd.Series(ev[kind].fillna(0.0).values, index=pd.to_datetime(ev["date"]))
    return g.reindex(dates).fillna(0.0).values


def distribution(ev, D):
    """Unweighted and identifying-variation-weighted distribution of gamma over U.S. events."""
    tau = pd.DataFrame(D.tau, index=D.dates, columns=D.ccy)
    tb = tau.mean(axis=1)
    tt = tau.sub(tb, axis=0)
    e = ev.copy()
    d = pd.to_datetime(e["date"])
    e["w_avg"] = (tb.reindex(d).values) ** 2
    e["w_rel"] = (tt.reindex(d) ** 2).sum(axis=1).values
    e = e[e["gamma"].notna()]
    out = []
    for nm, w in (("unweighted", np.ones(len(e))), ("weight: taubar^2 (avg)", e["w_avg"].values),
                  ("weight: sum tau~^2 (rel)", e["w_rel"].values)):
        w = w / w.sum()
        g = e["gamma"].values
        o = np.argsort(g)
        cw = np.cumsum(w[o])
        q = lambda p: float(g[o][np.searchsorted(cw, p)])  # noqa: E731
        out.append(dict(weighting=nm, n_events=len(e), mean=float((w * g).sum()), p10=q(0.10), p25=q(0.25), median=q(0.5),
                        p75=q(0.75), p90=q(0.90), max=float(g.max()), share_zero=float(w[g == 0].sum()),
                        share_positive=float(w[g > 0].sum())))
    cats = e.groupby("gamma_cat", observed=False).size().rename("n_events").reset_index()
    return pd.DataFrame(out), cats


def proportionality(ev, smat, P):
    """Per-target retaliation ratios s_j/tau_j for multi-target events with matched retaliation."""
    tau = P["tau"]
    rows = []
    for _, e in ev[(ev["n_targets"] > 1)].iterrows():
        d = pd.Timestamp(e["date"])
        for c in e["targets"].split(";"):
            t, s = tau.loc[d, c], smat.loc[d, c]
            rows.append(dict(date=e["date"], ccy=c, tau=t, s_matched=s, ratio=s / t if t else np.nan, gamma_event=e["gamma"]))
    return pd.DataFrame(rows)


def main():
    D = F.data()
    for conv in ("narr", "narr_early", "narr_weak", "panel", "mx", "news"):
        ev, smat, un = build(conv)
        ev.to_csv(R.p_int("gamma_%s.csv" % conv), index=False)
        smat.to_csv(R.p_int("smatched_%s.csv" % conv))
        if conv == "narr":
            ev.to_csv(R.p_res("gamma_events.csv"), index=False)
            un.to_csv(R.p_res("gamma_unmatched_foreign.csv"), index=False)
            dist, cats = distribution(ev, D)
            dist.to_csv(R.p_res("gamma_distribution.csv"), index=False)
            cats.to_csv(R.p_res("gamma_categories.csv"), index=False)
            proportionality(ev, smat, database()[1]).to_csv(R.p_res("gamma_proportionality.csv"), index=False)
        print(conv, "events", len(ev), "gamma>0:", int((ev["gamma"] > 0).sum()), flush=True)
    # 'value' convention = baseline matching with the dollar-revenue ratio
    ev = pd.read_csv(R.p_int("gamma_narr.csv"))
    ev["gamma"] = ev["gamma_value"]
    ev.to_csv(R.p_int("gamma_value.csv"), index=False)


if __name__ == "__main__":
    main()
