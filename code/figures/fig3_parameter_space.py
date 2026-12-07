"""Figure 3: parameter space for bystander depreciation under a unilateral
tariff, US-like shares (alpha_D = 0.8, alpha_T = 0.4).

A depreciates against an untariffed bystander iff rho > N rho_D
(Proposition 3.2), with rho_D = alpha_D eta + (1 - alpha_D)(1 - alpha_T).
The thresholds for N = 3 and N = 5 are drawn in the (eta, rho) plane with the
single-elasticity diagonal rho = eta.  eta >= 1 throughout, so MML holds on
the whole panel (Theorem 3.1); this is asserted on the plotted grid.

Checks: each threshold equals N * rho_D from the closed form, the bystander
response from the linear solver changes sign on it, and the diagonal lies
strictly below the N = 3 threshold.  (The earlier comparative-static figure
is still produced by figS_unilateral.py.)"""
import numpy as np

import style
from style import BLUE, GREY, INK, MUTED, ORANGE, SHADE, plt
from model import closed_forms as cf
from model import linear as lin

aD, aT = cf.US_LIKE["aD"], cf.US_LIKE["aT"]
ETA = (1.0, 3.0)
RHO = (0.0, 12.0)
eta = np.linspace(*ETA, 401)


def threshold(N, e):
    return N * (aD * e + (1 - aD) * (1 - aT))


def bystander(N, e, r):
    d = np.zeros((N, N)); d[0, 1] = 1.0
    return lin.response(lin.symmetric_base(N, aD=aD, aT=aT, eta=e, rho=r), d)[1]


# --- verification -----------------------------------------------------------
for N in (3, 5):
    th = threshold(N, eta)
    assert np.allclose(th, [N * cf.rhoD(aD, aT, e) for e in eta], atol=1e-12)
    assert np.all(th > eta)                                   # rho = eta never crosses
    for e in (1.0, 1.5, 2.0, 2.5, 3.0):
        t = threshold(N, e)
        assert abs(cf.unilateral(N, aD, aT, e, t)[2]) < 1e-12
        assert bystander(N, e, 0.98 * t) < 0 < bystander(N, e, 1.02 * t)
        assert np.isclose(bystander(N, e, 1.3 * t), cf.unilateral(N, aD, aT, e, 1.3 * t)[2])
    E, R = np.meshgrid(eta, np.linspace(*RHO, 241)[1:])
    assert np.all(cf.MN(N, aD, E, R) > 0)                      # MML on the panel
assert np.isclose(threshold(3, 1.5), 3.96) and np.isclose(threshold(5, 1.5), 6.60)

# --- figure -----------------------------------------------------------------
th3, th5 = threshold(3, eta), threshold(5, eta)
LIGHT, DARK = "#f3f3f3", SHADE   # N = 3 only; both N
fig, ax = plt.subplots(figsize=(3.9, 2.9))
ax.fill_between(eta, th3, th5, color=LIGHT, lw=0, zorder=0)
ax.fill_between(eta, th5, RHO[1], color=DARK, lw=0, zorder=0)
ax.plot(eta, th3, color=BLUE, lw=1.6, ls="-")
ax.plot(eta, th5, color=ORANGE, lw=1.6, ls=(0, (5, 2)))
ax.plot(eta, eta, color=GREY, lw=1.0, ls=(0, (1, 1.5)))

ax.text(2.55, threshold(3, 2.55) - 0.35, r"$\rho=3\rho_D$", fontsize=8.5, color=INK,
        rotation=0, ha="left", va="top")
ax.text(2.05, threshold(5, 2.05) + 0.25, r"$\rho=5\rho_D$", fontsize=8.5, color=INK,
        ha="right", va="bottom")
ax.text(2.95, 3.35, r"$\rho=\eta$", fontsize=8.5, color=INK, ha="right", va="bottom")

ax.text(1.08, 11.0, "depreciation for $N=3$ and $N=5$", fontsize=8, color=MUTED,
        ha="left", va="center")
ax.text(2.5, 8.5, "$N=3$ only", fontsize=8, color=MUTED, ha="center", va="center")
ax.text(2.3, 0.75, "no bystander depreciation", fontsize=8, color=MUTED,
        ha="center", va="center")

ax.set_xlim(*ETA); ax.set_ylim(*RHO)
ax.set_xlabel(r"domestic-import elasticity, $\eta$")
ax.set_ylabel(r"cross-origin elasticity, $\rho$")
style.save(fig, "fig3_parameter_space.pdf")
