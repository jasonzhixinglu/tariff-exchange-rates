"""Responses of the financial variables themselves to tariff and retaliation announcements (2018-20).

Common variables (aggregate regression, same regressors and controls as specification A, with four
lags of the variable's own daily change instead of the NEER lags):
    x_{t+h} - x_{t-1} = a + lam tau_bar_t + kap s_bar_t + 4 own lags + VIX_{t-1} + (US-EA 10y)_{t-1} + u
  x in {dbar2, dbar10 (average U.S.-partner differential over the yield-covered partners), us2, us10,
  VIX, S&P 500 (100 log)}; also the binary specification (tau_bar, R tau_bar, R).
Relative yields (date FE, yield-covered sub-panel only; tau~ and s~ are then relative to the average of
those partners): d_{j,t+h} - d_{j,t-1} = a_j + mu_t + lam tau~_jt + kap s~_jt + 4 own lags + u.
Closes are used throughout: at h = 0 the window (close t-1, close t] differs from the noon FX window.

Outputs: results/finresp_reps.csv (jackknife replicates), finresp_stats.csv
"""
import copy

import numpy as np
import pandas as pd

import fc_common as C
import lp_fc as L
from fc_common import F, LP, A

COMMON = {"dbar2": ("dbar2", 100, "bp"), "dbar10": ("dbar10", 100, "bp"), "us2": ("us2", 100, "bp"),
          "us10": ("us10", 100, "bp"), "vix": ("vix", 1, "VIX pts"), "spx": ("spx", 1, "% (100 log)")}


def series_data(D, X):
    """Copy of D whose 'exchange rates' are X (calendar x J) for outcome and own lags."""
    Dx = copy.copy(D)
    Dx.L = X
    return Dx


def run(hs=C.HS):
    D = F.data()
    fin = L.Fin(D)
    rows = L.common_rows(D, fin)
    ev = F.events(D)
    J = len(D.ccy)
    cols = {}
    for nm, (k, scale, _) in COMMON.items():
        X = np.repeat((scale * fin.v[k])[:, None], J, axis=1)
        Dx = series_data(D, X)
        for sk in ("Q", "B"):
            _, regs, fe = F.spec_regs(D, "%s_avg" % sk)
            Ax = A.AvgData(Dx)
            for h in hs:
                vals = []
                for g in [None] + list(ev):
                    r = rows if g is None else rows & (D.dates != g)
                    f = LP.fit(Ax, regs, h, "unit", rows=r)
                    vals.append(f["b"])
                vals = np.array(vals)
                for i, n in enumerate(f["names"]):
                    cols["%s|%s|%d|%s" % (nm, sk, h, n)] = vals[:, i]
        print("finresp", nm, flush=True)
    rep = pd.DataFrame(cols, index=["none"] + [g.date().isoformat() for g in ev])
    # relative yields on the covered sub-panel
    Dc = LP.Data(F.panel("corrected"), F.fx(), samples=("2018-2020",), weights="equal", ccy=fin.cov)
    fc = L.Fin(Dc, covered=fin.cov)
    evc = F.events(Dc)
    rc = L.common_rows(Dc, fc)
    cols2 = {}
    for m in (2, 10):
        Dx = series_data(Dc, 100 * fc.v["d%d" % m])
        _, regs, fe = F.spec_regs(Dc, "Q_rel")
        for h in hs:
            vals = []
            for g in [None] + list(evc):
                r = rc if g is None else rc & (Dc.dates != g)
                vals.append(LP.fit(Dx, regs, h, "twoway", rows=r)["b"])
            vals = np.array(vals)
            for i, n in enumerate(("lam_rel", "kap_rel")):
                cols2["drel%d|Q|%d|%s" % (m, h, n)] = vals[:, i]
    rep2 = pd.DataFrame(cols2, index=["none"] + [g.date().isoformat() for g in evc])
    rep.to_csv(C.p_res("finresp_reps.csv"))
    rep2.to_csv(C.p_res("finresp_reps_rel.csv"))
    out = []
    for R, label in ((rep, "common"), (rep2, "relative (covered sub-panel)")):
        for c in R.columns:
            var, sk, h, coef = c.split("|")
            d = C.jk_stat(R, lambda r, c=c: r[c])
            unit = COMMON[var][2] if var in COMMON else "bp"
            out.append(dict(block=label, var=var, sk=sk, h=int(h), coef=coef, unit=unit, **d))
        # means over h0-10 and h5-10
        keys = sorted({tuple(c.split("|")[i] for i in (0, 1, 3)) for c in R.columns})
        for var, sk, coef in keys:
            for nm, H in (("mean h0-10", C.HS), ("mean h5-10", C.LATE)):
                fn = (lambda r, var=var, sk=sk, coef=coef, H=H: np.mean([r["%s|%s|%d|%s" % (var, sk, h, coef)] for h in H]))
                d = C.jk_stat(R, fn)
                unit = COMMON[var][2] if var in COMMON else "bp"
                out.append(dict(block=label, var=var, sk=sk, h=-1 if nm == "mean h0-10" else -2, coef=coef + " " + nm,
                                unit=unit, **d))
    pd.DataFrame(out).to_csv(C.p_res("finresp_stats.csv"), index=False)


if __name__ == "__main__":
    run()
