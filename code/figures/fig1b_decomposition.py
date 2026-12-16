"""Figure 2: average protection and relative treatment under partner symmetry (schematic, no data).

Four partners with tariff changes t_j. Bilateral responses follow Theorem 2.3,
d nu_j = lam_avg * tbar + lam_rel * (t_j - tbar), with illustrative lam_avg < lam_rel < 0
(depreciation-positive convention, so both responses are appreciations). The highlighted point
is the arithmetic mean of the four partner points: (tbar, d nu_A^E) with d nu_A^E = lam_avg * tbar.
A slope triangle on the last partner shows lam_rel = (d nu_j - d nu_A^E) / (t_j - tbar).
"""
import numpy as np

import style
from style import BLUE, INK, ORANGE, plt

GREEN = "#138a60"                            # darker aqua for lines
ORANGE_T, GREEN_T, BLUE_T = "#b5461a", "#0b6644", "#1d5fae"   # darker tones for text
LAM_AVG, LAM_REL = -0.60, -0.25             # illustrative, not calibrated
t = np.array([0.4, 0.8, 1.6, 2.2])           # tariff changes on four partners
tbar = t.mean()
nu = LAM_AVG * tbar + LAM_REL * (t - tbar)
nu_E = nu.mean()
assert np.isclose(nu_E, LAM_AVG * tbar)     # mean point lies on the ray through the origin
j = 3                                        # partner used for the slope triangle

fig, ax = plt.subplots(figsize=(4.3, 3.2))
ax.set_xlim(0.0, 2.65)
ax.set_ylim(-1.52, 0.0)
fs = 8.5

# average protection: ray from the origin to the mean point, and the mean point's projections
ax.plot([0, tbar], [0, nu_E], color=ORANGE, lw=1.2, ls=(0, (5, 2)), zorder=2)
ax.plot([tbar, tbar], [nu_E, 0], color=ORANGE, lw=0.8, ls=(0, (3, 2)), zorder=1)
ax.plot([0, tbar], [nu_E, nu_E], color=ORANGE, lw=0.8, ls=(0, (3, 2)), zorder=1)

# relative treatment: partners on a line with slope lam_rel through the mean point
xr = np.array([0.15, 2.55])
ax.plot(xr, nu_E + LAM_REL * (xr - tbar), color=GREEN, lw=1.5, zorder=3)
ax.plot(t, nu, "o", color=GREEN, ms=5.5, mec="white", mew=0.8, zorder=4)

# slope triangle for partner j
tj, nj = t[j], nu[j]
ax.plot([tbar, tj], [nu_E, nu_E], color=GREEN, lw=0.8, ls=(0, (3, 2)), zorder=1)
ax.plot([tj, tj], [nu_E, nj], color=GREEN, lw=0.8, ls=(0, (3, 2)), zorder=1)
sx, sy = 0.055, 0.042
ax.plot([tj - sx, tj - sx, tj], [nu_E, nu_E - sy, nu_E - sy], color=GREEN, lw=0.6, zorder=1)
ax.text((tbar + tj) / 2, nu_E + 0.03, r"$t_j-\bar t$", fontsize=fs, color=GREEN_T, ha="center", va="bottom")
ax.text(tj + 0.05, (nu_E + nj) / 2, r"$d\nu_j-d\nu_A^E$", fontsize=fs, color=GREEN_T, ha="left", va="center")
ax.text(tj, nj - 0.06, r"$j$", fontsize=fs, ha="center", va="top")

ax.plot([tbar], [nu_E], "D", color=BLUE, ms=6.5, mec="white", mew=0.8, zorder=5)
ax.text(tbar - 0.06, nu_E - 0.05, "average", fontsize=7.5, color=BLUE_T, ha="right", va="top")

# slope labels
ax.text(0.47, LAM_AVG * 0.47 + 0.03, r"$\lambda_{\mathrm{avg}}$", fontsize=9, color=ORANGE_T, ha="left", va="bottom")
ax.text(1.92, nu_E + LAM_REL * (1.92 - tbar) - 0.09, r"$\lambda_{\mathrm{rel}}$", fontsize=9, color=GREEN_T,
        ha="center", va="top")

# axis marks: origin, average protection and effective response
ax.text(-0.04, 0.0, "0", fontsize=fs, ha="right", va="center", clip_on=False)
ax.text(tbar + 0.03, -0.025, r"$\bar t$", fontsize=fs, ha="left", va="top")
ax.text(-0.04, nu_E, r"$d\nu_A^E$", fontsize=fs, ha="right", va="center", clip_on=False)

# the two slopes
ax.text(0.08, -1.26, r"$\mathbf{Average\ protection}$", fontsize=9.5, color=ORANGE_T, ha="left", va="center")
ax.text(0.08, -1.41, r"$\lambda_{\mathrm{avg}}=d\nu_A^E/\bar t$", fontsize=fs, color=ORANGE_T, ha="left", va="center")
ax.text(1.30, -1.26, r"$\mathbf{Relative\ treatment}$", fontsize=9.5, color=GREEN_T, ha="left", va="center")
ax.text(1.30, -1.41, r"$\lambda_{\mathrm{rel}}=(d\nu_j-d\nu_A^E)/(t_j-\bar t)$", fontsize=fs, color=GREEN_T,
        ha="left", va="center")

# axes: origin at the top-left corner; x axis along d nu = 0
ax.spines["bottom"].set_visible(False)
ax.spines["top"].set_visible(True)
ax.set_xticks([])
ax.set_yticks([])
ax.text(2.65, 0.03, r"Tariff change against partner $j$, $t_j$", fontsize=9, ha="right", va="bottom", clip_on=False)
ax.set_ylabel(r"Bilateral exchange-rate response, $d\nu_j$", labelpad=26)
style.save(fig, "fig1b_decomposition.pdf")
