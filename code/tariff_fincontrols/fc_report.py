"""(fc_report.py) Render tariff_shock_FINANCIAL_CONTROLS_REPORT.{md,pdf} from report_template.md and the result files.

The narrative is in report_template.md; every table is generated here from data/tariff_fincontrols/results
({{TABLE:name}}), figures replace {{FIG:n|caption}}. Rendering: pandoc (gfm -> HTML, images embedded)
-> headless Chrome --print-to-pdf (as for the two previous reports).
"""
import datetime
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd

import fc_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_MD = os.path.join(C.DATA, "tariff_shock_FINANCIAL_CONTROLS_REPORT.md")
OUT_PDF = os.path.join(C.DATA, "tariff_shock_FINANCIAL_CONTROLS_REPORT.pdf")

def _load_prev():
    """The previous report's renderer (CSS, browser lookup), loaded by path: it has the same module name."""
    import importlib.util
    p = os.path.join(C.ROOT, "code", "tariff_followup", "make_report.py")
    spec = importlib.util.spec_from_file_location("followup_make_report", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


PREV = _load_prev()

FIGS = {1: "fig1_irfs.png", 2: "fig2_finresp.png", 3: "fig3_decomp.png", 4: "fig4_slp.png", 5: "fig5_implied.png",
        6: "fig6_subsequent.png"}
MAINSPECS = [("A", "A existing baseline"), ("B5", "B5 predetermined: yields, VIX, equities"),
             ("C3", "C3 contemporaneous yields"), ("C4", "C4 contemporaneous VIX, equities"),
             ("C5", "C5 contemporaneous all"), ("C6", "C6 C5 + heterogeneous exposures"), ("D", "D financially adjusted")]


def f(x, d=2, sign=False):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    return ("%+.*f" if sign else "%.*f") % (d, x)


def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


def fp(p):
    return "<0.001" if p < 0.001 else "%.3f" % p


_ST = {}


def S():
    if "st" not in _ST:
        _ST["st"] = pd.read_csv(C.p_res("stats_all.csv"))
        _ST["te"] = pd.read_csv(C.p_res("tests_all.csv"))
    return _ST["st"], _ST["te"]


def g(spec, stat, h, sk="Q"):
    st, _ = S()
    x = st[(st.spec == spec) & (st.sk == sk) & (st.stat == stat) & (st.h == h)]
    return x.iloc[0] if len(x) else None


def gt(spec, test, h=-1, sk="Q"):
    _, te = S()
    x = te[(te.spec == spec) & (te.sk == sk) & (te.test == test) & (te.h == h)]
    return x.iloc[0] if len(x) else None


def cell(r, d=2, se=True):
    if r is None:
        return "–"
    s = f(r["est"], d, True) + stars(r["p"])
    return s + (" (%s)" % f(r["se"], d) if se else "")


def md(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(PREV.esc(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(PREV.esc(r[c]) for c in cols) + " |")
    return "\n".join(out)


# ----------------------------------------------------------------------------- tables
def t_summary():
    rows = []
    for s, lab in MAINSPECS:
        rows.append({"specification": lab,
                     "λavg h0": cell(g(s, "lam_avg", 0)),
                     "λavg mean h0-10": cell(g(s, "lam_avg mean h0-10", -1)),
                     "λavg mean h5-10": cell(g(s, "lam_avg mean h5-10", -2)),
                     "λrel mean h0-10": cell(g(s, "lam_rel mean h0-10", -1), 3),
                     "κavg mean h0-10": cell(g(s, "kap_avg mean h0-10", -1)),
                     "κrel mean h0-10": cell(g(s, "kap_rel mean h0-10", -1), 3)})
    return md(pd.DataFrame(rows))


def t_tests():
    rows = []
    for s, lab in MAINSPECS:
        def p1(stat, h):
            r = g(s, stat, h)
            return fp(r["p"]) if r is not None else "–"

        def pt(test, h=-1):
            r = gt(s, test, h)
            return fp(r["p"]) if r is not None else "–"
        rows.append({"specification": lab.split(" ")[0],
                     "λavg>0, h5-10": p1("lam_avg>0 mean h5-10", -2),
                     "λavg path=0, sup-t": pt("sup-t: lam_avg(h)=0 all h"),
                     "λrel path=0, sup-t": pt("sup-t: lam_rel(h)=0 all h"),
                     "κavg path=0, sup-t": pt("sup-t: kap_avg(h)=0 all h"),
                     "λrel>0, h5-10": p1("lam_rel>0 mean h5-10", -2),
                     "λavg=λrel, mean": p1("lam_avg-lam_rel mean h0-10", -1),
                     "λavg=λrel path, sup-t": pt("sup-t: lam_avg(h)=lam_rel(h) all h"),
                     "λrel>λavg, h5-10": p1("lam_rel-lam_avg>0 mean h5-10", -2),
                     "κavg<0, mean": p1("kap_avg<0 mean h0-10", -1),
                     "δavg(0)<0 (binary)": (fp(g(s, "del_avg<0", 0, "B")["p"]) if g(s, "del_avg<0", 0, "B") is not None else "–"),
                     "restrictions, mean (2)": pt("retaliation restrictions, mean h0-10 (2)"),
                     "restrictions, h0 (2)": pt("retaliation restrictions (2)", 0),
                     "bystander path=0, sup-t": pt("sup-t: bystander(h)=0 all h"),
                     "bystander<0, h5-10": p1("bystander<0 mean h5-10", -2)})
    return md(pd.DataFrame(rows))


def t_pathwald():
    rows = []
    for s, lab in MAINSPECS:
        d = {"specification": lab.split(" ")[0]}
        for test in ("lam_avg(h)=0 all h", "lam_rel(h)=0 all h", "kap_avg(h)=0 all h", "lam_avg(h)=lam_rel(h) all h",
                     "bystander(h)=0 all h", "retaliation restrictions, all h (22)"):
            w, t = gt(s, test), gt(s, "sup-t: " + test)
            d[test] = "Wald p %s; sup-t p %s" % (fp(w["p"]) if w is not None else "–", fp(t["p"]) if t is not None else "–")
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_controls():
    a = pd.read_csv(C.p_res("audit_controls.csv"))
    return md(a.rename(columns={"definition_timing": "definition and timing"}))


def t_reproduction():
    a = pd.read_csv(C.p_res("audit_reproduction.csv"))
    a["max_abs_diff_full"] = a["max_abs_diff_full"].map(lambda x: "%.0e" % x)
    a["max_abs_diff_replicates"] = a["max_abs_diff_replicates"].map(lambda x: "%.0e" % x)
    return md(a.rename(columns={"n_coef_series": "coefficient series", "max_abs_diff_full": "max diff, full sample",
                                "max_abs_diff_replicates": "max diff, 49 replicates"}))


def t_coverage():
    c = pd.read_csv(C.p_res("fin_coverage.csv"))
    c = c[c.series.str.match(r"^(us|vix|spx$|y2_|y10_)")]
    return md(c.rename(columns={"n_obs_2017_06_2021_03": "obs 2017-06..2021-03", "n_ffilled_2017_06_2021_03": "carried forward",
                                "n_missing_after_ffill_2017_06_2021_03": "missing"}))


def t_timing():
    return md(pd.read_csv(C.p_res("fin_timing.csv")).rename(columns={"offset_vs_noon_ET_hours": "close minus noon ET (h)"}))


def t_finresp():
    fr = pd.read_csv(C.p_res("finresp_stats.csv"))
    rows = []
    names = {"us2": "U.S. 2y yield (bp)", "us10": "U.S. 10y yield (bp)", "dbar2": "2y differential, U.S. − partner avg. (bp)",
             "dbar10": "10y differential (bp)", "vix": "VIX (points)", "spx": "S&P 500 (%)"}
    for v, lab in names.items():
        d = {"variable": lab}
        for coef, cl in (("lam_avg", "per 1pp τ̄"), ("kap_avg", "per 1pp s̄")):
            for h, hl in ((0, "h0"), (5, "h5"), (-1, "mean h0-10")):
                c = coef if h >= 0 else coef + " mean h0-10"
                x = fr[(fr.block == "common") & (fr["var"] == v) & (fr.sk == "Q") & (fr.coef == c) & (fr.h == h)]
                d["%s %s" % (cl, hl)] = cell(x.iloc[0], 1, False) if len(x) else "–"
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_finresp_binary():
    fr = pd.read_csv(C.p_res("finresp_stats.csv"))
    rows = []
    for v, lab in (("us2", "U.S. 2y (bp)"), ("us10", "U.S. 10y (bp)"), ("dbar2", "2y differential (bp)"), ("vix", "VIX"), ("spx", "S&P 500 (%)")):
        d = {"variable": lab}
        for coef in ("lam_avg", "del_avg"):
            for h in (0, -1):
                c = coef if h >= 0 else coef + " mean h0-10"
                x = fr[(fr.block == "common") & (fr["var"] == v) & (fr.sk == "B") & (fr.coef == c) & (fr.h == h)]
                d["%s %s" % ({"lam_avg": "τ̄ (R=0)", "del_avg": "R·τ̄"}[coef], "h0" if h == 0 else "mean h0-10")] = \
                    cell(x.iloc[0], 1, False) if len(x) else "–"
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_relyields():
    fr = pd.read_csv(C.p_res("finresp_stats.csv"))
    x = fr[(fr.block != "common") & fr.h.isin([0, 5, 10, -1])]
    rows = []
    for _, r in x.iterrows():
        rows.append({"differential": r["var"].replace("drel", "") + "y", "coefficient": r["coef"], "h": int(r["h"]) if r["h"] >= 0 else "mean",
                     "estimate (bp)": cell(r, 1)})
    return md(pd.DataFrame(rows))


def t_precision():
    nb = pd.read_csv(C.p_res("noise_by_h.csv"))
    rows = []
    for s, lab in MAINSPECS:
        x = nb[(nb.spec == s)]
        if not len(x):
            continue
        a = x[x.coef == "lam_avg"]
        r_ = x[x.coef == "lam_rel"]
        k = x[x.coef == "kap_avg"]
        rows.append({"specification": lab.split(" ")[0], "resid. s.d. NEER, mean h": f(a.rsd.mean(), 3),
                     "R² NEER, mean h": f(a.r2.mean(), 2), "jk s.e. λavg, mean h": f(a.se_jk.mean(), 3),
                     "DK s.e. λavg, mean h": f(a.se_dk.mean(), 3), "CI width λavg vs A": f(a.ci90_width_ratio_vs_A.mean(), 2),
                     "CI width κavg vs A": f(k.ci90_width_ratio_vs_A.mean(), 2),
                     "jk s.e. λrel, mean h": f(r_.se_jk.mean(), 3), "CI width λrel vs A": f(r_.ci90_width_ratio_vs_A.mean(), 2)})
    return md(pd.DataFrame(rows))


def t_sehorizon():
    st, _ = S()
    rows = []
    for stat in ("lam_avg", "kap_avg", "lam_rel"):
        for s in ("A", "C5", "D"):
            d = {"coefficient": stat, "spec": s}
            for h in (0, 1, 2, 3, 5, 7, 10):
                r = g(s, stat, h)
                d["h%d" % h] = f(r["se"], 3) if r is not None else "–"
            rows.append(d)
    return md(pd.DataFrame(rows))


def t_dfit():
    d = pd.read_csv(C.p_res("D_fit.csv"))
    rows = []
    for smp, x in d.groupby("sample", sort=False):
        cur = x[~x.series.isin(["NEER (avg)", "relative (pooled)"])]
        rows.append({"sample": smp, "days": int(x.n.iloc[0]), "NEER R²": f(x[x.series == "NEER (avg)"].r2.iloc[0], 2),
                     "relative R²": f(x[x.series == "relative (pooled)"].r2.iloc[0], 2),
                     "bilateral R², median": f(cur.r2.median(), 2), "bilateral R², min": f(cur.r2.min(), 2),
                     "bilateral R², max": f(cur.r2.max(), 2)})
    t = pd.DataFrame(rows)
    loyo = t[t["sample"].str.contains("leave-one-year")]
    other = t[~t["sample"].str.contains("leave-one-year")]
    summ = pd.DataFrame([{"sample": "D: leave-one-year-out, average over 2014-21 test years", "days": int(loyo.days.sum()),
                          "NEER R²": f(loyo["NEER R²"].astype(float).mean(), 2), "relative R²": f(loyo["relative R²"].astype(float).mean(), 2),
                          "bilateral R², median": f(loyo["bilateral R², median"].astype(float).mean(), 2), "bilateral R², min": "",
                          "bilateral R², max": ""}])
    return md(pd.concat([other, summ, loyo]))


def t_dvariants():
    rows = []
    lab = {"D": "baseline: 2014-21, excl. [g-1, g+10], lags 0-1", "D_pre": "pre-sample only, 2014-17", "D_x0": "exclude event days only",
           "D_x2": "exclude [g-1, g+2]", "D_ex2020": "also exclude Feb 15 - Jun 30 2020", "D_lag0": "same-day changes only (no lag)"}
    for s, l in lab.items():
        rows.append({"variant": l, "λavg mean h0-10": cell(g(s, "lam_avg mean h0-10", -1)),
                     "λavg mean h5-10": cell(g(s, "lam_avg mean h5-10", -2)), "κavg mean h0-10": cell(g(s, "kap_avg mean h0-10", -1)),
                     "λrel mean h0-10": cell(g(s, "lam_rel mean h0-10", -1), 3)})
    return md(pd.DataFrame(rows))


def t_sequential():
    rows = []
    for s in ("A", "B1", "B2", "B3", "B4", "B5", "C1", "C2", "C3", "C4", "C5", "C6", "C5t", "D"):
        import lp_fc as L
        rows.append({"spec": L.LABEL.get(s, s), "λavg h0": cell(g(s, "lam_avg", 0)), "λavg mean h5-10": cell(g(s, "lam_avg mean h5-10", -2)),
                     "κavg mean h0-10": cell(g(s, "kap_avg mean h0-10", -1)), "λrel mean h0-10": cell(g(s, "lam_rel mean h0-10", -1), 3),
                     "κrel mean h0-10": cell(g(s, "kap_rel mean h0-10", -1), 3),
                     "δavg h0 (binary)": cell(g(s, "del_avg", 0, "B")), "λavg(R=0) h0 (binary)": cell(g(s, "lam_avg", 0, "B"))})
    return md(pd.DataFrame(rows))


def t_binary():
    rows = []
    for s, lab in MAINSPECS:
        d = {"specification": lab.split(" ")[0]}
        for stat, nm in (("lam_avg", "λavg(R=0)"), ("del_avg", "δavg"), ("lam_avg(R=1)", "λavg(R=1)"), ("lam_rel", "λrel(R=0)"), ("del_rel", "δrel")):
            d[nm + " h0"] = cell(g(s, stat, 0, "B"))
            d[nm + " mean h0-10"] = cell(g(s, stat + " mean h0-10", -1, "B"))
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_implied():
    rows = []
    for s, lab in [("A", "A"), ("C5", "C5"), ("D", "D"), ("SLP_orig_r3", "smooth LP, original"), ("SLP_adj_r3", "smooth LP, adjusted")]:
        for nm, l in (("target", "vs target"), ("bystander", "vs bystander"), ("neer", "effective")):
            d = {"spec": lab, "response": l}
            for h in (0, 1, 5, 10):
                d["h%d" % h] = cell(g(s, "tariff10_" + nm, h))
            d["mean h5-10"] = cell(g(s, "tariff10_%s mean h5-10" % nm, -2))
            rows.append(d)
    return md(pd.DataFrame(rows))


def t_retal_implied():
    rows = []
    for s in ("A", "C4", "C5", "D"):
        for nm, l in (("retaliator", "vs retaliator"), ("bystander", "vs bystander"), ("neer", "effective")):
            d = {"spec": s, "response to 10pp retaliation": l}
            for h in (0, 1, 5, 10):
                d["h%d" % h] = cell(g(s, "retal10_" + nm, h))
            rows.append(d)
    return md(pd.DataFrame(rows))


def t_subsequent():
    sub = pd.read_csv(C.p_res("sub_summary.csv"))
    sub = sub[sub.h.isin([1, 2, 5, 10])]
    t = pd.DataFrame({"h": sub.h, "share of events followed by another": sub.share_with_other.map(lambda x: "%.0f%%" % (100 * x)),
                      "mean number of later events": sub.mean_n.map(lambda x: f(x, 2)),
                      "mean Σ|τ̄| later (pp)": sub.mean_abs_tau.map(lambda x: f(x, 2)),
                      "mean Σ|s̄| later (pp)": sub.mean_abs_s.map(lambda x: f(x, 2)),
                      "mean |τ̄| of the event itself": sub.mean_abs_tau_own.map(lambda x: f(x, 2)),
                      "mean |s̄| of the event itself": sub.mean_abs_s_own.map(lambda x: f(x, 2))})
    return md(t)


def t_dynspecs():
    rows = []
    for s, lab in (("A", "A: LP, total response"), ("S", "S: LP holding later shocks fixed"), ("DL", "DL: joint distributed lag"),
                   ("ISO", "ISO: isolated events only (14)"), ("D", "D: adjusted, LP"), ("DS", "DS: adjusted, holding later shocks"),
                   ("DDL", "DDL: adjusted, distributed lag"), ("SLP_orig_r3", "smooth LP, original"), ("SLP_adj_r3", "smooth LP, adjusted"),
                   ("SLP_orig_r2", "smooth LP, original, r = 2"), ("SLP_adj_r2", "smooth LP, adjusted, r = 2")):
        rows.append({"specification": lab, "λavg h0": cell(g(s, "lam_avg", 0)), "λavg mean h0-10": cell(g(s, "lam_avg mean h0-10", -1)),
                     "λavg mean h5-10": cell(g(s, "lam_avg mean h5-10", -2)),
                     "dissipation λavg(0)−λavg(5-10)": cell(g(s, "dissipation: lam_avg(0) - lam_avg(5-10)", -3)),
                     "κavg mean h0-10": cell(g(s, "kap_avg mean h0-10", -1)), "λrel mean h0-10": cell(g(s, "lam_rel mean h0-10", -1), 3)})
    return md(pd.DataFrame(rows))


def t_slpcv():
    cv = pd.read_csv(C.p_res("slp_cv.csv"))
    rows = []
    for (o, r, k), x in cv.groupby(["outcome", "r", "kind"]):
        best = x[x.chosen].iloc[0]
        lp = x[x.grid == 0].cv.iloc[0]
        rows.append({"outcome": o, "penalty order r": r, "regression": k, "chosen λ (relative)": "%.3g" % best.grid,
                     "top of grid?": "yes" if best.grid == x.grid.max() else "no",
                     "CV loss: unrestricted LP − chosen": f(lp - best.cv, 3)})
    return md(pd.DataFrame(rows))


def t_influence():
    inf = pd.read_csv(C.p_res("infl_events.csv"))
    mv = pd.read_csv(C.p_res("infl_finmoves.csv")).set_index("event")
    rows = []
    for stat in ("lam_avg mean h5-10", "kap_avg mean h0-10"):
        a = inf[(inf.spec == "A") & (inf.stat == stat)].sort_values("abs_infl", ascending=False).head(5)
        for _, r in a.iterrows():
            dinf = inf[(inf.spec == "D") & (inf.stat == stat) & (inf.event == r.event)]
            m = mv.loc[r.event]
            rows.append({"statistic": stat, "event": r.event, "description": str(r.description)[:70],
                         "τ̄ / s̄ (pp)": "%s / %s" % (f(m.tau_bar, 2), f(m.s_bar, 2)),
                         "influence, A": f(r.influence, 3, True), "influence, D": f(dinf.influence.iloc[0], 3, True) if len(dinf) else "–",
                         "NEER h5 (%)": f(m.neer_h5, 2, True), "U.S. 2y h5 (bp)": f(m.us2_h5, 0, True),
                         "VIX h5": f(m.vix_h5, 1, True), "S&P h5 (%)": f(m.spx_h5, 1, True)})
    return md(pd.DataFrame(rows))


def t_cov():
    s = pd.read_csv(C.p_res("stats_cov.csv"))
    rows = []
    for spec in ("cov_A", "cov_C5"):
        d = {"specification": spec.replace("cov_", "") + " on the 7 yield-covered currencies (CNY, EUR, CAD, JPY, GBP, CHF, AUD)"}
        for stat in ("lam_avg mean h0-10", "lam_rel mean h0-10", "kap_avg mean h0-10", "kap_rel mean h0-10"):
            x = s[(s.spec == spec) & (s.stat == stat)]
            d[stat.replace("lam_", "λ").replace("kap_", "κ")] = cell(x.iloc[0]) if len(x) else "–"
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_loadings():
    l_ = pd.read_csv(C.p_res("D_loadings.csv"))
    l_ = l_[l_.variant == "D"].drop(columns="variant")
    se = pd.read_csv(C.p_res("D_loadings_boot_se.csv"), index_col=0)["se_boot"]
    out = []
    for _, r in l_.iterrows():
        d = {"ccy": r.ccy}
        for k in ("x2", "x10", "vix", "spx"):
            for lg in (0, 1):
                c = "%s_l%d" % (k, lg)
                d[c] = "%s (%s)" % (f(r[c], 2), f(se["%s|%s" % (r.ccy, c)], 2))
        out.append(d)
    return md(pd.DataFrame(out))


TABLES = {k[2:]: v for k, v in globals().items() if k.startswith("t_") and callable(v)}


def keys():
    k = {}
    a = pd.read_csv(C.p_res("audit_sample.csv"), index_col=0)["value"]
    for n in ("n_used", "n_events_jackknife", "n_us_event_days", "n_foreign_retaliation_days", "n_R1_days"):
        k[n.upper()] = str(a[n])
    return k


def build_md():
    src = open(os.path.join(HERE, "report_template.md"), encoding="utf-8").read()
    for k_, v in keys().items():
        src = src.replace("{{%s}}" % k_, v)
    src = re.sub(r"\{\{TABLE:(\w+)\}\}", lambda m: TABLES[m.group(1)](), src)

    def fig(m):
        n, cap = int(m.group(1)), m.group(2)
        path = os.path.join(C.FIGURES, FIGS[n]).replace("\\", "/")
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
        open(css, "w", encoding="utf-8").write(PREV.CSS)
        subprocess.run(["pandoc", mdp, "-f", "gfm", "-s", "--embed-resources", "-c", css, "-o", html, "--resource-path", C.DATA,
                        "--metadata", "title=Financial controls and tariff transmission, 2018–20",
                        "--metadata", "subtitle=Second follow-up to the tariff-shock report",
                        "--metadata", "date=" + datetime.date.today().isoformat()], check=True)
        subprocess.run([PREV.browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + os.path.join(tmp, "profile"), "--print-to-pdf=" + OUT_PDF,
                        "file:///" + html.replace("\\", "/")], check=True, timeout=180)
    if not os.path.exists(OUT_PDF):
        raise SystemExit("browser did not write " + OUT_PDF)
    print("wrote", OUT_PDF)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
