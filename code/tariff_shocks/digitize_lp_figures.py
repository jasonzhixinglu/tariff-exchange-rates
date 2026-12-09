"""Digitize the local-projection figures of BoE SWP 1139 from their vector paths.

Figure 3 (PDF page 14), Figure 4 (page 17) and Appendix Figure B.1 (page 25). In each panel and
for each series, the estimate is a 61-point polyline (h = 0..60) and the 68% / 90% bands are
closed polygons. h maps linearly from the left to the right end of the estimate line; the y axis
is calibrated per panel from the printed tick labels.
Output: data/tariff_shocks/digitized/figure{3,4,B1}_digitized.csv
"""
import os
import re
import sys

import numpy as np
import pandas as pd
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import OUT_DIGITIZED, RAW  # noqa: E402

PDF = os.path.join(RAW, "boe_swp", "trading_blows_boe_swp_aug2025.pdf")
EUR_COLS = {(0.0, 0.0, 1.0): "effective_usd", (1.0, 0.271, 0.0): "effective_eur", (1.0, 0.498, 0.0): "eur_per_usd",
            (0.431, 0.557, 0.518): "effective_usd"}  # blended outline where the blue band overlaps orange
FIGURES = {
    "figure3": dict(page=14, colours={(1.0, 0.0, 0.0): "effective_cny", (0.0, 0.0, 1.0): "effective_usd",
                                      (0.502, 0.0, 0.502): "cny_per_usd"},
                    rows=["A_average", "B1_no_retaliation", "B2_marginal_retaliation", "B1plusB2_retaliation"]),
    "figure4": dict(page=17, colours=EUR_COLS,
                    rows=["B1_no_retaliation", "B2_marginal_retaliation", "B1plusB2_retaliation"]),
    "figureB1": dict(page=25, colours=EUR_COLS, rows=["A_average"]),
}
BILATERAL = {"cny_per_usd", "eur_per_usd"}
NUM = re.compile(r"^[-−]?\d+(\.\d+)?$")


def _pts(d):
    out = []
    for it in d["items"]:
        if it[0] == "l":
            out += [(it[1].x, it[1].y), (it[2].x, it[2].y)]
    return np.array(out)


def digitize(name, page, colours, rows):
    pg = pymupdf.open(PDF)[page]
    lines, bands = [], []
    for d in pg.get_drawings():
        col = tuple(round(v, 3) for v in (d.get("color") or ()))
        if d["type"] != "s" or col not in colours:
            continue
        if len(d["items"]) == 60:
            lines.append((colours[col], d))
        elif len(d["items"]) > 100:
            bands.append((colours[col], d))
    words = pg.get_text("words")
    out = []
    for series, d in lines:
        r = d["rect"]
        x0, x1, yc = r.x0, r.x1, (r.y0 + r.y1) / 2
        # bands of this series whose nearest same-series line (same x0) is this one
        mine = []
        for s, b in bands:
            if s != series or abs(b["rect"].x0 - x0) > 1:
                continue
            bc = (b["rect"].y0 + b["rect"].y1) / 2
            near = min((abs(bc - (l["rect"].y0 + l["rect"].y1) / 2), id(l)) for s2, l in lines
                       if s2 == series and abs(l["rect"].x0 - x0) < 1)
            if near[1] == id(d):
                mine.append(b)
        ylo = min([b["rect"].y0 for b in mine] + [r.y0]) - 30
        yhi = max([b["rect"].y1 for b in mine] + [r.y1]) + 30
        ticks = [(float(w[4].replace("−", "-")), (w[1] + w[3]) / 2) for w in words
                 if NUM.match(w[4]) and x0 - 15 < w[2] < x0 and ylo < (w[1] + w[3]) / 2 < yhi]
        tk = pd.DataFrame(ticks, columns=["v", "y"]).drop_duplicates("v")
        a, b = np.polyfit(tk["y"], tk["v"], 1)
        resid = float(np.max(np.abs(a * tk["y"] + b - tk["v"])))
        hof = lambda x: (x - x0) / (x1 - x0) * 60  # noqa: E731
        p = _pts(d)
        est = {int(round(hof(x))): a * y + b for x, y in p}
        env = {}
        for lab, bb in zip(["68", "90"], sorted(mine, key=lambda z: z["rect"].height)[:2]):
            q = _pts(bb)
            hh, vv = np.round(hof(q[:, 0])).astype(int), a * q[:, 1] + b
            for h in range(61):
                m = hh == h
                if m.any():
                    env.setdefault(h, {})["lo" + lab] = vv[m].min()
                    env[h]["hi" + lab] = vv[m].max()
        for h in range(61):
            out.append(dict(figure=name, column="bilateral" if series in BILATERAL else "effective", series=series,
                            panel_y=round(yc, 1), h=h, beta=est.get(h, np.nan), **env.get(h, {}),
                            ytick_fit_maxres=resid, n_ticks=len(tk), n_bands=len(mine)))
    df = pd.DataFrame(out)
    ymap = {}
    for col, g in df[["column", "panel_y"]].drop_duplicates().groupby("column"):
        ys = sorted(g["panel_y"])
        clusters, cur = [], [ys[0]]
        for y in ys[1:]:
            (cur.append(y) if y - cur[-1] < 60 else (clusters.append(cur), cur := [y]))
        clusters.append(cur)
        if len(clusters) != len(rows):
            raise RuntimeError("%s: %d panel rows found, expected %d" % (name, len(clusters), len(rows)))
        for i, cl in enumerate(clusters):
            for y in cl:
                ymap[(col, y)] = rows[i]
    df.insert(1, "panel", [ymap[(c, y)] for c, y in zip(df["column"], df["panel_y"])])
    df = df.drop(columns="panel_y").sort_values(["panel", "series", "h"])
    df["source"] = "BoE SWP 1139 (Aug 2025), %s, vector paths (PDF page %d)" % (name, page + 1)
    df["value_status"] = "digitized"
    bad = df[["lo68", "hi68", "lo90", "hi90"]].isna().any(axis=1).sum()
    order_ok = ((df.lo90 <= df.lo68 + 1e-6) & (df.lo68 <= df.beta + 1e-6) & (df.beta <= df.hi68 + 1e-6)
                & (df.hi68 <= df.hi90 + 1e-6)).mean()
    path = os.path.join(OUT_DIGITIZED, "%s_digitized.csv" % name)
    df.to_csv(path, index=False)
    print("%s: %d series-panels, max tick residual %.1e, missing band cells %d, ordered share %.3f -> %s" % (
        name, df.groupby(["panel", "series"]).ngroups, df["ytick_fit_maxres"].max(), bad, order_ok, path))
    return df


def main():
    os.makedirs(OUT_DIGITIZED, exist_ok=True)
    return {k: digitize(k, **v) for k, v in FIGURES.items()}


if __name__ == "__main__":
    main()
