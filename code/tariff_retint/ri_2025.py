"""2025 episode: tariff transmission conditional on retaliation intensity (addendum; never pooled with 2018-20).

Three exercises, all on data already built by earlier follow-ups (nothing upstream is modified):

1. Daily panel, 2025 sample (2 Jan - 11 Apr 2025, the panel's 2025 window; outcomes to h = 20, which keeps
   Geneva (12 May) out of every window). gamma from the same matching code as 2018-20 (ri_gamma.build with
   the 2025 sample): 'narr' (baseline: closest preceding explicitly linked U.S. event; implementation actions
   count, as in 2018-20) and 'news' (implementation actions excluded on both sides). Models M1, M2, M3, M3c,
   M4 as in ri_models, delete-one-event jackknife (G = 15 announcement days: U.S. and foreign).
2. Intraday announcement units (data/tariff_followup: 49 units, 31 Jan - 11 Aug 2025; 3-hour baseline window,
   24-hour and H.10 daily windows). Each foreign unit is assigned to exactly one U.S. unit by its stated
   motive (inputs/y25_unit_matching.csv); a unit whose own content has both sides (Canada's Feb 3 pause,
   Geneva) counts its own foreign content as matched. gamma_k = sbar^m_k / taubar_k with the 2018-20 rules
   (sign conflict -> 0 and flagged; small denominators flagged; no truncation). Cross-section regressions
   over U.S. units with a delete-one-unit jackknife.
3. Out of sample: the 2018-20 h = 0 coefficients (M1, M3, M4 joint; baseline gamma) predict every 2025
   unit's response from its own taubar, tau~ and gamma.

Outputs: data/tariff_retint/{intermediate,results}/y25_*.csv
"""
import os

import numpy as np
import pandas as pd
import ri_common as R
import ri_gamma as G
import ri_models as M
import ri_results as RS
from ri_common import F

S25 = ("2025-01-01", "2025-12-31")
HS25 = list(range(0, 21))
RANGES25 = {"impact": [0], "1-5": list(range(1, 6)), "6-10": list(range(6, 11)), "11-20": list(range(11, 21))}
FU = os.path.join(R.ROOT, "data", "tariff_followup")
MATCH = os.path.join(R.DATA, "inputs", "y25_unit_matching.csv")
CCY = ["CNY", "EUR", "CAD", "MXN", "JPY", "KRW", "TWD", "INR", "GBP", "CHF", "BRL", "AUD", "THB", "MYR"]
WINDOWS = ["short", "24h", "h10"]
DESC = {
    "2025-01-31": "Feb 1 IEEPA tariffs confirmed: 25% Canada (10% energy), 25% Mexico, 10% China",
    "2025-02-03": "30-day pause for Canada and Mexico",
    "2025-02-04": "10% on China takes effect (implementation)",
    "2025-03-03": "Canada/Mexico 25% goes ahead Mar 4; China +10% (to 20%)",
    "2025-03-06": "USMCA-compliant imports exempted",
    "2025-03-26": "25% Section 232 tariff on autos and parts",
    "2025-04-02": "Liberation Day: 10% baseline + Annex I reciprocal rates",
    "2025-04-03": "Auto tariff takes effect (implementation)",
    "2025-04-07": "10% baseline in force (implementation, weekend roll-forward)",
    "2025-04-08": "Additional 50% on China (to 104%)",
    "2025-04-09": "China raised to 125%; 104% in force",
    "2025-04-10": "90-day pause on Annex I rates above 10% (non-China)",
}


# ----------------------------------------------------------------------------- 1. daily gamma
def daily_gamma():
    D = F.data(sample="2025")
    out = {}
    for conv in ("narr", "news"):
        ev, sm, un = G.build(conv, S25)
        ev["description"] = ev["date"].map(DESC).fillna("")
        name = "y25_" + conv
        ev.to_csv(R.p_int("gamma_%s.csv" % name), index=False)
        sm.to_csv(R.p_int("smatched_%s.csv" % name))
        un.to_csv(R.p_res("y25_gamma_unmatched_%s.csv" % conv), index=False)
        dist, cats = G.distribution(ev, D)
        dist.to_csv(R.p_res("y25_gamma_distribution_%s.csv" % conv), index=False)
        out[conv] = ev
    ev = out["narr"].merge(out["news"][["date", "gamma", "s_bar_matched", "matched_actions"]], on="date", suffixes=("", "_news"))
    ev.to_csv(R.p_res("y25_gamma_events.csv"), index=False)
    return ev


# ----------------------------------------------------------------------------- 1. daily LP
DAILY_MODELS = (("M1", ("avg", "rel", "joint")), ("M2", ("avg", "rel")), ("M3", ("avg", "rel", "joint")),
                ("M3c", ("avg",)), ("M4", ("joint",)))


def daily_reps(conv):
    D = F.data(sample="2025")
    c = M.Ctx(D, conv="y25_" + conv)
    rep = pd.concat([M.replicates(c, m, k, HS25) for m, k in DAILY_MODELS], axis=1)
    rep.to_csv(R.p_int("rep_y25_%s_event.csv" % conv))
    cv = []
    for m in ("M1", "M3", "M4"):
        for h in HS25:
            cv.append(dict(model=m, h=h, sse=M.cv_error(c, m, "joint", h)))
    pd.DataFrame(cv).to_csv(R.p_res("y25_daily_cv_%s.csv" % conv), index=False)
    return rep, c


def daily_summary(rep, conv):
    """lambda / delta / lambda(gamma=1) / theory delta by horizon and range; restriction tests (n1 = 14)."""
    R.HS = HS25                      # local override: the summariser iterates over R.HS and RS.RANGES
    RS.RANGES = RANGES25
    out = []
    for m, src in (("M1", "sep"), ("M1", "joint"), ("M2", "sep"), ("M3", "sep"), ("M3", "joint"), ("M3c", "sep"), ("M4", "joint")):
        p = RS.paths(rep, m, src)
        out.append(p)
    p = pd.concat(out)
    p["conv"] = conv
    tests = []
    for lab, hs in RANGES25.items():
        g1, g2 = RS.restriction_fns("M3", "joint", "joint", hs, R.N1)
        Fs, pv, Gn = F.jk_wald(rep, [g1, g2])
        tests.append(dict(conv=conv, horizon=lab, F=Fs, p=pv, G=Gn))
        for t, fn, alt in (("lam_avg > 0", RS.rng_fn("M1", "avg", "lam_avg", hs), "greater"),
                           ("lam_rel > 0", RS.rng_fn("M1", "rel", "lam_rel", hs), "greater"),
                           ("del_avg < 0 (M3)", RS.rng_fn("M3", "avg", "del_avg", hs), "less")):
            s = RS.jk(rep, fn, alt)
            tests.append(dict(conv=conv, horizon=lab, test=t, est=s["est"], se=s["se"], p=s["p"], G=s["G"]))
    return p, pd.DataFrame(tests)


# ----------------------------------------------------------------------------- 2. intraday units
def unit_table():
    ev = pd.read_csv(os.path.join(FU, "intermediate", "events_2025.csv"))
    meta = ev[ev.window == "short"].set_index("unit_id")
    con = pd.read_csv(os.path.join(FU, "intermediate", "units_2025_content.csv")).set_index("unit_id")
    tau = con[["tau_" + c for c in CCY]].values
    s = con[["s_" + c for c in CCY]].values
    ids = list(con.index)
    mt = pd.read_csv(MATCH)
    if mt["foreign_unit"].duplicated().any():
        raise RuntimeError("a foreign unit is matched twice")
    is_us = (np.abs(tau) > 0.05).any(axis=1)
    sm = np.where(is_us[:, None], s, 0.0)                 # own foreign content of mixed-side units
    matched = {i: [] for i in ids}
    for r in mt.itertuples():
        a, b = ids.index(r.foreign_unit), ids.index(r.us_unit)
        if is_us[a]:
            raise RuntimeError("foreign unit %s has U.S. content" % r.foreign_unit)
        sm[b] += s[a]
        matched[r.us_unit].append(r.foreign_unit)
    foreign_only = [ids[i] for i in range(len(ids)) if not is_us[i] and np.abs(s[i]).sum() > 0]
    unmatched = [u for u in foreign_only if u not in set(mt["foreign_unit"])]
    rows = []
    for i, u in enumerate(ids):
        if not is_us[i]:
            continue
        tb, sb = tau[i].mean(), sm[i].mean()
        conflict = sb != 0 and np.sign(sb) != np.sign(tb)
        g = np.nan if tb == 0 else (0.0 if conflict else sb / tb)
        own = np.abs(s[i]).sum() > 0
        unres = any(np.abs(s[ids.index(f)]).sum() == 0 for f in matched[u])
        rows.append(dict(unit_id=u, time_et=meta.loc[u, "time_et"], kind=meta.loc[u, "kind"], phase=meta.loc[u, "phase"],
                         description=meta.loc[u, "description"], targets=";".join(np.array(CCY)[np.abs(tau[i]) > 0.05]),
                         tau_bar=tb, tau_max=float(tau[i][np.argmax(np.abs(tau[i]))]),
                         matched_units=";".join(matched[u] + ([u + " (own)"] if own else [])),
                         s_bar_matched=sb, gamma=g, sign_conflict=bool(conflict), small_denominator=abs(tb) < G.SMALL,
                         unresolved=bool(unres), single_target=int((np.abs(tau[i]) > 0.05).sum() == 1)))
    ut = pd.DataFrame(rows)
    ut.to_csv(R.p_res("y25_units_gamma.csv"), index=False)
    pd.DataFrame(dict(unit_id=unmatched)).to_csv(R.p_res("y25_units_unmatched.csv"), index=False)
    smat = pd.DataFrame(sm, index=ids, columns=CCY)
    return ut, pd.DataFrame(tau, index=ids, columns=CCY), smat


def unit_arrays(ut, tau, window):
    bil = pd.read_csv(os.path.join(FU, "intermediate", "events_2025_bilateral.csv"))
    E = bil[bil.window == window].pivot(index="unit_id", columns="currency", values="e")[CCY]
    ids = list(ut["unit_id"])
    E = E.loc[ids].values
    T = tau.loc[ids].values
    ok = ~np.isnan(E)
    J = ok.sum(axis=1)
    eb = np.nansum(E, axis=1) / J
    tbk = np.where(ok, T, 0).sum(axis=1) / J                    # tau mean over available currencies
    et = np.where(ok, E - eb[:, None], np.nan)
    tt = np.where(ok, T - tbk[:, None], np.nan)
    g = ut["gamma"].fillna(0.0).values
    return dict(ids=ids, E=E, eb=eb, tb=T.mean(axis=1), tt=tt, et=et, g=g, ok=ok, J=J, tbk=tbk)


def _ols(y, X):
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    return b


UNIT_MODELS = {
    "M1": {"avg": lambda a: [a["tb"]], "rel": lambda a: [a["tt"]]},
    "M2g": {"avg": lambda a: [a["tb"], (a["g"] > 0) * a["tb"]], "rel": lambda a: [a["tt"], ((a["g"] > 0) * 1.0)[:, None] * a["tt"]]},
    "M3": {"avg": lambda a: [a["tb"], a["g"] * a["tb"]], "rel": lambda a: [a["tt"], a["g"][:, None] * a["tt"]]},
    "M3c": {"avg": lambda a: [a["tb"], a["g"] * a["tb"], a["g"]]},
}
NAMES = {"M1": {"avg": ["lam_avg"], "rel": ["lam_rel"]}, "M2g": {"avg": ["lam_avg", "del_avg"], "rel": ["lam_rel", "del_rel"]},
         "M3": {"avg": ["lam_avg", "del_avg"], "rel": ["lam_rel", "del_rel"]}, "M3c": {"avg": ["lam_avg", "del_avg", "c_g"]}}


def unit_fit(a, model, kind, keep):
    if kind == "avg":
        X = np.column_stack([np.ones(len(a["eb"]))] + UNIT_MODELS[model]["avg"](a))[keep]
        return _ols(a["eb"][keep], X)[1:]
    if kind == "rel":
        cols = UNIT_MODELS[model]["rel"](a)
        m = a["ok"] & keep[:, None]
        X = np.column_stack([c[m] for c in cols])
        return _ols(a["et"][m], X)
    # joint (M1 / M3 / M4): e_jk = const + ...
    n1 = R.N1
    tb = np.repeat(a["tb"][:, None], len(CCY), axis=1)
    g = np.repeat(a["g"][:, None], len(CCY), axis=1)
    tt = a["tt"]
    if model == "M1":
        cols = [tb, tt]
    elif model == "M3":
        cols = [tb, tt, g * tb, g * tt]
    else:
        cols = [tb - g * tb / n1 - g * tt / n1, tt + g * tb * (-n1 + 1.0 / n1) + g * tt / n1]
    m = a["ok"] & keep[:, None]
    X = np.column_stack([np.ones(m.sum())] + [c[m] for c in cols])
    return _ols(a["E"][m], X)


def unit_reps(a, sample_mask=None):
    """Replicate table (rows 'none' + deleted unit) for all unit-level models."""
    n = len(a["ids"])
    base = np.ones(n, bool) if sample_mask is None else sample_mask.copy()
    dels = [None] + [i for i in range(n) if base[i]]
    cols = {}
    for model, kinds in UNIT_MODELS.items():
        for kind in kinds:
            vals = []
            for d in dels:
                k = base.copy()
                if d is not None:
                    k[d] = False
                vals.append(unit_fit(a, model, kind, k))
            vals = np.array(vals)
            for i, nm in enumerate(NAMES[model][kind]):
                cols["%s_%s|0|%s" % (model, kind, nm)] = vals[:, i]
    for model in ("M1", "M3", "M4"):
        vals = []
        for d in dels:
            k = base.copy()
            if d is not None:
                k[d] = False
            vals.append(unit_fit(a, model, "joint", k)[1:])
        vals = np.array(vals)
        nm = {"M1": ["lam_avg", "lam_rel"], "M3": ["lam_avg", "lam_rel", "del_avg", "del_rel"], "M4": ["lam_avg", "lam_rel"]}[model]
        for i, x in enumerate(nm):
            cols["%s_joint|0|%s" % (model, x)] = vals[:, i]
    idx = ["none"] + [a["ids"][d] for d in dels[1:]]
    return pd.DataFrame(cols, index=pd.Index(idx, name="dropped"))


def unit_cv(a, sample_mask=None):
    """Leave-one-unit-out squared prediction error of e_jk (joint models, with constant)."""
    n = len(a["ids"])
    base = np.ones(n, bool) if sample_mask is None else sample_mask.copy()
    out = {}
    for model in ("M1", "M3", "M4"):
        full_k = base.copy()
        sse = 0.0
        for i in np.where(base)[0]:
            k = full_k.copy()
            k[i] = False
            b = unit_fit(a, model, "joint", k)
            one = np.zeros(n, bool)
            one[i] = True
            m = a["ok"][i]
            tb, tt, g = a["tb"][i], a["tt"][i][m], a["g"][i]
            if model == "M1":
                X = [np.full(m.sum(), tb), tt]
            elif model == "M3":
                X = [np.full(m.sum(), tb), tt, np.full(m.sum(), g * tb), g * tt]
            else:
                n1 = R.N1
                X = [tb - g * tb / n1 - g * tt / n1, tt + g * tb * (-n1 + 1.0 / n1) + g * tt / n1]
            X = np.column_stack([np.ones(m.sum())] + X)
            sse += float(((a["E"][i][m] - X @ b) ** 2).sum())
        out[model] = sse
    return out


def unit_summary(rep, window, sample):
    rows = []
    th = lambda r, i: R.theory_delta(r["M3_joint|0|lam_avg"], r["M3_joint|0|lam_rel"])[i]  # noqa: E731
    stats_ = [
        ("M1", "avg", "lam_avg", lambda r: r["M1_avg|0|lam_avg"]),
        ("M1", "rel", "lam_rel", lambda r: r["M1_rel|0|lam_rel"]),
        ("M2g", "avg", "del_avg (binary)", lambda r: r["M2g_avg|0|del_avg"]),
        ("M2g", "rel", "del_rel (binary)", lambda r: r["M2g_rel|0|del_rel"]),
        ("M3", "avg", "lam_avg", lambda r: r["M3_avg|0|lam_avg"]),
        ("M3", "avg", "del_avg", lambda r: r["M3_avg|0|del_avg"]),
        ("M3", "avg", "lam_avg(g=1)", lambda r: r["M3_avg|0|lam_avg"] + r["M3_avg|0|del_avg"]),
        ("M3", "rel", "lam_rel", lambda r: r["M3_rel|0|lam_rel"]),
        ("M3", "rel", "del_rel", lambda r: r["M3_rel|0|del_rel"]),
        ("M3", "rel", "lam_rel(g=1)", lambda r: r["M3_rel|0|lam_rel"] + r["M3_rel|0|del_rel"]),
        ("M3c", "avg", "del_avg", lambda r: r["M3c_avg|0|del_avg"]),
        ("M3c", "avg", "c_g", lambda r: r["M3c_avg|0|c_g"]),
        ("M3 joint", "avg", "del_avg - theory", lambda r: r["M3_joint|0|del_avg"] - th(r, 0)),
        ("M3 joint", "rel", "del_rel - theory", lambda r: r["M3_joint|0|del_rel"] - th(r, 1)),
        ("M4", "avg", "lam_avg", lambda r: r["M4_joint|0|lam_avg"]),
        ("M4", "rel", "lam_rel", lambda r: r["M4_joint|0|lam_rel"]),
    ]
    for m, side, stat, fn in stats_:
        alt = "less" if stat == "del_avg" and m == "M3" else "two"
        s = RS.jk(rep, fn, alt)
        rows.append(dict(window=window, sample=sample, model=m, side=side, stat=stat, **s))
    g1 = lambda r: r["M3_joint|0|del_avg"] - th(r, 0)  # noqa: E731
    g2 = lambda r: r["M3_joint|0|del_rel"] - th(r, 1)  # noqa: E731
    Fs, pv, Gn = F.jk_wald(rep, [g1, g2])
    rows.append(dict(window=window, sample=sample, model="M3 joint", side="joint", stat="restriction F", est=Fs, p=pv, G=Gn))
    return rows


def units_analysis(ut, tau):
    rows, cvrows, infl = [], [], []
    for w in WINDOWS:
        a = unit_arrays(ut, tau, w)
        kinds = ut["kind"].values
        samples = {
            "all U.S. units": np.ones(len(ut), bool),
            "excl. mixed (Apr 9 pause, Geneva)": ~np.isin(kinds, ["mixed"]),
            "escalations only": ut["tau_bar"].values > 0,
            "excl. China-only units": ut["targets"].values != "CNY",
            "excl. Liberation Day": ut["unit_id"].values != "U21_apr2_liberation",
        }
        for sname, mask in samples.items():
            rep = unit_reps(a, mask)
            if w == "short" and sname == "all U.S. units":
                rep.to_csv(R.p_int("rep_y25_units_short.csv"))
                for stat, fn in (("del_avg", lambda r: r["M3_avg|0|del_avg"]), ("del_rel", lambda r: r["M3_rel|0|del_rel"])):
                    full = fn(rep.loc["none"])
                    for u, r in rep.drop(index="none").iterrows():
                        infl.append(dict(stat=stat, dropped=u, est_without=fn(r), shift=fn(r) - full))
            rows += unit_summary(rep, w, sname)
            cv = unit_cv(a, mask)
            cvrows.append(dict(window=w, sample=sname, n_units=int(mask.sum()), **{"sse_" + k: v for k, v in cv.items()},
                               **{"ratio_%s_M1" % k: cv[k] / cv["M1"] for k in ("M3", "M4")}))
    pd.DataFrame(rows).to_csv(R.p_res("y25_units_estimates.csv"), index=False)
    pd.DataFrame(cvrows).to_csv(R.p_res("y25_units_cv.csv"), index=False)
    inf = pd.DataFrame(infl)
    inf["abs_shift"] = inf["shift"].abs()
    inf.sort_values(["stat", "abs_shift"], ascending=[True, False]).to_csv(R.p_res("y25_units_influence.csv"), index=False)


# ----------------------------------------------------------------------------- 3. out of sample
def oos(ut, tau):
    """2018-20 h = 0 coefficients (main set, baseline gamma) applied to each 2025 unit."""
    rep = pd.read_csv(R.p_int("rep_main_event.csv"), index_col=0).loc["none"]
    co = {}
    for h in (0, 1):
        co[("M1", h)] = (rep["M1_joint|%d|lam_avg" % h], rep["M1_joint|%d|lam_rel" % h], 0.0, 0.0)
        co[("M3", h)] = (rep["M3_joint|%d|lam_avg" % h], rep["M3_joint|%d|lam_rel" % h],
                         rep["M3_joint|%d|del_avg" % h], rep["M3_joint|%d|del_rel" % h])
        la, lr = rep["M4_joint|%d|lam_avg" % h], rep["M4_joint|%d|lam_rel" % h]
        co[("M4", h)] = (la, lr) + R.theory_delta(la, lr)
    rows, pred_rows = [], []
    for w in WINDOWS:
        a = unit_arrays(ut, tau, w)
        for (m, h), (la, lr, da, dr) in co.items():
            pa = (la + da * a["g"]) * a["tb"]
            pr = (lr + dr * a["g"])[:, None] * a["tt"]
            for sname, mask in (("all U.S. units", np.ones(len(ut), bool)), ("escalations only", ut["tau_bar"].values > 0),
                                ("excl. Liberation Day", ut["unit_id"].values != "U21_apr2_liberation")):
                y, p = a["eb"][mask], pa[mask]
                yt, ptt = a["et"][mask], pr[mask]
                okm = ~np.isnan(yt)
                ss0a, ss1a = float((y ** 2).sum()), float(((y - p) ** 2).sum())
                ss0r, ss1r = float((yt[okm] ** 2).sum()), float(((yt[okm] - ptt[okm]) ** 2).sum())
                sl_a = float((y * p).sum() / (p * p).sum()) if (p * p).sum() > 0 else np.nan
                sl_r = float((yt[okm] * ptt[okm]).sum() / (ptt[okm] ** 2).sum())
                rows.append(dict(window=w, coef_h=h, model=m, sample=sname, n_units=int(mask.sum()),
                                 lam_avg=la, lam_rel=lr, del_avg=da, del_rel=dr,
                                 r2oos_avg=1 - ss1a / ss0a, r2oos_rel=1 - ss1r / ss0r, slope_avg=sl_a, slope_rel=sl_r,
                                 corr_avg=float(np.corrcoef(y, p)[0, 1]) if np.std(p) > 0 else np.nan))
            if h == 0:
                for i, u in enumerate(a["ids"]):
                    pred_rows.append(dict(window=w, model=m, unit_id=u, gamma=a["g"][i], tau_bar=a["tb"][i],
                                          e_bar=a["eb"][i], pred_avg=pa[i]))
    pd.DataFrame(rows).to_csv(R.p_res("y25_oos.csv"), index=False)
    pd.DataFrame(pred_rows).to_csv(R.p_res("y25_oos_predictions.csv"), index=False)


def liberation(ut, tau):
    """Liberation Day: what delta (given the 2018-20 lambda) or what gamma (given the theory delta) would
    reproduce the observed common dollar move, for each window and coefficient horizon."""
    rep = pd.read_csv(R.p_int("rep_main_event.csv"), index_col=0)
    rows = []
    for w in WINDOWS:
        a = unit_arrays(ut, tau, w)
        i = a["ids"].index("U21_apr2_liberation")
        tb, g, y = a["tb"][i], a["g"][i], a["eb"][i]
        for h in (0, 1, 2, 5):
            r0 = rep.loc["none"]
            la, lr = r0["M3_joint|%d|lam_avg" % h], r0["M3_joint|%d|lam_rel" % h]
            da = r0["M3_joint|%d|del_avg" % h]
            la1 = r0["M1_joint|%d|lam_avg" % h]
            l4a, l4r = r0["M4_joint|%d|lam_avg" % h], r0["M4_joint|%d|lam_rel" % h]
            dth = R.theory_delta(l4a, l4r)[0]
            # jackknife s.e. of the M1 prediction
            pr = RS.jk(rep, lambda r: r["M1_joint|%d|lam_avg" % h] * tb)
            rows.append(dict(window=w, coef_h=h, tau_bar=tb, gamma=g, e_bar=y,
                             pred_M1=la1 * tb, pred_M1_se=pr["se"], pred_M3=(la + da * g) * tb,
                             pred_M4=(l4a + dth * g) * tb, del_avg_M3=da, del_avg_theory=dth,
                             del_required=(y / tb - la) / g, gamma_required_theory=(y / tb - l4a) / dth if dth != 0 else np.nan))
    pd.DataFrame(rows).to_csv(R.p_res("y25_liberation.csv"), index=False)


# ----------------------------------------------------------------------------- variation comparison
def variation(ev25, ut):
    """How much gamma variation each episode supplies: weighted moments of gamma and of the interaction regressor."""
    ev18 = pd.read_csv(R.p_int("gamma_narr.csv"))
    D18, D25 = F.data(), F.data(sample="2025")
    out = []
    for lab, ev, D in (("2018-20 daily (narr)", ev18, D18), ("2025 daily (narr)", ev25, D25),
                       ("2025 daily (news)", ev25.assign(gamma=ev25["gamma_news"]), D25)):
        tau = pd.DataFrame(D.tau, index=D.dates, columns=D.ccy)
        tb = tau.mean(axis=1)
        tt = tau.sub(tb, axis=0)
        d = pd.to_datetime(ev["date"])
        e = ev.assign(wa=tb.reindex(d).values ** 2, wr=(tt.reindex(d) ** 2).sum(axis=1).values)
        e = e[e["gamma"].notna() & e["wa"].notna()]
        out.append(_var_row(lab, e["gamma"].values, e["wa"].values, e["wr"].values))
    con = pd.read_csv(os.path.join(FU, "intermediate", "units_2025_content.csv")).set_index("unit_id")
    T = con.loc[ut["unit_id"], ["tau_" + c for c in CCY]].values
    tb = T.mean(axis=1)
    out.append(_var_row("2025 intraday units", ut["gamma"].fillna(0).values, tb ** 2, ((T - tb[:, None]) ** 2).sum(axis=1)))
    pd.DataFrame(out).to_csv(R.p_res("y25_variation.csv"), index=False)


def _var_row(lab, g, wa, wr):
    def wm(w):
        w = w / w.sum()
        m = (w * g).sum()
        return m, np.sqrt((w * (g - m) ** 2).sum())
    ma, sa = wm(wa)
    mr, sr = wm(wr)
    top = np.argsort(-(g ** 2 * wa))
    share_top = float((g ** 2 * wa)[top[:1]].sum() / (g ** 2 * wa).sum()) if (g ** 2 * wa).sum() > 0 else np.nan
    return dict(sample=lab, n_events=len(g), n_positive=int((g > 0).sum()), max_gamma=float(np.max(g)),
                mean_w_avg=ma, sd_w_avg=sa, mean_w_rel=mr, sd_w_rel=sr, top_event_share_interaction=share_top)


def main():
    ev = daily_gamma()
    print(ev[["date", "tau_bar", "gamma", "gamma_news"]].round(3).to_string(), flush=True)
    allp, allt = [], []
    for conv in ("narr", "news"):
        rep, c = daily_reps(conv)
        p, t = daily_summary(rep, conv)
        allp.append(p)
        allt.append(t)
        print("daily", conv, "done", flush=True)
    pd.concat(allp).to_csv(R.p_res("y25_daily_paths.csv"), index=False)
    pd.concat(allt).to_csv(R.p_res("y25_daily_tests.csv"), index=False)
    ut, tau, smat = unit_table()
    smat.to_csv(R.p_int("y25_units_smatched.csv"))
    print(ut[["unit_id", "tau_bar", "s_bar_matched", "gamma", "sign_conflict", "unresolved"]].round(3).to_string(), flush=True)
    units_analysis(ut, tau)
    oos(ut, tau)
    liberation(ut, tau)
    variation(ev, ut)
    print("done")


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    main()
