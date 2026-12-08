"""Paper Figure 4 (fig:tot): aggregate terms-of-trade response to a marginal
tariff by A on B, decomposed into average protection and relative treatment.

With b the vector of A's import weights over partners, M_A the value of A's
imports, K = (-J)^{-1} and kappa_j = b' K e_j, kappa_bar = sum_j b_Aj kappa_j,

    R_{A|B} = b' dnu
            = M_A b_AB [ -rho_D^A kappa_bar  +  rho_A (kappa_bar - kappa_B) ]
                         average protection     relative treatment

R_{A|B} > 0 is an aggregate terms-of-trade deterioration.  J, K and kappa are
recomputed at every rho (rho is common to all countries, as in the original
figure).  Panels: (a) symmetric benchmark, (b) small, low-weight target;
baselines from code/checks/asymmetry_checks.py.  The original target/bystander
decomposition (and supplement panel c) is still produced by
figS_aggregate_tot.py.

Checks: the disturbance vector equals the closed form behind the decomposition;
the two contributions sum to b' dnu from the linear solver at every rho; the
relative-treatment term vanishes under symmetry; MML holds at every plotted
rho; the reversal threshold in (b) equals the root of the original figure's
polynomial (3.344) and the root of rho_A (1 - kappa_B / kappa_bar) = rho_D^A."""
import os
import sys

import numpy as np
from scipy.optimize import brentq

import style
from style import AVG, INK, MUTED, REL, TOT, plt

sys.path.insert(0, os.path.join(style.ROOT, "code", "checks"))
import asymmetry_checks as ac  # noqa: E402
from model import asymmetry as asy  # noqa: E402
from model import linear as lin  # noqa: E402

XR = (1.0, 10.0)
YLIM = (-0.45, 0.20)
rho = np.linspace(*XR, 451)
TB = 0  # index of the target B among A's partners


def decompose(base, r):
    bb = lin.with_rho(base, r)
    B = lin.unpack(bb)
    b = lin.import_weights(bb)                          # (N-1,), A's import weights
    J = lin.reduced_jacobian(bb)
    assert lin.mml(J), r
    K = np.linalg.inv(-J)
    kappa = b @ K                                       # kappa_j = b' K e_j
    kbar = b @ kappa
    MA = B["aT"][0] * (1 - B["h"][0]) * B["y"][0]
    rD, rA = lin.own_rhoD(bb), B["rho"][0]
    bAB = b[TB]
    # disturbance closed form: F_j = M_A b_AB [(rho_A - rho_D^A) b_Aj - rho_A 1{j=B}]
    F = MA * bAB * ((rA - rD) * b - rA * np.eye(len(b))[TB])
    assert np.allclose(F, lin.disturbance(bb, ac.D), atol=1e-13)
    avg = -MA * bAB * rD * kbar
    rel = MA * bAB * rA * (kbar - kappa[TB])
    total = b @ lin.response(bb, ac.D)                  # existing aggregate response
    assert abs(avg + rel - total) < 1e-13, (r, avg + rel, total)
    cond = rA * (1 - kappa[TB] / kbar) - rD             # > 0 iff reversal (kbar > 0)
    assert kbar > 0 and np.sign(cond) == np.sign(total) or abs(total) < 1e-12
    return avg, rel, total, cond


def curves(base):
    return np.array([decompose(base, r) for r in rho])


summary = {}
for name, fn in (("a", ac.example_a), ("b", ac.example_b)):
    base, q = fn()
    C = curves(base)
    avg, rel, total, cond = C.T
    assert C[:, :3].min() > YLIM[0] and C[:, :3].max() < YLIM[1]
    assert np.all(avg < 0)
    if name == "a":
        assert np.abs(rel).max() < 1e-13 and np.all(total < 0)
        star = None
    else:
        roots = asy.positive_roots(q)                   # original figure's threshold
        assert len(roots) == 1
        star = brentq(lambda r: decompose(base, r)[2], 2.0, 5.0, xtol=1e-12)
        star_c = brentq(lambda r: decompose(base, r)[3], 2.0, 5.0, xtol=1e-12)
        assert abs(star - roots[0]) < 1e-8 and abs(star_c - roots[0]) < 1e-8
        assert abs(roots[0] - 3.344) < 1e-3
        assert np.all(rel > 0)                         # relative treatment works against A
    summary[name] = dict(max_abs_rel=np.abs(rel).max(), star=star,
                         total_range=(total.min(), total.max()))

    fig, ax = plt.subplots(figsize=(style.PANEL_W, 2.4))
    style.zero_line(ax)
    # all three curves at their true values; contributions drawn over the total,
    # so the coincidence of total and average protection in (a) stays visible
    ax.plot(rho, total, color=TOT["color"], ls=TOT["ls"], lw=2.2, zorder=2)
    ax.plot(rho, avg, color=AVG["color"], ls=AVG["ls"], lw=1.2, zorder=3)
    ax.plot(rho, rel, color=REL["color"], ls=REL["ls"], lw=1.2, zorder=3)
    if name == "a":
        ax.text(5.5, 0.06, "Relative treatment $=0$;\ntotal = average protection",
                fontsize=8, color=MUTED, ha="center", va="center")
    if star is not None:
        ax.axvline(star, color=MUTED, lw=0.6, ls=(0, (1, 1.5)))
        ax.plot([star], [0.0], "o", color=INK, ms=3.5, zorder=5)
        ax.text(star + 0.2, 0.185, r"$\rho^*_{\mathrm{ToT}}=%.2f$" % star, fontsize=8.5, va="top")
    ax.set_xlim(*XR); ax.set_ylim(*YLIM)
    ax.set_yticks([-0.4, -0.2, 0.0, 0.2])
    style.ticks(ax, x="%d", y="%.1f")
    ax.set_xlabel(r"Cross-origin elasticity, $\rho$")
    ax.set_ylabel(r"Terms-of-trade deterioration, $R_{A|B}$")
    style.save(fig, "fig4%s_tot_decomposition.pdf" % name)

# shared legend, placed under both panels in LaTeX
fig = plt.figure(figsize=(5.6, 0.25))
handles = [plt.Line2D([], [], color=AVG["color"], lw=1.2, ls=AVG["ls"]),
           plt.Line2D([], [], color=REL["color"], lw=1.2, ls=REL["ls"]),
           plt.Line2D([], [], color=TOT["color"], lw=2.2, ls=TOT["ls"])]
fig.legend(handles, ["Average protection", "Relative treatment", r"Total, $R_{A|B}$"],
           loc="center", ncol=3, handlelength=2.6, columnspacing=2.0)
style.save(fig, "fig4_tot_decomposition_legend.pdf")

for k, v in summary.items():
    print(k, v)
