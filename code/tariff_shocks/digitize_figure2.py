"""Recover the plotted values of Figure 2 from the vector graphics in the BoE PDF.

Figure 2 of Ostry, Lloyd and Corsetti (BoE SWP 1139, August 2025) is drawn as
vector paths (no raster images). Every marker is a path whose bounding box,
stroke/fill colour and shape we can read exactly. We calibrate each panel's
axes from its own tick marks (y: tick values printed on the axis; x: dated
ticks), map each marker centre to (date, value), and classify the marker:

    orange circle  -> U.S. shock vs China          (panel a, c)
    black square   -> U.S. shock vs World          (panel a, c)
    red circle     -> China tariff shock on U.S.   (panel b, d)
    blue square    -> RoW (EU/Canada) shock on U.S.(panel b, d)
    filled         -> retaliated (U.S.) / is retaliation (RoW)
    hollow         -> not retaliated / not retaliation

These are *digitized author values*, kept separate from the reconstructed
series. Precision: about 0.001 pp on the value axis; dates are snapped to the
nearest calendar day and the snap residual is reported (2018-20 panels have
~0.19 pt/day, so +/-1 day ambiguity is possible there; 2025 panels ~2.6 pt/day).
"""
import datetime as dt
import os
import sys

import numpy as np
import pandas as pd
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import RAW, OUT_DIGITIZED  # noqa: E402

PDF = os.path.join(RAW, "boe_swp", "trading_blows_boe_swp_aug2025.pdf")
PAGE = 11  # zero-based; printed page 11

# Panel definitions: y tick values (top to bottom order irrelevant) and dated x ticks,
# in the order they appear left to right. Panel frames are identified by the black
# stroked axis rectangles (sorted top to bottom).
PANELS = [
    dict(panel="a", side="US", period="2018-2020", yticks=[-1, 0, 1, 2],
         xticks=["2017-07-01", "2018-01-01", "2018-07-01", "2019-01-01",
                 "2019-07-01", "2020-01-01", "2020-07-01", "2021-01-01"]),
    dict(panel="b", side="RoW", period="2018-2020", yticks=[-0.2, 0, 0.2, 0.4, 0.6],
         xticks=["2017-07-01", "2018-01-01", "2018-07-01", "2019-01-01",
                 "2019-07-01", "2020-01-01", "2020-07-01", "2021-01-01"]),
    dict(panel="c", side="US", period="2025", yticks=[-5, 0, 5, 10, 15],
         xticks=["2025-02-01", "2025-02-15", "2025-03-01", "2025-03-15",
                 "2025-04-01", "2025-04-15"]),
    dict(panel="d", side="RoW", period="2025", yticks=[-0.5, 0, 0.5, 1, 1.5, 2],
         xticks=["2025-02-01", "2025-02-15", "2025-03-01", "2025-03-15",
                 "2025-04-01", "2025-04-15"]),
]

ORANGE, RED, BLACK, BLUE = (1.0, 0.498, 0.0), (1.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 1.0)


def _close(c, ref):
    return c is not None and all(abs(a - b) < 0.01 for a, b in zip(c, ref))


def _colour_name(c):
    for name, ref in (("orange", ORANGE), ("red", RED), ("black", BLACK), ("blue", BLUE)):
        if _close(c, ref):
            return name
    return None


def extract():
    doc = pymupdf.open(PDF)
    page = doc[PAGE]
    drawings = page.get_drawings()

    # Plot frames: black stroked single rectangles wider than 250pt, taller than 80pt.
    frames = [d["rect"] for d in drawings
              if d["type"] == "s" and _close(d.get("color"), BLACK)
              and len(d["items"]) == 1 and d["items"][0][0] == "re"
              and d["rect"].width > 250 and d["rect"].height > 80]
    frames = sorted(frames, key=lambda r: r.y0)
    if len(frames) != 4:
        raise RuntimeError("expected 4 plot frames, found %d" % len(frames))

    # Tick marks: short black lines just outside the frame.
    lines = [d["rect"] for d in drawings
             if d["type"] == "s" and _close(d.get("color"), BLACK)
             and len(d["items"]) == 1 and d["items"][0][0] == "l"]

    rows = []
    for spec, fr in zip(PANELS, frames):
        ytk = sorted([(r.y0 + r.y1) / 2 for r in lines
                      if r.x1 <= fr.x0 + 0.3 and r.x0 >= fr.x0 - 3 and r.height < 0.5
                      and fr.y0 - 1 <= r.y0 <= fr.y1 + 1], reverse=True)  # bottom -> top
        xtk = sorted([(r.x0 + r.x1) / 2 for r in lines
                      if r.y0 >= fr.y1 - 0.3 and r.y1 <= fr.y1 + 3 and r.width < 0.5
                      and fr.x0 - 1 <= r.x0 <= fr.x1 + 1])
        yv = sorted(spec["yticks"])
        if len(ytk) != len(yv) or len(xtk) != len(spec["xticks"]):
            raise RuntimeError("tick mismatch in panel %s: %d/%d y, %d/%d x" % (
                spec["panel"], len(ytk), len(yv), len(xtk), len(spec["xticks"])))
        ay, by = np.polyfit(ytk, yv, 1)
        xdays = [dt.date.fromisoformat(s).toordinal() for s in spec["xticks"]]
        ax, bx = np.polyfit(xtk, xdays, 1)
        yres = np.max(np.abs(np.polyval([ay, by], ytk) - yv))
        xres = np.max(np.abs(np.polyval([ax, bx], xtk) - xdays))

        # Markers inside the frame. A marker may be drawn as a fill path plus a
        # stroke path (filled) or stroke only (hollow circle) or a 4-segment
        # outline only (hollow square). Group paths by rounded centre.
        groups = {}
        for d in drawings:
            r = d["rect"]
            if not (3.5 < r.width < 6 and 3.5 < r.height < 6):
                continue
            if not (fr.x0 < (r.x0 + r.x1) / 2 < fr.x1 and fr.y0 < (r.y0 + r.y1) / 2 < fr.y1):
                continue
            col = _colour_name(d.get("fill") if d["type"] == "f" else d.get("color"))
            if col is None:
                continue
            shape = "circle" if d["items"][0][0] == "c" else "square"
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            key = (round(cx, 0), round(cy, 0), col, shape)
            g = groups.setdefault(key, dict(cx=[], cy=[], parts=[]))
            g["cx"].append(cx)
            g["cy"].append(cy)
            g["parts"].append((d["type"], len(d["items"])))

        for (_, _, col, shape), g in groups.items():
            cx, cy = float(np.mean(g["cx"])), float(np.mean(g["cy"]))
            parts = g["parts"]
            if shape == "circle":
                filled = any(t == "f" for t, _ in parts)
            else:  # squares: filled ones carry an extra single-rect fill
                filled = ("f", 1) in parts
            xday = ax * cx + bx
            day = int(round(xday))
            rows.append(dict(
                panel=spec["panel"], side=spec["side"], period=spec["period"],
                colour=col, shape=shape, filled=filled,
                series={("orange", "circle"): "US_vs_China", ("black", "square"): "US_vs_World",
                        ("red", "circle"): "China_on_US", ("blue", "square"): "RoW_on_US"}[(col, shape)],
                date=dt.date.fromordinal(day).isoformat(),
                date_snap_residual_days=round(xday - day, 2),
                value_pp=round(float(ay * cy + by), 4),
                x_pt=round(cx, 3), y_pt=round(cy, 3),
                axis_fit_maxres_y=float(yres), axis_fit_maxres_x_days=float(xres),
                pt_per_day=round(1 / ax, 3), pp_per_pt=round(abs(ay), 5),
            ))
    df = pd.DataFrame(rows).sort_values(["panel", "date", "series"]).reset_index(drop=True)
    df.insert(0, "digitized_id", ["F2%s_%02d" % (p, i + 1) for p, i in
                                  zip(df["panel"], df.groupby("panel").cumcount())])
    df["retaliation_marker"] = df["filled"].astype(int)
    df["source"] = "BoE SWP 1139 (Aug 2025), Figure 2, vector paths on PDF page 12"
    df["value_status"] = "digitized"
    return df


def main():
    df = extract()
    os.makedirs(OUT_DIGITIZED, exist_ok=True)
    out = os.path.join(OUT_DIGITIZED, "figure2_digitized.csv")
    df.to_csv(out, index=False)
    print("figure 2 markers by panel/series/filled:")
    print(df.groupby(["panel", "series", "filled"]).size().to_string())
    print("wrote", os.path.relpath(out))
    return df


if __name__ == "__main__":
    main()
