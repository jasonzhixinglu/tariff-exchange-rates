"""Render the 2025 addendum: ri_2025_template.md + tables from results/y25_* -> markdown -> PDF
(pandoc HTML + headless Chrome, CSS and browser lookup reused from code/tariff_followup/make_report.py)."""
import datetime
import os
import re
import subprocess
import sys
import tempfile

import pandas as pd

import ri_common as R
from ri_report import _load_prev, f, fp, md, stars, z

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_MD = os.path.join(R.DATA, "tariff_shock_RETALIATION_INTENSITY_2025.md")
OUT_PDF = os.path.join(R.DATA, "tariff_shock_RETALIATION_INTENSITY_2025.pdf")
FIGS = {1: "y25_fig1_gamma.png", 2: "y25_fig2_daily.png", 3: "y25_fig3_units.png", 4: "y25_fig4_deltas.png"}
RNG = ["impact", "1-5", "6-10", "11-20"]
_C = {}


def res(n):
    if n not in _C:
        _C[n] = pd.read_csv(R.p_res(n))
    return _C[n]


def c3(r, d=3):
    return "%s%s (%s)" % (f(r["est"], d, True), stars(r["p"]), f(r["se"], d))


def flags(r, keys):
    return ", ".join(lab for k, lab in keys if bool(r.get(k, False))) or "–"


# ----------------------------------------------------------------------------- tables
def t_daily_gamma():
    e = res("y25_gamma_events.csv")
    rows = []
    for _, r in e.assign(deesc=e["tau_bar"] < 0).iterrows():
        rows.append({"Date": r["date"], "U.S. announcement": r["description"], "τ̄": z(r["tau_bar"], 2),
                     "Matched foreign actions (narr)": str(r["matched_actions"]) if pd.notna(r["matched_actions"]) else "none",
                     "s̄ᵐ": z(r["s_bar_matched"], 2), "γ narr": z(r["gamma"], 2), "γ news": z(r["gamma_news"], 2),
                     "γ value": z(r["gamma_value"], 2), "R (db)": int(r["R_database"]),
                     "Flags": flags(r, [("implementation", "impl."), ("unresolved", "unresolved"), ("sign_conflict", "sign conflict"),
                                        ("small_denominator", "small τ̄"), ("deesc", "de-escalation")])})
    un = res("y25_gamma_unmatched_narr.csv")
    note = "\n\nUnmatched foreign actions (no explicit narrative link to a resolved U.S. event): " + \
        "; ".join("%s (%s, %s, s = %.2f)" % (a.action_id, a.imposing, str(a.date)[:10], a.s) for a in un.itertuples()) + \
        ". They answer the Section 232 steel/aluminium extension, whose U.S. dates (10 Feb, 12 Mar) are unresolved in the panel."
    return md(pd.DataFrame(rows)) + note


def t_units_gamma():
    u = res("y25_units_gamma.csv")
    show = u[(u.gamma.abs() > 1e-9) | u.sign_conflict | u.unresolved]
    rows = []
    for _, r in show.iterrows():
        rows.append({"Unit": r["unit_id"], "Time (ET)": r["time_et"], "Kind": r["kind"].replace("_", " "), "τ̄": z(r["tau_bar"], 2),
                     "Matched foreign units": r["matched_units"] if pd.notna(r["matched_units"]) else "–",
                     "s̄ᵐ": z(r["s_bar_matched"], 2), "γ": z(r["gamma"], 2),
                     "Flags": flags(r, [("sign_conflict", "sign conflict → γ = 0"), ("unresolved", "unresolved magnitude"),
                                        ("small_denominator", "small τ̄")])})
    n0 = len(u) - len(show)
    return md(pd.DataFrame(rows)) + "\n\nThe other %d U.S. units have no matched foreign response (γ = 0). " % n0 + \
        "All 14 foreign units are matched to exactly one U.S. unit; none is left unmatched."


def t_variation():
    v = res("y25_variation.csv")
    rows = []
    for _, r in v.iterrows():
        rows.append({"Sample": r["sample"], "U.S. events": int(r["n_events"]), "γ > 0": int(r["n_positive"]), "max γ": f(r["max_gamma"]),
                     "mean γ (w: τ̄²)": f(r["mean_w_avg"]), "s.d. γ (w: τ̄²)": f(r["sd_w_avg"]),
                     "mean γ (w: Στ̃²)": f(r["mean_w_rel"]), "s.d. γ (w: Στ̃²)": f(r["sd_w_rel"]),
                     "largest event's share of Σγ²τ̄²": "%.0f%%" % (100 * r["top_event_share_interaction"])})
    return md(pd.DataFrame(rows))


def _p(conv, model, src, side, stat, hz):
    p = res("y25_daily_paths.csv")
    x = p[(p.conv == conv) & (p.model == model) & (p.src == src) & (p.side == side) & (p.stat == stat) & (p.horizon == hz)]
    return x.iloc[0] if len(x) else None


def t_daily():
    spec = [("M1: λavg", "narr", "M1", "sep", "avg", "lam"), ("M1: λrel", "narr", "M1", "sep", "rel", "lam"),
            ("M3: δavg (narr)", "narr", "M3", "sep", "avg", "del"), ("M3: δavg (news)", "news", "M3", "sep", "avg", "del"),
            ("M3: λavg(γ=1) (news)", "news", "M3", "sep", "avg", "lam(g=1)"),
            ("M3: δrel (narr)", "narr", "M3", "sep", "rel", "del"), ("M3: δrel (news)", "news", "M3", "sep", "rel", "del"),
            ("M3c: δavg (narr)", "narr", "M3c", "sep", "avg", "del"),
            ("M3: δavg, theory value (narr)", "narr", "M3", "joint", "avg", "del_theory"),
            ("M4: λavg (narr)", "narr", "M4", "joint", "avg", "lam"), ("M4: λrel (narr)", "narr", "M4", "joint", "rel", "lam"),
            ("M4: λrel (news)", "news", "M4", "joint", "rel", "lam")]
    rows = []
    for lab, conv, m, src, side, stat in spec:
        d = {"Coefficient": lab}
        for hz in RNG:
            x = _p(conv, m, src, side, stat, hz)
            d["impact" if hz == "impact" else "h " + hz] = c3(x) if x is not None else "–"
        rows.append(d)
    return md(pd.DataFrame(rows))


def t_daily_tests():
    t = res("y25_daily_tests.csv")
    rows = []
    for conv in ("narr", "news"):
        cv = res("y25_daily_cv_%s.csv" % conv).copy()
        cv["rng"] = pd.cut(cv.h, [-1, 0, 5, 10, 20], labels=RNG)
        s = cv.pivot_table(index="rng", columns="model", values="sse", aggfunc="sum", observed=False)
        for hz in RNG:
            w = t[(t.conv == conv) & (t.horizon == hz) & t.test.isna()].iloc[0]
            rows.append({"γ": conv, "Horizon": "impact" if hz == "impact" else "h " + hz,
                         "Restriction test (M3 joint, N−1 = 14): F (p)": "%.2f (%s)" % (w.F, fp(w.p)),
                         "LOEO SSE, M3 / M1": f(s.loc[hz, "M3"] / s.loc[hz, "M1"]), "LOEO SSE, M4 / M1": f(s.loc[hz, "M4"] / s.loc[hz, "M1"])})
    return md(pd.DataFrame(rows))


def _u(w, sample, model, stat):
    u = res("y25_units_estimates.csv")
    x = u[(u.window == w) & (u["sample"] == sample) & (u.model == model) & (u.stat == stat)]
    return x.iloc[0] if len(x) else None


def t_units():
    spec = [("M1: λavg", "M1", "lam_avg"), ("M1: λrel", "M1", "lam_rel"), ("Binary 1[γ>0]: δavg", "M2g", "del_avg (binary)"),
            ("Binary 1[γ>0]: δrel", "M2g", "del_rel (binary)"), ("M3: λavg", "M3", "lam_avg"), ("M3: δavg", "M3", "del_avg"),
            ("M3: λavg(γ=1)", "M3", "lam_avg(g=1)"), ("M3: λrel", "M3", "lam_rel"), ("M3: δrel", "M3", "del_rel"),
            ("M3c: δavg", "M3c", "del_avg"), ("M3c: γ main effect", "M3c", "c_g"),
            ("M3 joint: δavg − theory", "M3 joint", "del_avg - theory"), ("M3 joint: δrel − theory", "M3 joint", "del_rel - theory"),
            ("M4: λavg", "M4", "lam_avg"), ("M4: λrel", "M4", "lam_rel")]
    rows = []
    for lab, m, st in spec:
        d = {"Coefficient": lab}
        for w, wl in (("short", "3-hour"), ("24h", "24-hour"), ("h10", "H.10 daily")):
            d[wl] = c3(_u(w, "all U.S. units", m, st))
        rows.append(d)
    d = {"Coefficient": "Restriction test, F(2, 30) (p)"}
    cv = res("y25_units_cv.csv")
    d2, d3 = {"Coefficient": "LOUO SSE, M3 / M1"}, {"Coefficient": "LOUO SSE, M4 / M1"}
    for w, wl in (("short", "3-hour"), ("24h", "24-hour"), ("h10", "H.10 daily")):
        x = _u(w, "all U.S. units", "M3 joint", "restriction F")
        d[wl] = "%.2f (%s)" % (x["est"], fp(x["p"]))
        c = cv[(cv.window == w) & (cv["sample"] == "all U.S. units")].iloc[0]
        d2[wl], d3[wl] = f(c.ratio_M3_M1), f(c.ratio_M4_M1)
    rows += [d, d2, d3]
    return md(pd.DataFrame(rows))


def t_units_rob():
    samples = ["all U.S. units", "excl. mixed (Apr 9 pause, Geneva)", "escalations only", "excl. China-only units", "excl. Liberation Day"]
    cv = res("y25_units_cv.csv")
    rows = []
    for s in samples:
        c = cv[(cv.window == "short") & (cv["sample"] == s)].iloc[0]
        x = _u("short", s, "M3 joint", "restriction F")
        rows.append({"Sample (3-hour window)": s, "Units": int(c.n_units), "M1 λavg": c3(_u("short", s, "M1", "lam_avg")),
                     "M1 λrel": c3(_u("short", s, "M1", "lam_rel")), "M3 δavg": c3(_u("short", s, "M3", "del_avg")),
                     "M3 δrel": c3(_u("short", s, "M3", "del_rel")), "Restriction F (p)": "%.2f (%s)" % (x["est"], fp(x["p"])),
                     "SSE M3/M1": f(c.ratio_M3_M1), "SSE M4/M1": f(c.ratio_M4_M1)})
    return md(pd.DataFrame(rows))


def t_oos():
    o = res("y25_oos.csv")
    rows = []
    for w, wl in (("short", "3-hour"), ("24h", "24-hour"), ("h10", "H.10 daily")):
        for s in ("all U.S. units", "excl. Liberation Day"):
            d = {"Window": wl, "Units": s}
            for h in (0, 1):
                for m in ("M1", "M3", "M4"):
                    x = o[(o.window == w) & (o["sample"] == s) & (o.coef_h == h) & (o.model == m)].iloc[0]
                    d["%s h=%d: R² avg / rel" % (m, h)] = "%s / %s" % (f(x.r2oos_avg), f(x.r2oos_rel))
            rows.append(d)
    return md(pd.DataFrame(rows))


def t_liberation():
    L = res("y25_liberation.csv")
    rows = []
    for _, r in L.iterrows():
        rows.append({"Window": {"short": "3-hour", "24h": "24-hour", "h10": "H.10 daily"}[r.window], "2018–20 coefficients at h": int(r.coef_h),
                     "Observed ē (%)": f(r.e_bar, 2, True), "Predicted, M1": "%s (%s)" % (f(r.pred_M1, 2, True), f(r.pred_M1_se, 2)),
                     "Predicted, M3": f(r.pred_M3, 2, True), "Predicted, M4": f(r.pred_M4, 2, True),
                     "2018–20 δavg (M3)": f(r.del_avg_M3, 2, True), "δavg needed at γ = 0.145": f(r.del_required, 2, True),
                     "theory δavg (M4 λ)": f(r.del_avg_theory, 2, True),
                     "γ needed with theory δavg": f(r.gamma_required_theory, 1) if r.gamma_required_theory > 0 else "none (wrong sign)"})
    return md(pd.DataFrame(rows))


TABLES = {k[2:]: v for k, v in globals().items() if k.startswith("t_")}


def build_md():
    src = open(os.path.join(HERE, "ri_2025_template.md"), encoding="utf-8").read()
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
    css = prev.CSS + "\ntable{font-size:7.4pt} td,th{padding:2px 4px}\n"
    with tempfile.TemporaryDirectory() as tmp:
        mdp, cssp, html = (os.path.join(tmp, x) for x in ("r.md", "s.css", "r.html"))
        open(mdp, "w", encoding="utf-8").write(src)
        open(cssp, "w", encoding="utf-8").write(css)
        subprocess.run(["pandoc", mdp, "-f", "gfm", "-s", "--embed-resources", "-c", cssp, "-o", html, "--resource-path", R.DATA,
                        "--metadata", "title=Retaliation intensity and tariff transmission: the 2025 episode",
                        "--metadata", "subtitle=Addendum to the retaliation-intensity follow-up (2018–20)",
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
