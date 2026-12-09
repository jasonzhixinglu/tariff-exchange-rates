"""Literal transcription of Table A.1 (both panels) from the BoE PDF.

Reads words with coordinates from PDF pages 24-25 (printed pp. 23-24) and
rebuilds each row: printed date, description (joined across wrapped lines),
the U.S. event code and the RoW event code exactly as printed. Nothing is
corrected here; derived fields are only added as clearly separate columns.
"""
import datetime as dt
import os
import re
import sys

import pandas as pd
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import RAW, OUT  # noqa: E402

PDF = os.path.join(RAW, "boe_swp", "trading_blows_boe_swp_aug2025.pdf")
PAGES = (23, 24)  # zero-based
DATE_RE = re.compile(r"^\d{2}-[A-Z][a-z]{2}-\d{2}$")
CODE_RE = re.compile(r"^-?[01]$|^[−-]1$")


def _words(page):
    return [dict(x0=w[0], y0=w[1], x1=w[2], y1=w[3], t=w[4]) for w in page.get_text("words")]


def extract():
    doc = pymupdf.open(PDF)
    rows = []
    for pn in PAGES:
        ws = _words(doc[pn])
        # column anchors from the header words
        us_hdr = [w for w in ws if w["t"] == "US"]
        row_hdr = [w for w in ws if w["t"] == "RoW"]
        us_x = us_hdr[0]["x0"]
        row_x = row_hdr[0]["x0"]
        desc_x = [w for w in ws if w["t"] == "Description"][0]["x0"]
        panel_marks = sorted([w for w in ws if w["t"] in ("A:", "B:")], key=lambda w: w["y0"])
        dates = sorted([w for w in ws if DATE_RE.match(w["t"]) and w["x0"] < desc_x - 5],
                       key=lambda w: w["y0"])
        foot = [w for w in ws if w["t"] in ("Continued",) or re.fullmatch(r"2[34]", w["t"])]
        ybottom = min([w["y0"] for w in foot if w["y0"] > 600] or [800])
        for i, d in enumerate(dates):
            ytop = d["y0"] - 1
            ynext = dates[i + 1]["y0"] - 1 if i + 1 < len(dates) else ybottom
            # a panel header between this row and the next ends the row early
            for pm in panel_marks:
                if ytop < pm["y0"] < ynext:
                    ynext = pm["y0"] - 1
            desc = [w for w in ws if desc_x - 2 <= w["x0"] < us_x - 3 and ytop <= w["y0"] < ynext]
            desc = sorted(desc, key=lambda w: (round(w["y0"]), w["x0"]))
            text = " ".join(w["t"] for w in desc)
            text = re.sub(r"(\w)- (\w)", r"\1\2", text)  # rejoin hyphenated line breaks
            text = text.replace("’", "'").replace("‘", "'").replace("–", "-")
            us = [w for w in ws if abs(w["x0"] - us_x) < 12 and abs(w["y0"] - d["y0"]) < 3]
            rw = [w for w in ws if abs(w["x0"] - row_x) < 12 and abs(w["y0"] - d["y0"]) < 3]
            panel = "A" if not panel_marks or d["y0"] < max(
                [pm["y0"] for pm in panel_marks if pm["t"] == "B:"] or [1e9]) else "B"
            if pn == 24 and any(pm["t"] == "B:" and pm["y0"] < d["y0"] for pm in panel_marks):
                panel = "B"
            rows.append(dict(pdf_page=pn + 1, printed_date=d["t"], description=text,
                             us_event_printed=us[0]["t"] if us else "",
                             row_event_printed=rw[0]["t"] if rw else "", panel=panel))
    df = pd.DataFrame(rows)
    df.insert(0, "row_id", ["A1_%s%02d" % (p, i + 1) for p, i in
                            zip(df["panel"], df.groupby("panel").cumcount())])
    # derived (clearly separated) fields
    df["date"] = [dt.datetime.strptime(s, "%d-%b-%y").date().isoformat() for s in df["printed_date"]]
    df["weekday"] = pd.to_datetime(df["date"]).dt.day_name()
    df["is_business_day"] = pd.to_datetime(df["date"]).dt.dayofweek < 5
    norm = lambda s: int(s.replace("−", "-")) if s else None  # noqa: E731
    df["us_code"] = df["us_event_printed"].map(norm)
    df["row_code"] = df["row_event_printed"].map(norm)
    df["has_us_action"] = df["us_code"].fillna(0) != 0
    df["has_row_action"] = df["row_code"].fillna(0) != 0
    df["has_both"] = df["has_us_action"] & df["has_row_action"]
    df["source"] = "BoE SWP 1139 (Aug 2025), Appendix Table A.1, PDF pp. 24-25"
    return df


def main():
    df = extract()
    out = os.path.join(OUT, "events_as_published.csv")
    df.to_csv(out, index=False)
    for p, g in df.groupby("panel"):
        print("panel %s: %d rows, %d US-coded, %d RoW-coded, %d both, %d non-business days"
              % (p, len(g), g.has_us_action.sum(), g.has_row_action.sum(), g.has_both.sum(),
                 (~g.is_business_day).sum()))
    print("wrote", os.path.relpath(out))
    return df


if __name__ == "__main__":
    main()
