"""Section 5.3: influential events and residual variance.

For the main specifications:
  * delete-one-event influence (full-sample estimate minus the estimate without the event) on
    lam_avg, kap_avg, lam_rel, kap_rel averaged over h = 0..10, and on lam_avg mean h5-10;
  * the financial-market moves on the most influential event dates (windows h = 0 and h = 5, closes),
    as z-scores relative to all 2018-20 business days;
  * residual s.d. and R2 by horizon, jackknife and Driscoll-Kraay s.e. and CI widths relative to A.

Outputs: results/infl_events.csv, infl_finmoves.csv, noise_by_h.csv
"""
import numpy as np
import pandas as pd

import fc_common as C
import lp_fc as L
from fc_common import F

SPECS = ["A", "B5", "C3", "C4", "C5", "C6", "D", "S", "DL"]
STATS = {
    "lam_avg mean h0-10": ("Q_avg", "lam_avg", C.HS), "lam_avg mean h5-10": ("Q_avg", "lam_avg", C.LATE),
    "kap_avg mean h0-10": ("Q_avg", "kap_avg", C.HS), "lam_rel mean h0-10": ("Q_rel", "lam_rel", C.HS),
    "kap_rel mean h0-10": ("Q_rel", "kap_rel", C.HS),
}


def describe():
    """Event descriptions: the published event table, else the database's action records (e.g. foreign
    actions rolled from a weekend)."""
    e = pd.read_csv(C.os.path.join(C.ROOT, "data", "tariff_shocks", "events_as_published.csv"))
    out = e.groupby("date")["description"].apply(lambda x: " / ".join(x)).to_dict()
    a = pd.read_csv(C.os.path.join(C.ROOT, "data", "tariff_shocks", "corrected", "event_actions.csv"))
    a = a[a["in_baseline"] == 1]
    for d, x in a.groupby("event_date"):
        if d not in out:
            out[d] = " / ".join("%s: %s" % (i, str(p)[:60]) for i, p in zip(x["imposing"], x["products"]))
    return out


def main():
    desc = describe()
    infl = []
    for s in SPECS:
        try:
            rep = pd.read_csv(C.p_res("rep_%s.csv" % s), index_col=0)
        except FileNotFoundError:
            continue
        for nm, (key, coef, H) in STATS.items():
            v = rep[["%s|%d|%s" % (key, h, coef) for h in H]].mean(axis=1)
            d = v["none"] - v.drop("none")
            for g, x in d.items():
                infl.append(dict(spec=s, stat=nm, event=g, influence=x, abs_infl=abs(x), full=v["none"]))
    inf = pd.DataFrame(infl)
    inf["rank"] = inf.groupby(["spec", "stat"])["abs_infl"].rank(ascending=False)
    inf["description"] = inf["event"].map(lambda g: desc.get(g, "(foreign retaliation / other)")[:160])
    inf.to_csv(C.p_res("infl_events.csv"), index=False)

    # financial moves on event dates
    D = F.data()
    fin = L.Fin(D)
    ev = F.events(D)
    tb, tt, sb, st, S, R = C.A.parts(D, "s_con")
    moves = []
    allz = {}
    for k, sc in (("dbar2", 100), ("dbar10", 100), ("us2", 100), ("us10", 100), ("vix", 1), ("spx", 1)):
        for h in (0, 5):
            x = sc * fin.win(k, h)
            allz[(k, h)] = (np.nanmean(x), np.nanstd(x), x)
    ebar = {h: D.avg(D.y(h)) for h in (0, 5)}
    for g in ev:
        i = int(np.where(D.dates == g)[0][0])
        row = dict(event=g.date().isoformat(), tau_bar=float(np.nan_to_num(tb[i, 0])), s_bar=float(sb[i, 0]),
                   description=desc.get(g.date().isoformat(), "(foreign retaliation / other)")[:160])
        for h in (0, 5):
            row["neer_h%d" % h] = float(ebar[h][i])
            for (k, hh), (m, sd, x) in allz.items():
                if hh == h:
                    row["%s_h%d" % (k, h)] = float(x[i])
                    row["%s_h%d_z" % (k, h)] = float((x[i] - m) / sd)
        moves.append(row)
    pd.DataFrame(moves).to_csv(C.p_res("infl_finmoves.csv"), index=False)

    # noise by horizon
    st_ = pd.read_csv(C.p_res("stats_all.csv"))
    rows = []
    for s in ["A", "B5", "C3", "C4", "C5", "C6", "D"]:
        try:
            dg = pd.read_csv(C.p_res("diag_%s.csv" % s))
        except FileNotFoundError:
            continue
        dg = dg[(dg["sk"] == "Q") & (dg["spec"] == s)]
        for _, r in dg.iterrows():
            q = st_[(st_["spec"] == s) & (st_["sk"] == "Q") & (st_["stat"] == r["coef"]) & (st_["h"] == r["h"])]
            a = st_[(st_["spec"] == "A") & (st_["sk"] == "Q") & (st_["stat"] == r["coef"]) & (st_["h"] == r["h"])]
            if not len(q):
                continue
            rows.append(dict(spec=s, kind=r["kind"], coef=r["coef"], h=r["h"], est=q["est"].iloc[0], se_jk=q["se"].iloc[0],
                             se_dk=r["se_dk"], rsd=r["rsd"], r2=r["r2"],
                             ci90_width_ratio_vs_A=(q["hi90"].iloc[0] - q["lo90"].iloc[0]) / (a["hi90"].iloc[0] - a["lo90"].iloc[0])))
    pd.DataFrame(rows).to_csv(C.p_res("noise_by_h.csv"), index=False)


if __name__ == "__main__":
    main()
