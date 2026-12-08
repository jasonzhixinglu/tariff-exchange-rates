"""Figure 3: parameter space for bystander depreciation under a unilateral
tariff, N = 3, US-like shares (alpha_D = 0.8, alpha_T = 0.4).

A depreciates against an untariffed bystander iff rho > N rho_D
(Proposition 3.2), with rho_D = alpha_D eta + (1 - alpha_D)(1 - alpha_T).
The threshold rho = 3 rho_D is drawn in the (eta, rho) plane, with the region
above it shaded and the single-elasticity diagonal rho = eta.  eta >= 1
throughout, so MML holds on the whole panel (Theorem 3.1); this is asserted
on the plotted grid.

Checks: the threshold equals N * rho_D from the closed form, the bystander
response from the linear solver changes sign on it, and the diagonal lies
strictly below it.  (The earlier comparative-static figure is still produced
by figS_unilateral.py.)"""
import numpy as np

import style
from style import BLUE, GREY, INK, MUTED, SHADE, plt
from model import closed_forms as cf
from model import linear as lin

N = 3
aD, aT = cf.US_LIKE["aD"], cf.US_LIKE["aT"]
ETA = (1.0, 3.0)
RHO = (0.0, 9.0)
eta = np.linspace(*ETA, 401)


def threshold(e):
    return N * (aD * e + (1 - aD) * (1 - aT))


def bystander(e, r):
    d = np.zeros((N, N)); d[0, 1] = 1.0
    return lin.response(lin.symmetric_base(N, aD=aD, aT=aT, eta=e, rho=r), d)[1]


# --- verification -----------------------------------------------------------
th = threshold(eta)
assert np.allclose(th, [N * cf.rhoD(aD, aT, e) for e in eta], atol=1e-12)
assert np.all(th > eta)                                       # rho = eta never crosses
assert th.max() < RHO[1]                                      # threshold fully visible
for e in (1.0, 1.5, 2.0, 2.5, 3.0):
    t = threshold(e)
    assert abs(cf.unilateral(N, aD, aT, e, t)[2]) < 1e-12
    assert bystander(e, 0.98 * t) < 0 < bystander(e, 1.02 * t)
    assert np.isclose(bystander(e, 1.3 * t), cf.unilateral(N, aD, aT, e, 1.3 * t)[2])
E, R = np.meshgrid(eta, np.linspace(*RHO, 241)[1:])
assert np.all(cf.MN(N, aD, E, R) > 0)                          # MML on the panel
assert np.isclose(threshold(1.5), 3.96)

# --- figure -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(3.9, 2.9))
ax.fill_between(eta, th, RHO[1], color=SHADE, lw=0, zorder=0)
ax.plot(eta, th, color=BLUE, lw=1.6)
ax.plot(eta, eta, color=GREY, lw=1.0, ls=(0, (1, 1.5)))

ax.text(2.55, threshold(2.55) - 0.3, r"$\rho=3\rho_D$", fontsize=8.5, color=INK,
        ha="left", va="top")
ax.text(2.95, 3.25, r"$\rho=\eta$", fontsize=8.5, color=INK, ha="right", va="bottom")
ax.text(1.12, 8.3, "Bystander depreciation", fontsize=8, color=MUTED, ha="left", va="center")
ax.text(2.3, 0.6, "No bystander depreciation", fontsize=8, color=MUTED,
        ha="center", va="center")

ax.set_xlim(*ETA); ax.set_ylim(*RHO)
ax.set_xlabel(r"Domestic$\endash$import substitution elasticity, $\eta$")
ax.set_ylabel(r"Cross-origin elasticity, $\rho$")
ax.set_xticks([1.0, 1.5, 2.0, 2.5, 3.0]); ax.set_yticks([0, 2, 4, 6, 8])
style.ticks(ax, x="%.1f", y="%d")
style.save(fig, "fig3_parameter_space.pdf")
