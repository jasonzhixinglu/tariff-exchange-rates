"""Render data/tariff_panel/REPORT.md, with the figures, to data/tariff_panel/REPORT.pdf.

    python code/tariff_panel/make_pdf.py

Pipeline: REPORT.md + figure blocks -> pandoc (standalone HTML, images embedded) -> headless
Chrome/Edge --print-to-pdf. No LaTeX needed. Run after build.py so the figures are current.
"""
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from panel_paths import DATA, FIGURES  # noqa: E402

# Each figure is inserted just before the named section heading.
FIGS = {
    "## 3. Sign and restriction tests": (
        "irf_corrected.png",
        "<b>Figure 1.</b> Response paths, corrected database, equal weights, in % per 1pp tariff "
        "shock (increase = USD appreciation); bands are 90% Driscoll–Kraay. Top row: average "
        "protection λavg; middle row: relative treatment λrel (joint model; left without retaliation, "
        "R = 0, right with R = 1). Bottom row: theory-restricted two-parameter model with quantitative "
        "retaliation (λavg left, λrel right). The 2025 bands (green) are far too narrow for 12 events; use the "
        "jackknife s.e. in the tables."),
    "## 7. Robustness": (
        "model_comparison_corrected.png",
        "<b>Figure 2.</b> Leave-one-event-out R² by horizon, corrected database. Top row: the "
        "cross-currency average (panel NEER); bottom row: each currency's deviation from that average. "
        "Below zero means a model predicts held-out events worse than a zero tariff effect. No "
        "bilateral-exposure model predicts deviations; only the Ostry et al. currency-specific "
        "loadings do, in 2025. The restricted model (red) is the most stable for the pooled average."),
    "## 8. Caveats": (
        "irf_author.png",
        "<b>Figure 3.</b> As Figure 1, on the author-matched tariff database. Signs and shapes match "
        "the corrected database (numbers in Section 7)."),
}

CSS = """
@page { size: A4; margin: 16mm 14mm; }
body { font-family: Cambria, Georgia, serif; font-size: 10pt; line-height: 1.38; color: #1a1a1a;
       max-width: none; margin: 0; }
h1.title { font-size: 19pt; margin: 0 0 2pt 0; }
p.subtitle { font-size: 11.5pt; color: #444; margin: 0; }
p.date { color: #666; margin: 2pt 0 12pt 0; }
h2 { font-size: 13.5pt; border-bottom: 1px solid #bbb; padding-bottom: 2pt; margin-top: 16pt;
     break-after: avoid; }
code { font-family: Consolas, monospace; font-size: 8.8pt; background: #f3f3f3; padding: 0 2px; }
table { border-collapse: collapse; width: 100%; font-size: 8.2pt; margin: 6pt 0 10pt 0;
        break-inside: avoid; }
th, td { border-bottom: 1px solid #ddd; padding: 2.5pt 4pt; text-align: left; vertical-align: top; }
thead th { border-bottom: 1.5px solid #555; background: #f5f5f5; }
figure { margin: 10pt 0 12pt 0; break-inside: avoid; }
figure img { width: 100%; }
figcaption { font-size: 8.8pt; color: #333; margin-top: 3pt; }
li { margin: 1.5pt 0; }
a { color: #1a4fa0; text-decoration: none; }
"""


def browser():
    # Chrome first: headless Edge on this machine exits without writing the PDF.
    for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"):
        if os.path.exists(p):
            return p
    for n in ("msedge", "google-chrome", "chromium", "chrome"):
        if shutil.which(n):
            return shutil.which(n)
    raise SystemExit("no Edge/Chrome found for --print-to-pdf")


def main():
    src = open(os.path.join(DATA, "REPORT.md"), encoding="utf-8").read()
    src = re.sub(r"^# .*\n", "", src, count=1)  # the title goes in the metadata
    for head, (fig, cap) in FIGS.items():
        assert head in src, head
        path = os.path.join(FIGURES, fig).replace("\\", "/")
        block = '<figure><img src="%s"><figcaption>%s</figcaption></figure>\n\n' % (path, cap)
        src = src.replace(head, block + head, 1)
    out = os.path.join(DATA, "REPORT.pdf")
    with tempfile.TemporaryDirectory() as tmp:
        md, css, html = (os.path.join(tmp, f) for f in ("report.md", "style.css", "report.html"))
        open(md, "w", encoding="utf-8").write(src)
        open(css, "w", encoding="utf-8").write(CSS)
        subprocess.run(["pandoc", md, "-f", "gfm", "-s", "--embed-resources", "-c", css, "-o", html,
                        "--resource-path", DATA,
                        "--metadata", "title=Average protection and relative treatment in the bilateral USD panel",
                        "--metadata", "subtitle=Panel local projections on the Trading Blows tariff databases",
                        "--metadata", "date=" + datetime.date.today().isoformat()], check=True)
        subprocess.run([browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + os.path.join(tmp, "profile"),
                        "--print-to-pdf=" + out, "file:///" + html.replace("\\", "/")],
                       check=True, timeout=120)
    if not os.path.exists(out):
        raise SystemExit("browser did not write " + out)
    print("wrote", out)


if __name__ == "__main__":
    main()
