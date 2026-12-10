"""Smooth local projections of M3 for h = 0..60 (original and financially adjusted outcomes).

At each h the controls / fixed effects are partialled out exactly as in the unrestricted LP (Frisch-Waugh).
The tariff coefficients (lam, delta) are restricted to beta_c(h) = sum_k theta_ck B_k(u(h)), with
cubic B-splines in u = log(1+h) and a knot at every horizon (63 functions: with no penalty the SLP
reproduces the unrestricted LP at every h). Penalty (O'Sullivan): lambda * integral (beta_c''(u))^2 du,
computed by Gauss-Legendre quadrature on the uneven knot intervals. Working on the log-horizon axis lets
the response move quickly at short horizons and slowly at long ones; the penalty's null space is a line in
log(1+h), which flattens with h, so long horizons are never driven by a low-order polynomial fitted to the
short end. No sign, monotonicity or persistence restriction. Check: the same penalty on the h axis.
lambda: leave-one-event-out CV (49 events; each event's rows at every horizon removed and predicted).
Inference: event jackknife with lambda fixed; also at 0.1x and 10x the CV lambda. Effective degrees of
freedom per coefficient path reported (61 = unrestricted LP).

Outputs: intermediate/rep_SLP_<outcome>_<axis>_<pen>.csv (columns 'M3_<kind>|h|coef'), results/slp_cv.csv,
results/slp_edf.csv, results/slp_check.csv
"""
import os
import sys

import numpy as np
import pandas as pd
from scipy.interpolate import BSpline

import ri_common as R
import ri_estimate as E
import ri_models as M
from ri_common import F

HS = R.HS
GRID = np.r_[0.0, np.logspace(-4, 9, 53)]   # top end = the linear-in-log(1+h) limit (edf -> 2)


def basis_pen(axis="log", deg=3):
    x = np.log1p(np.array(HS, float)) if axis == "log" else np.array(HS, float)
    t = np.r_[[x[0]] * deg, x, [x[-1]] * deg]
    nb = len(t) - deg - 1
    splines = [BSpline(t, np.eye(nb)[i], deg) for i in range(nb)]
    Bm = np.column_stack([s(x) for s in splines])
    Bm[-1, :] = 0.0
    Bm[-1, -1] = 1.0
    gq, gw = np.polynomial.legendre.leggauss(4)
    P = np.zeros((nb, nb))
    for a, b in zip(x[:-1], x[1:]):
        u = (a + b) / 2 + (b - a) / 2 * gq
        d2 = np.column_stack([s.derivative(2)(u) for s in splines])
        P += (d2 * (gw * (b - a) / 2)[:, None]).T @ d2
    return Bm, P


def blocks(c, kind, Dy):
    out = []
    for h in HS:
        f, k = M.fit(c, "M3", kind, h, c.rows, Dy)
        Xall, yd, w = f["Xall"], f["yd"], f["w"]
        T, J, K = Xall.shape
        sw = np.sqrt(w)
        Xf = (Xall * sw[:, :, None]).reshape(T * J, K)
        yf = (yd * sw).reshape(T * J)
        dates = np.repeat(c.D.dates[f["rows"]].values, J)
        Xt, Ct = Xf[:, :k], Xf[:, k:]
        if Ct.shape[1]:
            Pm = np.linalg.pinv(Ct.T @ Ct) @ Ct.T
            Xt = Xt - Ct @ (Pm @ Xt)
            yf = yf - Ct @ (Pm @ yf)
        out.append((Xt, yf, dates))
    return out, f["names"][:k]


def normal_eq(bl, Bm, events):
    k = bl[0][0].shape[1]
    nb = Bm.shape[1]
    ZZ = np.zeros((k * nb, k * nb))
    Zy = np.zeros(k * nb)
    ZZg = {g: np.zeros_like(ZZ) for g in events}
    Zyg = {g: np.zeros_like(Zy) for g in events}
    for hi, (Xt, yt, dates) in enumerate(bl):
        Z = np.einsum("nc,b->ncb", Xt, Bm[hi]).reshape(len(yt), k * nb)
        ZZ += Z.T @ Z
        Zy += Z.T @ yt
        for g in events:
            m = dates == np.datetime64(g)
            if m.any():
                ZZg[g] += Z[m].T @ Z[m]
                Zyg[g] += Z[m].T @ yt[m]
    return ZZ, Zy, ZZg, Zyg


def solve(ZZ, Zy, lam, Pen):
    return np.linalg.lstsq(ZZ + lam * Pen, Zy, rcond=None)[0]


def run_one(c, kind, Dy, axis):
    bl, names = blocks(c, kind, Dy)
    Bm, P1 = basis_pen(axis)
    nb, k = Bm.shape[1], len(names)
    ev = c.events
    ZZ, Zy, ZZg, Zyg = normal_eq(bl, Bm, ev)
    Pen = np.kron(np.eye(k), P1)
    scale = np.trace(ZZ) / np.trace(Pen)
    cv = []
    for lam in GRID:
        e = 0.0
        for g in ev:
            th = solve(ZZ - ZZg[g], Zy - Zyg[g], lam * scale, Pen)
            e += -2 * th @ Zyg[g] + th @ ZZg[g] @ th
        cv.append(e)
    cv = np.array(cv)
    best = int(np.argmin(cv))
    beta = lambda t: t.reshape(k, nb) @ Bm.T  # noqa: E731
    out = dict(names=names, cvcurve=cv, best=best, scale=scale)
    for pen, mult in (("cv", 1.0), ("x0.1", 0.1), ("x10", 10.0)):
        lam = GRID[best] * scale * mult
        reps = [solve(ZZ, Zy, lam, Pen)] + [solve(ZZ - ZZg[g], Zy - Zyg[g], lam, Pen) for g in ev]
        out[pen] = np.array([beta(t) for t in reps])
        H = np.linalg.solve(ZZ + lam * Pen, ZZ)
        out["edf_" + pen] = [float(np.trace(H[i * nb:(i + 1) * nb, i * nb:(i + 1) * nb])) for i in range(k)]
    out["unpen"] = beta(solve(ZZ, Zy, 0.0, Pen))
    return out


def main():
    D = F.data()
    Dadj, Dfin = E.fin_outcomes(D)
    rows = E.common_rows(D, [Dadj, Dfin])
    c = M.Ctx(D, rows=rows)
    lp = pd.read_csv(R.p_int("rep_adj_event.csv"), index_col=0).loc["none"]
    lp0 = pd.read_csv(R.p_int("rep_main_c_event.csv"), index_col=0).loc["none"]
    cvrows, edf, check = [], [], []
    for oname, Dy in (("orig", None), ("adj", Dadj)):
        for axis in ("log", "h"):
            cols = {p: {} for p in ("cv", "x0.1", "x10")}
            for kind in ("avg", "rel"):
                res = run_one(c, kind, Dy, axis)
                for p in cols:
                    for i, n in enumerate(res["names"]):
                        for h in HS:
                            cols[p]["M3_%s|%d|%s" % (kind, h, n)] = res[p][:, i, h]
                    edf += [dict(outcome=oname, axis=axis, kind=kind, coef=n, pen=p, edf=res["edf_" + p][i],
                                 lam_rel=GRID[res["best"]] * {"cv": 1, "x0.1": 0.1, "x10": 10}[p])
                            for i, n in enumerate(res["names"])]
                for j, g in enumerate(GRID):
                    cvrows.append(dict(outcome=oname, axis=axis, kind=kind, grid=g, cv=res["cvcurve"][j], chosen=j == res["best"]))
                ref = lp0 if oname == "orig" else lp
                for i, n in enumerate(res["names"]):
                    for h in HS:
                        check.append(dict(outcome=oname, axis=axis, kind=kind, coef=n, h=h,
                                          diff=res["unpen"][i, h] - ref["M3_%s|%d|%s" % (kind, h, n)]))
            for p, cc in cols.items():
                rep = pd.DataFrame(cc, index=pd.Index(["none"] + [g.date().isoformat() for g in c.events], name="dropped"))
                rep.to_csv(R.p_int("rep_SLP_%s_%s_%s.csv" % (oname, axis, p)))
            print("SLP", oname, axis, "done", flush=True)
    pd.DataFrame(cvrows).to_csv(R.p_res("slp_cv.csv"), index=False)
    pd.DataFrame(edf).to_csv(R.p_res("slp_edf.csv"), index=False)
    ch = pd.DataFrame(check)
    ch.to_csv(R.p_res("slp_check.csv"), index=False)
    print("max |unpenalized SLP - LP| =", ch["diff"].abs().max())


if __name__ == "__main__":
    main()
