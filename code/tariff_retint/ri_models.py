"""Local projections of the exchange rate on U.S. tariff announcements conditional on retaliation intensity.

Aggregate (NEER):  ebar_{t+h}-ebar_{t-1} = a + (lam_avg + del_avg g_t) taubar_t [+ c g_t] + controls
Relative (date FE): e_{j,t+h}-e_{j,t-1} = a_j + mu_t + (lam_rel + del_rel g_t) tau~_jt + own lags
Joint (currency FE): both, with VIX_{t-1}, (US-EA 10y)_{t-1} and own lags (as in the previous reports).
Controls are the existing predetermined ones (4 own lags; VIX and the 10y spread in the aggregate and
joint regressions). Tariff regressors are zero on days without a U.S. announcement; foreign retaliation
announcements do NOT enter as separate shocks.

Models: M1 no interaction; M2 database binary R (tau x R, R main effect in avg); M3 continuous gamma
(main); M3c M3 + gamma main effect; M3m matched retaliation components (sbar^m, s~^m on the U.S. date);
M4 theory-restricted joint model (two parameters; delta = theory_delta(lam)).
Inference: delete-one-event jackknife (49 events: U.S. days + foreign retaliation days) and a grouped
month-block jackknife deleting all announcements of a calendar month together (dependence across nearby
announcements); Driscoll-Kraay HAC (lag h+4) handles overlapping windows; Driscoll-Kraay s.e. of the coefficients as a check.
"""
import numpy as np
import pandas as pd

import ri_common as R
import ri_gamma as G
from ri_common import F, LP, A



class Ctx:
    def __init__(self, D, conv="narr", gamma_kind="gamma", rows=None, events=None, drop_dates=(), n1=None):
        self.D = D
        self.n1 = n1 or len(D.ccy)
        tb, tt, sb, st, S, Rr = A.parts(D, "s_con")
        self.tb, self.tt, self.R = tb, tt, Rr
        self.g = G.gamma_series(conv, D.dates, gamma_kind)[:, None]
        sm = pd.read_csv(R.p_int("smatched_%s.csv" % ("narr" if conv == "value" else conv)), index_col=0, parse_dates=True)
        sm = sm.reindex(D.dates).fillna(0.0)[D.ccy].values
        self.smb = D.avg(sm)[:, None]
        self.smt = D.dev(sm)
        ev = F.events(D) if events is None else events
        drop = pd.to_datetime(list(drop_dates))
        self.events = [e for e in ev if e not in set(drop)]
        r = D.ok.copy() if rows is None else rows.copy()
        r &= ~np.isin(D.dates, drop)
        self.rows = r
        self.groups = clusters(self.events)


def clusters(events, gap=None):
    """Dependence-robust blocks: all announcements of the same calendar month are deleted together
    (chaining events less than 20 business days apart merges 30 of the 49 events into one block)."""
    ev = sorted(events)
    groups = {}
    for e in ev:
        groups.setdefault((e.year, e.month), []).append(e)
    return list(groups.values())


def regs(c, model, kind, n1=None):
    tb, tt, g = c.tb, c.tt, c.g
    n1 = n1 or c.n1
    if model == "M1":
        return {"avg": [("lam_avg", tb)], "rel": [("lam_rel", tt)], "joint": [("lam_avg", tb), ("lam_rel", tt)]}[kind]
    if model == "M2":
        Rr = c.R
        return {"avg": [("lam_avg", tb), ("del_avg", Rr * tb), ("d_R", Rr)], "rel": [("lam_rel", tt), ("del_rel", Rr * tt)],
                "joint": [("lam_avg", tb), ("lam_rel", tt), ("del_avg", Rr * tb), ("del_rel", Rr * tt), ("d_R", Rr)]}[kind]
    if model == "M2g":   # binary indicator built from the matched gamma: 1[gamma > 0]
        Rg = (g > 0).astype(float)
        return {"avg": [("lam_avg", tb), ("del_avg", Rg * tb), ("d_R", Rg)], "rel": [("lam_rel", tt), ("del_rel", Rg * tt)],
                "joint": [("lam_avg", tb), ("lam_rel", tt), ("del_avg", Rg * tb), ("del_rel", Rg * tt), ("d_R", Rg)]}[kind]
    if model == "M3b":   # binary + continuous: does gamma add information beyond 1[gamma > 0]?
        Rg = (g > 0).astype(float)
        return {"avg": [("lam_avg", tb), ("bin_avg", Rg * tb), ("del_avg", g * tb)],
                "rel": [("lam_rel", tt), ("bin_rel", Rg * tt), ("del_rel", g * tt)],
                "joint": [("lam_avg", tb), ("lam_rel", tt), ("bin_avg", Rg * tb), ("bin_rel", Rg * tt),
                          ("del_avg", g * tb), ("del_rel", g * tt)]}[kind]
    if model == "M3":
        return {"avg": [("lam_avg", tb), ("del_avg", g * tb)], "rel": [("lam_rel", tt), ("del_rel", g * tt)],
                "joint": [("lam_avg", tb), ("lam_rel", tt), ("del_avg", g * tb), ("del_rel", g * tt)]}[kind]
    if model == "M3c":
        return {"avg": [("lam_avg", tb), ("del_avg", g * tb), ("c_g", g)], "rel": [("lam_rel", tt), ("del_rel", g * tt)],
                "joint": [("lam_avg", tb), ("lam_rel", tt), ("del_avg", g * tb), ("del_rel", g * tt), ("c_g", g)]}[kind]
    if model == "M3m":
        return {"avg": [("lam_avg", tb), ("kap_avg", c.smb)], "rel": [("lam_rel", tt), ("kap_rel", c.smt)],
                "joint": [("lam_avg", tb), ("lam_rel", tt), ("kap_avg", c.smb), ("kap_rel", c.smt)]}[kind]
    if model.startswith("M4"):
        # e = lam_avg [tb + d_avg^a g tb + d_rel^a g tt] + lam_rel [tt + d_avg^r g tb + d_rel^r g tt]
        # with delta_avg = -n1 lam_rel + (lam_rel - lam_avg)/n1, delta_rel = (lam_rel - lam_avg)/n1
        xa = tb - g * tb / n1 - g * tt / n1
        xr = tt + g * tb * (-n1 + 1.0 / n1) + g * tt / n1
        return [("lam_avg", xa), ("lam_rel", xr)]
    raise ValueError(model)


def fit(c, model, kind, h, rows, Dy=None, extra=None, n1=None):
    D = c.D
    rg = regs(c, model, "joint" if model.startswith("M4") else kind, n1)
    k = len(rg)
    rg = rg + (extra(kind, h) if extra else [])
    if kind == "avg":
        Dx, fe = A.AvgData(Dy or D), "unit"
    elif kind == "rel":
        Dx, fe = (Dy or D), "twoway"
    else:
        Dx, fe = (Dy or D), "unit"
    f = LP.fit(Dx, rg, h, fe, rows=rows)
    return f, k


def replicates(c, model, kinds=("avg", "rel"), hs=R.HS, Dy=None, jk="event", extra=None, n1=None, diag=False):
    """Columns '<model>_<kind>|h|coef'; rows 'none' + deleted events (jk='event') or clusters ('group')."""
    if jk == "event":
        dels = [[e] for e in c.events]
        idx = [e.date().isoformat() for e in c.events]
    elif jk == "month":
        dels = c.groups
        idx = ["G%02d:%s" % (i, g[0].date().isoformat()) for i, g in enumerate(c.groups)]
    else:
        dels, idx = [], []
    cols, dg = {}, []
    for kind in kinds:
        for h in hs:
            f, k = fit(c, model, kind, h, c.rows, Dy, extra, n1)
            vals = [f["b"][:k]]
            for d in dels:
                r = c.rows & ~np.isin(c.D.dates, d)
                vals.append(fit(c, model, kind, h, r, Dy, extra, n1)[0]["b"][:k])
            vals = np.array(vals)
            for i, n in enumerate(f["names"][:k]):
                cols["%s_%s|%d|%s" % (model, kind, h, n)] = vals[:, i]
            if diag:
                u = f["yd"] - f["Xall"] @ f["b_all"]
                w = f["w"]
                dg.append(dict(model=model, kind=kind, h=h, n=f["n"], rss=float((w * u ** 2).sum()),
                               tss=float((w * f["yd"] ** 2).sum()), **{"se_dk_" + n: float(np.sqrt(f["V"][i, i]))
                                                                       for i, n in enumerate(f["names"][:k])}))
    rep = pd.DataFrame(cols, index=pd.Index(["none"] + idx, name="dropped"))
    return (rep, pd.DataFrame(dg)) if diag else rep


def cv_error(c, model, kind, h, Dy=None, n1=None):
    """Leave-one-event-out squared prediction error of the event's own outcomes (demeaned, weighted)."""
    f, k = fit(c, model, kind, h, c.rows, Dy, None, n1)
    dates = c.D.dates[f["rows"]]
    err = 0.0
    for e in c.events:
        m = dates == e
        if not m.any():
            continue
        r = c.rows & (c.D.dates != e)
        fe, _ = fit(c, model, kind, h, r, Dy, None, n1)
        pred = f["Xall"][m] @ fe["b_all"]
        err += float((f["w"][m] * (f["yd"][m] - pred) ** 2).sum())
    return err
