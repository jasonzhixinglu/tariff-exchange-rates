"""Hourly FX and market data for the 2025 event analysis (Yahoo Finance via yfinance).

Yahoo serves 1-hour bars only for the last 730 days, so the cache in data/tariff_followup/raw/hourly/
is the reproducible input: once fetched, everything downstream runs offline from it.

    python code/tariff_followup/fx_hourly.py            # fetch anything missing
    python code/tariff_followup/fx_hourly.py --refresh  # re-download

Bars are stamped with their start time (UTC); we use the bar close and stamp it at the bar END
(start + 1h), so a quote stamped t is the last price observed at or before t.
e_c = 100 log(foreign currency per USD): increase = USD appreciation (same convention as the panel).
"""
import os
import sys
import time

import numpy as np
import pandas as pd

import fu_common as F

RAWH = os.path.join(F.RAW, "hourly")
os.makedirs(RAWH, exist_ok=True)
START, END = "2024-12-16", "2025-09-30"

# panel currency -> (Yahoo ticker, invert: ticker quotes USD per foreign unit)
FX = {"CNY": ("CNY=X", False), "EUR": ("EURUSD=X", True), "CAD": ("CAD=X", False), "MXN": ("MXN=X", False),
      "JPY": ("JPY=X", False), "KRW": ("KRW=X", False), "TWD": ("TWD=X", False), "INR": ("INR=X", False),
      "GBP": ("GBPUSD=X", True), "CHF": ("CHF=X", False), "BRL": ("BRL=X", False), "AUD": ("AUDUSD=X", True),
      "THB": ("THB=X", False), "MYR": ("MYR=X", False)}
EXTRA = {"CNH": ("CNH=X", False), "DXY": ("DX-Y.NYB", False), "ES": ("ES=F", False), "TNX": ("^TNX", False)}


def fetch(refresh=False):
    import yfinance as yf
    man = []
    for name, (tk, inv) in {**FX, **EXTRA}.items():
        path = os.path.join(RAWH, "%s.csv" % name)
        if os.path.exists(path) and not refresh:
            continue
        for attempt in range(3):
            try:
                d = yf.download(tk, start=START, end=END, interval="1h", progress=False, auto_adjust=False)
                break
            except Exception as e:  # noqa: BLE001
                print("  retry", tk, e)
                time.sleep(3)
        if isinstance(d.columns, pd.MultiIndex):
            d.columns = d.columns.get_level_values(0)
        d = d[["Open", "High", "Low", "Close"]].dropna()
        d.index = pd.to_datetime(d.index, utc=True)
        d.index.name = "bar_start_utc"
        d.to_csv(path)
        man.append(dict(series=name, ticker=tk, inverted=inv, n_bars=len(d), first=d.index.min(), last=d.index.max(),
                        retrieved=pd.Timestamp.now(tz="UTC").isoformat()))
        print("  %s %s: %d bars" % (name, tk, len(d)))
    if man:
        mp = os.path.join(RAWH, "manifest.csv")
        old = pd.read_csv(mp) if os.path.exists(mp) else pd.DataFrame()
        new = pd.DataFrame(man)
        if len(old):
            old = old[~old["series"].isin(new["series"])]
        pd.concat([old, new]).to_csv(mp, index=False)


def load():
    """Hourly quotes stamped at bar end (UTC). Returns DataFrame with e_<CCY> (100 log foreign per USD)
    for the 14 panel currencies and CNH, plus DXY (index), ES (S&P 500 futures, 100 log), TNX (10y
    yield, %)."""
    out = {}
    for name, (tk, inv) in {**FX, **EXTRA}.items():
        d = pd.read_csv(os.path.join(RAWH, "%s.csv" % name), index_col=0, parse_dates=True)
        s = d["Close"].astype(float)
        s.index = pd.to_datetime(s.index, utc=True) + pd.Timedelta(hours=1)
        s = s[~s.index.duplicated(keep="last")]
        if name in FX or name == "CNH":
            out["e_" + name] = (-1 if inv else 1) * 100 * np.log(s)
        elif name in ("DXY", "ES"):
            out[name] = 100 * np.log(s)
        else:
            out[name] = s / 10 if s.median() > 20 else s  # ^TNX quoted as 10x yield in some feeds
    return pd.DataFrame(out).sort_index()


if __name__ == "__main__":
    fetch(refresh="--refresh" in sys.argv)
    h = load()
    print(h.notna().sum())
