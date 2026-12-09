"""Robustness of Figures 3, 4 and B.1: one-at-a-time ablations, Mexico/Turkey, leave-one-event-out.

1. Ablations (data). Starting from the author-matched database, each correction is switched on
   alone ("author + X"); starting from the corrected database, each is switched off alone
   ("corrected - X"). Single-switch runs from the author side keep the author's magnitudes through
   the stored per-action calibration factors, so added actions are not rescaled.
2. Ablations (method): controls vs lags only, news-only shock, global sample drop vs zero.
3. Mexico and Turkey: their retaliation added as responders (author + mx_tr, corrected + mx_tr).
4. Leave-one-event-out: each U.S. event day dropped in turn (author and corrected, controls).

Outputs: data/tariff_shocks/robustness/
  configurations.csv      switches of every configuration
  event_inputs.csv        eps, eps_ret and Ret on every event day, by configuration
  ablation_summary.csv    summary statistics (lp.summarize) for every configuration and spec
  headline.csv            the headline statistics, one row per configuration
  loo_summary.csv         headline statistics with each event dropped
  loo_influence.csv       range across drops and the most influential event per statistic
  tables.md               the report tables (published / author / corrected, ablations, leave-one-out)
  ablation_headline.png, loo_ranges.png
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_shocks as B  # noqa: E402
import lp  # noqa: E402
from paths import DATA  # noqa: E402

ROB = os.path.join(DATA, "robustness")
A, C = B.CONFIGS["author"], B.CONFIGS["corrected"]
AS = dict(A, calibrate="stored")

# name -> (config, description, group)
DATA_CONFIGS = {
    "author": (A, "Author-matched database (published sequence, markers, Figure 2 magnitudes)", "baseline"),
    "author+weekend_roll": (dict(AS, weekend_roll=True), "Weekend-dated actions rolled to Monday", "author + one correction"),
    "author+missed_us": (dict(AS, missed_us=True), "Omitted U.S. actions added (Dec 1 2018, Feb 24 2019, May 5 2019, Dec 13 2019 List 4A halving, Feb 14 2020)", "author + one correction"),
    "author+missed_foreign": (dict(AS, missed_foreign=True), "Omitted foreign actions added (CN Jun 1 2019, CA Jul 1 2018, CA May 17 2019)", "author + one correction"),
    "author+leg_split": (dict(AS, leg_split=True), "U.S. days split into China and world legs", "author + one correction"),
    "author+eu_usd_den": (dict(AS, eu_usd_den=True), "Euro-area denominator in US$", "author + one correction"),
    "author+rebuilt_magnitudes": (dict(A, calibrate=False), "Rebuilt magnitudes instead of Figure 2 values", "author + one correction"),
    "author+own_scope_labels": (dict(AS, author_labels=False), "China/world labels from the coding, not the marker colours", "author + one correction"),
    "author+window_rule": (dict(AS, retaliation="window"), "Retaliation = any CN/EU/CA action within 7 days", "author + one correction"),
    "author+targeted_rule": (dict(AS, retaliation="targeted"), "Retaliation = targeted, direction-matched 7-day rule", "author + one correction"),
    "author+mx_tr": (dict(AS, mx_tr=True), "Mexican and Turkish retaliation added to the author markers", "Mexico/Turkey"),
    "corrected": (C, "Corrected database", "baseline"),
    "corrected-weekend_roll": (dict(C, weekend_roll=False), "No weekend roll (missed weekend actions still rolled)", "corrected - one correction"),
    "corrected-missed_us": (dict(C, missed_us=False), "Omitted U.S. actions not added", "corrected - one correction"),
    "corrected-missed_foreign": (dict(C, missed_foreign=False), "Omitted foreign actions not added", "corrected - one correction"),
    "corrected-leg_split": (dict(C, leg_split=False), "No China/world leg split", "corrected - one correction"),
    "corrected-eu_usd_den": (dict(C, eu_usd_den=False), "Euro-area denominator in EUR (author convention)", "corrected - one correction"),
    "corrected-rebuilt_magnitudes": (dict(C, calibrate="stored"), "Author (Figure 2) magnitudes where available", "corrected - one correction"),
    "corrected-own_scope_labels": (dict(C, author_labels=True), "China/world labels from the marker colours", "corrected - one correction"),
    "corrected-targeted_rule": (dict(C, retaliation="author_markers"), "Retaliation = author markers (window rule where unpublished)", "corrected - one correction"),
    "corrected+mx_tr": (dict(C, mx_tr=True), "Mexican and Turkish responders added (targeted rule)", "Mexico/Turkey"),
}
# methodological variants: (base database, spec, news, global_mode)
METHOD = {
    "controls": ("controls", False, "drop"),
    "lags_only": ("lags_only", False, "drop"),
    "news_only_shock": ("controls", True, "drop"),
    "global_zero": ("controls", False, "zero"),
}
# headline statistics: (figure, panel, outcome, label)
HEAD = [
    ("figure3", "B1_no_retaliation", "effective_usd", "F3 b1 eff USD"),
    ("figure3", "B2_marginal_retaliation", "effective_usd", "F3 b2 eff USD"),
    ("figure3", "B1_no_retaliation", "cny_per_usd", "F3 b1 CNY/USD"),
    ("figure3", "B2_marginal_retaliation", "cny_per_usd", "F3 b2 CNY/USD"),
    ("figure3", "B2_marginal_retaliation", "effective_cny", "F3 b2 eff CNY"),
    ("figure3", "A_average", "effective_usd", "F3 avg eff USD"),
    ("figure4", "B1_no_retaliation", "effective_usd", "F4 b1 eff USD"),
    ("figure4", "B2_marginal_retaliation", "effective_usd", "F4 b2 eff USD"),
    ("figure4", "B1plusB2_retaliation", "effective_usd", "F4 b1+b2 eff USD"),
    ("figure4", "B2_marginal_retaliation", "eur_per_usd", "F4 b2 EUR/USD"),
    ("figureB1", "A_average", "effective_usd", "B1 avg eff USD"),
]


def event_inputs(name, daily):
    rows = []
    for figure, sample in (("figure3", "all"), ("figure4", "global")):
        sh = lp.shocks(daily, sample)
        ev = sh[sh["eps"].fillna(0) != 0].copy()
        ev["configuration"], ev["sample"] = name, sample
        rows.append(ev.reset_index())
    return pd.concat(rows, ignore_index=True)


def headline(summ, keys):
    out = []
    for f, p, o, lab in HEAD:
        s = summ[(summ["figure"] == f) & (summ["panel"] == p) & (summ["outcome"] == o)]
        s = s[keys + ["avg_h5_25", "n_sig90", "n_sig90_pos", "n_sig90_neg"]].copy()
        s["statistic"] = lab
        out.append(s)
    return pd.concat(out, ignore_index=True)


def run_all(daily, spec="controls", news=False, global_mode="drop", drop_dates=()):
    return pd.concat([lp.run_figure(daily, f, spec=spec, news=news, global_mode=global_mode, drop_dates=drop_dates)
                      for f in lp.FIGURES], ignore_index=True)


def ablations():
    cfg_rows, inputs, summ = [], [], []
    dailies = {}
    for name, (cfg, desc, group) in DATA_CONFIGS.items():
        r = B.construct(cfg, full=False)
        dailies[name] = r["daily"]
        cfg_rows.append(dict(configuration=name, group=group, description=desc, **cfg))
        inputs.append(event_inputs(name, r["daily"]))
        methods = METHOD if name in ("author", "corrected") else {"controls": METHOD["controls"]}
        for mname, (spec, news, gm) in methods.items():
            s = lp.summarize(run_all(r["daily"], spec, news, gm))
            s.insert(0, "configuration", name if mname == "controls" else "%s|%s" % (name, mname))
            s.insert(1, "method", mname)
            summ.append(s)
        print("ablation", name)
    pub = pd.concat([pd.read_csv(os.path.join(DATA, "digitized", "%s_digitized.csv" % f)).assign(figure=f)
                     for f in lp.FIGURES]).rename(columns={"series": "outcome"})
    pub["n_events"], pub["n_ret_events"] = np.nan, np.nan
    ps = lp.summarize(pub.assign(se=np.nan, nobs=np.nan)[["figure", "panel", "outcome", "h", "beta", "se", "lo68",
                                                           "hi68", "lo90", "hi90", "nobs", "n_events", "n_ret_events"]])
    ps.insert(0, "configuration", "published")
    ps.insert(1, "method", "published")
    summ = pd.concat([ps] + summ, ignore_index=True)
    return pd.DataFrame(cfg_rows), pd.concat(inputs, ignore_index=True), summ, dailies


def stored_matches_live():
    a = B.construct(A, full=False)["daily"]
    s = B.construct(AS, full=False)["daily"]
    num = a.select_dtypes("number").columns
    return float((a[num].astype(float) - s[num].astype(float)).abs().max().max())


def loo(dailies):
    rows = []
    for db in ("author", "corrected"):
        d = dailies[db]
        for figure, sample in (("figure3", "all"), ("figure4", "global"), ("figureB1", "global")):
            sh = lp.shocks(d, sample)
            days = sh.index[sh["eps"].fillna(0) != 0]
            for day in [None] + list(days):
                e = lp.run_figure(d, figure, drop_dates=[] if day is None else [day])
                s = lp.summarize(e)
                s.insert(0, "db", db)
                s.insert(1, "dropped", "none" if day is None else day.date().isoformat())
                s["dropped_eps"] = np.nan if day is None else sh.loc[day, "eps"]
                s["dropped_ret"] = np.nan if day is None else sh.loc[day, "ret"]
                rows.append(s)
        print("loo", db)
    return pd.concat(rows, ignore_index=True)


def influence(lo):
    out = []
    for f, p, o, lab in HEAD:
        for db in ("author", "corrected"):
            g = lo[(lo["db"] == db) & (lo["figure"] == f) & (lo["panel"] == p) & (lo["outcome"] == o)]
            full = g[g["dropped"] == "none"].iloc[0]
            d = g[g["dropped"] != "none"].copy()
            d["shift"] = d["avg_h5_25"] - full["avg_h5_25"]
            top = d.loc[d["shift"].abs().idxmax()]
            sign_flips = d[np.sign(d["avg_h5_25"]) != np.sign(full["avg_h5_25"])]["dropped"].tolist()
            out.append(dict(statistic=lab, db=db, full_avg_h5_25=full["avg_h5_25"], full_n_sig90=full["n_sig90"],
                            loo_min=d["avg_h5_25"].min(), loo_max=d["avg_h5_25"].max(),
                            loo_min_n_sig90=d["n_sig90"].min(), loo_max_n_sig90=d["n_sig90"].max(),
                            most_influential=top["dropped"], its_eps=top["dropped_eps"], its_ret=top["dropped_ret"],
                            avg_without_it=top["avg_h5_25"], n_sig90_without_it=top["n_sig90"],
                            drops_flipping_sign=";".join(sign_flips)))
    return pd.DataFrame(out)


SIGN = {lab: (-1 if ("b2" in lab or "b1+b2" in lab) else 1) for _, _, _, lab in HEAD}
SIGN["F3 b2 eff CNY"] = 1   # retaliation: the CNY appreciates


def cell(avg, npos, nneg, lab):
    n = npos if SIGN[lab] > 0 else nneg
    return "%.2f (%d)" % (avg, n)


def tables(hd, inf, path):
    stats = [h[3] for h in HEAD]
    def tab(rows, title):
        L = ["### " + title, "", "| configuration | " + " | ".join(stats) + " |",
             "|---|" + "---:|" * len(stats)]
        for conf in rows:
            g = hd[hd["configuration"] == conf].set_index("statistic")
            if g.empty:
                continue
            L.append("| %s | " % conf + " | ".join(
                cell(g.loc[s_, "avg_h5_25"], g.loc[s_, "n_sig90_pos"], g.loc[s_, "n_sig90_neg"], s_) for s_ in stats) + " |")
        return L + [""]
    L = ["# Robustness tables (generated by robustness.py)", "",
         "Cells: average response over h = 5-25 (% per 1pp tariff shock), and in parentheses the number of",
         "horizons h = 0..60 (of 61) at which the 90% band excludes zero with the published sign",
         "(positive for b1, the averages and b2 on the effective CNY; negative for the other b2 and b1+b2).",
         "Controls spec unless marked.", ""]
    L += tab(["published", "author", "corrected", "author|lags_only", "corrected|lags_only",
              "author|news_only_shock", "corrected|news_only_shock", "author|global_zero", "corrected|global_zero"],
             "Published, author-matched and corrected")
    L += tab(["author"] + [k for k in DATA_CONFIGS if k.startswith("author+")], "Author database plus one correction")
    L += tab(["corrected"] + [k for k in DATA_CONFIGS if k.startswith("corrected-") or k == "corrected+mx_tr"],
             "Corrected database minus one correction (and plus Mexico/Turkey)")
    L += ["### Leave-one-event-out", "",
          "| statistic | db | all events | min | max | most influential day (eps, Ret) | without it | drops that flip the sign |",
          "|---|---|---:|---:|---:|---|---:|---|"]
    for _, r in inf.iterrows():
        L.append("| %s | %s | %.2f | %.2f | %.2f | %s (%.2f, %d) | %.2f | %s |" % (
            r["statistic"], r["db"], r["full_avg_h5_25"], r["loo_min"], r["loo_max"], r["most_influential"],
            r["its_eps"], r["its_ret"], r["avg_without_it"],
            r["drops_flipping_sign"] if isinstance(r["drops_flipping_sign"], str) and r["drops_flipping_sign"] else "none"))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def plot_headline(hd, path):
    order = ["published", "author"] + [k for k in DATA_CONFIGS if k.startswith("author+")] + \
            ["corrected"] + [k for k in DATA_CONFIGS if k.startswith("corrected-") or k == "corrected+mx_tr"] + \
            ["author|lags_only", "author|news_only_shock", "corrected|lags_only", "corrected|news_only_shock"]
    stats = [h[3] for h in HEAD]
    fig, axes = plt.subplots(1, len(stats), figsize=(2.0 * len(stats), 0.32 * len(order) + 1.6), sharey=True)
    for ax, st in zip(axes, stats):
        g = hd[hd["statistic"] == st].set_index("configuration")
        y = np.arange(len(order))
        v = g["avg_h5_25"].reindex(order).values
        sig = g["n_sig90"].reindex(order).values
        ax.axvline(0, color="#888888", lw=0.8)
        pubv = g["avg_h5_25"].get("published", np.nan)
        ax.axvline(pubv, color="#1F3FD1", lw=0.8, ls=":")
        col = ["#1F3FD1" if o == "published" else ("#333333" if s >= 10 else "#BBBBBB") for o, s in zip(order, sig)]
        ax.scatter(v, y, c=col, s=22, zorder=3)
        ax.set_title(st, fontsize=8)
        ax.tick_params(axis="x", labelsize=7)
        ax.grid(axis="x", color="#EEEEEE", lw=0.6)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    axes[0].set_yticks(np.arange(len(order)))
    axes[0].set_yticklabels(order, fontsize=7)
    axes[0].invert_yaxis()
    fig.suptitle("Average response over h = 5-25 (% per 1pp shock). Dark = 90% band excludes zero at >= 10 of 61 "
                 "horizons; grey = fewer; blue = published (dotted line).", fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_loo(lo, path):
    stats = [h for h in HEAD if h[0] != "figureB1"]
    fig, axes = plt.subplots(2, len(stats) // 2 + len(stats) % 2, figsize=(15, 7))
    for ax, (f, p, o, lab) in zip(axes.ravel(), stats):
        for k, (db, col) in enumerate((("author", "#1F3FD1"), ("corrected", "#D62728"))):
            g = lo[(lo["db"] == db) & (lo["figure"] == f) & (lo["panel"] == p) & (lo["outcome"] == o)]
            full = g[g["dropped"] == "none"]["avg_h5_25"].iloc[0]
            d = g[g["dropped"] != "none"]
            ax.scatter(np.full(len(d), k) + np.random.default_rng(0).uniform(-0.15, 0.15, len(d)), d["avg_h5_25"],
                       s=10, color=col, alpha=0.6)
            ax.scatter([k], [full], s=60, marker="_", color="black", lw=2)
        ax.axhline(0, color="#888888", lw=0.8)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["author", "corrected"], fontsize=8)
        ax.set_title(lab, fontsize=9)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    for ax in axes.ravel()[len(stats):]:
        ax.axis("off")
    fig.suptitle("Leave-one-event-out: average response over h = 5-25 with each U.S. event day dropped "
                 "(dots); black bar = all events", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    os.makedirs(ROB, exist_ok=True)
    gap = stored_matches_live()
    print("stored vs live author calibration, max abs difference in daily shocks: %.2e" % gap)
    if gap > 1e-9:
        raise RuntimeError("stored author calibration does not reproduce the author database")
    cfg, inputs, summ, dailies = ablations()
    cfg.to_csv(os.path.join(ROB, "configurations.csv"), index=False)
    inputs.to_csv(os.path.join(ROB, "event_inputs.csv"), index=False)
    summ.to_csv(os.path.join(ROB, "ablation_summary.csv"), index=False)
    hd = headline(summ, ["configuration", "method"])
    hd.to_csv(os.path.join(ROB, "headline.csv"), index=False)
    plot_headline(hd, os.path.join(ROB, "ablation_headline.png"))
    lo = loo(dailies)
    lo.to_csv(os.path.join(ROB, "loo_summary.csv"), index=False)
    inf = influence(lo)
    inf.to_csv(os.path.join(ROB, "loo_influence.csv"), index=False)
    plot_loo(lo, os.path.join(ROB, "loo_ranges.png"))
    tables(hd, inf, os.path.join(ROB, "tables.md"))
    print(hd.pivot_table(index="configuration", columns="statistic", values="avg_h5_25", sort=False).round(2).to_string())
    print(inf.round(2).to_string())


if __name__ == "__main__":
    main()
