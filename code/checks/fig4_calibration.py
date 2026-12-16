"""Verification of the asymmetric three-country example in Section 3.3 (rho*_ToT ~ 3.34).

The example's linear system (model/linear.py) is parameterized by baseline
shares (incomes y, home shares h, origin shares b) solved once from primitives
at rho_bar = 3.96, and rho is then varied with the shares held fixed.  This
script asks whether that is a valid balanced free-trade equilibrium at each
plotted rho, by evaluating the exact nonlinear model (model/nested_ces.py) at
the baseline exchange rates under two readings:

  (A) fixed primitives: beta and alpha_D held at their rho_bar values;
  (B) recalibrated preference weights: beta_i(rho) and alpha_D,i(rho) chosen so
      that, at the baseline prices, the allocation (h, b, hence y) is unchanged.

For each plotted rho it reports the maximum absolute trade-balance residual
(all countries), MML, the gap between the linear Jacobian/disturbance and the
exact model's complex-step Jacobian/disturbance under (B), equation (3.14)
against d nu = (-J)^{-1} G^{(A)} t for a tariff on B and for a general tariff
vector, and the reversal threshold against equation (3.15).

    python code/checks/fig4_calibration.py      -> results/fig4_calibration.json
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import asymmetry_checks as ac  # noqa: E402
from model import asymmetry as asy  # noqa: E402
from model import linear as lin  # noqa: E402
from model import nested_ces as nc  # noqa: E402

RHO_GRID = np.linspace(1.0, 10.0, 451)        # the plotted grid of Figure 4
T_GENERAL = np.array([0.3, 0.7])              # a non-uniform tariff vector by A


def baseline(name):
    if name == "a":
        P = nc.symmetric(3, rho=ac.RHO_BAR, aD=0.8, aT=0.4, eta=1.5)
    else:
        P = asy.three_country_prims(L=(1, 0.22, 1), beta_AB=0.2, rho=ac.RHO_BAR,
                                    aD=0.8, aT=0.4, eta=1.5)
    nu = nc.solve(P)
    return P, nu, nc.baseline_shares(P, nu)


def recalibrate(P, nu, base, rho):
    """Preference weights that reproduce the baseline shares at baseline prices."""
    N = P.N
    p = np.exp(nc.full(nu)[None, :] - nc.full(nu)[:, None])
    beta = np.zeros((N, N))
    aD = np.zeros(N)
    for i in range(N):
        js = [j for j in range(N) if j != i]
        w = base["b"][i, js] * p[i, js] ** (rho - 1.0)
        beta[i, js] = w / w.sum()
        PM = nc._ces_index(beta[i, js], p[i, js], rho)
        X = PM ** (1.0 - P.eta[i])
        h = base["h"][i]
        aD[i] = h * X / (1.0 - h + h * X)
    return P.with_(rho=np.full(N, rho), beta=beta, aD=aD)


def tb_residual(P, nu):
    return float(np.abs(nc.trade_balances(nc.full(nu), P, np.zeros((P.N, P.N)))).max())


def decomposition(bb, t):
    """Equation (3.14) and the direct response b' (-J)^{-1} G^{(A)} t."""
    N = 3
    b = lin.import_weights(bb)
    J = lin.reduced_jacobian(bb)
    K = np.linalg.inv(-J)
    G = np.column_stack([lin.disturbance(bb, np.eye(N)[[0]].T @ np.eye(N)[[j]])
                         for j in range(1, N)])         # G^{(A)}: columns = tau_Aj
    direct = b @ K @ G @ t
    B = lin.unpack(bb)
    MA = B["aT"][0] * (1 - B["h"][0]) * B["y"][0]
    rD, rA = lin.own_rhoD(bb), B["rho"][0]
    kappa = b @ K
    kbar = b @ kappa
    tb = b @ t
    cov = b @ (kappa * t) - kbar * tb
    formula = -MA * (rD * kbar * tb + rA * cov)
    cond = rA * (1 - kappa[0] / kbar) - rD
    return direct, formula, cond, lin.mml(J), J, G


def run():
    out = {}
    for name in ("a", "b"):
        P, nu, base = baseline(name)
        bal = float(np.abs(lin.balance_residual(base)).max())
        rows = dict(tb_fixed=[], tb_recal=[], jac_gap=[], G_gap=[], mml=[],
                    eq314_B=[], eq314_general=[], R=[], cond=[])
        for r in RHO_GRID:
            Pf = P.with_(rho=np.full(3, r))
            Pr = recalibrate(P, nu, base, r)
            rows["tb_fixed"].append(tb_residual(Pf, nu))
            rows["tb_recal"].append(tb_residual(Pr, nu))
            # the recalibrated economy has exactly the baseline shares...
            br = nc.baseline_shares(Pr, nu)
            assert np.allclose(br["h"], base["h"], atol=1e-12)
            assert np.allclose(br["b"], base["b"], atol=1e-12)
            assert np.allclose(br["y"], base["y"], atol=1e-12)
            # ...and the linear system used for the figure is its exact linearization
            bb = lin.with_rho(base, r)
            dnu_ex, Jex = nc.local_response(Pr, np.zeros((3, 3)), nu,
                                            np.array([[0, 1, 0], [0, 0, 0], [0, 0, 0.]]))
            direct, formula, cond, mml, J, G = decomposition(bb, np.array([1.0, 0.0]))
            rows["jac_gap"].append(float(np.abs(J - Jex).max()))
            rows["G_gap"].append(float(np.abs(lin.response(bb, ac.D) - dnu_ex).max()))
            rows["mml"].append(bool(mml))
            rows["eq314_B"].append(float(abs(direct - formula)))
            d2, f2, _, _, _, _ = decomposition(bb, T_GENERAL)
            rows["eq314_general"].append(float(abs(d2 - f2)))
            rows["R"].append(float(direct))
            rows["cond"].append(float(cond))
        R, cond = np.array(rows["R"]), np.array(rows["cond"])
        res = dict(
            baseline_balance_residual=bal,
            max_tb_residual_fixed_primitives=max(rows["tb_fixed"]),
            max_tb_residual_recalibrated=max(rows["tb_recal"]),
            max_linear_vs_exact_jacobian_gap=max(rows["jac_gap"]),
            max_linear_vs_exact_response_gap=max(rows["G_gap"]),
            mml_all=all(rows["mml"]),
            max_eq314_gap_tariff_on_B=max(rows["eq314_B"]),
            max_eq314_gap_general_t=max(rows["eq314_general"]),
            sign_R_equals_sign_cond=bool(np.all(np.sign(R) == np.sign(cond))),
        )
        if name == "b":
            bb = lambda r: lin.with_rho(base, r)  # noqa: E731
            fR = lambda r: decomposition(bb(r), np.array([1.0, 0.0]))[0]  # noqa: E731
            fC = lambda r: decomposition(bb(r), np.array([1.0, 0.0]))[2]  # noqa: E731
            res["rho_star_R"] = brentq(fR, 2, 5, xtol=1e-12)
            res["rho_star_eq315"] = brentq(fC, 2, 5, xtol=1e-12)
            res["rho_star_polynomial"] = float(asy.positive_roots(ac.import_Q(base))[0])
            res["b_AB"] = float(lin.import_weights(base)[0])
            Pr_lo, Pr_hi = recalibrate(P, nu, base, 1.0), recalibrate(P, nu, base, 10.0)
            res["beta_A_at_rho_1"] = Pr_lo.beta[0, 1:].tolist()
            res["beta_A_at_rho_10"] = Pr_hi.beta[0, 1:].tolist()
            res["aD_at_rho_1"] = Pr_lo.aD.tolist()
            res["aD_at_rho_10"] = Pr_hi.aD.tolist()
            res["nu_baseline"] = nu.tolist()
        out[name] = res
    return out


if __name__ == "__main__":
    out = run()
    path = os.path.join(os.path.dirname(HERE), "results", "fig4_calibration.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))
