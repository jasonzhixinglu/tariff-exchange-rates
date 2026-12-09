"""Replicate Figures 3, 4 and B.1 for the author-matched and corrected databases (see lp.py).

Databases: author, corrected, corrected_news (corrected database, news-only shock).
Specs: controls (VIX + U.S.-EA 10y differential + 4 lags), lags_only.
Outputs (data/tariff_shocks/lp/):
  lp_estimates.csv          every estimate (figure, db, spec, outcome, panel, h)
  lp_fit_to_published.csv   fit to the digitized published estimates
  lp_summary.csv            average h5-25, h20, peak, number of horizons significant at 90%
  lp_sample.csv             observations, events and retaliated events
  <figure>_<db>_<spec>.png  replication (solid, 68%/90% bands) over the published estimates (dashed)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lp  # noqa: E402
from paths import DATA, OUT_DIGITIZED, variant_dirs  # noqa: E402

LP = os.path.join(DATA, "lp")
DBS = {"author": ("author", False), "corrected": ("corrected", False), "corrected_news": ("corrected", True)}
SPECS = ["controls", "lags_only"]
COL = {"effective_usd": "#1F3FD1", "effective_cny": "#D62728", "effective_eur": "#E8730C",
       "cny_per_usd": "#7B1F8C", "eur_per_usd": "#8C6D1F"}
NAMES = {"effective_usd": "Effective USD", "effective_cny": "Effective CNY", "effective_eur": "Effective EUR",
         "cny_per_usd": "CNY per USD (CNH proxy)", "eur_per_usd": "EUR per USD"}
TITLES = {"A_average": "Average: $\\hat\\beta$", "B1_no_retaliation": "$\\hat\\beta_1$: no retaliation",
          "B2_marginal_retaliation": "$\\hat\\beta_2$: marginal from retaliation",
          "B1plusB2_retaliation": "$\\hat\\beta_1+\\hat\\beta_2$: retaliation"}
FIGNAME = {"figure3": "Figure 3 (all U.S. events)", "figure4": "Figure 4 (global events)",
           "figureB1": "Figure B.1 (global events, average)"}
DBNAME = {"author": "author-matched database", "corrected": "corrected database",
          "corrected_news": "corrected database, news-only shock"}


def daily_of(variant):
    out, _, _ = variant_dirs(variant)
    return pd.read_csv(os.path.join(out, "daily_tariff_shocks.csv"))


def published():
    p = []
    for f in lp.FIGURES:
        d = pd.read_csv(os.path.join(OUT_DIGITIZED, "%s_digitized.csv" % f))
        d["figure"] = f
        p.append(d.rename(columns={"series": "outcome"}))
    return pd.concat(p, ignore_index=True)


def fit(est, pub, keys):
    j = est.merge(pub[["figure", "panel", "outcome", "h", "beta", "lo90", "hi90"]],
                  on=["figure", "panel", "outcome", "h"], suffixes=("", "_pub"))
    j["abs_gap"] = (j["beta"] - j["beta_pub"]).abs()
    j["same_sign"] = np.sign(j["beta"]) == np.sign(j["beta_pub"])
    j["pub_inside_our90"] = (j["beta_pub"] >= j["lo90"]) & (j["beta_pub"] <= j["hi90"])
    w = j[(j["h"] >= 5) & (j["h"] <= 25)]
    s = j.groupby(keys).apply(lambda g: pd.Series(dict(
        corr=np.corrcoef(g["beta"], g["beta_pub"])[0, 1], mean_abs_gap=g["abs_gap"].mean(),
        same_sign_share=g["same_sign"].mean(), pub_inside_our90_share=g["pub_inside_our90"].mean())),
        include_groups=False).reset_index()
    a = w.groupby(keys).agg(avg_h5_25=("beta", "mean"), pub_avg_h5_25=("beta_pub", "mean")).reset_index()
    return s.merge(a, on=keys)


def draw(est, pub, figure, title, path):
    f = lp.FIGURES[figure]
    effective = [o for o in f["outcomes"] if o.startswith("effective")]
    bilateral = [o for o in f["outcomes"] if not o.startswith("effective")]
    nr = len(f["panels"])
    fig, axes = plt.subplots(nr, 2, figsize=(11, 3.2 * nr + 0.9), sharex=True, squeeze=False)
    for r, panel in enumerate(f["panels"]):
        for c, outs in enumerate([effective, bilateral]):
            ax = axes[r, c]
            ax.axhline(0, color="#555555", lw=0.8, ls="--")
            for o in outs:
                e = est[(est["outcome"] == o) & (est["panel"] == panel)]
                ax.fill_between(e["h"], e["lo90"], e["hi90"], color=COL[o], alpha=0.13, lw=0)
                ax.fill_between(e["h"], e["lo68"], e["hi68"], color=COL[o], alpha=0.22, lw=0)
                ax.plot(e["h"], e["beta"], color=COL[o], lw=1.7, label=NAMES[o] + " (replication)")
                p = pub[(pub["figure"] == figure) & (pub["outcome"] == o) & (pub["panel"] == panel)]
                ax.plot(p["h"], p["beta"], color=COL[o], lw=1.2, ls=(0, (4, 2)), alpha=0.9,
                        label=NAMES[o].replace(" (CNH proxy)", " (CNH)") + " (published)")
            ax.set_title(TITLES[panel] + ("  [effective]" if c == 0 else "  [bilateral]"), fontsize=9, loc="left")
            ax.grid(axis="y", color="#E5E5E5", lw=0.6)
            for sp in ("top", "right"):
                ax.spines[sp].set_visible(False)
            if r == nr - 1:
                ax.set_xlabel("business days after the event")
            if c == 0:
                ax.set_ylabel("% per 1pp tariff shock")
            ax.set_xticks(range(0, 61, 8))
    hd = {}
    for ax in axes.ravel():
        for h, l in zip(*ax.get_legend_handles_labels()):
            hd.setdefault(l, h)
    fig.legend(list(hd.values()), list(hd.keys()), loc="lower center", ncol=3, fontsize=8, frameon=False)
    fig.suptitle(title, fontsize=10)
    fig.tight_layout(rect=(0, 0.6 / (3.2 * nr + 0.9) + 0.03, 1, 1 - 0.55 / (3.2 * nr + 0.9)))
    fig.savefig(path, dpi=160)
    plt.close(fig)


def main():
    os.makedirs(LP, exist_ok=True)
    est = []
    for db, (variant, news) in DBS.items():
        d = daily_of(variant)
        for spec in SPECS:
            for figure in lp.FIGURES:
                e = lp.run_figure(d, figure, spec=spec, news=news)
                e.insert(1, "db", db)
                e.insert(2, "spec", spec)
                est.append(e)
    est = pd.concat(est, ignore_index=True)
    est.to_csv(os.path.join(LP, "lp_estimates.csv"), index=False)
    pub = published()
    keys = ["figure", "db", "spec", "panel", "outcome"]
    fit(est, pub, keys).to_csv(os.path.join(LP, "lp_fit_to_published.csv"), index=False)
    summ = lp.summarize(est)
    ps = pub.assign(db="published", spec="published", n_events=np.nan, n_ret_events=np.nan)
    summ = pd.concat([lp.summarize(ps.reindex(columns=est.columns)), summ], ignore_index=True)
    summ.to_csv(os.path.join(LP, "lp_summary.csv"), index=False)
    n = est.groupby(["figure", "db", "spec"]).agg(nobs=("nobs", "max"), n_events=("n_events", "max"),
                                                  n_ret_events=("n_ret_events", "max")).reset_index()
    n.to_csv(os.path.join(LP, "lp_sample.csv"), index=False)
    for figure in lp.FIGURES:
        for db in DBS:
            for spec in SPECS:
                e = est[(est["figure"] == figure) & (est["db"] == db) & (est["spec"] == spec)]
                title = "%s replication, %s (%s).\nSolid = replication with 68%%/90%% bands; dashed = published." % (
                    FIGNAME[figure], DBNAME[db],
                    "VIX + U.S.-EA 10y differential + 4 lags" if spec == "controls" else "4 lags, no controls")
                draw(e, pub, figure, title, os.path.join(LP, "%s_%s_%s.png" % (figure, db, spec)))
    print(n.to_string(index=False))


if __name__ == "__main__":
    main()
