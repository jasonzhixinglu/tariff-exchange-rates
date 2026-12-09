"""Readers for the cached raw sources (see fetch_sources.py).

All monetary outputs are in billions of US dollars unless the name says
otherwise. Dates are pandas Timestamps.
"""
import functools
import json
import os
import re
import sys

import numpy as np
import pandas as pd
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import RAW  # noqa: E402

EU28 = ["AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC",
        "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK",
        "SVN", "ESP", "SWE", "GBR"]
EU27 = [c for c in EU28 if c != "GBR"]
GROUPS = {"EU28": EU28, "EU27": EU27}


def expand(codes):
    out = []
    for c in codes:
        out.extend(GROUPS.get(c, [c]))
    return out


def prev_quarter(ts):
    p = pd.Period(ts, "Q") - 1
    return p


# ---------------------------------------------------------------- denominators
@functools.lru_cache(None)
def bea_b021rc():
    d = pd.read_csv(os.path.join(RAW, "bea", "B021RC.csv"))
    d["q"] = pd.PeriodIndex(d["period"].str.replace("Q", "-Q"), freq="Q")
    return d.set_index("q")["B021RC_musd_saar"] / 1000.0


@functools.lru_cache(None)
def imf_bop_gs():
    d = pd.read_csv(os.path.join(RAW, "imf", "bop_q_imports.csv"))
    d = d[(d["INDICATOR"] == "GS") & (d["BOP_ACCOUNTING_ENTRY"] == "DB_T")]
    d["q"] = pd.PeriodIndex(d["TIME_PERIOD"].str.replace("-Q", "Q").str.replace("Q", "-Q"), freq="Q")
    d["bn"] = d["OBS_VALUE"] / 1e9
    return d.set_index(["COUNTRY", "q"])["bn"].sort_index()


@functools.lru_cache(None)
def eurostat_p7():
    j = json.load(open(os.path.join(RAW, "eurostat", "nama_10_gdp_P7.json")))
    ids, sz = j["id"], j["size"]
    inv = {k: {i: v for v, i in j["dimension"][k]["category"]["index"].items()} for k in ids}
    rows = []
    for flat, val in j["value"].items():
        f = int(flat)
        coords = []
        for s in reversed(sz):
            coords.append(f % s)
            f //= s
        lab = {k: inv[k][c] for k, c in zip(ids, coords[::-1])}
        rows.append((lab["geo"], int(lab["time"]), val))
    d = pd.DataFrame(rows, columns=["geo", "year", "meur"])
    return d.set_index(["geo", "year"])["meur"]


@functools.lru_cache(None)
def census_gs_monthly():
    import openpyxl
    wb = openpyxl.load_workbook(os.path.join(RAW, "census", "exhibit_history.xlsx"), read_only=True)
    ws = wb.worksheets[0]
    months = ["January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December"]
    rows, yr = [], None
    for r in ws.iter_rows(values_only=True):
        a = str(r[0]).strip() if r[0] is not None else ""
        if a.isdigit() and len(a) == 4:
            yr = int(a)
            continue
        if a in months and yr and r[7] is not None:
            rows.append((pd.Period("%d-%02d" % (yr, months.index(a) + 1), "M"), r[7]))
    s = pd.Series({p: float(v) for p, v in rows}).sort_index() / 1000.0
    return s


def denominator(economy, ts, convention="author"):
    """Total imports of the imposing economy (USD bn, annual rate) used in eq. (1).

    convention='author' reproduces the conventions recovered from Figure 2;
    convention='usd_quarterly' applies one consistent rule to all economies:
    previous quarter's BOP imports of goods and services x4, USD.
    Returns (value, label).
    """
    ts = pd.Timestamp(ts)
    pq = prev_quarter(ts)
    if economy == "US":
        if convention == "ttm":
            m = census_gs_monthly()
            end = pd.Period(ts, "M") - 1
            return float(m.loc[end - 11:end].sum()), "US BOP goods+services imports, 12 months to %s" % end
        v = float(bea_b021rc().loc[pq])
        return v, "BEA B021RC %s SAAR" % pq
    code = {"CN": "CHN", "CA": "CAN", "EU": "G163", "MX": "MEX", "TR": "TUR"}[economy]
    if economy == "EU" and convention == "author":
        year = min(ts.year, 2024)
        v = float(eurostat_p7().loc[("EA19", year)]) / 1000.0
        return v, "Eurostat EA19 P7 %d, EUR bn used as USD bn (author convention)" % year
    v = 4 * float(imf_bop_gs().loc[(code, pq)])
    return v, "IMF BOP %s G&S imports %s x4" % (code, pq)


# ------------------------------------------------------------------------ FX
@functools.lru_cache(None)
def fx_monthly():
    d = pd.read_csv(os.path.join(RAW, "imf", "er_monthly.csv"))
    d["m"] = pd.PeriodIndex(d["TIME_PERIOD"].str.replace("-M", "-"), freq="M")
    return d.set_index(["COUNTRY", "m"])["OBS_VALUE"]


def to_usd(value, currency, ts):
    if currency in (None, "", "USD") or pd.isna(value):
        return value, None
    code = {"CAD": "CAN", "EUR": "G163"}[currency]
    m = pd.Period(pd.Timestamp(ts), "M")
    rate = float(fx_monthly().loc[(code, m)])  # national currency per USD
    return value / rate, rate


# ------------------------------------------------------------ partner imports
@functools.lru_cache(None)
def imts_us_by_partner():
    d = pd.read_csv(os.path.join(RAW, "imf", "imts_usa_imports_by_partner_monthly.csv"))
    d["m"] = pd.PeriodIndex(d["TIME_PERIOD"].str.replace("-M", "-"), freq="M")
    d["bn"] = d["OBS_VALUE"] / 1e9
    return d.set_index(["COUNTERPART_COUNTRY", "m"])["bn"].sort_index()


@functools.lru_cache(None)
def imts_row_from_us():
    d = pd.read_csv(os.path.join(RAW, "imf", "imts_row_imports_from_us_monthly.csv"))
    d["m"] = pd.PeriodIndex(d["TIME_PERIOD"].str.replace("-M", "-"), freq="M")
    d["bn"] = d["OBS_VALUE"] / 1e9
    return d.set_index(["COUNTRY", "COUNTERPART_COUNTRY", "m"])["bn"].sort_index()


def ttm_window(ts):
    end = pd.Period(pd.Timestamp(ts), "M") - 1
    return end - 11, end


def us_imports_ttm(partner, ts):
    """US imports from partner (or group) over the 12 months before the event month."""
    s = imts_us_by_partner()
    a, b = ttm_window(ts)
    tot = 0.0
    for p in expand([partner]):
        try:
            x = s.loc[p].loc[a:b]
        except KeyError:
            continue
        if len(x) < 12:
            return np.nan
        tot += float(x.sum())
    return tot


def row_imports_from_us_ttm(reporter, ts):
    code = {"CN": "CHN", "CHN": "CHN", "CA": "CAN", "CAN": "CAN", "EU": "G998", "EA": "G163",
            "MX": "MEX", "MEX": "MEX", "TR": "TUR", "TUR": "TUR"}[reporter]
    s = imts_row_from_us()
    a, b = ttm_window(ts)
    x = s.loc[(code, "USA")].loc[a:b]
    return float(x.sum()) if len(x) == 12 else np.nan


# ------------------------------------------------------------- HS proxies
@functools.lru_cache(None)
def comtrade_partner_iso():
    j = json.load(open(os.path.join(RAW, "comtrade", "partnerAreas.json"), encoding="utf-8"))
    rows = j.get("results", j)
    m = {}
    for r in rows:
        code = r.get("PartnerCode", r.get("id"))
        iso = r.get("PartnerCodeIsoAlpha3") or r.get("partnerCodeIsoAlpha3")
        if code is not None and iso:
            m[int(code)] = iso
    m[490] = "TWN"   # 'Other Asia, nes' = Taiwan in UN Comtrade
    m[0] = "WLD"
    m[251] = "FRA"   # France incl. Monaco
    m[699] = "IND"
    m[842] = "USA"
    m[757] = "CHE"
    m[579] = "NOR"
    return m


@functools.lru_cache(None)
def comtrade_proxy():
    d = pd.read_csv(os.path.join(RAW, "comtrade", "us_imports_product_proxies.csv"))
    iso = comtrade_partner_iso()
    d["partner"] = d["partnerCode"].map(iso)
    d["bn"] = d["value_usd"] / 1e9
    g = d.groupby(["year", "group", "partner"])["bn"].sum()
    return g


def proxy_values(groups, year, only=None, except_=None):
    """Partner -> USD bn for the sum of proxy groups (World row excluded)."""
    g = comtrade_proxy()
    tot = None
    for grp in groups:
        s = g.loc[(year, grp)]
        tot = s if tot is None else tot.add(s, fill_value=0)
    world = float(tot.get("WLD", np.nan))
    tot = tot.drop(labels=[k for k in tot.index if k in ("WLD",) or str(k).startswith(("X", "_"))],
                   errors="ignore")
    if only:
        tot = tot.reindex(expand(only)).dropna()
    if except_:
        tot = tot.drop(labels=[k for k in expand(except_) if k in tot.index])
    return tot[tot > 0], world


# --------------------------------------------------------------- Annex I
@functools.lru_cache(None)
def annex1_rates():
    """Country -> reciprocal tariff rate (%) from Annex I of EO 14257."""
    doc = pymupdf.open(os.path.join(RAW, "fedreg", "WH_Annex_I_2025-04-02.pdf"))
    rows = []
    for page in doc:
        words = page.get_text("words")
        rates, name_words = [], []
        for w in words:
            x0, y0, x1, y1, t = w[:5]
            if re.fullmatch(r"\d+%", t):
                rates.append(((y0 + y1) / 2, int(t[:-1])))
            elif x0 < 300 and t not in ("Country", "ANNEX", "I", "Reciprocal", "Tariff,", "Adjusted"):
                name_words.append(((y0 + y1) / 2, x0, t))
        rates = sorted(rates)
        # each name word belongs to the rate row with the nearest vertical centre
        # (handles names that wrap onto two lines, e.g. 'Democratic Republic of the / Congo')
        buckets = {i: [] for i in range(len(rates))}
        for yc, x0, t in name_words:
            i = int(np.argmin([abs(yc - ry) for ry, _ in rates]))
            buckets[i].append((round(yc), x0, t))
        for i, (_, r) in enumerate(rates):
            name = " ".join(t for _, _, t in sorted(buckets[i]))
            if not name:
                raise RuntimeError("Annex I parse: rate without a country name")
            rows.append((name, r))
    name_iso = {
        "Algeria": "DZA", "Angola": "AGO", "Bangladesh": "BGD", "Bosnia and Herzegovina": "BIH",
        "Botswana": "BWA", "Brunei": "BRN", "Cambodia": "KHM", "Cameroon": "CMR", "Chad": "TCD",
        "China": "CHN", "Democratic Republic of the Congo": "COD",
        "Equatorial Guinea": "GNQ", "European Union": "EU27", "Falkland Islands": "FLK", "Fiji": "FJI",
        "Guyana": "GUY", "India": "IND", "Indonesia": "IDN", "Iraq": "IRQ", "Israel": "ISR",
        "Japan": "JPN", "Jordan": "JOR", "Kazakhstan": "KAZ", "Laos": "LAO", "Lesotho": "LSO",
        "Libya": "LBY", "Liechtenstein": "LIE", "Madagascar": "MDG", "Malawi": "MWI",
        "Malaysia": "MYS", "Mauritius": "MUS", "Moldova": "MDA", "Mozambique": "MOZ",
        "Myanmar (Burma)": "MMR", "Namibia": "NAM", "Nauru": "NRU", "Nicaragua": "NIC",
        "Nigeria": "NGA", "North Macedonia": "MKD", "Norway": "NOR", "Pakistan": "PAK",
        "Philippines": "PHL", "Serbia": "SRB", "South Africa": "ZAF", "South Korea": "KOR",
        "Sri Lanka": "LKA", "Switzerland": "CHE", "Syria": "SYR", "Taiwan": "TWN", "Thailand": "THA",
        "Tunisia": "TUN", "Vanuatu": "VUT", "Venezuela": "VEN", "Vietnam": "VNM", "Zambia": "ZMB",
        "Zimbabwe": "ZWE"}
    out = {}
    for n, r in rows:
        key = "CIV" if n.startswith("C") and "Ivoire" in n else name_iso.get(n)
        if key is None:
            raise RuntimeError("unmapped Annex I country: %r" % n)
        for iso in expand([key]):
            out[iso] = r
    return out
