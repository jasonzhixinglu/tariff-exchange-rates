"""Final results document: markdown with computed values -> PDF (pandoc + headless Chrome)."""
import os
import re
import subprocess
import tempfile

import pandas as pd

import fn_calib as K  # noqa: E402  (puts the earlier folders on the path)
from fn_calib import DATA, FIG, RES  # noqa: E402
from ri_report import _load_prev  # noqa: E402

PDF = os.path.join(DATA, "tariff_shock_FINAL_EMPIRICAL_RESULTS.pdf")
MD = PDF[:-3] + "md"


def rd(n):
    return pd.read_csv(os.path.join(RES, n + ".csv"))


def num(x, d=2, sign=True):
    s = ("%+.*f" if sign else "%.*f") % (d, x)
    return (s[1:] if float(s) == 0 and s[0] in "+-" else s).replace("-", "−")


def one(d, **k):
    for a, b in k.items():
        d = d[d[a] == b]
    assert len(d) == 1, (k, len(d))
    return d.iloc[0]


def coef(ref):
    x = one(rd("reference_coefficients"), ref=ref)
    f = lambda n, v, s: "$\\lambda_{\\mathrm{%s}}=%.3f$ (%.3f)" % (n, v, s)  # noqa: E731
    return f("avg", x["lam_avg"], x["se_avg"]) + ", " + f("rel", x["lam_rel"], x["se_rel"])


CSS = """
@page{size:A4;margin:15mm 15mm 14mm 15mm}
body{max-width:none;font-size:10.4pt;line-height:1.45} h1.title{font-size:16pt;margin-bottom:2px} .subtitle{margin:0 0 6px 0}
h2{font-size:12.5pt;margin:12px 0 6px 0} h3{font-size:10.6pt;margin:10px 0 4px 0;break-after:avoid} p{margin:5px 0}
figure{margin:6px 0 8px 0;break-inside:avoid;text-align:center} figure img{max-width:100%} figcaption{font-size:8.9pt;text-align:left;line-height:1.3}
.cap p{font-size:8.9pt;line-height:1.35;margin:3px 0} h2.brk,h3.brk{break-before:page} math[display=block]{margin:5px 0}
"""


def build():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fn_template.md"), encoding="utf-8").read()
    q = rd("news_share")
    b9, ret = one(q, event="apr9", scenario="broad"), q[q["scenario"] != "none"]
    qi = "at least %d%%" % int(100 * (ret["hi90"] - ret["lo90"]).min())
    u2 = (K.B.weights("trade", K.CCY)[K.CCY].values @ K.observed("apr2", None)).mean()
    for k, v in (("C15", coef("1-5")), ("C1", coef("day 1")), ("B9", num(b9["predicted_effective_full"])), ("O9", num(b9["observed_effective"])), ("QI", qi), ("U2", num(u2))):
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
        for a in ("three-2025", "observed-versus"):
            assert s.count('<h2 id="' + a) == 1
            s = s.replace('<h2 id="' + a, '<h2 class="brk" id="' + a)
        open(html, "w", encoding="utf-8").write(s)
        print(s.count('class="sec"'), s.count('class="brk"'))
        subprocess.run([prev.browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--user-data-dir=" + os.path.join(tmp, "p"),
                        "--print-to-pdf=" + PDF, "file:///" + html.replace("\\", "/")], check=True, timeout=180)
    print("wrote", PDF)


if __name__ == "__main__":
    build()
