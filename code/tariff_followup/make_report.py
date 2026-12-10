"""Render tariff_shock_FOLLOWUP_REPORT.{md,pdf} from report_template.md and the result files.

    python make_report.py

The narrative lives in report_template.md. Every table is generated here from data/tariff_followup/results
and intermediate files ({{TABLE:name}} placeholders), and figures replace {{FIG:n}}. Rendering: pandoc (gfm ->
standalone HTML, images embedded) -> headless Chrome --print-to-pdf, as in code/tariff_panel/make_pdf.py.
"""
import datetime
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fu_common as F  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
R = F.RESULTS
OUT_MD = os.path.join(F.DATA, "tariff_shock_FOLLOWUP_REPORT.md")
OUT_PDF = os.path.join(F.DATA, "tariff_shock_FOLLOWUP_REPORT.pdf")


def f(x, d=2, sign=False):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    return ("%+.*f" if sign else "%.*f") % (d, x)


def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


def esc(x):
    return str(x).replace("$", r"\$").replace("*", r"\*").replace("|", "/")


def md(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(esc(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(esc(r[c]) for c in cols) + " |")
    return "\n".join(out)


def stats():
    return pd.read_csv(os.path.join(R, "est2018_stats.csv"))


# ---------------------------------------------------------------- 2018-20 tables
def t_coefs():
    s = stats()
    b = s[(s.variant == "baseline") & (s.source == "sep")]
    rows = []
    for h in (0, 1, 2, 3, 5, 10):
        r = {"h": h}
        for st, lab in (("lam_avg", "λavg"), ("lam_rel", "λrel"), ("lam_avg-lam_rel", "λavg − λrel"),
                        ("kap_avg", "κavg"), ("kap_rel", "κrel")):
            x = b[(b.stat == st) & (b.h == h)].iloc[0]
            r[lab] = "%s%s (%s)" % (f(x.est, 3), stars(x.p), f(x.se_jk, 3))
        rows.append(r)
    for code, lab in ((-1, "mean h0–10"), (-2, "mean h5–10")):
        r = {"h": lab}
        for st, l2 in (("lam_avg", "λavg"), ("lam_rel", "λrel"), ("lam_avg-lam_rel", "λavg − λrel"),
                       ("kap_avg", "κavg"), ("kap_rel", "κrel")):
            x = b[(b.stat == st + (" mean h0-10" if code == -1 else " mean h5-10"))]
            r[l2] = "%s%s (%s)" % (f(x.est.iloc[0], 3), stars(x.p.iloc[0]), f(x.se_jk.iloc[0], 3)) if len(x) else "–"
        rows.append(r)
    return md(pd.DataFrame(rows))


def t_implied():
    s = stats()
    b = s[(s.variant == "baseline") & (s.source == "sep")]
    rows = []
    for st, lab in (("tariff10_target", "10pp U.S. tariff on one partner: vs that partner"),
                    ("tariff10_bystander", "  … vs each bystander"),
                    ("tariff10_neer", "  … NEER (equal weights)"),
                    ("retal10_retaliator", "10pp retaliation by one partner: vs the retaliator (estimated κ)"),
                    ("retal10_theory_retaliator", "  … vs the retaliator (theory κ from λ)"),
                    ("retal10_neer", "  … NEER (estimated κ)"),
                    ("retal10_theory_neer", "  … NEER (theory κ from λ)")):
        r = {"response, %": lab}
        for h in (0, 1, 3, 5, 10):
            x = b[(b.stat == st) & (b.h == h)].iloc[0]
            r["h=%d" % h] = "%s%s [%s, %s]" % (f(x.est), stars(x.p), f(x.lo90), f(x.hi90))
        rows.append(r)
    return md(pd.DataFrame(rows))


def t_tests():
    s = stats()
    r = pd.read_csv(os.path.join(R, "est2018_restriction_tests.csv"))
    d = pd.read_csv(os.path.join(R, "est2018_dynamics_influence.csv"))
    b = s[(s.variant == "baseline") & (s.source == "sep")]
    g = lambda st, h: b[(b.stat == st) & (b.h == h)].iloc[0]  # noqa: E731
    rows = []
    for h in (0, 1, 5, 10):
        x = g("lam_avg-lam_rel", h)
        rows.append(("λavg = λrel (own-bilateral exposure), h=%d" % h, f(x.est, 3), "t(48), p = %s" % f(x.p, 3)))
    x = g("lam_rel-lam_avg>0 mean h0-10", -1)
    rows.append(("λrel > λavg (one-sided), mean h0–10", f(x.est, 3), "p = %s" % f(x.p, 3)))
    for h in (0, 1, 5, 10):
        y = r[(r.variant == "baseline") & (r.source == "sep") & (r.h == h) & r.test.str.startswith("theory")].iloc[0]
        rows.append(("Symmetric retaliation restrictions (κavg, κrel = theory), h=%d" % h, "F = %s" % f(y.F),
                     "F(2,%d), p = %s" % (y.G - 1, f(y.p, 3))))
    for st, lab in (("dyn: lam_rel(5-10) - lam_rel(0)", "Relative build-up λrel(5–10) − λrel(0)"),
                    ("dyn: lam_avg(0) - lam_avg(5-10)", "Average front-loading λavg(0) − λavg(5–10)"),
                    ("dyn: DiD [rel build-up] - [avg build-up]", "Difference in dynamics (DiD)")):
        x = g(st, -3)
        rows.append((lab, f(x.est, 3), "p = %s" % f(x.p, 3)))
    for _, z in d.iloc[1:].iterrows():
        rows.append(("  DiD dropping %d most influential event(s) (%s)" % (len(z.dropped.split(";")), z.dropped),
                     f(z.est, 3), "p = %s" % f(z.p, 3)))
    bb = s[(s.variant == "baseline") & (s.source == "binary") & (s.h == 0)]
    for st, lab in (("lam_avg(R=0)", "Binary R: λavg, unretaliated U.S. events, h=0"),
                    ("del_avg", "Binary R: δavg (retaliated − unretaliated), h=0"),
                    ("lam_avg(R=1)", "Binary R: λavg, retaliated U.S. events, h=0")):
        x = bb[bb.stat == st].iloc[0]
        rows.append((lab, f(x.est, 3), "p = %s" % f(x.p, 3)))
    return md(pd.DataFrame(rows, columns=["test", "estimate", "inference"]))


def t_robust():
    s = stats()
    r = pd.read_csv(os.path.join(R, "est2018_restriction_tests.csv"))
    sel = [("lam_avg", 0, "λavg, h=0"), ("lam_avg", 1, "λavg, h=1"), ("lam_rel mean h0-10", -1, "λrel, mean h0–10"),
           ("lam_avg-lam_rel mean h0-10", -1, "λavg − λrel, mean h0–10"),
           ("tariff10_bystander mean h5-10", -2, "bystander response to 10pp, mean h5–10"),
           ("retal10_retaliator", 0, "USD vs a 10pp retaliator, h=0"),
           ("dyn: DiD [rel build-up] - [avg build-up]", -3, "difference in dynamics")]
    rows = []
    for st, h, lab in sel:
        row = {"statistic": lab}
        for v, vl in (("baseline", "baseline"), ("author", "author db"), ("trade", "trade weights"), ("news", "news dating")):
            x = s[(s.variant == v) & (s.source == "sep") & (s.stat == st) & (s.h == h)]
            row[vl] = "%s (p=%s)" % (f(x.est.iloc[0], 3), f(x.p.iloc[0], 2)) if len(x) else "–"
        rows.append(row)
    row = {"statistic": "restrictions F-test p, h=0 / h=1"}
    for v, vl in (("baseline", "baseline"), ("author", "author db"), ("trade", "trade weights"), ("news", "news dating")):
        y = r[(r.variant == v) & (r.source == "sep") & r.test.str.startswith("theory")]
        row[vl] = "%s / %s" % (f(y[y.h == 0].p.iloc[0], 3), f(y[y.h == 1].p.iloc[0], 3))
    rows.append(row)
    y = r[(r.variant == "s_att") & r.test.str.startswith("theory")]
    rows.append({"statistic": "restrictions F-test p, h=0 / h=1, retaliation attributed to the U.S. event (s_att)",
                 "baseline": "%s / %s" % (f(y[y.h == 0].p.iloc[0], 3), f(y[y.h == 1].p.iloc[0], 3)),
                 "author db": "", "trade weights": "", "news dating": ""})
    return md(pd.DataFrame(rows))


# ---------------------------------------------------------------- 2025 tables
def _units():
    return pd.read_csv(os.path.join(F.INPUTS, "units_2025.csv"))


def t_chronology(post=False):
    ev = pd.read_csv(os.path.join(F.INTER, "events_2025.csv"))
    s = ev[ev.window == "short"].set_index("unit_id")
    d = ev[ev.window == "h10"].set_index("unit_id")
    u = _units()
    u = u[(u.time_et >= "2025-04-11 17:00") if post else (u.time_et < "2025-04-11 17:00")]
    rows = []
    for _, x in u.iterrows():
        a, b = s.loc[x.unit_id], d.loc[x.unit_id]
        t = pd.Timestamp(x.time_et)
        tm = t.strftime("%a %d %b %H:%M")
        if isinstance(x.pre_time_et, str) and x.pre_time_et:
            tm += " (≤)" if "upper bound" in str(x.separable) else ""
        if x.time_basis in ("approx", "provisional"):
            tm += " (approx.)"
        rows.append({"time (ET)": tm, "announcement": x.description, "class": x.kind.replace("_", " "),
                     "τ̄": f(a.tau_bar, 1) if abs(a.tau_bar) > 0.005 else "", "s̄": f(a.s_bar, 2) if abs(a.s_bar) > 0.005 else "",
                     "ē (3h)": f(a.e_bar), "targets": f(a.e_targets), "others": f(a.e_bystanders),
                     "diff": f(a.diff_targets_minus_bystanders), "majors": f(a.e_majors), "EM/comm.": f(a.e_em_commodity),
                     "S&P fut. %": f(a.ES_pct, 1), "ē (H.10)": f(b.e_bar)})
    return md(pd.DataFrame(rows))


def t_separability():
    u = _units()
    u = u[u.separable.fillna("") != ""]
    return md(pd.DataFrame({"unit": [pd.Timestamp(t).strftime("%d %b %H:%M") + " " + i.split("_", 1)[1] for t, i in zip(u.time_et, u.unit_id)],
                            "what cannot be separated / timing note": u.separable}))


def t_retaliation():
    r = pd.read_csv(os.path.join(R, "retaliation_events.csv"))
    rows = []
    for _, x in r.iterrows():
        if x.episode == "2025" and x.window not in ("short", "h10"):
            continue
        rows.append({"episode": x.episode, "window": "H.10" if x.window == "h10" else "3h",
                     "date": str(x.date)[:16], "retaliator": x.retaliator, "s (pp)": f(x.s, 1),
                     "ē": f(x.e_bar), "vs retaliator": f(x.e_retaliator), "vs others": f(x.e_others),
                     "differential": f(x.diff_retaliator), "isolated": "yes" if x.isolated == 1 else "no",
                     "note": x.timing if x.episode == "2018-20" else ""})
    df = pd.DataFrame(rows)
    df = pd.concat([df[df.episode == "2018-20"], df[(df.episode == "2025") & (df.window == "3h")],
                    df[(df.episode == "2025") & (df.window == "H.10")]])
    return md(df)


def t_retal_summary():
    s = pd.read_csv(os.path.join(R, "retaliation_summary.csv"))
    s = s.sort_values(["episode", "window", "sample"])
    rows = []
    for _, x in s.iterrows():
        rows.append({"episode": x.episode, "window": {"h10": "H.10 daily", "short": "3h", "24h": "24h"}[x.window],
                     "sample": x["sample"], "n": int(x.n), "mean s (pp)": f(x.mean_s, 1),
                     "mean ē": f(x.mean_e_bar), "median ē": f(x.median_e_bar), "share ē < 0": f(x.share_e_bar_negative),
                     "mean differential": f(x.mean_diff_retaliator), "median differential": f(x.median_diff_retaliator),
                     "slope ē on s̄ (s.e.)": "%s (%s)" % (f(x.slope_e_bar_per_pp_sbar), f(x.se_slope))})
    return md(pd.DataFrame(rows))


# ---------------------------------------------------------------- section 5 tables
def t_cumulative(label="baseline"):
    c = pd.read_csv(os.path.join(R, "cf_cumulative_april.csv"))
    c = c[c.label == label]
    specs = [("A", 0.0, 0.0, "A"), ("B", 0.5, 0.0, "B, γ = 0.5"), ("B", 1.0, 0.0, "B, γ = 1"),
             ("C", 0.0, 1.0, "C, θ = 1"), ("C", 0.0, 2.0, "C, θ = 2"), ("C", 0.0, 5.0, "C, θ = 5"),
             ("C'", 0.0, 2.0, "C′, θ = 2")]
    rows = []
    for cs, cl in (("unrestricted", "unrestricted"), ("restricted", "theory-restricted"),
                   ("theory kappa from lambda", "λ estimated, κ from theory")):
        for h in (0, 1, 5):
            r = {"coefficients": cl, "h": h}
            for m, g, t, lab in specs:
                x = c[(c.coefs == cs) & (c.h == h) & (c.model == m) & (c.gamma == g) & (c.theta == t)].iloc[0]
                r[lab] = "%s [%s, %s]" % (f(x.pred, 1), f(x.pred_lo, 1), f(x.pred_hi, 1))
            rows.append(r)
    x = c.iloc[0]
    note = ("Observed: %s%% from 2 Apr 16:04 to 11 Apr 17:00 ET; %s%% summed over the 3-hour announcement "
            "windows; %s%% over 24-hour windows." % (f(x.obs_total_apr2_to_apr11), f(x.obs_windows_short), f(x.obs_windows_24h)))
    return md(pd.DataFrame(rows)) + "\n\n" + note


def t_split():
    """Escalation phase (Apr 2 - Apr 8) vs pause phase (Apr 9 - 11): predicted (Model A, h=0 and h=1) vs observed."""
    import run_counterfactual as RC
    RC.load()
    p = pd.read_csv(os.path.join(R, "cf_predictions.csv"), usecols=["label", "coefs", "h", "model", "gamma", "theta",
                                                                    "unit_id", "pred_e_bar", "obs_e_bar_short"])
    p = p[(p.label == "baseline") & (p.model == "A")]
    u = _units().set_index("unit_id")
    phases = (("2 Apr 16:04 – 8 Apr 17:00 (escalation)", "2025-04-02", "2025-04-08 17:00"),
              ("9 Apr – 11 Apr 17:00 (China 84–125%, pause)", "2025-04-08 17:00", "2025-04-11 17:00"))
    rows = []
    for lab, a, b in phases:
        ids = u[(u.time_et >= a) & (u.time_et < b)].index
        r = {"phase": lab}
        for cs, cl in (("unrestricted", "unrestricted"), ("theory kappa from lambda", "κ from theory")):
            for h in (0, 1):
                x = p[(p.coefs == cs) & (p.h == h) & p.unit_id.isin(ids)]
                r["pred. %s h=%d" % (cl, h)] = f(x.pred_e_bar.sum(), 1)
        x = p[(p.coefs == "unrestricted") & (p.h == 0) & p.unit_id.isin(ids)]
        r["obs. 3h windows"] = f(x.obs_e_bar_short.sum(), 2)
        t0 = "2025-04-02 16:04" if a == "2025-04-02" else a
        r["obs. whole period"] = f(RC.total_move(t0, b)[0], 2)
        rows.append(r)
    return md(pd.DataFrame(rows))


def t_stars():
    p_ = os.path.join(R, "cf_cumulative_star.csv")
    if not os.path.exists(p_):
        return "*(pending: run run_counterfactual.py)*"
    c = pd.read_csv(p_)
    rows = []
    for _, x in c.iterrows():
        rows.append({"coefficients": {"unrestricted": "unrestricted", "restricted": "theory-restricted",
                                      "theory kappa from lambda": "λ est., κ theory"}[x.coefs],
                     "h": int(x.h), "parameter": x.parameter, "target": x.target, "observed": f(x.observed),
                     "pred. at 0": f(x.pred_at_0, 1),
                     "value that fits": f(x.star) if np.isfinite(x.star) else "none in [0, 20]",
                     "replicates solvable": "%d%%" % round(100 * x.share_replicates_solvable),
                     "replicates 5–95%": ("%s – %s" % (f(x.jk_p05), f(x.jk_p95))) if np.isfinite(x.jk_p05) else "–"})
    return md(pd.DataFrame(rows))


def t_gamma_units():
    g = pd.read_csv(os.path.join(R, "cf_gamma_star.csv"))
    g = g[(g.window == "short") & (((g.h == 0) & (g.coefs == "unrestricted")) | ((g.h == 1) & (g.coefs == "theory kappa from lambda")))]
    g = g[g.unit_id.str.contains("U01|U09|U20|U21|U25|U28")]
    rows = []
    for _, x in g.iterrows():
        rows.append({"unit": x.unit_id.split("_", 1)[1], "coefficients": x.coefs, "h": int(x.h), "τ̄": f(x.tau_bar, 1),
                     "observed ē": f(x.obs_e_bar), "Model A ē": f(x.pred_A_e_bar), "κavg": f(x.kap_avg),
                     "γ*": f(x.gamma_star) if np.isfinite(x.gamma_star) else "none ≥ 0",
                     "replicates 5–95%": ("%s – %s" % (f(x.gamma_star_jk_p05), f(x.gamma_star_jk_p95)))
                     if x.share_replicates_solvable > 0.5 else "mostly unsolvable",
                     "implied China / EU (pp)": ("%s / %s" % (f(x.implied_CNY_pp, 1), f(x.implied_EUR_pp, 1)))
                     if np.isfinite(x.gamma_star) else "–"})
    return md(pd.DataFrame(rows))


def t_theta_units():
    t = pd.read_csv(os.path.join(R, "cf_theta_star.csv"))
    t = t[(t.window == "short") & (t.gamma == 0) & (t.variant == "C") & (t.h.isin([0, 1]))]
    t = t[t.unit_id.str.contains("U23|U26|U30|U02|U17")]
    t = t[((t.h == 0) & (t.coefs != "theory kappa from lambda")) | ((t.h == 1) & (t.coefs == "theory kappa from lambda"))]
    rows = []
    for _, x in t.iterrows():
        rows.append({"unit": x.unit_id.split("_", 1)[1], "coefficients": x.coefs, "h": int(x.h),
                     "s̄": f(x.s_bar), "observed ē": f(x.obs_e_bar), "Model A ē": f(x.pred_A_e_bar),
                     "κavg": f(x.kap_avg), "θ*": f(x.theta_star) if np.isfinite(x.theta_star) else "–",
                     "extra pp per partner": f(x.implied_extra_pp_per_partner, 1) if np.isfinite(x.implied_extra_pp_per_partner) else "–",
                     "θ ≥ 0 fits?": "yes" if x.rationalizable_theta_ge_0 else "no"})
    return md(pd.DataFrame(rows))


def t_narrative():
    n = pd.read_csv(os.path.join(F.INPUTS, "narrative_evidence.csv"))
    return "%d dated entries in `inputs/narrative_evidence.csv` (columns: %s)." % (len(n), ", ".join(n.columns))


def t_validation():
    v = open(os.path.join(R, "validation.md"), encoding="utf-8").read()
    return v.split("\n", 1)[1].replace("\n## ", "\n#### ")


TABLES = {"coefs": t_coefs, "implied": t_implied, "tests": t_tests, "robust": t_robust,
          "chronology": t_chronology, "chronology_post": lambda: t_chronology(True), "separability": t_separability,
          "retaliation": t_retaliation, "retal_summary": t_retal_summary, "cumulative": t_cumulative,
          "cumulative_trade": lambda: t_cumulative("trade weights"), "cumulative_cov": lambda: t_cumulative("coverage 0.7"),
          "cumulative_author": lambda: t_cumulative("author db coefs"),
          "split": t_split, "stars": t_stars, "gamma_units": t_gamma_units, "theta_units": t_theta_units,
          "narrative": t_narrative, "validation": t_validation}

FIGS = {1: "fig1_2018_paths.png", 2: "fig2_2018_implied.png", 3: "fig3_retaliation_episodes.png",
        4: "fig4_2025_chronology.png", 5: "fig5_models_april.png"}

CSS = """
@page { size: A4; margin: 15mm 13mm; }
body { font-family: Cambria, Georgia, serif; font-size: 10pt; line-height: 1.4; color: #1a1a1a; max-width: none; margin: 0; }
h1.title { font-size: 18pt; margin: 0 0 2pt 0; }
p.subtitle { font-size: 11pt; color: #444; margin: 0; }
p.date { color: #666; margin: 2pt 0 12pt 0; }
h2 { font-size: 13.5pt; border-bottom: 1px solid #bbb; padding-bottom: 2pt; margin-top: 18pt; break-after: avoid; }
h3 { font-size: 11pt; margin-top: 12pt; break-after: avoid; }
h4 { font-size: 10pt; margin-top: 10pt; break-after: avoid; }
code { font-family: Consolas, monospace; font-size: 8.6pt; background: #f3f3f3; padding: 0 2px; }
table { border-collapse: collapse; width: 100%; font-size: 7.6pt; margin: 6pt 0 10pt 0; }
tr { break-inside: avoid; }
th, td { border-bottom: 1px solid #ddd; padding: 2pt 3pt; text-align: left; vertical-align: top; }
thead th { border-bottom: 1.5px solid #555; background: #f5f5f5; }
figure { margin: 10pt 0 12pt 0; break-inside: avoid; }
figure img { width: 100%; }
figcaption { font-size: 8.6pt; color: #333; margin-top: 3pt; }
blockquote { margin: 8pt 0; padding: 4pt 10pt; border-left: 3px solid #1f5fbf; background: #f4f7fc; }
li { margin: 1.5pt 0; }
.pb { break-before: page; }
"""


def browser():
    # Chrome first: headless Edge on this machine exits without writing the PDF.
    import shutil
    for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"):
        if os.path.exists(p):
            return p
    for n in ("google-chrome", "chromium", "chrome", "msedge"):
        if shutil.which(n):
            return shutil.which(n)
    raise SystemExit("no Chrome/Edge found for --print-to-pdf")


def keys():
    s = pd.read_csv(os.path.join(R, "retaliation_summary.csv"))
    g = lambda ep, w, col: s[(s.episode == ep) & (s.window == w) & (s["sample"] == "all")][col].iloc[0]  # noqa: E731
    k = {"RET_MEAN_SHORT": f(g("2025", "short", "mean_e_bar"), 2, True), "RET_MED_SHORT": f(g("2025", "short", "median_e_bar"), 2, True),
         "RET_MEAN_H10": f(g("2025", "h10", "mean_e_bar"), 2, True), "RET_MEAN_1820": f(g("2018-20", "h10", "mean_e_bar"), 2, True),
         "RET_SLOPE_SHORT": "%s (s.e. %s)" % (f(g("2025", "short", "slope_e_bar_per_pp_sbar"), 3, True), f(g("2025", "short", "se_slope"), 3))}
    p = os.path.join(HERE, "report_stars_text.md")
    k["STARS_TEXT"] = open(p, encoding="utf-8").read().strip() if os.path.exists(p) else ""
    return k


def build_md():
    src = open(os.path.join(HERE, "report_template.md"), encoding="utf-8").read()
    for k_, v in keys().items():
        src = src.replace("{{%s}}" % k_, v)
    src = re.sub(r"\{\{TABLE:(\w+)\}\}", lambda m: TABLES[m.group(1)](), src)

    def fig(m):
        n, cap = int(m.group(1)), m.group(2)
        path = os.path.join(F.FIGURES, FIGS[n]).replace("\\", "/")
        return '<figure><img src="%s"><figcaption><b>Figure %d.</b> %s</figcaption></figure>' % (path, n, cap.strip())
    src = re.sub(r"\{\{FIG:(\d)\|(.*?)\}\}", fig, src, flags=re.S)
    open(OUT_MD, "w", encoding="utf-8").write(src)
    return src


def main():
    src = build_md()
    src = re.sub(r"^# .*\n", "", src, count=1)
    with tempfile.TemporaryDirectory() as tmp:
        mdp, css, html = (os.path.join(tmp, x) for x in ("r.md", "s.css", "r.html"))
        open(mdp, "w", encoding="utf-8").write(src)
        open(css, "w", encoding="utf-8").write(CSS)
        subprocess.run(["pandoc", mdp, "-f", "gfm", "-s", "--embed-resources", "-c", css, "-o", html,
                        "--resource-path", F.DATA,
                        "--metadata", "title=Multilateral tariff transmission and expected retaliation",
                        "--metadata", "subtitle=Follow-up to the tariff-shock report: 2018–20 evidence and the 2025 episode",
                        "--metadata", "date=" + datetime.date.today().isoformat()], check=True)
        subprocess.run([browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + os.path.join(tmp, "profile"), "--print-to-pdf=" + OUT_PDF,
                        "file:///" + html.replace("\\", "/")], check=True, timeout=180)
    if not os.path.exists(OUT_PDF):
        raise SystemExit("browser did not write " + OUT_PDF)
    print("wrote", OUT_PDF)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
