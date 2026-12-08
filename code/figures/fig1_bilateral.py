"""Figure 1: bilateral tariff and exchange-rate adjustment (schematic, no data).

Sign convention (stated in the caption): a rise in nu is a depreciation of A."""
import numpy as np

import style
from style import BLUE, INK, MUTED, ORANGE, plt

fig, ax = plt.subplots(figsize=(4.2, 3.2))
slope, shift = 1.0, 0.6          # TB_{A nu} > 0 and TB_{A tau} d tau > 0 (illustrative)
x = np.linspace(-1.2, 1.0, 50)
ax.axhline(0, color=MUTED, lw=0.6)
ax.axvline(0, color=MUTED, lw=0.6)
ax.plot(x, slope * x, color=BLUE, label="Initial trade-balance schedule")
ax.plot(x, slope * x + shift, color=ORANGE, linestyle=(0, (5, 2)),
        label="Post-tariff trade-balance schedule (local linearization)")
xs = -shift / slope
ax.plot([xs], [0], "o", color=INK, ms=4, zorder=5)
# equilibrium annotation, in the empty upper-left region above both schedules
ax.annotate(r"$d\nu^*=-\,\mathrm{TB}_{A\tau}\,d\tau/\mathrm{TB}_{A\nu}<0$", xy=(xs, 0),
            xytext=(-1.20, 1.30), fontsize=8.5, ha="left", va="center",
            arrowprops=dict(arrowstyle="->", lw=0.6, color=INK, shrinkA=2, shrinkB=4))
# vertical shift at nu = 0.85, label offset to the right of the arrow and above the solid schedule
x0 = 0.85
ax.annotate("", xy=(x0, x0 + shift), xytext=(x0, x0),
            arrowprops=dict(arrowstyle="->", lw=0.8, color=INK, shrinkA=0, shrinkB=0))
ax.text(x0 + 0.07, x0 + 0.72 * shift, r"$\mathrm{TB}_{A\tau}\,d\tau$", fontsize=8.5, va="center", ha="left")
ax.text(0.72, 0.30, r"slope $\mathrm{TB}_{A\nu}>0$", fontsize=8.5, color=BLUE, ha="left", va="top")
ax.set_xlabel(r"Exchange-rate change, $d\nu$")
ax.set_ylabel(r"Trade-balance change, $d\mathrm{TB}_A$")
ax.set_xticks([]); ax.set_yticks([])
ax.set_xlim(-1.25, 1.35); ax.set_ylim(-1.0, 1.6)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1, handlelength=2.6)
style.save(fig, "fig1_bilateral.pdf")
