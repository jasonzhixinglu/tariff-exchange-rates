"""Partner yields beyond the advanced-economy sources (found by the source search documented in README).

  AUD  RBA statistical table F2 (daily capital-market yields, Australian Government 2y FCMYGBAG2D and
       10y FCMYGBAG10D; RBA's assessment of closing yields, Sydney).
  CNY  10y: ChinaBond government bond yield curve (中债国债收益率曲线), official, one file per year.
       2y:  the same ChinaBond curve's 2y point (the official yearly download has no 2y tenor), via the
            eastmoney public data API (series EMM00588704; non-official redistribution). Its 10y series
            (EMM00166466) equals ChinaBond's 10y exactly on every shared date (checked in `check`).
Not used (reasons in the report appendix): TWD (2y benchmark stale on most days), MYR (no 2y; traded
benchmark bonds only), BRL (individual bonds only), MXN, KRW, INR, THB (no keyless daily source).
"""
import glob
import json
import os
import warnings

import pandas as pd

YEARS = range(2014, 2022)
CB_URL = ("https://yield.chinabond.com.cn/cbweb-pbc-web/pbc/historyDown?startDate=%d-01-01&endDate=%d-12-31"
          "&gjqx=0&qxId=ycqx&locale=cn_ZH")
EM_URL = ("https://datacenter.eastmoney.com/api/data/v1/get?reportName=RPTA_WEB_TREASURYYIELD&columns=ALL"
          "&sortColumns=SOLAR_DATE&sortTypes=-1&source=WEB&client=WEB&pageSize=500&pageNumber=%d"
          "&filter=(SOLAR_DATE%%3E%%3D%%272013-12-01%%27)(SOLAR_DATE%%3C%%3D%%272022-01-31%%27)")
SOURCES = dict({"chinabond_%d" % y: (CB_URL % (y, y), ".xlsx") for y in YEARS},
               **{"eastmoney_treasuryyield_p%d" % p: (EM_URL % p, ".json") for p in range(1, 6)},
               rba_f02d=("https://www.rba.gov.au/statistics/tables/xls/f02d.xlsx", ".xlsx"))


def _chinabond(raw):
    out = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for y in YEARS:
            x = pd.read_excel(os.path.join(raw, "chinabond_%d.xlsx" % y))
            x = x[x.iloc[:, 0] == "中债国债收益率曲线"]
            out.append(pd.Series(x["10年"].astype(float).values, index=pd.to_datetime(x["日期"])))
    s = pd.concat(out).sort_index()
    return s[~s.index.duplicated()]


def _eastmoney(raw):
    rows = []
    for p in sorted(glob.glob(os.path.join(raw, "eastmoney_treasuryyield_p*.json"))):
        rows += json.load(open(p, encoding="utf-8"))["result"]["data"]
    d = pd.DataFrame(rows)
    d.index = pd.to_datetime(d["SOLAR_DATE"])
    d = d[~d.index.duplicated()].sort_index()
    return d["EMM00588704"].astype(float).dropna(), d["EMM00166466"].astype(float).dropna()


def _rba(raw):
    a = pd.read_excel(os.path.join(raw, "rba_f02d.xlsx"), header=None)
    hdr = a.index[a.iloc[:, 0].astype(str) == "Series ID"][0]
    ids = a.iloc[hdr].tolist()
    d = a.iloc[hdr + 1:]
    d = d[pd.to_datetime(d[0], errors="coerce").notna()]
    idx = pd.to_datetime(d[0])
    y2 = pd.Series(pd.to_numeric(d[ids.index("FCMYGBAG2D")], errors="coerce").values, index=idx)
    y10 = pd.Series(pd.to_numeric(d[ids.index("FCMYGBAG10D")], errors="coerce").values, index=idx)
    return y2.dropna(), y10.dropna()


def load(raw):
    cb10 = _chinabond(raw)
    em2, _ = _eastmoney(raw)
    return {"CNY": (em2, cb10), "AUD": _rba(raw)}


def check(raw):
    """Max |eastmoney 10y - ChinaBond 10y| on shared dates, and the number of shared dates."""
    cb10 = _chinabond(raw)
    _, em10 = _eastmoney(raw)
    j = pd.concat([cb10, em10], axis=1, join="inner")
    return float((j.iloc[:, 0] - j.iloc[:, 1]).abs().max()), len(j)
