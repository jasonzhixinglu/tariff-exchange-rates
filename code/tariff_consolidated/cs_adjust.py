"""Financial adjustment of exchange rates (baseline outcome of the report), for 2018-20 and 2025.

Specification D of code/tariff_fincontrols/adjust.py, unchanged: per currency, the daily change is regressed on the
current and lagged daily changes of the 2y and 10y yield differentials, the VIX and the S&P 500 on non-announcement
days; the cumulated fitted component Phi is subtracted from the log exchange rate.
  base      loadings trained 2014-02..2021-12, event windows excluded (baseline; also applied to 2025)
  pre       trained 2014-2017 only (strictly before the sample)
  ex2020    without 2020-02-15..2020-06-30
  lag0      contemporaneous factors only
  y2224     trained 2022-01..2024-12 (2025 only)
The loadings are always those of the baseline event calendar, whatever the estimation set.
"""
import glob
import json
import os
import sys
import zipfile
import io

import numpy as np
import pandas as pd

import cs_common as C
from cs_common import F

sys.path.insert(0, os.path.join(C.ROOT, "code", "tariff_fincontrols"))
import adjust as AD  # noqa: E402
import fin_data as FD  # noqa: E402
import fin_extra as FE  # noqa: E402

RAW = os.path.join(C.DATA, "raw")
VARIANTS = {"base": {}, "pre": dict(end="2017-12-31"), "ex2020": dict(exclude=[("2020-02-15", "2020-06-30")]),
            "lag0": dict(lags=(0,))}
_W = {}


def setup():
    if "fin" not in _W:
        fin = FD.load()
        _W.update(fin=fin, cov=FD.covered_set(fin), ev=F.events(F.data()))
    return _W["fin"], _W["cov"], _W["ev"]


def days(**kw):
    fin, cov, ev = setup()
    return AD.train_days(fin, ev, **kw)


def phi(variant="base", boot=None):
    """Phi on the calendar of F.fx() (rows) x 14 currencies; boot = seed of a block-bootstrap draw."""
    key = ("phi", variant, boot)
    if key not in _W or boot is not None:
        fin, cov, ev = setup()
        opt = dict(VARIANTS[variant])
        lags = opt.pop("lags", (0, 1))
        d = days(**opt)
        if boot is None:
            B, _ = AD.fit_loadings(fin, cov, d, lags)
        else:
            rng = np.random.default_rng(20180301 + boot)
            B = AD.fit_loadings_idx(fin, cov, AD.block_bootstrap_days(d, rng), lags)
        P = AD.phi_matrix(fin, cov, B, F.fx().index, lags)
        if boot is not None:
            return P
        _W[key] = P
    return _W[key]


def adjusted(D, variant="base", boot=None):
    """Copy of the panel Data object with the adjusted outcome (own-lag controls: original rates)."""
    assert list(D.ccy) == AD.C.CCY
    return AD.outcome_data(D, D.L - phi(variant, boot))


# --------------------------------------------------------------------------- 2025
def fin2025():
    """Financial panel 2021-10..2025-09 from the extension files; same definitions as fin_data.load_raw."""
    if "fin25" in _W:
        return _W["fin25"]
    old = FD.RAW
    years, fx = FE.YEARS, AD.C.CCY
    FD.RAW, FE.YEARS = RAW, range(2021, 2026)
    try:
        cols = {"us2": FD._fred("DGS2"), "us10": FD._fred("DGS10"), "vix": FD._fred("VIXCLS"), "spx": 100 * np.log(FD._fred("SP500"))}
        y = {"EUR": (FD._ecb("2Y"), FD._ecb("10Y")), "CAD": FD._boc(), "JPY": FD._mof(), "CHF": FD._snb(), "GBP": _boe25()}
        y.update(FE.load(RAW))
        for c, (a, b) in y.items():
            cols["y2_" + c], cols["y10_" + c] = a, b
        for c, (sid, inv) in FD.FX_IDS.items():
            x = FD._fred(sid)
            cols["e_" + c] = 100 * np.log(1 / x if inv else x)
    finally:
        FD.RAW, FE.YEARS = old, years
    raw = pd.DataFrame(cols).sort_index()
    cal = pd.bdate_range("2021-10-01", "2025-09-30")
    raw = raw.reindex(cal)
    fixed = raw["e_JPY"].notna()
    last = {c: raw[c].last_valid_index() for c in raw}
    out = raw.copy()
    for c in raw:
        out[c] = raw[c].ffill(limit=FD.FFILL_YIELD if c.startswith(("y2_", "y10_")) else FD.FFILL)
    _W["fin25"] = (out, fixed, last)
    return _W["fin25"]


def loadings25(which="base"):
    """Loadings applied to 2025: 'base' (2014-21, as in 2018-20) or 'y2224' (trained on 2022-24)."""
    fin, cov, ev = setup()
    if which == "base":
        return AD.fit_loadings(fin, cov, days())[0]
    o, fixed, _ = fin2025()
    d = pd.Series((o.index >= "2022-01-01") & (o.index <= "2024-12-31") & fixed.values, index=o.index)
    return AD.fit_loadings(o, cov, d)[0]


def phi25(which="base"):
    """Phi on the calendar of F.fx() for 2025 (NaN before 2022 and where a factor is missing)."""
    key = ("phi25", which)
    if key not in _W:
        o, _, _ = fin2025()
        _W[key] = AD.phi_matrix(o, setup()[1], loadings25(which), F.fx().index)
    return _W[key]


def fit25():
    """R2 of the financial component out of sample, outside announcement windows."""
    o, fixed, _ = fin2025()
    cov = setup()[1]
    ev = F.events(F.data(sample="2025"))
    rows = []
    for lab, a, b in (("2022-24", "2022-01-01", "2024-12-31"), ("2025, announcement windows excluded", "2025-01-02", "2025-07-31"),
                      ("2025, all days", "2025-01-02", "2025-07-31")):
        m = (o.index >= a) & (o.index <= b) & fixed.values
        if "excluded" in lab:
            m &= ~AD.event_mask(o.index, ev, 1, 2)
        for w in ("base", "y2224"):
            for r in AD.r2_table(o, cov, loadings25(w), pd.Series(m, index=o.index), lab):
                rows.append(dict(r, loadings=w))
    return pd.DataFrame(rows)


def _boe25():
    """2016 to 2024 from the archive; 2025 sheets if the archive contains them."""
    z = zipfile.ZipFile(os.path.join(RAW, "boe_glc_nominal.zip"))
    out = []
    for nm in z.namelist():
        tail = nm.split("_")[-1]
        if not ("2016 to 2024" in tail or "2025" in tail):
            continue
        x = pd.read_excel(io.BytesIO(z.open(nm).read()), sheet_name="4. spot curve", header=None)
        yrs = x.iloc[3, 1:].astype(float).values
        d = x.iloc[5:]
        d = d[pd.to_datetime(d[0], errors="coerce").notna()]
        c2, c10 = (1 + int(np.where(np.isclose(yrs, m))[0][0]) for m in (2.0, 10.0))
        out.append(pd.DataFrame({"a": d[c2].astype(float).values, "b": d[c10].astype(float).values}, index=pd.to_datetime(d[0])))
    b = pd.concat(out).sort_index()
    b = b[~b.index.duplicated()]
    return b["a"], b["b"]


if __name__ == "__main__":
    o, fixed, last = fin2025()
    print(pd.Series(last).astype(str).to_string())
    print(o.loc["2025-01":"2025-08"].isna().sum())
