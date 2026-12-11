"""Download the 2022-2025 extension of the financial data used by the financial adjustment.

Same sources and definitions as code/tariff_fincontrols/{fetch_fin,fin_extra}.py, whose raw files end on 2021-12-31
(they are not touched). The extension is only used for the 2025 descriptive analysis.
Files go to data/tariff_consolidated/raw/ with a manifest (URL, SHA-256). Re-run with --refresh to download again.
"""
import hashlib
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

import cs_common as C

RAW = os.path.join(C.DATA, "raw")
S, E = "2021-10-01", "2025-12-31"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=%s&cosd=" + S + "&coed=" + E
ECB = ("https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_%s"
       "?startPeriod=" + S + "&endPeriod=" + E + "&format=csvdata")
CB = ("https://yield.chinabond.com.cn/cbweb-pbc-web/pbc/historyDown?startDate=%d-01-01&endDate=%d-12-31"
      "&gjqx=0&qxId=ycqx&locale=cn_ZH")
EM = ("https://datacenter.eastmoney.com/api/data/v1/get?reportName=RPTA_WEB_TREASURYYIELD&columns=ALL"
      "&sortColumns=SOLAR_DATE&sortTypes=-1&source=WEB&client=WEB&pageSize=500&pageNumber=%d"
      "&filter=(SOLAR_DATE%%3E%%3D%%272021-10-01%%27)(SOLAR_DATE%%3C%%3D%%272025-12-31%%27)")
FX_IDS = ["DEXCHUS", "DEXUSEU", "DEXCAUS", "DEXMXUS", "DEXJPUS", "DEXKOUS", "DEXTAUS", "DEXINUS", "DEXUSUK",
          "DEXSZUS", "DEXBZUS", "DEXUSAL", "DEXTHUS", "DEXMAUS"]
SOURCES = {"fred_%s.csv" % s: FRED % s for s in ["DGS2", "DGS10", "VIXCLS", "SP500"] + FX_IDS}
SOURCES.update({
    "ecb_AAA_2Y.csv": ECB % "2Y", "ecb_AAA_10Y.csv": ECB % "10Y",
    "boc_benchmark.csv": "https://www.bankofcanada.ca/valet/observations/BD.CDN.2YR.DQ.YLD,BD.CDN.10YR.DQ.YLD/csv"
                         "?start_date=" + S + "&end_date=" + E,
    "mof_jgb.csv": "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv",
    "snb_rendoblid.csv": "https://data.snb.ch/api/cube/rendoblid/data/csv/en",
    "boe_glc_nominal.zip": "https://www.bankofengland.co.uk/-/media/boe/files/statistics/yield-curves/glcnominalddata.zip",
    "rba_f02d.xlsx": "https://www.rba.gov.au/statistics/tables/xls/f02d.xlsx",
})
SOURCES.update({"chinabond_%d.xlsx" % y: CB % (y, y) for y in range(2021, 2026)})
SOURCES.update({"eastmoney_treasuryyield_p%d.json" % p: EM % p for p in range(1, 4)})


def get(url):
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research data download)"})
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if k == 3:
                raise
            print("  retry", url[:80], e, flush=True)
            time.sleep(5 * (k + 1))


def main(refresh=False):
    os.makedirs(RAW, exist_ok=True)
    rows = []
    for f, url in SOURCES.items():
        p = os.path.join(RAW, f)
        if refresh or not os.path.exists(p):
            try:
                data = get(url)
            except Exception as e:  # noqa: BLE001
                print("FAILED", f, e, flush=True)
                continue
            with open(p, "wb") as fh:
                fh.write(data)
            print("downloaded", f, len(data), flush=True)
        with open(p, "rb") as fh:
            h = hashlib.sha256(fh.read()).hexdigest()
        rows.append('%s,"%s",%s,%s' % (f, url, h, datetime.now(timezone.utc).strftime("%Y-%m-%d")))
    with open(os.path.join(RAW, "manifest.csv"), "w") as fh:
        fh.write("file,url,sha256,checked_utc\n" + "\n".join(rows) + "\n")


if __name__ == "__main__":
    main("--refresh" in sys.argv[1:])
