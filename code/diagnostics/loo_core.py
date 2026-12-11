"""Shared pieces for the leave-one-announcement-out diagnostic of the 2018-20 bloc LPs (baseline specification, financially
adjusted outcomes, trade weights). Reads the stored replicates; re-fits nothing except the full-sample LP, whose weights are
used to attribute coefficient changes to (announcement, calendar day, bloc)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "code", "tariff_final"))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import fn_bloc as B  # noqa: E402
import ri_models as M  # noqa: E402

OUT = os.path.join(ROOT, "data", "tariff_final", "diagnostics", "loo")
REP = pd.read_csv(os.path.join(B.INTER, "rep_bloc_trade.csv"), index_col=0)
HS = range(0, 21)


def coef(name, h, rep=REP):
    a, r = rep["M2_avg|%d|lam_avg" % h], rep["M2_rel|%d|lam_rel" % h]
    return {"la0": a, "lr0": r, "la1": a + rep["M2_avg|%d|del_avg" % h], "lr1": r + rep["M2_rel|%d|del_rel" % h]}[name]


def events():
    """The 49 jackknife units: date, kind (US announcement or foreign-only day), R, bloc tariff changes (pp)."""
    _, _, c, _ = B.setup("trade")
    D, idx = c.D, pd.Index(c.D.dates)
    us = set(D.dates[np.asarray(D.us_event).astype(bool)])
    rows = []
    for e in c.events:
        i = idx.get_loc(e)
        rows.append(dict(date=e, us=e in us, R=int(D.R[i]), tM=D.tau[i, 0], tC=D.tau[i, 1], tE=D.tau[i, 2],
                         tbar=float(c.tb[i, 0])))
    return pd.DataFrame(rows)


def weights(kind, h):
    """LP weights omega (dates x blocs) with lam_kind(0) = sum omega * y(h), and the outcome y(h), on the estimation rows."""
    _, _, c, Dy = B.setup("trade")
    f, _ = M.fit(c, "M2", kind, h, c.rows, Dy)
    Xd, w = f["Xall"], f["w"]
    T, J, K = Xd.shape
    sw = np.sqrt(w)
    Xf = (Xd * sw[:, :, None]).reshape(T * J, K)
    om = (np.linalg.pinv(Xf.T @ Xf) @ Xf.T)[0].reshape(T, J) * sw
    Dx = M.A.AvgData(Dy) if kind == "avg" else Dy
    dates = c.D.dates[f["rows"]]
    y = Dx.y(h)[f["rows"]]
    assert abs((om * y).sum() - coef("la0" if kind == "avg" else "lr0", h)["none"]) < 1e-9
    return pd.DataFrame(om, index=dates), Dx


def by_day(kind, h0, h1):
    """lam(h1) - lam(h0) split exactly into contributions of (announcement date t, calendar day s, bloc j):
    y_{t,h} = sum_{k=0..h} dy_{t+k}, so cell (t, s, j) gets [om1 1(s-t<=h1) - om0 1(s-t<=h0)] dy_{s,j}."""
    o0, Dx = weights(kind, h0)
    o1, _ = weights(kind, h1)
    _, _, c, _ = B.setup("trade")
    alld = pd.DatetimeIndex(c.D.dates)
    ext = alld.append(pd.bdate_range(alld[-1] + pd.offsets.BDay(1), periods=h1 + 1))   # windows running past 2020
    Y = [np.zeros_like(Dx.y(0))] + [Dx.y(k) for k in range(h1 + 1)]                     # dy_{t+k} = y(k)_t - y(k-1)_t
    om0, om1 = o0.reindex(alld).fillna(0.0).values, o1.reindex(alld).fillna(0.0).values
    T, J = om0.shape
    cell = []
    for t in np.flatnonzero(np.abs(om0).sum(1) + np.abs(om1).sum(1)):
        for k in range(h1 + 1):
            v = (om1[t] - (om0[t] if k <= h0 else 0.0)) * (Y[k + 1][t] - Y[k][t])
            for j in range(J):
                if v[j] != 0 and np.isfinite(v[j]):
                    cell.append((alld[t], ext[t + k], j, v[j]))
    out = pd.DataFrame(cell, columns=["t", "s", "j", "v"])
    tot = coef("la0" if kind == "avg" else "lr0", h1)["none"] - coef("la0" if kind == "avg" else "lr0", h0)["none"]
    assert abs(out["v"].sum() - tot) < 1e-8, (out["v"].sum(), tot)
    return out
