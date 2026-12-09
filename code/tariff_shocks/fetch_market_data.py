"""Download daily market data for the Figure 3 local projections -> data/tariff_shocks/raw/market/.

Series (2017-06-01 to 2021-06-30):
  BIS WS_EER daily nominal broad effective exchange rates: US, CN, XM (euro area)
  FRED DEXCHUS  CNY per USD, noon NY buying rate (proxy for the authors' CNH/USD; no free CNH history)
  FRED DEXUSEU  USD per EUR, noon NY buying rate (EUR per USD = 1 / DEXUSEU)
  FRED VIXCLS   VIX
  FRED DGS10    U.S. 10-year Treasury yield
  ECB YC        euro-area AAA government 10-year spot yield (proxy for the EU leg of the yield differential)
Not available from free sources (documented, not used): the Stavrakeva-Tang macro-news index,
Du-Tepper-Verdelhan 3-month CIP deviations, a daily China 10-year yield, CNH history.
"""
import hashlib
import io
import os
import sys
import urllib.request
from datetime import datetime, timezone

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import RAW  # noqa: E402

S, E = "2017-06-01", "2021-06-30"
MARKET = os.path.join(RAW, "market")
SERIES = {
    "bis_neer_US": "https://stats.bis.org/api/v1/data/WS_EER/D.N.B.US?startPeriod=%s&endPeriod=%s&format=csv" % (S, E),
    "bis_neer_CN": "https://stats.bis.org/api/v1/data/WS_EER/D.N.B.CN?startPeriod=%s&endPeriod=%s&format=csv" % (S, E),
    "bis_neer_XM": "https://stats.bis.org/api/v1/data/WS_EER/D.N.B.XM?startPeriod=%s&endPeriod=%s&format=csv" % (S, E),
    "fred_DEXCHUS": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXCHUS&cosd=%s&coed=%s" % (S, E),
    "fred_DEXUSEU": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXUSEU&cosd=%s&coed=%s" % (S, E),
    "fred_VIXCLS": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS&cosd=%s&coed=%s" % (S, E),
    "fred_DGS10": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=%s&coed=%s" % (S, E),
    "ecb_EA_AAA_10Y": ("https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_10Y"
                       "?startPeriod=%s&endPeriod=%s&format=csvdata" % (S, E)),
}


def fetch(refresh=False):
    os.makedirs(MARKET, exist_ok=True)
    man = []
    for name, url in SERIES.items():
        path = os.path.join(MARKET, name + ".csv")
        if refresh or not os.path.exists(path):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research data download)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            with open(path, "wb") as f:
                f.write(data)
            print("downloaded", name)
        with open(path, "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        man.append(dict(name=name, url=url, file=os.path.relpath(path, RAW).replace("\\", "/"), sha256=h,
                        checked_utc=datetime.now(timezone.utc).strftime("%Y-%m-%d")))
    pd.DataFrame(man).to_csv(os.path.join(MARKET, "manifest.csv"), index=False)


def load():
    """Daily market panel indexed by date (calendar days with observations)."""
    def bis(code):
        d = pd.read_csv(os.path.join(MARKET, "bis_neer_%s.csv" % code))
        return d.set_index(pd.to_datetime(d["TIME_PERIOD"]))["OBS_VALUE"].astype(float)

    def fred(sid):
        d = pd.read_csv(os.path.join(MARKET, "fred_%s.csv" % sid), na_values=".")
        return d.set_index(pd.to_datetime(d.iloc[:, 0])).iloc[:, 1].astype(float)

    ecb = pd.read_csv(os.path.join(MARKET, "ecb_EA_AAA_10Y.csv"))
    ecb = ecb.set_index(pd.to_datetime(ecb["TIME_PERIOD"]))["OBS_VALUE"].astype(float)
    df = pd.DataFrame({"neer_usd": bis("US"), "neer_cny": bis("CN"), "neer_eur": bis("XM"),
                       "cny_per_usd": fred("DEXCHUS"),
                       "eur_per_usd": 1.0 / fred("DEXUSEU"), "vix": fred("VIXCLS"), "us10y": fred("DGS10"),
                       "ea10y": ecb})
    return df.sort_index()


def main(argv=None):
    fetch(refresh="--refresh" in (argv or sys.argv[1:]))
    print(load().describe().T[["count", "mean", "min", "max"]])


if __name__ == "__main__":
    main()
