"""Render the consolidated empirical report: cs_report_template.md + tables/values from data/tariff_consolidated/results
-> markdown -> PDF (pandoc HTML + headless Chrome; CSS and browser lookup reused from tariff_followup/make_report.py).

Template placeholders (every number in the text is computed from the result files):
  {{TABLE:name}}                      functions t_<name>
  {{FIG:n|caption}}                   figures (FIGS)
  {{e;set;statistic;horizon}}         estimate; also p (two-sided), up / lo (one-sided >0 / <0), pm (two-sided, month
                                      blocks), ci (90% interval), se
  {{c;file;column;k=v,k=v;digits}}    one cell of a result file; digits 'p' formats a p-value, 'd' an integer
"""
import datetime
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd

import cs_common as C
import cs_results as S
from ri_report import _load_prev, f, md, stars, z

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_MD = os.path.join(C.DATA, "tariff_shock_CONSOLIDATED_EMPIRICAL_REPORT.md")
OUT_PDF = os.path.join(C.DATA, "tariff_shock_CONSOLIDATED_EMPIRICAL_REPORT.pdf")
FIGS = {1: "fig1_channels.png", 2: "fig2_retaliation.png", 3: "fig3_timing.png", 4: "fig4_realigned.png",
        5: "fig5_2025_chronology.png", 6: "fig6_episodes.png", 7: "figS1_differences.png", 8: "figS2_unadjusted.png", 9: "fig_theory.png"}
FIGLAB = {9: "5", 5: "6", 6: "7", 7: "S1", 8: "S2"}
RNG = ["impact", "1-5", "6-10", "11-20", "21-40", "41-60"]
_C = {}


def res(n, d=C.RESULTS):
    k = os.path.join(d, n)
    if k not in _C:
        _C[k] = pd.read_csv(k)
    return _C[k]


def get(df, **kw):
    m = np.ones(len(df), bool)
    for k, v in kw.items():
        m &= (df[k] == v).values
    r = df[m]
    if len(r) != 1:
        raise KeyError("%s: %d rows" % (kw, len(r)))
    return r.iloc[0]


def c3(r, d=3):
    return "%s%s (%s)" % (f(r["est"], d, True), stars(r["p"]), f(r["se"], d))


def sname(stat):
    """'M2 del_avg' -> 'δavg'"""
    return stat.split(" ", 1)[1].replace("lam_", "λ").replace("del_", "δ")


def pv(p):
    return "<0.001" if p < 0.001 else "%.3f" % p


# ----------------------------------------------------------------------------- values used in the text
def stat_value(kind, name, stat, h):
    hs = C.RANGES[h] if h in C.RANGES else [int(x) for x in h[1:].split("_")]
    R = S.load(name, "month" if kind == "pm" else "event")
    r = S.jkv(R, S.stat_fns(hs)[stat], {"up": "greater", "lo": "less"}.get(kind, "two"))
    if kind == "e":
        return f(r["est"], 2, True)
    if kind == "se":
        return f(r["se"], 2)
    if kind == "ci":
        return "[%s, %s]" % (f(r["lo90"], 2), f(r["hi90"], 2))
    return pv(r["p"])


def cell(file, col, flt, dg):
    d = res(file)
    for kv in flt.split(","):
        k, v = kv.split("=", 1)
        d = d[d[k].map(str) == v]
    if len(d) != 1:
        raise KeyError("%s %s: %d rows" % (file, flt, len(d)))
    x = d.iloc[0][col]
    return pv(x) if dg == "p" else ("%d" % x if dg == "d" else ("%.0f%%" % (100 * x) if dg == "pct" else (f(x, int(dg[1:])) if dg[0] == "u" else f(x, int(dg), True))))


# ----------------------------------------------------------------------------- tables
def t_classification():
    S = res("r_summary.csv")
    rows = []
    for _, r in S.iterrows():
        rows.append({"U.S. event days": {"all": "All", "R=0": "Unretaliated (R = 0)", "R=1": "Retaliated (R = 1)"}[r["group"]],
                     "n": int(r["n"]), "escalations / de-escalations": "%d / %d" % (r["escalations"], r["deescalations"]),
                     "China-only / incl. world leg": "%d / %d" % (r["china_only"], r["world"]),
                     "implementation only": int(r["implementation_only"]), "mean τ̄ (pp)": f(r["mean_tau"], 2, True),
                     "mean abs(τ̄)": f(r["mean_abs_tau"], 2), "max τ̄": f(r["max_tau"], 2),
                     "Σ τ̄² (avg. variation)": f(r["sum_sq_tau"], 2), "Σ τ̃² (rel. variation)": f(r["sum_sq_tau_rel"], 0)})
    return md(pd.DataFrame(rows))


def t_agreement():
    A = res("r_agreement.csv")
    lab = {"R_targeted": "Targeted, direction-matched 7-day rule (previous reports)", "R_window": "Any CN/EU/CA action within 0-7 days",
           "R_narrative": "Narrative link"}
    rows = [{"Alternative": lab[r["alt"]], "retaliated days": int(r["n_retaliated"]), "agrees with BoE": "%d of %d" % (r["agree"], r["n"]),
             "BoE = 1, alt. = 0": str(r["boe1_alt0"]) if pd.notna(r["boe1_alt0"]) else "–",
             "BoE = 0, alt. = 1": str(r["boe0_alt1"]) if pd.notna(r["boe0_alt1"]) else "–"} for _, r in A.iterrows() if r["alt"] in lab]
    return md(pd.DataFrame(rows))


T1 = [("**No interaction (M1)**", None), ("λavg", "M1 lam_avg"), ("λrel", "M1 lam_rel"), ("λavg − λrel", "M1 lam_avg - lam_rel"),
      ("**Binary retaliation (M2)**", None), ("λavg(0): unretaliated", "M2 lam_avg(0)"), ("λavg(1): retaliated", "M2 lam_avg(1)"),
      ("δavg = λavg(1) − λavg(0)", "M2 del_avg"), ("d_R (retaliated-day intercept)", "M2 d_R"),
      ("λrel(0): unretaliated", "M2 lam_rel(0)"), ("λrel(1): retaliated", "M2 lam_rel(1)"), ("δrel = λrel(1) − λrel(0)", "M2 del_rel")]
HN = {"impact": "h = 0", "1-5": "h 1–5", "6-10": "h 6–10", "11-20": "h 11–20", "21-40": "h 21–40", "41-60": "h 41–60"}


def _main(name):
    R = S.load(name)
    rows = []
    for lab, stat in T1:
        rows.append(dict({"": lab}, **{HN[h]: "" if stat is None else c3(S.jkv(R, S.stat_fns(C.RANGES[h])[stat]), 2) for h in RNG}))
    return md(pd.DataFrame(rows))


def t_main():
    return _main("base")


def t_mainfix():
    return _main("fix")


def t_mainun():
    return _main("unadj")


TESTROWS = [("λavg > 0 (M1)", "M1 lam_avg"), ("λrel > 0 (M1)", "M1 lam_rel"), ("λavg = λrel (M1)", "M1 lam_avg - lam_rel"),
            ("λavg(0) > 0", "M2 lam_avg(0)"), ("δavg < 0", "M2 del_avg"), ("λavg(1) = 0", "M2 lam_avg(1)"),
            ("λrel(0) > 0", "M2 lam_rel(0)"), ("λrel(1) > 0", "M2 lam_rel(1)"), ("δrel = 0", "M2 del_rel")]


def t_tests():
    T = res("tests.csv")
    rows = []
    for lab, stat in TESTROWS:
        row = {"Hypothesis (H1)": lab}
        for h in RNG:
            e, m = get(T, stat=stat, horizon=h, jk="event"), get(T, stat=stat, horizon=h, jk="month")
            row[h] = "%s / %s" % (pv(e["p"]), pv(m["p"]))
        rows.append(row)
    W = T[T["alt"] == "wald"]
    out = md(pd.DataFrame(rows).rename(columns={"impact": "h = 0"}))
    wl = []
    for stat, lab in (("lam_avg = lam_rel ranges up to 20 (M1)", "λavg = λrel jointly at h = 0, 1–5, 6–10, 11–20"),
                      ("lam_avg = lam_rel all ranges (M1)", "λavg = λrel jointly at all six ranges"),
                      ("del_avg all ranges", "δavg = 0 jointly at all six ranges"), ("del_rel all ranges", "δrel = 0 jointly at all six ranges")):
        e, m = get(W, stat=stat, jk="event"), get(W, stat=stat, jk="month")
        wl.append({"Joint Wald test": lab, "F (event jackknife)": f(e["est"], 2), "p": pv(e["p"]),
                   "F (month-block)": f(m["est"], 2), "p ": pv(m["p"])})
    return out + "\n\n" + md(pd.DataFrame(wl))


def t_implied():
    I = res("implied.csv")
    rows = []
    for spec, lab in (("M1", "No interaction (M1)"), ("M2 R=0", "Unretaliated (M2, R = 0)"), ("M2 R=1", "Retaliated (M2, R = 1)")):
        for resp, rl in (("target", "vs the tariffed partner"), ("bystander", "vs an untariffed bystander"), ("effective", "nominal effective (14 ccy)")):
            rows.append(dict({"Specification": lab, "USD response": rl},
                             **{h: c3(get(I, spec=spec, response=resp, horizon=h), 2) for h in ("impact", "1-5", "11-20", "41-60")}))
    return md(pd.DataFrame(rows).rename(columns={"impact": "h = 0", "1-5": "h 1–5", "11-20": "h 11–20", "41-60": "h 41–60"}))


def t_finresp():
    d = res("finresp_r.csv")
    lab = [("us2", "U.S. 2y yield (bp)"), ("us10", "U.S. 10y yield (bp)"), ("dbar2", "2y differential, U.S. − partners (bp)"),
           ("dbar10", "10y differential (bp)"), ("vix", "VIX (points)"), ("spx", "S&P 500 (%)")]
    rows = []
    for v, l in lab:
        for st, sl in (("M1 lam_avg", "all"), ("M2 lam_avg(0)", "unretaliated"), ("M2 lam_avg(1)", "retaliated"), ("M2 del_avg", "difference")):
            rows.append(dict({"Per 1pp τ̄": l if sl == "all" else "", "Announcements": sl},
                             **{n: c3(get(d, var=v, stat=st, horizon=h), 1) for h, n in (("impact", "h = 0"), ("1-5", "h 1–5"), ("6-10", "h 6–10"), ("11-20", "h 11–20"))}))
    return md(pd.DataFrame(rows))


def t_finadj():
    Fa = res("finadj.csv")
    Fa = Fa[Fa["dating"] == "calendar"]
    rows = []
    for stat, lab in (("M1 lam_avg", "λavg (M1)"), ("M1 lam_rel", "λrel (M1)"), ("M2 lam_avg(0)", "λavg(0)"), ("M2 lam_avg(1)", "λavg(1)"), ("M2 del_avg", "δavg"),
                      ("M2 lam_rel(0)", "λrel(0)"), ("M2 lam_rel(1)", "λrel(1)"), ("M2 del_rel", "δrel")):
        for outc, ol in (("unadjusted", "unadjusted"), ("adjusted", "adjusted"), ("adjusted - unadjusted", "difference")):
            rows.append(dict({"Statistic": lab if outc == "unadjusted" else "", "Outcome": ol},
                             **{HN[h]: c3(get(Fa, stat=stat, horizon=h, outcome=outc), 2) for h in RNG}))
    return md(pd.DataFrame(rows))


# --- timing
def t_lags():
    d = res("tm_lags.csv")
    rows = []
    for _, r in d.iterrows():
        ut = r["us_time_et"] if isinstance(r["us_time_et"], str) else "n/a"
        ft = r["foreign_time_et"] if isinstance(r["foreign_time_et"], str) else "n/a"
        lag = int(r["lag_fixings"])
        kind = {"new": "new measure", "implementation": "implementation", "exemption": "exemption", "withdrawal": "withdrawal"}[r["kind"]]
        if r["response_to_event"] == "no":
            kind += ", not a response"
        rows.append({"U.S. event": r["date"], "time (ET)": ut, "τ̄": f(r["tau_bar"], 2, True), "Foreign": "%s, %s, %s" % (r["responder"], r["foreign_date"][5:], ft),
                     "Type": kind, "Lag, fixings": "%+d" % lag if lag else "0", "Earlier signal": r["earlier_signal"] if isinstance(r["earlier_signal"], str) else ""})
    return md(pd.DataFrame(rows))


def t_change():
    d = res("tm_change.csv")
    rows = []
    for s, lab in (("fix", "Dated at first fixing (timing baseline)"), ("base", "Dated by announcement day"), ("fix_ver", "Re-dated only where the time is verified"),
                   ("t_genuine", "Retaliated events: new foreign measures only"), ("t_same", "Retaliated events: same-fixing responses only"),
                   ("t_noimpl", "Without implementation dates"), ("t_future", "Controlling for later U.S. tariffs"), ("t_noautos", "Without 23 May 2018"),
                   ("t_nomar1", "Without 1 March 2018"), ("t_no1908", "Without August–September 2019")):
        row = {"Sample": lab}
        for t, tl in (("impact", "fixing 0"), ("1-5", "1–5"), ("6-10", "6–10"), ("11-20", "11–20"), ("6-10 minus impact", "6–10 minus 0"), ("11-20 minus 6-10", "11–20 minus 6–10")):
            row[tl] = c3(get(d, set=s, coef="del_avg", test=t), 2)
        rows.append(row)
    return md(pd.DataFrame(rows))


def t_changerel():
    d = res("tm_change.csv")
    rows = []
    for s, lab in (("fix", "Dated at first fixing"), ("base", "Dated by announcement day"), ("t_genuine", "New foreign measures only"), ("t_future", "Controlling for later U.S. tariffs")):
        row = {"Sample": lab}
        for t, tl in (("impact", "fixing 0"), ("1-5", "1–5"), ("6-10", "6–10"), ("11-20", "11–20"), ("6-10 minus impact", "6–10 minus 0"), ("11-20 minus impact", "11–20 minus 0")):
            row[tl] = c3(get(d, set=s, coef="del_rel", test=t), 2)
        rows.append(row)
    return md(pd.DataFrame(rows))


SG = {True: "+", False: "−"}


def t_thsigns():
    """predicted and estimated signs, main text"""
    d = res("th_signs.csv")
    rows = []
    for s, lab in (("base", "Announcement day"), ("fix", "First fixing")):
        for h in RNG:
            r = get(d, set=s, horizon=h)
            rows.append({"Dating": lab if h == "impact" else "", "Horizon": HN[h],
                         "λavg(0)": "%s (%s)" % (f(r["la0"], 2, True), f(r["la0_se"], 2)), "λrel(0)": "%s (%s)" % (f(r["lr0"], 2, True), f(r["lr0_se"], 2)),
                         "λrel(0) − λavg(0)": "%s%s (%s)" % (f(r["gap"], 2, True), stars(r["gap_p"]), f(r["gap_se"], 2)), "predicted δrel": SG[r["gap"] > 0],
                         "δrel": "%s%s (%s)" % (f(r["dr"], 3, True), stars(r["dr_p"]), f(r["dr_se"], 3)), "signs agree": "yes" if r["same"] else "no",
                         "p: same / opposite": "%.2f / %.2f" % (r["p_same"], r["p_opp"])})
    return md(pd.DataFrame(rows))


def t_thjoint():
    """joint pattern of the two channels"""
    d = res("th_signs.csv")
    rows = []
    for s, lab in (("base", "Announcement day"), ("fix", "First fixing")):
        for h in RNG:
            r = get(d, set=s, horizon=h)
            cell_ = lambda k, dg=2: "%s%s (%s)" % (f(r[k], dg, True), stars(r[k + "_p"]), f(r[k + "_se"], dg))  # noqa: E731
            rows.append({"Dating": lab if h == "impact" else "", "Horizon": HN[h], "δavg (predicted −)": cell_("da"), "δrel (predicted sign)": "%s  [%s]" % (cell_("dr"), SG[r["gap"] > 0]),
                         "δavg larger than δrel": "yes" if abs(r["da"]) > abs(r["dr"]) else "no",
                         "λavg(1)": cell_("la1"), "λrel(1)": cell_("lr1"), "λavg(1), λrel(1) opposite": "yes" if r["la1"] * r["lr1"] < 0 else "no"})
    return md(pd.DataFrame(rows))


def t_thsets():
    d = res("th_signs.csv")
    rows = []
    for s in d["set"].unique():
        row = {"Set": d[d["set"] == s]["label"].iloc[0]}
        for h in ("impact", "1-5", "6-10", "11-20"):
            r = get(d, set=s, horizon=h)
            row[HN[h]] = "%s%s → %s%s (%s)" % (f(r["gap"], 2, True), stars(r["gap_p"]), f(r["dr"], 2, True), stars(r["dr_p"]), "✓" if r["same"] else "✗")
        rows.append(row)
    return md(pd.DataFrame(rows))


def t_thtiming():
    d = res("th_timing.csv")
    rows = []
    for s in d["set"].unique():
        row = {"Sample": d[d["set"] == s]["label"].iloc[0]}
        for t, tl in (("impact", "fixing 0"), ("1-5", "1–5"), ("6-10", "6–10"), ("11-20", "11–20"), ("1-5 minus impact", "1–5 minus 0"), ("6-10 minus impact", "6–10 minus 0"), ("11-20 minus 6-10", "11–20 minus 6–10")):
            row[tl] = c3(get(d, set=s, test=t), 2)
        row["p, constant"] = "%.2f" % get(d, set=s, test="constant")["p"]
        rows.append(row)
    return md(pd.DataFrame(rows))


def t_thevents():
    e, m = res("th_events.csv"), res("th_events_mean.csv")
    rows = [{"Foreign announcement": "%s, %s%s" % (r["who"], r["foreign"], "" if r["boe"] else " (BoE: unretaliated)"), "Σ τ̃²": f(r["disp"], 1), "before": f(r["before"], 2, True),
             "first fixing": f(r["day"], 2, True), "+5": f(r["post5"], 2, True), "+10": f(r["post10"], 2, True), "+5, net of unretaliated path": f(r["excess_post5"], 2, True),
             "+10, net": f(r["excess_post10"], 2, True)} for _, r in e.iterrows()]
    for g in m["group"].unique():
        for w, wl in (("equal", "mean"), ("pooled", "pooled slope")):
            z = {k: get(m, group=g, weighting=w, segment=k) for k in ("day", "post5", "post10")}
            rows.append({"Foreign announcement": "**%s, %s**" % (wl, g), "Σ τ̃²": "", "before": "", "first fixing": f(z["day"]["raw"], 2, True), "+5": f(z["post5"]["raw"], 2, True), "+10": f(z["post10"]["raw"], 2, True),
                         "+5, net of unretaliated path": "%s [%.2f]" % (f(z["post5"]["excess"], 2, True), z["post5"]["p"]), "+10, net": "%s [%.2f]" % (f(z["post10"]["excess"], 2, True), z["post10"]["p"])})
    return md(pd.DataFrame(rows))


def t_gap():
    g, m = res("tm_gap.csv"), res("tm_groupmeans.csv")
    rows = []
    for st, lab in ((0.0, "Unretaliated escalations, mean change (%)"), (1.0, "Retaliated escalations, mean change (%)")):
        z = m[(m["outcome"] == "adjusted") & (m["R_boe"] == st)].set_index("horizon")
        rows.append(dict({"Fixing-aligned, adjusted": "%s, n = %d" % (lab, z["n"].iloc[0])}, **{HN[h]: "%s (%s)" % (f(z.loc[h, "mean"], 2, True), f(z.loc[h, "se"], 2)) for h in RNG}))
    for t, lab in (("0.2", "Fitted gap at τ̄ = 0.2 pp"), ("typical", "Fitted gap at the mean τ̄ (%.2f pp)" % g[g["tau"] == "typical"]["tau_value"].iloc[0]), ("0.7", "Fitted gap at τ̄ = 0.7 pp")):
        rows.append(dict({"Fixing-aligned, adjusted": lab}, **{HN[h]: c3(get(g, set="fix", tau=t, horizon=h), 2) for h in RNG}))
    return md(pd.DataFrame(rows))


def t_phases_ev():
    d = res("tm_phases.csv")
    d = d[d["outcome"] == "adjusted"]
    rows = []
    for _, r in d.iterrows():
        rows.append({"U.S. event → foreign": "%s → %s %s" % (r["us"], r["who"], r["foreign"]), "BoE R": int(r["boe"]), "τ̄": f(r["tau_bar"], 2),
                     "fixings before": int(r["n_pre"]), "$ before": f(r["eq_pre"], 2, True), "$ first fixing": f(r["eq_day"], 2, True),
                     "$ +5": f(r["eq_post5"], 2, True), "$ +10": f(r["eq_post10"], 2, True), "$ +20": f(r["eq_post20"], 2, True),
                     "rel. before": f(r["rel_pre"], 2, True), "rel. +5": f(r["rel_post5"], 2, True), "rel. +20": f(r["rel_post20"], 2, True),
                     "Other news": r["other_news"] if isinstance(r["other_news"], str) else "–"})
    return md(pd.DataFrame(rows))


def t_realigned():
    d = res("tm_realigned_tests.csv")
    rows = []
    for g in ("classified as retaliated (3 dates)", "all separable (5 dates)"):
        for oc in ("adjusted", "unadjusted"):
            row = {"Foreign announcements": g, "Outcome": oc}
            for s, sl in (("pre", "before"), ("day", "first fixing"), ("post5", "+5"), ("post10", "+10"), ("post20", "+20")):
                x = get(d, outcome=oc, group=g, segment=s)
                row[sl] = "%s [%s]" % (f(x["mean"], 2, True), pv(x["p"]))
            rows.append(row)
    return md(pd.DataFrame(rows))


def t_prenews():
    d = res("tm_prenews.csv")
    rows = []
    for oc in ("adjusted", "unadjusted"):
        for g, gl in (("all", "all (M1)"), ("R=0", "unretaliated"), ("R=1", "retaliated")):
            row = {"Outcome": oc, "Announcements": gl}
            for nm in ("news after the fixing", "news before the fixing"):
                row["day-0 response, " + nm] = c3(get(d, outcome=oc, group=g, h=0, regressor=nm), 2)
            st = {"all": "M1 lam_avg", "R=0": "M2 lam_avg(0)", "R=1": "M2 del_avg"}[g]
            row["last fixing-to-fixing change before the news" + ""] = (c3(get(d, outcome=oc, group=st, h=-1), 2) + (" (δavg)" if g == "R=1" else ""))
            rows.append(row)
    return md(pd.DataFrame(rows))


def t_ustimes():
    d = C.us_times()
    rows = [{"Event day": r.date.date().isoformat(), "time (ET)": r.time_et if isinstance(r.time_et, str) else "n/a", "first noon fixing after": r.first_fixing.date().isoformat(),
             "confidence": r.confidence, "note": ("[source](%s). " % r.source if isinstance(r.source, str) else "") + r.note} for r in d.itertuples()]
    return md(pd.DataFrame(rows))


def t_overlap():
    d = res("tm_overlap.csv")
    d = d[d["R_boe"] == 1]
    rows = [{"Retaliated event": r["date"], "τ̄": f(r["tau_bar"], 2, True), "later U.S. announcements within 10 fixings": r["us_10"] if isinstance(r["us_10"], str) else "–",
             "further ones within 20": ";".join(x for x in str(r["us_20"]).split(";") if x not in str(r["us_10"]).split(";") and x != "nan") or "–",
             "Σ later τ̄ (20)": f(r["us_tau_20"], 2, True), "foreign announcements, 0–20": r["foreign_20"] if isinstance(r["foreign_20"], str) else "–"} for _, r in d.iterrows()]
    return md(pd.DataFrame(rows))


def t_tminfl():
    d = res("tm_influence.csv")
    d = d[(d["set"] == "fix") & (d["rank"] <= 3)]
    rows = []
    for st in ("impact", "11-20", "11-20 minus impact"):
        z = d[d["stat"] == st].sort_values("rank")
        rows.append({"δavg": st, "all events": f(z["full"].iloc[0], 2, True), "three most influential (estimate without)": "; ".join("%s (%s)" % (a, f(b, 2, True)) for a, b in zip(z["event"], z["without"])),
                     "range over all deletions": "%s to %s" % (f(z["min_loo"].iloc[0], 2, True), f(z["max_loo"].iloc[0], 2, True))})
    return md(pd.DataFrame(rows))


def t_y25():
    t = res("y25_table2.csv")
    rows = []
    for _, r in t.iterrows():
        codes = "".join(k for k, c in (("A", "announced"), ("T", "threatened"), ("E", "expected"), ("X", "exemptions")) if r[c] == 1) or "–"
        rows.append({"Announcement": "**%s**. %s" % (r["label"], r["content"]), "Δτ̄ (pp)": f(r["tau_bar"], 1, True),
                     "Broad $ adjusted": f(r["eq_h10"], 2, True), "Majors adjusted": f(r["maj_h10"], 2, True),
                     "EM/comm. adjusted": f(r["emc_h10"], 2, True), "Broad $ 3h, unadjusted": f(r["eq_short"], 2, True),
                     "Retaliation expectations at the time": "[%s] %s" % (codes, r["expectations_note"])})
    return md(pd.DataFrame(rows))


def _phases(oc):
    Ph = res("y25_phases.csv")
    rows = [{"Phase (noon to noon)": r["phase"], "Equal-wtd": f(r["eq"], 2, True), "Trade-wtd": f(r["trade"], 2, True), "Majors": f(r["maj"], 2, True),
             "EM/comm.": f(r["emc"], 2, True), "CNY": f(r["CNY"], 2, True), "EUR": f(r["EUR"], 2, True), "JPY": f(r["JPY"], 2, True), "MXN": f(r["MXN"], 2, True),
             "USD up vs": "%d of %d" % (r["n_up"], r["n_ccy"])} for _, r in Ph[Ph["outcome"] == oc].iterrows()]
    return md(pd.DataFrame(rows))


def t_phases():
    return _phases("adjusted")


def t_phasesun():
    return "*Unadjusted*\n\n" + _phases("unadjusted") + "\n\n*Adjusted with loadings trained on 2022–24*\n\n" + _phases("adjusted, 2022-24 loadings")


def t_fit25():
    d = res("y25_fit.csv")
    d = d[d["series"].isin(["NEER (avg)", "relative (pooled)"])]
    p = d.assign(series=d["series"].map({"NEER (avg)": "broad dollar", "relative (pooled)": "relative"}), loadings=d["loadings"].map({"base": "2014–21 (baseline)", "y2224": "2022–24"}))
    p = p.assign(v=[f(x, 2) for x in p["r2"]]).pivot_table(index=["sample", "loadings"], columns="series", values="v", aggfunc="first").reset_index()
    return md(p.rename(columns={"sample": "R² on days in", "loadings": "Loadings trained on"}))


def t_compare():
    E = res("ev_compare.csv")
    rows = []
    for g in ("2018-20 unretaliated", "2018-20 retaliated", "2025 U.S. escalations"):
        for oc, idx, il in (("adjusted", "eq", "adjusted, equal weights"), ("adjusted", "trade", "adjusted, trade weights"), ("unadjusted", "eq", "unadjusted, equal weights")):
            r = {"Group": g if il == "adjusted, equal weights" else "", "Broad dollar": il}
            for w, wl in (("d0", "first fixing"), ("d1", "+1"), ("d5", "+5")):
                x = get(E, outcome=oc, group=g, index=idx, window=w)
                r["mean, %s" % wl] = "%s (%s)" % (f(x["mean"], 2, True), f(x["se"], 2))
                r["per pp, %s" % wl] = "%s (%s)" % (f(x["slope"], 2, True), f(x["slope_se"], 2))
            x = get(E, outcome=oc, group=g, index=idx, window="d1")
            r["n; mean τ̄"] = "%d; %s" % (x["n"], f(x["mean_tau"], 2))
            rows.append(r)
    return md(pd.DataFrame(rows))


def t_y25rel():
    d = res("y25_daily_paths.csv")
    R = S.load("base")
    rows = []
    for h in ("impact", "1-5", "6-10", "11-20"):
        row = {"Horizon": HN[h]}
        for side in ("rel", "avg"):
            row["λ%s 2018–20" % side] = c3(S.jkv(R, S.stat_fns(C.RANGES[h])["M1 lam_" + side]), 2)
            row["λ%s 2025" % side] = c3(get(d, outcome="adjusted", horizon=h, side=side))
        rows.append(row)
    return md(pd.DataFrame(rows))


def t_y25win():
    d = res("y25_windows_rel.csv")
    rows = [{"Fixing windows with a U.S. tariff change": s, "n": int(get(d, outcome="adjusted", sample=s)["n_windows"]), "λrel, adjusted": c3(get(d, outcome="adjusted", sample=s)),
             "λrel, unadjusted": c3(get(d, outcome="unadjusted", sample=s))} for s in d["sample"].unique()]
    u = res("y25_daily_paths.csv")
    r2 = []
    for oc in ("adjusted", "unadjusted", "adjusted, 2022-24 loadings"):
        r2.append(dict({"Daily panel, λrel": oc}, **{HN[h]: c3(get(u, outcome=oc, horizon=h, side="rel")) for h in ("impact", "1-5", "6-10", "11-20")}))
    return md(pd.DataFrame(rows)) + "\n\n" + md(pd.DataFrame(r2))


def t_y25tgt():
    e = res("ev2025_dollar.csv").set_index("unit_id")
    rows = []
    for u in ("U01_jan31_confirm", "U06_feb9_steel", "U08_feb27_mar4_cn10", "U20_mar26_autos", "U21_apr2_liberation", "U25_apr8_china_104",
              "U28_apr9_pause", "U34_may12_geneva", "U41_jul12_eu_mx"):
        r = e.loc[u]
        rows.append({"Announcement": u.split("_", 1)[1].replace("_", " "), "affected partners": str(r["affected"]).replace(";", ", "),
                     "Δτ̄": f(r["tau_bar"], 1, True), "targets − others, noon window, adjusted": f(r["tgt_minus_byst_h10"], 2, True),
                     "targets − others, 3h, unadjusted": f(r["tgt_minus_byst_short"], 2, True)})
    return md(pd.DataFrame(rows))


def t_robust():
    R = res("robustness.csv")
    head = {"base": "Base", "fix": "First fixing", "fix_ver": "First fixing, verified", "author": "Author db", "trade": "Trade wts", "news": "News only", "r_targeted": "R targeted",
            "r_window": "R window", "r_narrative": "R narr.", "a_pre": "Loadings 2014–17", "a_ex2020": "Loadings ex Covid", "a_lag0": "No lags"}
    rows = []
    for stat, h in [("M1 lam_avg", "impact"), ("M1 lam_avg", "1-5"), ("M1 lam_avg", "11-20"), ("M1 lam_rel", "impact"), ("M1 lam_rel", "11-20"), ("M1 lam_rel", "41-60"),
                    ("M2 lam_avg(0)", "impact"), ("M2 lam_avg(0)", "11-20"), ("M2 del_avg", "impact"), ("M2 del_avg", "1-5"), ("M2 del_avg", "11-20"), ("M2 lam_avg(1)", "11-20"),
                    ("M2 lam_rel(0)", "11-20"), ("M2 lam_rel(1)", "11-20"), ("M2 del_rel", "11-20")]:
        row = {"Statistic": "%s, %s" % (sname(stat), h)}
        for s in head:
            x = R[(R["set"] == s) & (R["stat"] == stat) & (R["horizon"] == h)]
            row[head[s]] = ("%s%s" % (f(x["est"].iloc[0], 2, True), stars(x["p"].iloc[0]))) if len(x) else "="
        rows.append(row)
    return md(pd.DataFrame(rows))


def t_inference():
    I = res("inference.csv")
    rows = [{"Statistic": sname(r["stat"]), "Horizon": r["horizon"], "Estimate": f(r["est"], 3, True),
             "s.e. event JK (G=49)": f(r["se_event"], 3), "p": pv(r["p_event"]), "s.e. month JK (G=19)": f(r["se_month"], 3),
             "p ": pv(r["p_month"]), "s.e. Driscoll–Kraay": f(r["se_dk"], 3)} for _, r in I.iterrows()]
    return md(pd.DataFrame(rows))


def t_influence():
    In = res("influence.csv")
    In = In[In["rank"] == 1]
    cl = res("r_classification.csv").set_index("date")
    rows = []
    for _, r in In.iterrows():
        d = r["event"]
        desc = cl["description"].get(d, "foreign announcement day") if d in cl.index else "foreign announcement day"
        rows.append({"Statistic": sname(r["stat"]), "Horizon": r["horizon"], "Full sample": f(r["full"], 3, True),
                     "Most influential event": "%s (%s)" % (d, str(desc)[:70]), "Without it": f(r["without"], 3, True)})
    return md(pd.DataFrame(rows))


def t_events():
    c = res("r_classification.csv")
    e = res("ev2018_dollar.csv").set_index("date")
    rows = []
    for _, r in c.iterrows():
        d = r["date"]
        rows.append({"Date": d, "U.S. announcement": str(r["description"])[:95], "τ̄": f(r["tau_bar"], 2, True) if pd.notna(r["tau_bar"]) else "unres.",
                     "impl.": "yes" if r["implementation_only"] else "", "R BoE": int(r["R_boe"]),
                     "source": "marker" if r["R_boe_source"].startswith("author") else "window",
                     "targ./wind./narr.": "%d/%d/%d" % (r["R_targeted"], r["R_window"], r["R_narrative"]),
                     "$ first fixing": f(e.loc[d, "eq_d0"], 2, True) if d in e.index else "–",
                     "$ +5": f(e.loc[d, "eq_d5"], 2, True) if d in e.index else "–"})
    return md(pd.DataFrame(rows))


def t_paths():
    P = res("paths.csv")
    rows = []
    for h in C.SHOW:
        row = {"h": h}
        for stat, lab in (("M1 lam_avg", "λavg"), ("M1 lam_rel", "λrel"), ("M2 lam_avg(0)", "λavg(0)"), ("M2 lam_avg(1)", "λavg(1)"),
                          ("M2 lam_rel(0)", "λrel(0)"), ("M2 lam_rel(1)", "λrel(1)")):
            row[lab] = c3(get(P, stat=stat, horizon="h%d" % h))
        rows.append(row)
    return md(pd.DataFrame(rows))


TABLES = {k[2:]: v for k, v in globals().items() if k.startswith("t_")}


def build_md():
    src = open(os.path.join(HERE, "cs_report_template.md"), encoding="utf-8").read()
    src = re.sub(r"\{\{TABLE:(\w+)\}\}", lambda m: TABLES[m.group(1)](), src)
    src = re.sub(r"(?m)^(\| *)(\d{4})-(\d\d)-(\d\d)(?= *\|)", "\\1\\2\u2011\\3\u2011\\4", src)   # dates do not wrap
    src = re.sub(r"\{\{(e|p|up|lo|pm|ci|se);([^;}]+);([^;}]+);([^;}]+)\}\}", lambda m: stat_value(*m.groups()), src)
    src = re.sub(r"\{\{c;([^;}]+);([^;}]+);([^;}]+);([^;}]+)\}\}", lambda m: cell(*m.groups()), src)

    def fig(m):
        n, cap = int(m.group(1)), m.group(2)
        path = os.path.join(C.FIGURES, FIGS[n]).replace("\\", "/")
        return '<figure><img src="%s"><figcaption><b>Figure %s.</b> %s</figcaption></figure>' % (path, FIGLAB.get(n, n), cap.strip())
    src = re.sub(r"\{\{FIG:(\d)\|(.*?)\}\}", fig, src, flags=re.S)
    left = re.findall(r"\{\{.*?\}\}", src)
    if left:
        raise SystemExit("unresolved placeholders: %s" % left[:5])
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
        subprocess.run(["pandoc", mdp, "-f", "gfm", "-s", "--embed-resources", "-c", cssp, "-o", html, "--resource-path", C.DATA,
                        "--metadata", "title=Multilateral tariffs and exchange rates: consolidated empirical application",
                        "--metadata", "subtitle=U.S. tariff announcements 2018–20 (estimation) and 2025 (description), net of normal financial comovement",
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
