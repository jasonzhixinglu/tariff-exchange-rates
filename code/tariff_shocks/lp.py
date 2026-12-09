"""Local-projection engine for Figures 3, 4 and B.1 of BoE SWP 1139.

    (2)  e_{t+h} - e_{t-1} = a_h + b_h eps_t + g_h' x_{t-1} + u
    (3)  e_{t+h} - e_{t-1} = a_h + b1_h eps_t + b2_h eps_t^Ret + d_h Ret_t + g_h' x_{t-1} + u

e = 100 x log of the outcome; business days 2018-01-02..2020-12-31; eps = 0 on non-event days;
h = 0..60 business days; Newey-West (Bartlett, 4 lags) standard errors; 4 lags of the daily change
of the outcome. Controls x_{t-1}: spec "controls" adds lagged VIX and the lagged U.S.-euro-area AAA
10y yield differential (the authors' Stavrakeva-Tang news index, CIP deviations and China yields are
not freely available); spec "lags_only" has no controls.

Samples
  all     every U.S. event day (Figure 3). On a day split into China and world legs,
          eps^Ret = sum over legs of eps_leg x Ret_leg.
  global  the U.S. 'global' events (Figures 4 and B.1): eps = the world leg, Ret = its retaliation
          indicator. China-only event days are dropped from the sample ("drop", the default chosen
          by fit to the published figures) or kept as non-event days ("zero").

Outcomes: BIS daily broad NEER for the USD, CNY and EUR (increase = appreciation); CNY per USD
(onshore DEXCHUS stands in for the authors' CNH) and EUR per USD (1/DEXUSEU), where a decline is a
USD depreciation.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_market_data as M  # noqa: E402

H = 60
NLAGS = 4
HAC_LAGS = 4
Z90, Z68 = 1.6449, 0.9945
SAMPLE = ("2018-01-01", "2020-12-31")
VARS = {"effective_usd": "neer_usd", "effective_cny": "neer_cny", "effective_eur": "neer_eur",
        "cny_per_usd": "cny_per_usd", "eur_per_usd": "eur_per_usd"}
FIGURES = {
    "figure3": dict(sample="all", eq="B", outcomes=["effective_usd", "effective_cny", "cny_per_usd"],
                    panels=["A_average", "B1_no_retaliation", "B2_marginal_retaliation", "B1plusB2_retaliation"]),
    "figure4": dict(sample="global", eq="B", outcomes=["effective_usd", "effective_eur", "eur_per_usd"],
                    panels=["B1_no_retaliation", "B2_marginal_retaliation", "B1plusB2_retaliation"]),
    "figureB1": dict(sample="global", eq="A", outcomes=["effective_usd", "effective_eur", "eur_per_usd"],
                     panels=["A_average"]),
}


_MARKET = {}


def market():
    if "m" not in _MARKET:
        m = M.load()
        cal = pd.bdate_range("2017-06-01", "2021-06-30")
        m = m.reindex(cal).ffill(limit=3)
        for o, v in VARS.items():
            m["l_" + o] = 100 * np.log(m[v])
        m["yd"] = m["us10y"] - m["ea10y"]
        _MARKET["m"] = m
    return _MARKET["m"]


def shocks(daily, sample="all", news=False, global_mode="drop"):
    """eps, eps_ret, ret on business days of 2018-20 from a daily_tariff_shocks table."""
    d = daily.copy()
    d["date"] = pd.to_datetime(d["date"])
    d = d[(d["date"] >= SAMPLE[0]) & (d["date"] <= SAMPLE[1])].set_index("date")
    suf = "_news" if news else ""
    ch = d["us_china_shock%s_pp" % suf]
    wo = d["us_world_shock%s_pp" % suf]
    rc = d["retaliation_baseline_us_china"].astype(float).fillna(0)
    rw = d["retaliation_baseline_us_world"].astype(float).fillna(0)
    if sample == "all":
        eps = d["us_shock%s_pp" % suf]
        out = pd.DataFrame({"eps": eps, "eps_ret": ch.fillna(0) * rc + wo.fillna(0) * rw,
                            "ret": d["retaliation_baseline"].astype(float).fillna(0)})
        out.loc[eps.isna(), "eps_ret"] = np.nan
    else:
        out = pd.DataFrame({"eps": wo, "eps_ret": wo * rw, "ret": rw})
        china_only = (ch.fillna(0) != 0) & (wo.fillna(0) == 0)
        if global_mode == "drop":
            out = out[~china_only]
    return out


def _nw_cov(X, u, L):
    n = len(u)
    XtX_inv = np.linalg.inv(X.T @ X)
    Xu = X * u[:, None]
    S = Xu.T @ Xu
    for l in range(1, L + 1):
        w = 1 - l / (L + 1)
        G = Xu[l:].T @ Xu[:-l]
        S += w * (G + G.T)
    return XtX_inv @ S @ XtX_inv


def estimate(sh, outcomes, spec="controls", eqs=("A", "B"), H=H):
    """Returns a long table of estimates (one row per outcome, panel, h)."""
    m = market()
    pos = pd.Series(np.arange(len(m)), index=m.index)
    idx = pos.reindex(sh.index).values
    if np.isnan(idx).any():
        raise RuntimeError("shock dates outside the market calendar")
    idx = idx.astype(int)
    rows = []
    for out in outcomes:
        le = m["l_" + out].values
        de = np.r_[np.nan, np.diff(le)]
        ctrl = [de[idx - k] for k in range(1, NLAGS + 1)]
        if spec == "controls":
            ctrl += [m["vix"].values[idx - 1], m["yd"].values[idx - 1]]
        C = np.column_stack(ctrl)
        base = le[idx - 1]
        for eq in eqs:
            names = ["eps"] if eq == "A" else ["eps", "eps_ret", "ret"]
            Xs = sh[names].values
            X = np.column_stack([np.ones(len(sh)), Xs, C])
            for h in range(H + 1):
                y = le[idx + h] - base
                ok = ~np.isnan(y) & ~np.isnan(X).any(axis=1)
                Xo, yo = X[ok], y[ok]
                b = np.linalg.lstsq(Xo, yo, rcond=None)[0]
                u = yo - Xo @ b
                V = _nw_cov(Xo, u, HAC_LAGS)
                ev = Xs[ok]
                terms = ({"A_average": [1]} if eq == "A" else
                         {"B1_no_retaliation": [1, 0], "B2_marginal_retaliation": [0, 1],
                          "B1plusB2_retaliation": [1, 1]})
                for panel, w in terms.items():
                    wv = np.zeros(X.shape[1])
                    wv[1:1 + len(w)] = w
                    est, se = float(wv @ b), float(np.sqrt(wv @ V @ wv))
                    rows.append(dict(outcome=out, panel=panel, h=h, beta=est, se=se,
                                     lo68=est - Z68 * se, hi68=est + Z68 * se,
                                     lo90=est - Z90 * se, hi90=est + Z90 * se, nobs=int(ok.sum()),
                                     n_events=int((ev[:, 0] != 0).sum()),
                                     n_ret_events=int((ev[:, 1] != 0).sum()) if eq == "B" else np.nan))
    return pd.DataFrame(rows)


def run_figure(daily, figure, spec="controls", news=False, global_mode="drop", drop_dates=(), H=H):
    f = FIGURES[figure]
    sh = shocks(daily, f["sample"], news=news, global_mode=global_mode)
    if len(drop_dates):
        sh = sh.drop(index=pd.to_datetime(list(drop_dates)), errors="ignore")
    est = estimate(sh, f["outcomes"], spec, eqs=("A",) if f["eq"] == "A" else ("A", "B"), H=H)
    est = est[est["panel"].isin(f["panels"])]
    est.insert(0, "figure", figure)
    return est


def summarize(est, h0=5, h1=25):
    """Average over h0..h1, share of h in 0..60 where the 90% band excludes zero (and its sign), peak."""
    def f(g):
        w = g[(g["h"] >= h0) & (g["h"] <= h1)]
        sig = (g["lo90"] > 0) | (g["hi90"] < 0)
        return pd.Series(dict(avg_h5_25=w["beta"].mean(), beta_h20=g.loc[g["h"] == 20, "beta"].iloc[0],
                              peak=g.loc[g["beta"].abs().idxmax(), "beta"], n_sig90=int(sig.sum()),
                              n_sig90_pos=int((g["lo90"] > 0).sum()), n_sig90_neg=int((g["hi90"] < 0).sum()),
                              n_events=g["n_events"].max(),
                              n_ret_events=g["n_ret_events"].max()))
    keys = [c for c in est.columns if c not in ("h", "beta", "se", "lo68", "hi68", "lo90", "hi90",
                                                 "nobs", "n_events", "n_ret_events")]
    return est.groupby(keys, sort=False).apply(f, include_groups=False).reset_index()
