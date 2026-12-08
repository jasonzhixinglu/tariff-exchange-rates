"""Figure 2: average protection and relative treatment, N = 3, unilateral
tariff t = (1, 0) on B; US-like shares alpha_D = 0.8, alpha_T = 0.4 and
eta = 1.5 (rho_D = 1.32, N rho_D = 3.96), as in Figures 3 and 5.

Panels: rho = 2.2 < N rho_D and rho = 5.0 > N rho_D.  Each panel plots, in
the (dnu_B, dnu_c) plane, the average-protection component (along the
1 direction), the relative-treatment component (along the zero-sum
direction) and their sum, the equilibrium response.  Positive values are
depreciations of A.  Vectors come from Theorem 3.1 and are cross-checked
against the linear solver."""
import numpy as np

import style
from style import AVG, GREY, INK, MUTED, REL, TOT, plt
from model import closed_forms as cf
from model import linear as lin

N, CAL = 3, cf.US_LIKE
t = np.array([1.0, 0.0])
tbar = t.mean()
ttil = t - tbar

assert abs(cf.rhoD(**CAL) - 1.32) < 1e-12 and abs(N * cf.rhoD(**CAL) - 3.96) < 1e-12


def vectors(rho):
    common = cf.lamA(N, rho=rho, **CAL) * tbar * np.ones(2)
    rel = cf.lamR(N, rho=rho, **CAL) * ttil
    d = np.zeros((3, 3)); d[0, 1:] = t
    base = lin.symmetric_base(N, rho=rho, **CAL)
    eq = lin.response(base, d)
    assert lin.mml(lin.reduced_jacobian(base))
    assert np.allclose(common + rel, eq, atol=1e-12)
    # model cross-check (not plotted): F / j_S = common + N * rel
    F = lin.disturbance(base, d)
    jS = cf.m(CAL["aD"], CAL["aT"]) * cf.MN(N, rho=rho, aD=CAL["aD"], eta=CAL["eta"]) / (N - 1)
    assert np.allclose(F / jS, common + N * rel, atol=1e-12)
    return common, rel, eq, F


def arrow(ax, start, end, color, lw=1.8):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=10))


XL, YL = (-0.60, 0.30), (-0.42, 0.40)
for panel, rho in (("a", 2.2), ("b", 5.0)):
    common, rel, eq, F = vectors(rho)
    if panel == "a":
        assert F[1] > 0 and eq[1] < 0      # c gains at old rates, yet A appreciates against c
    else:
        assert eq[1] > 0
    assert XL[0] < eq[0] and eq[1] < YL[1]
    fig, ax = plt.subplots(figsize=(style.PANEL_W, 2.75))
    # guide lines: the common (1) direction and the zero-sum direction
    s = np.linspace(-0.42, 0.30, 2)
    ax.plot(s, s, color=GREY, lw=0.7, ls=(0, (4, 2)), zorder=0)
    z = np.linspace(-0.40, 0.30, 2)
    ax.plot(z, -z, color=GREY, lw=0.7, ls=(0, (1, 1.5)), zorder=0)
    ax.axhline(0, color=MUTED, lw=0.5, zorder=0); ax.axvline(0, color=MUTED, lw=0.5, zorder=0)
    ax.text(0.20, 0.33, "Common\ndirection", color=MUTED, fontsize=8, ha="center", va="center")
    ax.text(0.15, -0.33, "Zero-sum\ndirection", color=MUTED, fontsize=8, ha="center", va="center")
    arrow(ax, (0, 0), common, AVG["color"])
    arrow(ax, common, eq, REL["color"])
    arrow(ax, (0, 0), eq, TOT["color"], lw=2.0)
    ax.plot(*eq, "o", color=INK, ms=3.5, zorder=5)
    # direct labels, so the arrows read without colour
    ax.text(common[0] + 0.02, common[1] - 0.03, "Average\nprotection", fontsize=8.5,
            color=AVG["color"], ha="left", va="top")
    mid = (common + eq) / 2
    ax.text(mid[0] - 0.03, mid[1] - 0.03, "Relative\ntreatment", fontsize=8.5,
            color=REL["color"], ha="right", va="top")
    ax.text(eq[0] - 0.02, eq[1] + 0.04, r"Total, $d\nu$", fontsize=8.5, color=TOT["color"],
            ha="right", va="bottom")
    ax.set_xlim(*XL); ax.set_ylim(*YL)
    ax.set_xticks([-0.6, -0.4, -0.2, 0.0, 0.2])
    ax.set_yticks([-0.4, -0.2, 0.0, 0.2, 0.4])
    style.ticks(ax, x="%.1f", y="%.1f")
    ax.tick_params(labelsize=9)
    ax.set_aspect("equal")
    ax.set_xlabel(r"Response against target, $d\nu_B$")
    ax.set_ylabel(r"Response against bystander, $d\nu_c$")
    style.save(fig, "fig2%s_geometry.pdf" % panel)
