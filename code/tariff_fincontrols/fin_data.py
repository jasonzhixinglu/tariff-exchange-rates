"""Build the daily financial-market panel aligned with the H.10 noon exchange-rate calendar.

Output: data/tariff_fincontrols/intermediate/fin_daily.csv on Monday-Friday business days
2014-01-01..2021-12-31 (the calendar of the tariff panel), columns
  us2, us10            U.S. Treasury constant-maturity yields, % (FRED DGS2, DGS10)
  vix                  Cboe VIX close (FRED VIXCLS)
  spx                  100 x log S&P 500 close (Yahoo ^GSPC; checked against FRED SP500 on overlap)
  y2_<CCY>, y10_<CCY>  partner government yields, % (NaN where no daily source; see COVERAGE)
  e_<CCY>              100 x log(foreign per USD), H.10 noon (for the normal-comovement regressions)
Gaps on local holidays are forward-filled for at most 3 business days, exactly as the exchange
rates in the tariff panel (code/tariff_panel/fetch_fx.load); partner government yields carry the last
close over local market closures of up to 7 business days (Japan's 2019 Golden Week); the number of filled observations is
reported in results/fin_coverage.csv. Nothing else is interpolated; a currency without a daily
source has no yield (it is never proxied by another country's yield).

Differentials: d_j^(m) = y_US^(m) - y_j^(m). Average and relative components use equal weights
over the currencies with a yield source (the yield-covered set), see `components`.
"""
import io
import os
import zipfile

import numpy as np
import pandas as pd

import fc_common as C

RAW = C.RAW
S, E = "2014-01-01", "2021-12-31"
FX_IDS = {"CNY": ("DEXCHUS", False), "EUR": ("DEXUSEU", True), "CAD": ("DEXCAUS", False),
          "MXN": ("DEXMXUS", False), "JPY": ("DEXJPUS", False), "KRW": ("DEXKOUS", False),
          "TWD": ("DEXTAUS", False), "INR": ("DEXINUS", False), "GBP": ("DEXUSUK", True),
          "CHF": ("DEXSZUS", False), "BRL": ("DEXBZUS", False), "AUD": ("DEXUSAL", True),
          "THB": ("DEXTHUS", False), "MYR": ("DEXMAUS", False)}
FFILL = 3          # exchange rates, VIX, S&P 500 (as in the tariff panel)
FFILL_YIELD = 7    # government yields: last close carried over local market closures (e.g. Golden Week)

# timing of each source relative to the noon (12:00 ET) H.10 fixing; 'offset_h' = close minus noon ET
TIMING = [
    ("FX (all)", "FRB H.10 noon buying rates, New York", "12:00 ET", 0),
    ("U.S. 2y/10y", "FRED DGS2/DGS10 (Treasury par curve, bid quotes near 15:30 ET)", "~15:30 ET", 3.5),
    ("VIX", "FRED VIXCLS, Cboe close", "16:15 ET", 4.25),
    ("S&P 500", "Yahoo ^GSPC close (= FRED SP500 on overlap)", "16:00 ET", 4),
    ("EUR 2y/10y", "ECB AAA euro-area spot curve, end of day", "~17:00-18:00 CET = 11:00-12:00 ET", -0.5),
    ("GBP 2y/10y", "Bank of England nominal spot curve (GLC), close of business", "~16:15 London = 11:15 ET", -0.75),
    ("CAD 2y/10y", "Bank of Canada benchmark bond yields, end of day", "late afternoon ET (source does not state the cut-off)", 4),
    ("JPY 2y/10y", "MoF JGB constant-maturity yields, Tokyo close", "~15:00 JST = 01:00-02:00 ET", -10.5),
    ("CHF 2y/10y", "SNB spot rates of Confederation bonds, end of day", "~17:30 CET = 11:30 ET", -0.5),
    ("AUD 2y/10y", "RBA table F2, RBA assessment of closing yields", "~16:30 Sydney = 01:30-02:30 ET", -10),
    ("CNY 2y/10y", "ChinaBond government curve, end of day (2y via eastmoney)", "~17:00 Beijing = 04:00-05:00 ET", -7.5),
]


def _fred(name):
    d = pd.read_csv(os.path.join(RAW, "fred_%s.csv" % name), na_values=".")
    return d.set_index(pd.to_datetime(d.iloc[:, 0])).iloc[:, 1].astype(float)


def _ecb(m):
    d = pd.read_csv(os.path.join(RAW, "ecb_AAA_%s.csv" % m))
    return d.set_index(pd.to_datetime(d["TIME_PERIOD"]))["OBS_VALUE"].astype(float)


def _boc():
    with open(os.path.join(RAW, "boc_benchmark.csv"), encoding="utf-8-sig") as f:
        txt = f.read()
    body = txt[txt.index('"OBSERVATIONS"') + len('"OBSERVATIONS"'):].strip()
    d = pd.read_csv(io.StringIO(body))
    d = d.set_index(pd.to_datetime(d["date"]))
    return d["BD.CDN.2YR.DQ.YLD"].astype(float), d["BD.CDN.10YR.DQ.YLD"].astype(float)


def _mof():
    d = pd.read_csv(os.path.join(RAW, "mof_jgb.csv"), skiprows=1, na_values="-")
    d = d.set_index(pd.to_datetime(d["Date"], format="%Y/%m/%d"))
    return d["2Y"].astype(float), d["10Y"].astype(float)


def _snb():
    d = pd.read_csv(os.path.join(RAW, "snb_rendoblid.csv"), sep=";", skiprows=3)
    d["Date"] = pd.to_datetime(d["Date"])
    p = d.pivot_table(index="Date", columns="D0", values="Value", aggfunc="first")
    return p["2J"].astype(float), p["10J0"].astype(float)


def _boe():
    z = zipfile.ZipFile(os.path.join(RAW, "boe_glc_nominal.zip"))
    out = []
    for nm in z.namelist():
        yr = nm.split("_")[-1]
        if not any(k in yr for k in ("2005 to 2015", "2016 to 2024")):
            continue
        x = pd.read_excel(io.BytesIO(z.open(nm).read()), sheet_name="4. spot curve", header=None)
        yrs = x.iloc[3, 1:].astype(float).values
        dat = x.iloc[5:].copy()
        dat = dat[pd.to_datetime(dat[0], errors="coerce").notna()]
        idx = pd.to_datetime(dat[0])
        c2, c10 = 1 + int(np.where(np.isclose(yrs, 2.0))[0][0]), 1 + int(np.where(np.isclose(yrs, 10.0))[0][0])
        out.append(pd.DataFrame({"y2": dat[c2].astype(float).values, "y10": dat[c10].astype(float).values}, index=idx))
    b = pd.concat(out).sort_index()
    b = b[~b.index.duplicated()]
    return b["y2"], b["y10"]


def _extra():
    """Partner yields found by the source search (see README). Returns {ccy: (y2, y10)}."""
    import fin_extra
    return fin_extra.load(RAW)


def load_raw():
    cal = pd.bdate_range(S, E)
    cols = {"us2": _fred("DGS2"), "us10": _fred("DGS10"), "vix": _fred("VIXCLS")}
    spx = pd.read_csv(os.path.join(RAW, "yahoo_GSPC.csv"), index_col=0, parse_dates=True)["Close"].astype(float)
    cols["spx"] = 100 * np.log(spx)
    cols["spx_fred"] = 100 * np.log(_fred("SP500"))
    yields = {"EUR": (_ecb("2Y"), _ecb("10Y")), "CAD": _boc(), "JPY": _mof(), "CHF": _snb(), "GBP": _boe()}
    yields.update(_extra())
    for c, (y2, y10) in yields.items():
        cols["y2_" + c], cols["y10_" + c] = y2, y10
    for c, (sid, inv) in FX_IDS.items():
        x = _fred(sid)
        cols["e_" + c] = 100 * np.log(1 / x if inv else x)
    raw = pd.DataFrame(cols).sort_index()
    raw = raw[(raw.index >= S) & (raw.index <= E)]
    on_cal = raw.reindex(cal)
    filled = on_cal.copy()
    for c in filled.columns:
        lim = FFILL_YIELD if c.startswith(("y2_", "y10_")) else FFILL
        filled[c] = on_cal[c].ffill(limit=lim)
    return on_cal, filled


def coverage(on_cal, filled):
    rows = []
    win = (filled.index >= "2017-06-01") & (filled.index <= "2021-03-31")
    for c in filled.columns:
        x, x0 = filled[c], on_cal[c]
        nn = x.dropna()
        rows.append(dict(series=c, first=str(nn.index.min().date()) if len(nn) else "", last=str(nn.index.max().date()) if len(nn) else "",
                         n_obs_2017_06_2021_03=int(x0[win].notna().sum()), n_ffilled_2017_06_2021_03=int((x[win].notna() & x0[win].isna()).sum()),
                         n_missing_after_ffill_2017_06_2021_03=int(x[win].isna().sum())))
    return pd.DataFrame(rows)


def components(fin, covered, m):
    """Average and relative components of d_j^(m) = y_US^(m) - y_j^(m) over the covered set (equal
    weights). Returns (dbar Series, dtilde DataFrame with columns for covered currencies only)."""
    d = pd.DataFrame({c: fin["us%d" % m] - fin["y%d_%s" % (m, c)] for c in covered})
    dbar = d.mean(axis=1)
    return dbar, d.sub(dbar, axis=0)


def covered_set(fin):
    return [c for c in C.CCY if "y2_" + c in fin and "y10_" + c in fin
            and fin.loc["2017-06-01":"2021-03-31", ["y2_" + c, "y10_" + c]].notna().all().all()]


def load():
    p = C.p_int("fin_daily.csv")
    return pd.read_csv(p, index_col=0, parse_dates=True)


def main():
    on_cal, filled = load_raw()
    filled.to_csv(C.p_int("fin_daily.csv"))
    cov = coverage(on_cal, filled)
    C.save(cov, "fin_coverage.csv")
    C.save(pd.DataFrame(TIMING, columns=["series", "source", "observation_time", "offset_vs_noon_ET_hours"]), "fin_timing.csv")
    # consistency checks against the tariff panel's own inputs
    fx = C.F.fx()
    chk = []
    for c in C.CCY:
        a = filled["e_" + c].reindex(fx.index).loc["2017-06-01":"2021-12-31"]
        b = fx["e_" + c].loc["2017-06-01":"2021-12-31"]
        chk.append(dict(series="e_" + c, max_abs_diff_vs_panel=float((a - b).abs().max())))
    s = filled[["spx", "spx_fred"]].dropna()
    chk.append(dict(series="spx yahoo vs FRED (log pts)", max_abs_diff_vs_panel=float((s["spx"] - s["spx_fred"]).abs().max())))
    v = filled["vix"].reindex(fx.index).loc["2017-06-01":"2021-12-31"] - fx["vix"].loc["2017-06-01":"2021-12-31"]
    chk.append(dict(series="vix vs panel", max_abs_diff_vs_panel=float(v.abs().max())))
    import fin_extra
    mx, n = fin_extra.check(RAW)
    chk.append(dict(series="CNY 10y: eastmoney vs ChinaBond (%d shared dates)" % n, max_abs_diff_vs_panel=mx))
    C.save(pd.DataFrame(chk), "fin_consistency.csv")
    print(cov.to_string())
    print(pd.DataFrame(chk).to_string())
    print("covered:", covered_set(filled))


if __name__ == "__main__":
    main()
