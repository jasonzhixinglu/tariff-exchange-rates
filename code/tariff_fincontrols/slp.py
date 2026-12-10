"""Section 5.2: smooth local projections (Barnichon-Brownlees style) for h = 0..10.

For each regression (aggregate: lam_avg, kap_avg; relative: lam_rel, kap_rel) and outcome (original or
financially adjusted), the horizon-specific controls/fixed effects are partialled out at each h exactly
as in the unrestricted LP (Frisch-Waugh), and the tariff coefficients are restricted to
    beta_c(h) = sum_k theta_{c,k} B_k(h),   B = cubic B-splines with knots at every horizon
(13 basis functions; with no penalty this reproduces the unrestricted LP exactly), estimated by
    min_theta  sum_h || y~_h - X~_h beta(h) ||^2  +  lambda sum_c theta_c' D_r' D_r theta_c,
where D_r is the r-th difference matrix (baseline r = 3: shrinks towards a quadratic in h, which allows
humps and reversals; r = 2 shrinks towards a straight line and is reported as a check). No sign,
monotonicity or persistence restriction is imposed.
lambda is chosen by leave-one-event-out cross-validation: each of the 49 events is removed (its row at
every horizon), the SLP re-estimated, and the squared prediction error of that event's responses at
h = 0..10 summed; the grid minimum is used. Inference: event jackknife with lambda fixed at the CV
choice (controls partialled out on the full sample). Smoothing lowers variance at the cost of bias.

Outputs: results/rep_SLP_<outcome>_r<r>.csv, slp_cv.csv
"""
import numpy as np
import pandas as pd
from scipy.interpolate import BSpline

import adjust as AD
import fc_common as C
import fin_data as FD
import lp_fc as L
from fc_common import F, LP, A

HS = C.HS
GRID = np.r_[0.0, np.logspace(-3, 7, 51)]  # top of the grid = polynomial limit in practice


def basis(hs=HS, deg=3):
    inner = np.arange(hs[0], hs[-1] + 1, dtype=float)
    t = np.r_[[inner[0]] * deg, inner, [inner[-1]] * deg]
    nb = len(t) - deg - 1
    B = np.column_stack([BSpline(t, np.eye(nb)[i], deg)(np.array(hs, float)) for i in range(nb)])
    B[-1, -1] = 1.0  # right end point
    return B


def diffmat(n, r):
    Dm = np.eye(n)
    for _ in range(r):
        Dm = np.diff(Dm, axis=0)
    return Dm


def build_blocks(D, Dy, kind, rows, events):
    """For each h: residualized (weighted) tariff regressors and outcome, by date. Returns list of
    (Xt [n_obs x k], yt [n_obs], date index [n_obs]) and coefficient names."""
    out = []
    for h in HS:
        Dx, regs, fe = F.spec_regs(D, "Q_%s" % kind)
        k = len(regs)
        Dz = A.AvgData(Dy) if kind == "avg" else Dy
        f = LP.fit(Dz, regs, h, fe, rows=rows)
        Xall, yd, w = f["Xall"], f["yd"], f["w"]
        T, J, K = Xall.shape
        sw = np.sqrt(w)
        Xf = (Xall * sw[:, :, None]).reshape(T * J, K)
        yf = (yd * sw).reshape(T * J)
        dates = np.repeat(D.dates[f["rows"]].values, J)
        Xt, Ct = Xf[:, :k], Xf[:, k:]
        if Ct.shape[1]:
            P = np.linalg.pinv(Ct.T @ Ct) @ Ct.T
            Xt = Xt - Ct @ (P @ Xt)
            yf = yf - Ct @ (P @ yf)
        out.append((Xt, yf, dates))
    return out, [n for n, _ in regs]


def normal_eq(blocks, Bm, events):
    """Total and per-event contributions to Z'Z and Z'y, Z = [x_c(h) B(h)]."""
    k = blocks[0][0].shape[1]
    nb = Bm.shape[1]
    ZZ = np.zeros((k * nb, k * nb))
    Zy = np.zeros(k * nb)
    ZZg = {g: np.zeros_like(ZZ) for g in events}
    Zyg = {g: np.zeros_like(Zy) for g in events}
    for hi, (Xt, yt, dates) in enumerate(blocks):
        Z = np.kron(Xt, Bm[hi][None, :]) if False else np.einsum("nc,b->ncb", Xt, Bm[hi]).reshape(len(yt), k * nb)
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


def cv_curve(ZZ, Zy, ZZg, Zyg, Pen, events, scale):
    err = []
    for lam in GRID:
        e = 0.0
        for g in events:
            th = solve(ZZ - ZZg[g], Zy - Zyg[g], lam * scale, Pen)
            # prediction error of event g: ||y_g - Z_g th||^2 = y'y - 2 th'Z'y + th'Z'Z th (y'y constant)
            e += -2 * th @ Zyg[g] + th @ ZZg[g] @ th
        err.append(e)
    return np.array(err)


def run_one(D, Dy, kind, rows, events, r=3):
    blocks, names = build_blocks(D, Dy, kind, rows, events)
    Bm = basis()
    nb, k = Bm.shape[1], len(names)
    ZZ, Zy, ZZg, Zyg = normal_eq(blocks, Bm, events)
    Dm = diffmat(nb, r)
    Pen = np.kron(np.eye(k), Dm.T @ Dm)
    scale = np.trace(ZZ) / np.trace(Pen)
    cv = cv_curve(ZZ, Zy, ZZg, Zyg, Pen, events, scale)
    best = int(np.argmin(cv))
    lam = GRID[best] * scale
    th = solve(ZZ, Zy, lam, Pen)
    reps = [th] + [solve(ZZ - ZZg[g], Zy - Zyg[g], lam, Pen) for g in events]
    th0 = solve(ZZ, Zy, 0.0, Pen)  # unpenalized: must equal the unrestricted LP
    beta = lambda t: (t.reshape(k, nb) @ Bm.T)  # k x H  # noqa: E731
    return dict(names=names, reps=np.array([beta(t) for t in reps]), unpen=beta(th0), cv=cv, best=best,
                lam_rel=GRID[best])


def main():
    D = F.data()
    fobj = L.Fin(D)
    rows = L.common_rows(D, fobj)
    ev = F.events(D)
    finraw = FD.load()
    cov = FD.covered_set(finraw)
    Bt, _ = AD.fit_loadings(finraw, cov, AD.train_days(finraw, ev))
    Phi = AD.phi_matrix(finraw, cov, Bt, F.fx().index)
    outcomes = {"orig": D, "adj": AD.outcome_data(D, D.L - Phi)}
    cvrows, check = [], []
    for oname, Dy in outcomes.items():
        for r in (3, 2):
            cols = {}
            for kind in ("avg", "rel"):
                res = run_one(D, Dy, kind, rows, ev, r)
                for i, n in enumerate(res["names"]):
                    for h in HS:
                        cols["Q_%s|%d|%s" % (kind, h, n)] = res["reps"][:, i, h]
                for j, g in enumerate(GRID):
                    cvrows.append(dict(outcome=oname, r=r, kind=kind, grid=g, cv=res["cv"][j], chosen=j == res["best"]))
                # check: unpenalized SLP equals the LP
                for i, n in enumerate(res["names"]):
                    for h in HS:
                        lp = L.fit_one(D, fobj, "A", "Q", kind, h, rows, None if oname == "orig" else Dy)["b"][i]
                        check.append(dict(outcome=oname, r=r, kind=kind, coef=n, h=h, diff=res["unpen"][i, h] - lp))
            rep = pd.DataFrame(cols, index=pd.Index(["none"] + [g.date().isoformat() for g in ev], name="dropped"))
            rep.to_csv(C.p_res("rep_SLP_%s_r%d.csv" % (oname, r)))
            print("SLP", oname, r, "done", flush=True)
    pd.DataFrame(cvrows).to_csv(C.p_res("slp_cv.csv"), index=False)
    ch = pd.DataFrame(check)
    ch.to_csv(C.p_res("slp_check.csv"), index=False)
    print("max |unpenalized SLP - LP| =", ch["diff"].abs().max())


if __name__ == "__main__":
    main()
