"""Figure 5: exchange-rate responses and the extent of retaliation.

A tariffs B by dtau and B retaliates by gamma * dtau, gamma in [0, 1], at the
symmetric benchmark with N = 3, US-like shares (alpha_D = 0.8, alpha_T = 0.4,
eta = 1.5, so rho_D = 1.32) and rho = 3, between rho_D and N rho_D.  Responses
per unit dtau from the closed forms of Section 4.1 (positive = depreciation
of A's currency):

    dnu_B / dtau = -(1 - gamma) [N rho_D + (N-2) rho] / [N (N-1) M_N]
    dnu_c / dtau = ([1 + (N-1) gamma] rho - N rho_D) / [N (N-1) M_N]
    dnu^E / dtau = (gamma (N-2) rho - (N-1-gamma) rho_D) / [(N-1)^2 M_N]

with zero crossings gamma_c = (N rho_D / rho - 1) / (N - 1) and
gamma_E = (N-1) rho_D / [rho_D + (N-2) rho].  Each closed form is checked
against the linear solver over the plotted grid."""
import numpy as np

import style
from style import AQUA, BLUE, INK, MUTED, ORANGE, plt
from model import closed_forms as cf
from model import linear as lin

N, RHO = 3, 3.0
aD, aT, eta = 0.8, 0.4, 1.5
rD = cf.rhoD(aD, aT, eta)
M = cf.MN(N, aD, eta, RHO)
assert abs(rD - 1.32) < 1e-12 and rD < RHO < N * rD and M > 0
g = np.linspace(0.0, 1.0, 401)

dB = -(1 - g) * (N * rD + (N - 2) * RHO) / (N * (N - 1) * M)
dc = ((1 + (N - 1) * g) * RHO - N * rD) / (N * (N - 1) * M)
dE = (g * (N - 2) * RHO - (N - 1 - g) * rD) / ((N - 1) ** 2 * M)
g_c = (N * rD / RHO - 1) / (N - 1)
g_E = (N - 1) * rD / (rD + (N - 2) * RHO)

# --- verification against the linear solver ---------------------------------
base = lin.symmetric_base(N, aD=aD, aT=aT, eta=eta, rho=RHO)
assert lin.mml(lin.reduced_jacobian(base))
for k in range(0, len(g), 20):
    d = np.zeros((N, N)); d[0, 1] = 1.0; d[1, 0] = g[k]
    dnu = lin.response(base, d)
    assert np.allclose([dnu[0], dnu[1], dnu.mean()], [dB[k], dc[k], dE[k]], atol=1e-13)
for gz, curve in ((g_c, 1), (g_E, 2)):
    d = np.zeros((N, N)); d[0, 1] = 1.0; d[1, 0] = gz
    dnu = lin.response(base, d)
    assert abs([dnu[0], dnu[1], dnu.mean()][curve]) < 1e-13
assert np.all(dB[:-1] < 0) and abs(dB[-1]) < 1e-15
print("gamma_c = %.4f, gamma_E = %.4f" % (g_c, g_E))

# --- figure -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(4.4, 2.8))
style.zero_line(ax)
ax.plot(g, dB, color=BLUE, lw=1.6, label=r"Target, $d\nu_B$")
ax.plot(g, dc, color=ORANGE, lw=1.6, ls=(0, (5, 2)), label=r"Bystander, $d\nu_c$")
ax.plot(g, dE, color=AQUA, lw=1.6, ls=(0, (1, 1.5)), label=r"Effective, $d\nu^E_A$")
for gz, lab in ((g_c, r"$\gamma_c=%.2f$" % g_c), (g_E, r"$\gamma_E=%.2f$" % g_E)):
    ax.axvline(gz, color=MUTED, lw=0.5, ls=(0, (2, 2)), zorder=0)
    ax.plot([gz], [0.0], "o", color=INK, ms=3.5, zorder=5)
    ax.text(gz + 0.015, -0.015, lab, fontsize=8, color=INK, ha="left", va="top")
ax.set_xlim(0, 1)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
ax.set_xticklabels(["0.00\nUnilateral tariff", "0.25", "0.50", "0.75", "1.00\nEqual retaliation"])
style.ticks(ax, x=None, y="%.1f")
for t, ha in zip((ax.get_xticklabels()[0], ax.get_xticklabels()[-1]), ("left", "right")):
    t.set_ha(ha)
ax.set_xlabel(r"Retaliation intensity, $\gamma$")
ax.set_ylabel(r"Exchange-rate response per unit $d\tau$")
ax.legend(loc="lower right", handlelength=2.4)
style.save(fig, "fig5_retaliation.pdf")
