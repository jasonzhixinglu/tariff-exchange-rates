"""(ri_report.py) Render tariff_shock_RETALIATION_INTENSITY_REPORT.{md,pdf} from ri_report_template.md.

Narrative: ri_report_template.md. Tables: {{TABLE:name}} generated here from data/tariff_retint/results and
intermediate files. Figures: {{FIG:n|caption}}. Rendering as for the previous reports: pandoc (gfm -> HTML,
images embedded) -> headless Chrome --print-to-pdf (CSS and browser lookup reused from
code/tariff_followup/make_report.py, loaded by path).
"""
import datetime
import importlib.util
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd

import ri_common as R

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_MD = os.path.join(R.DATA, "tariff_shock_RETALIATION_INTENSITY_REPORT.md")
OUT_PDF = os.path.join(R.DATA, "tariff_shock_RETALIATION_INTENSITY_REPORT.pdf")
FIGS = {1: "fig1_gamma0.png", 2: "fig2_lambda_gamma.png", 3: "fig3_deltas.png", 4: "fig4_lambda_vs_gamma.png",
        5: "fig5_implied.png", 6: "fig6_gamma.png", 7: "fig7_slp.png", 8: "fig8_robustness.png"}
RNG = ["impact", "1-5", "6-10", "11-20", "21-40", "41-60"]


def _load_prev():
    p = os.path.join(R.ROOT, "code", "tariff_followup", "make_report.py")
    spec = importlib.util.spec_from_file_location("followup_make_report", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def f(x, d=2, sign=False):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    return ("%+.*f" if sign else "%.*f") % (d, x)


def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


def fp(p):
    return "<0.001" if p < 0.001 else "%.3f" % p


def cell(r, d=2):
    if r is None:
        return "–"
    return "%s%s (%s)" % (f(r["est"], d, True), stars(r["p"]), f(r["se"], d))


def md(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(str(r[c]) for c in cols) + " |")
    return "\n".join(out)


_C = {}


def res(name):
    if name not in _C:
        _C[name] = pd.read_csv(R.p_res(name))
    return _C[name]


def pth(model, src, side, stat, hz):
    p = res("paths.csv")
    x = p[(p.model == model) & (p.src == src) & (p.side == side) & (p.stat == stat) & (p.horizon == hz)]
    return x.iloc[0] if len(x) else None


def hl(h):
    return h if h == "impact" else "h " + h


# ----------------------------------------------------------------------------- tables
def _fallback_desc():
    """Product descriptions from the corrected database, for events without a published description."""
    b = pd.read_csv(os.path.join(R.ROOT, "data", "tariff_shocks", "corrected", "bilateral_tariff_shocks.csv"))
    b = b[b.side == "US"].drop_duplicates(["event_date", "action_id"])
    return b.groupby("event_date")["products"].apply(lambda x: "U.S.: " + " / ".join(str(v) for v in x)).to_dict()


def z(x, d):
    """Format without a negative zero."""
    v = round(float(x), d)
    return f(0.0 if v == 0 else v, d)


def t_events():
    e = res("gamma_events.csv")
    fb = _fallback_desc()
    e["description"] = [d if isinstance(d, str) and d.strip() and d != "nan" else fb.get(dt, "–") for d, dt in zip(e.description, e.date)]
    rows = []
    for _, r in e.iterrows():
        flags = []
        if r.unresolved:
            flags.append("unresolved part")
        if r.small_denominator:
            flags.append("small τ̄")
        if r.direction == "de-escalation":
            flags.append("de-escalation")
        if r.implementation:
            flags.append("implementation")
        if r.R_database == 1 and (r.gamma == 0):
            flags.append("database R=1, no matched action")
        rows.append({"U.S. announcement": r.date, "description": str(r.description)[:62] + ("…" if len(str(r.description)) > 62 else ""),
                     "targets (largest)": "%d (%s)" % (r.n_targets, r.top_target if isinstance(r.top_target, str) else "–"),
                     "τ̄ (pp)": f(r.tau_bar, 3), "matched retaliation": (str(r.matched_actions).replace(";", ", ") if isinstance(r.matched_actions, str) else "none"),
                     "retaliation dates": (str(r.matched_dates).replace(";", ", ") if isinstance(r.matched_dates, str) else "–"),
                     "s̄ matched (pp)": z(r.s_bar_matched, 3), "γ": z(r.gamma, 2) if not np.isnan(r.gamma) else "undef.",
                     "γ (value)": z(r.gamma_value, 2) if not np.isnan(r.gamma_value) else "–", "flags": "; ".join(flags)})
    return md(pd.DataFrame(rows))


def t_dist():
    d = res("gamma_distribution.csv")
    rows = [{"weighting": r.weighting, "events": r.n_events, "share γ = 0": f(r.share_zero, 2), "mean": f(r["mean"], 2),
             "p75": f(r.p75, 2), "p90": f(r.p90, 2), "max": f(r["max"], 2)} for _, r in d.iterrows()]
    c = res("gamma_categories.csv")
    cats = ", ".join("%s: %d" % (r.gamma_cat, r.n_events) for _, r in c.iterrows() if r.n_events)
    return md(pd.DataFrame(rows)) + "\n\nCounts by category (36 events with defined γ): " + cats + "."


def t_diag():
    d = res("diagnostics.csv").set_index("diagnostic")["value"]
    rows = [
        ("Share of Σ(γτ̄)² not explained by τ̄ (projection without constant, U.S. event days)", f(d["share of var(g taubar) not explained by taubar (no constant)"], 2)),
        ("Share of Σ(γτ̃)² not explained by τ̃ (pooled, U.S. event days)", f(d["share of var(g tau~) not explained by tau~ (no constant)"], 2)),
        ("corr(γ, τ̄) across events", f(d["corr(gamma, taubar) across events"], 2)),
        ("corr(γ, |τ̄|); Spearman", "%s; %s" % (f(d["corr(gamma, |taubar|) across events"], 2), f(d["spearman(gamma, |taubar|)"], 2))),
        ("Share of Σ(γτ̄)² from the 3 largest events", f(d["share of sum (g taubar)^2 from top 3 events"], 2)),
        ("Share of Σ(γτ̄)² from events with γ > 3 (China 2018 rounds)", f(d["share of sum (g taubar)^2 from gamma > 3 events"], 2)),
    ]
    ie = res("intervening_events.csv")
    for _, r in ie.iterrows():
        rows.append(("Share of U.S. events followed by another U.S. event within %d days (mean number)" % r.h,
                     "%s (%s)" % (f(r.share_with_later_US_event, 2), f(r.mean_later_events, 1))))
    return md(pd.DataFrame(rows, columns=["diagnostic", "value"]))


def t_gamma0():
    rows = []
    t = res("tests_41.csv")
    for hz in RNG:
        d = {"horizon": hl(hz)}
        for m, src, lab in (("M1", "sep", "M1"), ("M3", "sep", "M3"), ("M3", "adjusted", "M3 adj.")):
            d["λavg, %s" % lab] = cell(pth(m, src, "avg", "lam", hz))
            d["λrel, %s" % lab] = cell(pth(m, src, "rel", "lam", hz), 3)
        x = t[(t.model == "M3") & (t.src == "sep") & (t.horizon == hz)].set_index("test")
        d["p: λavg = λrel"] = fp(x.loc["lam_avg = lam_rel", "p"])
        d["p: λrel > λavg"] = fp(x.loc["lam_rel > lam_avg", "p"])
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_inter():
    rows = []
    ex = res("extra_models.csv")
    for hz in RNG:
        d = {"horizon": hl(hz)}
        d["δavg M3"] = cell(pth("M3", "sep", "avg", "del", hz))
        d["δrel M3"] = cell(pth("M3", "sep", "rel", "del", hz), 3)
        d["δavg M2 (database R)"] = cell(pth("M2", "sep", "avg", "del", hz))
        d["δrel M2"] = cell(pth("M2", "sep", "rel", "del", hz), 3)
        d["δavg M2g (1[γ>0])"] = cell(pth("M2g", "sep", "avg", "del", hz))
        x = ex[(ex.model == "M3c") & (ex.horizon == hz)].set_index("coef")
        d["δavg M3c (+ γ main effect)"] = cell(x.loc["del_avg"])
        d["γ main effect"] = cell(x.loc["c_g"])
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_nested():
    ex = res("extra_models.csv")
    rows = []
    for hz in RNG:
        x = ex[(ex.model == "M3b") & (ex.horizon == hz)].set_index("coef")
        rows.append({"horizon": hl(hz), "binary × τ̄": cell(x.loc["bin_avg"]), "γ × τ̄": cell(x.loc["del_avg"]),
                     "binary × τ̃": cell(x.loc["bin_rel"], 3), "γ × τ̃": cell(x.loc["del_rel"], 3)})
    return md(pd.DataFrame(rows))


def t_lamg():
    rows = []
    for hz in RNG:
        d = {"horizon": hl(hz)}
        for side in ("avg", "rel"):
            for g, st in ((0, "lam"), (0.5, "lam(g=0.5)"), (1, "lam(g=1)"), (3.2, "lam(g=3.2)")):
                d["λ%s(%g)" % (side, g)] = cell(pth("M3", "sep", side, st, hz), 2 if side == "avg" else 3)
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_t42():
    t = res("tests_42.csv")
    t = t[t.src == "sep"]
    rows = []
    for hz in RNG:
        x = t[t.horizon == hz].set_index("test")
        sm = x.loc["delta_rel small (|.|<0.10)"]
        rows.append({"horizon": hl(hz),
                     "δavg (p, H1: δavg<0)": "%s (%s)" % (f(x.loc["delta_avg < 0", "est"], 2, True), fp(x.loc["delta_avg < 0", "p"])),
                     "δrel [90% CI]": "%s [%s, %s]" % (f(sm.est, 3, True), f(sm.lo90, 2, True), f(sm.hi90, 2, True)),
                     "δrel verdict (band ±0.10)": sm.verdict,
                     "λrel(0.5) (p, >0)": "%s (%s)" % (f(x.loc["lam_rel(g=0.5) > 0", "est"], 3, True), fp(x.loc["lam_rel(g=0.5) > 0", "p"])),
                     "λrel(1) (p, >0)": "%s (%s)" % (f(x.loc["lam_rel(g=1) > 0", "est"], 3, True), fp(x.loc["lam_rel(g=1) > 0", "p"]))})
    return md(pd.DataFrame(rows))


def t_t43():
    t = res("tests_43.csv")
    rows = []
    for hz in RNG:
        d = {"horizon": hl(hz)}
        x = t[(t.src == "joint") & (t.n1 == 14) & (t.horizon == hz)].iloc[0]
        d["δavg: est vs theory"] = "%s vs %s" % (f(x.del_avg, 2, True), f(x.del_avg_theory, 2, True))
        d["δrel: est vs theory"] = "%s vs %s" % (f(x.del_rel, 3, True), f(x.del_rel_theory, 3, True))
        for n1 in (14, 7, 4, 30):
            y = t[(t.src == "joint") & (t.n1 == n1) & (t.horizon == hz)].iloc[0]
            d["F (p), N−1=%d" % n1] = "%s (%s)" % (f(y.F, 2), fp(y.p))
        y = t[(t.src == "adjusted") & (t.horizon == hz)].iloc[0]
        d["F (p), adjusted"] = "%s (%s)" % (f(y.F, 2), fp(y.p))
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_m4():
    rows = []
    for hz in RNG:
        rows.append({"horizon": hl(hz), "λavg M3 (joint)": cell(pth("M3", "joint", "avg", "lam", hz)),
                     "λavg M4": cell(pth("M4", "joint", "avg", "lam", hz)),
                     "λrel M3 (joint)": cell(pth("M3", "joint", "rel", "lam", hz), 3),
                     "λrel M4": cell(pth("M4", "joint", "rel", "lam", hz), 3),
                     "implied δavg M4": f(pth("M4", "joint", "avg", "del", hz)["est"], 2, True),
                     "implied δrel M4": f(pth("M4", "joint", "rel", "del", hz)["est"], 3, True)})
    return md(pd.DataFrame(rows))


def t_fit():
    fc = res("fit_compare.csv").set_index("horizon")
    rows = []
    for hz in RNG:
        x = fc.loc[hz]
        rows.append({"horizon": hl(hz), "CV M1": f(x.cv_ratio_M1_vs_M3, 3), "CV M2": f(x.cv_ratio_M2_vs_M3, 3),
                     "CV M2g": f(x.cv_ratio_M2g_vs_M3, 3), "CV M3b": f(x.cv_ratio_M3b_vs_M3, 3), "CV M3c": f(x.cv_ratio_M3c_vs_M3, 3),
                     "CV M4": f(x.cv_ratio_M4_vs_M3, 3), "CV M4 (N−1=7)": f(x.cv_ratio_M4n7_vs_M3, 3),
                     "in-sample RSS M4/M3": f(x.rss_M4 / x.rss_M3, 4), "RSS M1/M3": f(x.rss_M1 / x.rss_M3, 4)})
    return md(pd.DataFrame(rows))


def t_implied():
    im = res("implied_single_partner.csv")
    rows = []
    for (m, w, lab) in (("M1", "equal", "M1, equal weights"), ("M3", "equal", "M3, equal weights"), ("M4", "equal", "M4 (theory-restricted)"),
                        ("M3 adjusted", "equal", "M3, financially adjusted")):
        for g in ((0.0,) if m == "M1" else (0.0, 0.5, 1.0)):
            d = {"model": lab, "γ": f(g, 1)}
            for hz in ("1-5", "6-10", "11-20", "41-60"):
                for resp, k in (("target", "a"), ("bystander", "b"), ("effective", "n")):
                    x = im[(im.model == m) & (im.weights == w) & (im.gamma == g) & (im.horizon == hz) & (im.response == resp)]
                    if hz in ("6-10", "41-60") or resp == "target":
                        d["%s×10, h %s" % (k, hz)] = cell(x.iloc[0]) if len(x) else "–"
            rows.append(d)
    return md(pd.DataFrame(rows))


def t_weights():
    im = res("implied_single_partner.csv")
    rows = []
    for w in sorted(im.weights.unique(), key=lambda s: (s != "equal", s)):
        for m in ("M1", "M3"):
            for g in ((0.0,) if m == "M1" else (0.0, 1.0)):
                d = {"panel / weights": w, "model": m, "γ": f(g, 1)}
                for hz in ("1-5", "6-10", "11-20"):
                    for resp, k in (("target", "target"), ("bystander", "bystander"), ("effective", "effective")):
                        x = im[(im.model == m) & (im.weights == w) & (im.gamma == g) & (im.horizon == hz) & (im.response == resp)]
                        if hz == "6-10" or resp == "target":
                            d["%s, h %s" % (k, hz)] = cell(x.iloc[0]) if len(x) else "–"
                rows.append(d)
    return md(pd.DataFrame(rows))


ROBLAB = {"main": "baseline (narrative, closest preceding)", "noforeign": "drop foreign-only announcement days",
          "narr_early": "narrative, earliest U.S. event", "narr_weak": "narrative incl. weak links", "panel": "database link rule",
          "value": "γ as revenue (value) ratio", "mx": "+ Mexico 2018 retaliation", "news": "news only (no implementations)",
          "nolarge": "drop γ > 3 and small-τ̄ events", "single": "single-target U.S. events only", "escal": "escalations only",
          "trade": "trade weights", "major7": "7 major currencies", "future": "+ later U.S. tariffs over (t, t+h]",
          "adj": "financially adjusted outcome"}


def t_rob():
    rb = res("robustness.csv")
    rows = []
    for s, lab in ROBLAB.items():
        d = {"variant": lab}
        for coef, hz in (("lam_avg", "6-10"), ("lam_rel", "6-10"), ("del_avg", "1-5"), ("del_avg", "6-10"), ("del_avg", "11-20"),
                         ("del_rel", "6-10"), ("del_rel", "11-20")):
            x = rb[(rb.set == s) & (rb.model == "M3") & (rb.coef == coef) & (rb.horizon == hz)]
            nm = {"lam_avg": "λavg", "lam_rel": "λrel", "del_avg": "δavg", "del_rel": "δrel"}[coef]
            d["%s h %s" % (nm, hz)] = cell(x.iloc[0], 2 if coef.endswith("avg") else 3) if len(x) else "–"
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_infl():
    inf = pd.read_csv(R.p_res("influence_M3.csv"), header=[0, 1], index_col=0)
    ev = res("gamma_events.csv").set_index("date")
    rows = []
    for c in (("6-10", "del_avg"), ("11-20", "del_avg"), ("6-10", "lam_avg"), ("6-10", "lam_rel"), ("6-10", "del_rel")):
        s = inf[c]
        for d_ in s.abs().sort_values(ascending=False).index[:4]:
            g = ev.loc[d_, "gamma"] if d_ in ev.index else np.nan
            rows.append({"statistic": "%s, h %s" % (c[1].replace("lam_", "λ").replace("del_", "δ"), c[0]), "event": d_,
                         "influence (full − without event)": f(s[d_], 3, True), "γ of event": f(g, 2) if d_ in ev.index else "foreign day",
                         "τ̄": f(ev.loc[d_, "tau_bar"], 2) if d_ in ev.index else "–"})
    return md(pd.DataFrame(rows))


def t_supt():
    s = res("supt.csv")
    return md(pd.DataFrame([{"path (h = 0..60)": r.path, "sup-t 90% critical value": f(r.crit90, 2), "max |t|": f(r.max_abs_t, 2),
                             "zero path rejected at 10%": "yes" if r.reject_zero_path_10pct else "no",
                             "horizons outside the band": r.horizons_outside if isinstance(r.horizons_outside, str) else "–"} for _, r in s.iterrows()]))


def t_infer():
    p = res("paths.csv")
    dk = pd.read_csv(R.p_res("dk_main.csv"))
    rows = []
    for h in (0, 5, 10, 20, 40, 60):
        d = {"h": h}
        for side, coef in (("avg", "lam"), ("avg", "del"), ("rel", "lam"), ("rel", "del")):
            nm = "%s%s" % ("λ" if coef == "lam" else "δ", side)
            e = pth("M3", "sep", side, coef, "h%d" % h)
            mth = pth("M3", "sep, month-block jackknife", side, coef, "h%d" % h)
            x = dk[(dk.model == "M3") & (dk.kind == side) & (dk.h == h)].iloc[0]
            d["%s: event / month / DK" % nm] = "%s / %s / %s" % (f(e.se, 3), f(mth.se, 3), f(x["se_dk_%s_%s" % (coef, side)], 3))
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_slp():
    e = res("slp_edf.csv")
    rows = []
    for (o, ax, kind), g in e.groupby(["outcome", "axis", "kind"], sort=False):
        d = {"outcome": {"orig": "original", "adj": "adjusted"}[o], "penalty axis": {"log": "log(1+h) (baseline)", "h": "h (check)"}[ax],
             "regression": kind}
        for pen in ("cv", "x0.1", "x10"):
            x = g[g.pen == pen]
            d["edf λ / δ, %s" % ("CV" if pen == "cv" else pen)] = "%s / %s" % (f(x.edf.iloc[0], 1), f(x.edf.iloc[1], 1))
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_slpsum():
    import ri_figures as FG
    rows = []
    for side in ("avg", "rel"):
        for coef in ("lam", "del"):
            lp = {hz: pth("M3", "original (common sample)", side, coef, hz) for hz in ("6-10", "11-20", "41-60")}
            s = FG.slp_path("orig", side, coef)
            d = {"coefficient": ("λ" if coef == "lam" else "δ") + side}
            for hz in ("6-10", "11-20", "41-60"):
                hs = R.RANGES[hz]
                x = s[s.h.isin(hs)]
                d["LP h %s" % hz] = cell(lp[hz], 3)
                d["SLP h %s (mean of h, se at mid h)" % hz] = "%s (%s)" % (f(x.est.mean(), 3, True), f(x.se.iloc[len(x) // 2], 3))
            rows.append(d)
    return md(pd.DataFrame(rows))


def t_decomp():
    rows = []
    for hz in ("1-5", "6-10", "11-20", "41-60"):
        for side, coef in (("avg", "lam"), ("avg", "del"), ("rel", "lam"), ("rel", "del")):
            o = pth("M3", "original (common sample)", side, coef, hz)
            a = pth("M3", "adjusted", side, coef, hz)
            fi = pth("M3", "financial component", side, coef, hz)
            rows.append({"horizon": hl(hz), "coefficient": ("λ" if coef == "lam" else "δ") + side, "original": cell(o, 3),
                         "adjusted": cell(a, 3), "financial component": cell(fi, 3),
                         "check: orig − adj − fin": "%.1e" % (o.est - a.est - fi.est)})
    return md(pd.DataFrame(rows))


def t_paths():
    rows = []
    for h in R.SHOW:
        hz = "h%d" % h
        rows.append({"h": h, "λavg": cell(pth("M3", "sep", "avg", "lam", hz)), "δavg": cell(pth("M3", "sep", "avg", "del", hz)),
                     "λrel": cell(pth("M3", "sep", "rel", "lam", hz), 3), "δrel": cell(pth("M3", "sep", "rel", "del", hz), 3),
                     "λavg adj.": cell(pth("M3", "adjusted", "avg", "lam", hz)), "δavg adj.": cell(pth("M3", "adjusted", "avg", "del", hz)),
                     "λrel adj.": cell(pth("M3", "adjusted", "rel", "lam", hz), 3), "δrel adj.": cell(pth("M3", "adjusted", "rel", "del", hz), 3)})
    return md(pd.DataFrame(rows))


def t_prop():
    p = res("gamma_proportionality.csv")
    e = res("gamma_events.csv").set_index("date")
    multi = e[(e.n_targets > 1) & (e.gamma > 0)].index
    rows = []
    for d_ in multi:
        x = p[(p.date == d_) & (p.tau.abs() > 1e-9)]
        resp = x[x.s_matched.abs() > 0]
        rows.append({"U.S. event": d_, "targets": len(x), "retaliating": ", ".join(resp.ccy),
                     "s/τ of retaliators": ", ".join("%s %s" % (c, f(v, 2)) for c, v in zip(resp.ccy, resp.ratio)),
                     "event γ (s̄/τ̄)": f(e.loc[d_, "gamma"], 2)})
    return md(pd.DataFrame(rows))


TABLES = {k[2:]: v for k, v in globals().items() if k.startswith("t_") and callable(v)}


def build_md():
    src = open(os.path.join(HERE, "ri_report_template.md"), encoding="utf-8").read()
    src = re.sub(r"\{\{TABLE:(\w+)\}\}", lambda m: TABLES[m.group(1)](), src)

    def fig(m):
        n, cap = int(m.group(1)), m.group(2)
        path = os.path.join(R.FIGURES, FIGS[n]).replace("\\", "/")
        return '<figure><img src="%s"><figcaption><b>Figure %d.</b> %s</figcaption></figure>' % (path, n, cap.strip())
    src = re.sub(r"\{\{FIG:(\d)\|(.*?)\}\}", fig, src, flags=re.S)
    open(OUT_MD, "w", encoding="utf-8").write(src)
    return src


def main():
    prev = _load_prev()
    src = build_md()
    src = re.sub(r"^# .*\n", "", src, count=1)
    css = prev.CSS + "\ntable{font-size:7.6pt} td,th{padding:2px 4px}\n"
    with tempfile.TemporaryDirectory() as tmp:
        mdp, cssp, html = (os.path.join(tmp, x) for x in ("r.md", "s.css", "r.html"))
        open(mdp, "w", encoding="utf-8").write(src)
        open(cssp, "w", encoding="utf-8").write(css)
        subprocess.run(["pandoc", mdp, "-f", "gfm", "-s", "--embed-resources", "-c", cssp, "-o", html, "--resource-path", R.DATA,
                        "--metadata", "title=Tariff transmission conditional on retaliation intensity, 2018–20",
                        "--metadata", "subtitle=Third follow-up to the tariff-shock report",
                        "--metadata", "date=" + datetime.date.today().isoformat()], check=True)
        subprocess.run([prev.browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + os.path.join(tmp, "profile"), "--print-to-pdf=" + OUT_PDF,
                        "file:///" + html.replace("\\", "/")], check=True, timeout=180)
    if not os.path.exists(OUT_PDF):
        raise SystemExit("browser did not write " + OUT_PDF)
    print("wrote", OUT_PDF)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
