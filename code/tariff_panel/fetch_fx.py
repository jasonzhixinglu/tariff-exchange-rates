"""Daily bilateral USD exchange rates and controls for the tariff panel -> data/tariff_panel/raw/.

Baseline panel: 14 major U.S. trading partners with a floating or managed currency quoted in the
Federal Reserve H.10 release (FRED, noon New York buying rates, one consistent time stamp):
  CNY DEXCHUS, EUR DEXUSEU (inverted), CAD DEXCAUS, MXN DEXMXUS, JPY DEXJPUS, KRW DEXKOUS,
  TWD DEXTAUS, INR DEXINUS, GBP DEXUSUK (inverted), CHF DEXSZUS, BRL DEXBZUS, AUD DEXUSAL (inverted),
  THB DEXTHUS, MYR DEXMAUS.
Robustness only: TRY from the BIS daily series (WS_XRU, different time stamp). Vietnam, a large
2025 target, has no free daily series and is excluded.
Controls: FRED VIXCLS and DGS10, ECB euro-area AAA 10-year spot yield.
All rates are stored as foreign currency per USD; e = 100 log(rate), so an increase is a USD
appreciation.
"""
import hashlib
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from panel_paths import RAW  # noqa: E402

S, E = "2017-06-01", "2025-09-30"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=%s&cosd=" + S + "&coed=" + E
# currency -> (partner group, FRED id, quoted as USD per unit of foreign currency)
CURRENCIES = {
    "CNY": ("CHN", "DEXCHUS", False), "EUR": ("EU", "DEXUSEU", True), "CAD": ("CAN", "DEXCAUS", False),
    "MXN": ("MEX", "DEXMXUS", False), "JPY": ("JPN", "DEXJPUS", False), "KRW": ("KOR", "DEXKOUS", False),
    "TWD": ("TWN", "DEXTAUS", False), "INR": ("IND", "DEXINUS", False), "GBP": ("GBR", "DEXUSUK", True),
    "CHF": ("CHE", "DEXSZUS", False), "BRL": ("BRA", "DEXBZUS", False), "AUD": ("AUS", "DEXUSAL", True),
    "THB": ("THA", "DEXTHUS", False), "MYR": ("MYS", "DEXMAUS", False),
}
EXTRA = {"TRY": ("TUR", "bis_TRY")}
SERIES = dict({"fred_%s" % v[1]: FRED % v[1] for v in CURRENCIES.values()},
              fred_VIXCLS=FRED % "VIXCLS", fred_DGS10=FRED % "DGS10",
              ecb_EA_AAA_10Y=("https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_10Y"
                              "?startPeriod=%s&endPeriod=%s&format=csvdata" % (S, E)),
              bis_TRY="https://stats.bis.org/api/v1/data/WS_XRU/D.TR.TRY.A?startPeriod=%s&endPeriod=%s&format=csv" % (S, E))
FX = os.path.join(RAW, "fx")


def _get(url):
    for k in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research data download)"})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception as e:  # transient resets from FRED
            if k == 4:
                raise
            print("  retry", url[:70], e)
            time.sleep(5 * (k + 1))


def fetch(refresh=False):
    os.makedirs(FX, exist_ok=True)
    man = []
    for name, url in SERIES.items():
        path = os.path.join(FX, name + ".csv")
        if refresh or not os.path.exists(path):
            data = _get(url)
            with open(path, "wb") as f:
                f.write(data)
            print("downloaded", name)
        with open(path, "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        man.append(dict(name=name, url=url, file="fx/%s.csv" % name, sha256=h,
                        checked_utc=datetime.now(timezone.utc).strftime("%Y-%m-%d")))
    pd.DataFrame(man).to_csv(os.path.join(FX, "manifest.csv"), index=False)


def _fred(sid):
    d = pd.read_csv(os.path.join(FX, "fred_%s.csv" % sid), na_values=".")
    return d.set_index(pd.to_datetime(d.iloc[:, 0])).iloc[:, 1].astype(float)


def load(extra=False):
    """Business-day panel (2017-06-01..2025-09-30): e_<CCY> = 100 log(foreign per USD), controls.
    Gaps (holidays) are forward-filled for at most 3 business days."""
    cols = {}
    for c, (_, sid, inv) in CURRENCIES.items():
        x = _fred(sid)
        cols["e_" + c] = 100 * np.log(1 / x if inv else x)
    if extra:
        b = pd.read_csv(os.path.join(FX, "bis_TRY.csv"))
        cols["e_TRY"] = 100 * np.log(b.set_index(pd.to_datetime(b["TIME_PERIOD"]))["OBS_VALUE"].astype(float))
    ecb = pd.read_csv(os.path.join(FX, "ecb_EA_AAA_10Y.csv"))
    cols["vix"] = _fred("VIXCLS")
    cols["us10y"] = _fred("DGS10")
    cols["ea10y"] = ecb.set_index(pd.to_datetime(ecb["TIME_PERIOD"]))["OBS_VALUE"].astype(float)
    df = pd.DataFrame(cols).sort_index()
    cal = pd.bdate_range(S, E)
    df = df.reindex(cal).ffill(limit=3)
    df["yd"] = df["us10y"] - df["ea10y"]
    return df


def main(argv=None):
    fetch(refresh="--refresh" in (argv or sys.argv[1:]))
    d = load(extra=True)
    print(d.describe().T[["count", "min", "max"]].round(2))


if __name__ == "__main__":
    main()
