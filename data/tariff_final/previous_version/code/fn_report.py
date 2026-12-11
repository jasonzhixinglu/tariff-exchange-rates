"""Final results document: markdown with computed tables -> PDF (pandoc + headless Chrome)."""
import os
import re
import subprocess
import tempfile

import pandas as pd

from fn_calib import DATA, EPI, FIG, MEAS, RES, SCEN  # noqa: E402  (puts the earlier folders on the path)
from ri_report import _load_prev, stars  # noqa: E402

PDF = os.path.join(DATA, "tariff_shock_FINAL_EMPIRICAL_RESULTS.pdf")
MD = PDF[:-3] + "md"
H = ["impact", "1-5", "6-10", "11-20", "21-40", "41-60"]
HL = ["Impact (h = 0)", "Days 1–5", "Days 6–10", "Days 11–20", "Days 21–40", "Days 41–60"]


def rd(n):
    return pd.read_csv(os.path.join(RES, n + ".csv"))


def num(x, d=2, sign=True):
    s = ("%+.*f" if sign else "%.*f") % (d, x)
    return (s[1:] if float(s) == 0 and s[0] in "+-" else s).replace("-", "−")


def pv(p):
    return "<0.001" if p < 0.001 else "%.3f" % p


def md(rows, head, al):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join(al) + "|"] + ["| " + " | ".join(r) + " |" for r in rows])


def one(d, **k):
    for a, b in k.items():
        d = d[d[a] == b]
    assert len(d) == 1, (k, len(d))
    return d.iloc[0]


def table1():
    t = rd("table1")
    cols = ["lam_avg(0)", "lam_avg(1)", "del_avg", "lam_rel(0)", "lam_rel(1)", "del_rel"]
    rows = []
    for lv, nm in (("country", "A. Country level: 14 trading partners"), ("bloc", "B. Bloc level: majors, China, EM/commodity"), ("bloc_equal", "C. Bloc level, equal weights within blocs (robustness)")):
        rows.append(["**%s**" % nm] + [""] * 9)
        for h, l in zip(H, HL):
            r = {c: one(t, level=lv, horizon=h, stat=c) for c in cols}
            eq = one(t, level=lv, horizon=h, stat="lam_avg(0) - lam_rel(0)")
            f = lambda c: num(r[c]["est"], 3) + stars(r[c]["p"]).replace("*", "\\*").replace("\\\\*", "\\*") + "<br>" + "(%.3f)" % r[c]["se"]  # noqa: E731
            rows.append([l] + [f(c) for c in cols[:3]] + [pv(r["del_avg"]["p"])] + [f(c) for c in cols[3:]] + [pv(r["del_rel"]["p"]), pv(eq["p"])])
    return md(rows, ["Horizon", "$\\lambda_{avg}(0)$", "$\\lambda_{avg}(1)$", "$\\delta_{avg}$", "$p$: $\\delta_{avg}=0$", "$\\lambda_{rel}(0)$", "$\\lambda_{rel}(1)$", "$\\delta_{rel}$", "$p$: $\\delta_{rel}=0$",
                     "$p$: $\\lambda_{avg}(0)=\\lambda_{rel}(0)$"], [":--"] + ["--:"] * 9)


def coef(ref, level="bloc"):
    x = one(rd("reference_coefficients"), level=level, ref=ref)
    f = lambda n, v, s: "$\\lambda_{\\mathrm{%s}}=%.3f$ (%.3f)" % (n, v, s)  # noqa: E731
    return f("avg", x["lam_avg"], x["se_avg"]) + ", " + f("rel", x["lam_rel"], x["se_rel"])


HM = ["Effective", "Majors − EM", "Majors − China", "China − EM"]


def responses(kind):
    """rows: events x (observed, scenarios); columns: the four measures for trade- and equal-weighted blocs; 90% intervals below"""
    o, p = rd("observed"), rd("predictions")
    p = p[(p["kind"] == kind) & (p["observed_data"] == "adjusted")]
    W, R = ("trade", "equal"), []

    def cell(x):
        if abs(x["model"]) < 5e-4 and x["se"] < 5e-4:
            return "0"
        return "%s<br>[%s, %s]" % (num(x["model"]), num(x["lo90"]), num(x["hi90"]))
    for k, e in EPI.items():
        R.append(["**%s** (fixings of %s to %s)" % (e["title"], *(pd.Timestamp(e[x]).strftime("%B %d").replace(" 0", " ") for x in "ab"))] + [""] * 8)
        for lab, oc in (("Observed", "adjusted"), ("*Unadjusted*", "unadjusted"))[:2 if kind == "full news" else 1]:
            R.append([lab] + [num(one(o, event=k, outcome=oc, weights=w)[m]) for w in W for m in MEAS])
        for sc, v in SCEN.items():
            R.append([v[0].replace(" retaliation", "").replace("No", "None")] + [cell(one(p, event=k, scenario=sc, outcome=m, weights=w)) for w in W for m in MEAS])
    return md(R, [""] + HM + HM, [":--"] + ["--:"] * 8)


def table_fit():
    q = rd("news_share")
    pc = lambda x: num(100 * x, 0, sign=False) + "%"  # noqa: E731
    R = []
    for k, e in EPI.items():
        for sc, v in SCEN.items():
            row = [e["title"].split(":")[0] if sc == "none" else "", v[0].replace(" retaliation", "").replace("No", "None")]
            for oc in ("adjusted", "unadjusted"):
                for w in ("trade", "equal"):
                    z = one(q, event=k, scenario=sc, weights=w, observed_data=oc)
                    row += ["%.2f" % z["q"]] + (["[%.2f, %.2f]" % (z["lo90"], z["hi90"])] if oc == "adjusted" else []) + [pc(z["explained"]), pc(z["explained_cross"])]
            R.append(row)
    h = ["all", "cross"]
    return md(R, ["", ""] + (["$\\hat q$", "90% interval"] + h) * 2 + (["$\\hat q$"] + h) * 2, [":--", ":--"] + ["--:"] * 14)


CSS = """
@page{size:A4;margin:15mm 15mm 14mm 15mm}
body{max-width:none;font-size:10.4pt;line-height:1.45} h1.title{font-size:16pt;margin-bottom:2px} .subtitle{margin:0 0 6px 0}
h2{font-size:12.5pt;margin:12px 0 6px 0} h3{font-size:10.6pt;margin:10px 0 4px 0;break-after:avoid} p{margin:5px 0}
table{font-size:8.7pt;width:100%;break-inside:avoid;margin:7px 0} td,th{padding:2.3px 5px} td{white-space:nowrap} colgroup{display:none} tr.sec td{background:#f3f4f6;font-weight:600;white-space:normal} tr{break-inside:avoid}
figure{margin:6px 0 8px 0;break-inside:avoid;text-align:center} figure img{max-width:100%} figcaption{font-size:8.9pt;text-align:left;line-height:1.3}
table.t1{font-size:8pt} table.t1 td{padding:1.2px 4px;line-height:1.22} table.t1 th{padding:2px 4px} .keep{break-inside:avoid} table.t2{font-size:7.6pt} table.t2 td{padding:1.1px 3px;line-height:1.2} table.t2 th{padding:2px 3px} table.t4{font-size:7.6pt} table.t4 td,table.t4 th{padding:1.6px 2.6px} th.g{text-align:center;border-bottom:0.5px solid #999} .cap p{font-size:8.9pt;line-height:1.35;margin:3px 0} h2.brk,h3.brk{break-before:page} math[display=block]{margin:5px 0}
"""


def build():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fn_template.md"), encoding="utf-8").read()
    for k, v in (("TABLE1", table1()), ("TABLE2", table_fit()), ("TABLE3", responses("full news")), ("TABLE4", responses("fitted q")), ("C15", coef("1-5")), ("C1", coef("day 1")), ("E15", coef("1-5", "bloc_equal")), ("E1", coef("day 1", "bloc_equal"))):
        src = src.replace("{{%s}}" % k, v)
    src = re.sub(r"\{\{FIG:(\S+?)\|(\d+)\|(.*?)\}\}", lambda m: '<figure><img src="%s" style="width:%s%%"><figcaption>%s</figcaption></figure>' % (
        os.path.join(FIG, m.group(1)).replace("\\", "/"), m.group(2), m.group(3)), src, flags=re.S)
    assert "{{" not in src, re.findall(r"\{\{.*?\}\}", src)[:3]
    open(MD, "w", encoding="utf-8").write(src)
    prev = _load_prev()
    with tempfile.TemporaryDirectory() as tmp:
        mdp, cssp, html = (os.path.join(tmp, x) for x in ("r.md", "s.css", "r.html"))
        open(mdp, "w", encoding="utf-8").write(src)
        open(cssp, "w", encoding="utf-8").write(prev.CSS + CSS)
        subprocess.run(["pandoc", mdp, "-f", "markdown-implicit_figures", "-t", "html5", "-s", "--mathml", "--embed-resources", "-c", cssp, "-o", html,
                        "--metadata", "title=Multilateral tariffs and exchange rates: empirical results"], check=True)
        s = open(html, encoding="utf-8").read()
        for n in (9, 8):                                   # section rows of Tables 1, 3 and 4
            s = re.sub(r"<tr[^>]*>\s*<td[^>]*>(<strong>(?:(?!</td>).)*</strong>(?:(?!</td>).)*)</td>(?:\s*<td[^>]*></td>){%d}\s*</tr>" % n,
                       r'<tr class="sec"><td colspan="%d">\1</td></tr>' % (n + 1), s, flags=re.S)
        s = s.replace('<h2 id="three-2025', '<h2 class="brk" id="three-2025')
        grp = lambda cells: "<tr>" + "".join('<th colspan="%d" class="g">%s</th>' % c for c in cells) + "</tr>"  # noqa: E731
        tw = [(1, ""), (4, "Trade-weighted blocs"), (4, "Equal-weighted blocs")]
        news = [(2, ""), (4, "Trade-weighted"), (4, "Equal-weighted"), (3, "Unadjusted, trade"), (3, "Unadjusted, equal")]
        parts = re.split(r"(?=<table)", s)
        assert len(parts) == 5                              # Tables 1-4
        for n, (cls, g) in enumerate((("t1", None), ("t4", news), ("t2", tw), ("t2", tw)), 1):
            parts[n] = parts[n].replace("<table", '<table class="%s"' % cls, 1)
            if g:
                parts[n] = re.sub(r"<thead>", lambda m: "<thead>" + grp(g), parts[n], count=1)
        s = "".join(parts)
        open(html, "w", encoding="utf-8").write(s)
        print(s.count('class="sec"'), s.count('class="brk"'))
        subprocess.run([prev.browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--user-data-dir=" + os.path.join(tmp, "p"),
                        "--print-to-pdf=" + PDF, "file:///" + html.replace("\\", "/")], check=True, timeout=180)
    print("wrote", PDF)


if __name__ == "__main__":
    build()
