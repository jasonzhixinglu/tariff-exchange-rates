"""Download the daily financial-market data for the financial-controls follow-up -> data/tariff_fincontrols/raw/.

Sources (all public, no key; see README for timing of each series):
  U.S.          FRED DGS2, DGS10 (Treasury constant maturity, H.15), VIXCLS (Cboe close), SP500
                (S&P Dow Jones, close; FRED keeps 10 years only) and the S&P 500 index from Yahoo
                Finance (^GSPC, close) for the pre-sample.
  Euro area     ECB AAA euro-area government spot yields, 2y and 10y (YC dataflow).
  UK            Bank of England nominal government liability curve, daily spot (GLC archive).
  Canada        Bank of Canada Valet, benchmark bond yields 2y and 10y.
  Japan         Ministry of Finance JGB constant-maturity yields (jgbcme_all.csv).
  Switzerland   SNB spot interest rates of Confederation bonds (cube rendoblid).
  China         ChinaBond government curve 10y (official); 2y point via the eastmoney API (fin_extra.py).
  Australia     RBA table F2, 2y and 10y.
  FX            FRED H.10 noon buying rates for the 14 panel currencies, 2014-2021 (pre-sample for
                the normal financial comovement regressions; identical to the panel's series on overlap).
A manifest with URLs and SHA-256 hashes is written to raw/manifest.csv.
"""
import hashlib
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fc_common import RAW  # noqa: E402

S, E = "2014-01-01", "2021-12-31"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=%s&cosd=" + S + "&coed=" + E
ECB = ("https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_%s"
       "?startPeriod=" + S + "&endPeriod=" + E + "&format=csvdata")
FX_IDS = ["DEXCHUS", "DEXUSEU", "DEXCAUS", "DEXMXUS", "DEXJPUS", "DEXKOUS", "DEXTAUS", "DEXINUS", "DEXUSUK",
          "DEXSZUS", "DEXBZUS", "DEXUSAL", "DEXTHUS", "DEXMAUS"]

SOURCES = dict(
    {"fred_%s" % s: FRED % s for s in ["DGS2", "DGS10", "VIXCLS", "SP500"] + FX_IDS},
    ecb_AAA_2Y=ECB % "2Y", ecb_AAA_10Y=ECB % "10Y",
    boc_benchmark=("https://www.bankofcanada.ca/valet/observations/BD.CDN.2YR.DQ.YLD,BD.CDN.10YR.DQ.YLD/csv"
                   "?start_date=" + S + "&end_date=" + E),
    mof_jgb="https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv",
    snb_rendoblid="https://data.snb.ch/api/cube/rendoblid/data/csv/en",
    boe_glc_nominal="https://www.bankofengland.co.uk/-/media/boe/files/statistics/yield-curves/glcnominalddata.zip",
)
EXT = {"boe_glc_nominal": ".zip"}
from fin_extra import SOURCES as EXTRA_SOURCES  # noqa: E402  name -> (url, extension): ChinaBond, eastmoney, RBA


def _get(url):
    for k in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research data download)"})
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if k == 4:
                raise
            print("  retry", url[:80], e)
            time.sleep(5 * (k + 1))


def path_of(name):
    ext = EXT.get(name, EXTRA_SOURCES.get(name, (None, ".csv"))[1])
    return os.path.join(RAW, name + ext)


def fetch_yahoo_spx():
    """S&P 500 daily close from Yahoo Finance (pre-sample coverage; FRED SP500 only keeps 10 years)."""
    import yfinance as yf
    p = os.path.join(RAW, "yahoo_GSPC.csv")
    if not os.path.exists(p):
        d = yf.download("^GSPC", start=S, end="2022-01-01", interval="1d", auto_adjust=False, progress=False)
        d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
        d[["Close"]].to_csv(p)
    return p


def fetch(refresh=False):
    man = []
    allsrc = dict(SOURCES, **{k: v[0] for k, v in EXTRA_SOURCES.items()})
    for name, url in allsrc.items():
        p = path_of(name)
        if refresh or not os.path.exists(p):
            data = _get(url)
            with open(p, "wb") as f:
                f.write(data)
            print("downloaded", name, len(data))
        man.append((name, url, p))
    man.append(("yahoo_GSPC", "yfinance ^GSPC 1d", fetch_yahoo_spx()))
    rows = []
    for name, url, p in man:
        with open(p, "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        rows.append("%s,%s,%s,%s,%s" % (name, '"%s"' % url, os.path.basename(p), h,
                                        datetime.now(timezone.utc).strftime("%Y-%m-%d")))
    with open(os.path.join(RAW, "manifest.csv"), "w") as f:
        f.write("name,url,file,sha256,checked_utc\n" + "\n".join(rows) + "\n")


if __name__ == "__main__":
    fetch(refresh="--refresh" in sys.argv[1:])
