"""Download (once) and cache every external input of the tariff-shock replication.

Each source is saved under data/tariff_shocks/raw/<group>/ and logged in
raw/source_manifest.csv with URL, retrieval date, size and SHA-256. A file
that already exists is never re-downloaded, so the build is offline once the
cache is populated (pass --refresh to force re-download of API extracts).

Large downloads (BEA NipaDataQ.txt, IMF responses with full SDMX metadata)
are trimmed to the series we use; the untrimmed BEA flat file is kept locally
but git-ignored.
"""
import argparse
import datetime as dt
import hashlib
import io
import json
import os
import sys
import time
import urllib.request

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import RAW  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0 (research replication; tariff-shock database)"}
SDMX_CSV = {"Accept": "application/vnd.sdmx.data+csv;version=1.0.0", **UA}
TODAY = dt.date.today().isoformat()

# --------------------------------------------------------------------------
# Static documents (papers, timelines, official notices)
# --------------------------------------------------------------------------
DOCS = [
    ("boe_swp/trading_blows_boe_swp_aug2025.pdf",
     "https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2025/trading-blows-the-exchange-rate-response-to-tariffs-and-retaliations.pdf",
     "Baseline: Ostry, Lloyd & Corsetti, BoE Staff Working Paper No. 1,139 (August 2025)"),
    ("eui_wp/EUI_WP_June2025.pdf",
     "https://cadmus.eui.eu/server/api/core/bitstreams/04c89ee9-e3a0-4608-8895-1ca93055ef12/content",
     "Earlier version: EUI working paper (June 2025)"),
    ("cepr_dp/DP20452_v1.pdf", "https://danielostry.github.io/DP20452.pdf",
     "CEPR DP20452 v1 (July 2025)"),
    ("cepr_dp/DP20452_v2.pdf", "https://danielostry.github.io/DP20452-2.pdf",
     "CEPR DP20452 v2 / 'latest draft' (November 2025)"),
    ("piie/bown_kolb_trade_war_timeline.pdf",
     "https://www.piie.com/sites/default/files/documents/trump-trade-war-timeline.pdf",
     "Bown & Kolb, Trump's Trade War Timeline (text version, updated Jan 20 2025)"),
    ("piie/timeline_2018_2020.html",
     "https://www.piie.com/blogs/trade-and-investment-policy-watch/trumps-trade-war-timeline-date-guide",
     "Bown & Kolb timeline web page (wrapper; content in the PDF)"),
    ("piie/timeline_2025.html",
     "https://www.piie.com/blogs/realtime-economics/2025/trumps-trade-war-timeline-20-date-guide",
     "Bown, Trump's trade war timeline 2.0 web page (embeds Datawrapper NaAq8)"),
    ("piie/dw/v51.csv", "https://datawrapper.dwcdn.net/NaAq8/51/dataset.csv",
     "PIIE 2.0 timeline table, Datawrapper version 51 (last entry 2025-06-16; live when EUI WP posted)"),
    ("piie/dw/v57.csv", "https://datawrapper.dwcdn.net/NaAq8/57/dataset.csv",
     "PIIE 2.0 timeline table, Datawrapper version 57 (last entry 2025-07-22; live when BoE SWP posted)"),
    ("piie/dw/v40.csv", "https://datawrapper.dwcdn.net/NaAq8/40/dataset.csv",
     "PIIE 2.0 timeline table, Datawrapper version 40 (last entry 2025-04-14)"),
    ("piie/dw/v142.csv", "https://datawrapper.dwcdn.net/NaAq8/142/dataset.csv",
     "PIIE 2.0 timeline table, Datawrapper version 142 (current at retrieval)"),
    ("fedreg/EO_2025-06063.txt",
     "https://www.federalregister.gov/documents/full_text/text/2025/04/07/2025-06063.txt",
     "EO 14257 (Apr 2 2025) reciprocal tariffs, Federal Register text"),
    ("fedreg/EO_2025-06378.txt",
     "https://www.federalregister.gov/documents/full_text/text/2025/04/14/2025-06378.txt",
     "EO 14259 (Apr 8 2025) China 34->84"),
    ("fedreg/EO_2025-06462.txt",
     "https://www.federalregister.gov/documents/full_text/text/2025/04/15/2025-06462.txt",
     "EO 14266 (Apr 9 2025) pause and China 125"),
    ("fedreg/WH_Annex_I_2025-04-02.pdf",
     "https://www.whitehouse.gov/wp-content/uploads/2025/04/Annex-I.pdf",
     "Annex I to EO 14257: country-specific reciprocal tariff rates"),
    ("census/exhibit_history.xlsx",
     "https://www.census.gov/foreign-trade/statistics/historical/exhibit_history.xlsx",
     "Census/BEA FT-900 Exhibit 1 history: monthly US goods & services trade, SA, $mn"),
    ("eurostat/nama_10_gdp_P7.json",
     "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10_gdp?format=JSON&geo=EA19&geo=EA20&geo=EU27_2020&na_item=P7&unit=CP_MEUR&sinceTimePeriod=2016",
     "Eurostat nama_10_gdp P7 imports of goods and services, current prices, EUR mn (annual)"),
]

BEA_Q = ("bea/NipaDataQ.txt", "https://apps.bea.gov/national/Release/TXT/NipaDataQ.txt",
         "BEA NIPA quarterly flat file (git-ignored); B021RC extracted to bea/B021RC.csv")

IMF = "https://api.imf.org/external/sdmx/2.1/data/"
IMF_QUERIES = [
    ("imf/bop_q_imports.csv",
     IMF + "IMF.STA,BOP/CHN+CAN+USA+G163+DEU+MEX+TUR.DB_T.GS+G+S.USD.Q?startPeriod=2016-Q1&endPeriod=2025-Q4",
     "IMF BOP: quarterly imports (debit) of goods & services, goods, services, USD"),
    ("imf/imts_usa_imports_by_partner_monthly.csv",
     IMF + "IMF.STA,IMTS/USA.MG_CIF_USD..M?startPeriod=2016-01&endPeriod=2025-06",
     "IMF IMTS: US imports by partner, monthly, USD (values equal Census general imports)"),
    ("imf/imts_row_imports_from_us_monthly.csv",
     IMF + "IMF.STA,IMTS/CHN+CAN+G998+G163+MEX+TUR.MG_CIF_USD.USA+G001.M?startPeriod=2016-01&endPeriod=2025-06",
     "IMF IMTS: China, Canada, EU, euro area, Mexico, Turkey imports from US and from world, monthly, USD"),
    ("imf/er_monthly.csv",
     IMF + "IMF.STA,ER/CAN+G163+CHN+MEX.XDC_USD.PA_RT.M?startPeriod=2016-01&endPeriod=2025-12",
     "IMF ER: national currency per USD, period average, monthly (euro area = G163)"),
]
IMF_KEEP = ["COUNTRY", "BOP_ACCOUNTING_ENTRY", "INDICATOR", "UNIT", "COUNTERPART_COUNTRY", "TYPE_OF_TRANSFORMATION",
            "FREQUENCY", "TIME_PERIOD", "OBS_VALUE", "SCALE"]

# --------------------------------------------------------------------------
# UN Comtrade (public preview API, no key): product proxies by partner
# --------------------------------------------------------------------------
COMTRADE = "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
PRODUCT_PROXIES = {
    # Section 232 steel (2018 proclamation scope, approximated at HS4)
    "steel": ["7206", "7207", "7208", "7209", "7210", "7211", "7212", "7213", "7214", "7215",
              "7216", "7217", "7218", "7219", "7220", "7221", "7222", "7223", "7224", "7225",
              "7226", "7227", "7228", "7229", "7301", "7302", "7304", "7305", "7306"],
    # Section 232 aluminum (2018 scope, approximated at HS4)
    "aluminum": ["7601", "7604", "7605", "7606", "7607", "7608", "7609"],
    # Section 201 safeguards (Jan 2018), HS6 proxies
    "solar": ["854140"],
    "washers": ["845011", "845020"],
    # Section 232 autos: passenger vehicles and light trucks (PIIE $208bn = vehicles, not parts)
    "autos": ["8703", "8704"],
    "auto_parts": ["8708", "840733", "840734", "840820", "850710", "850760"],
    # 2025 IEEPA Canada/Mexico: energy (HS 27) and potash at the lower 10% rate
    "energy": ["27"],
    "potash": ["310420"],
}
COMTRADE_YEARS = [2017, 2024]
COMTRADE_REF = "https://comtradeapi.un.org/files/v1/app/reference/partnerAreas.json"


def _get(url, headers=UA, tries=3):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + 3 * k)
    raise RuntimeError("download failed: %s (%s)" % (url, last))


def _manifest_add(rows, rel, url, note):
    p = os.path.join(RAW, rel)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    rows.append(dict(file=rel.replace("\\", "/"), url=url, note=note,
                     bytes=os.path.getsize(p), sha256=h,
                     retrieved=_retrieved(rel)))


_PREV = {}


def _retrieved(rel):
    return _PREV.get(rel.replace("\\", "/"), TODAY)


def fetch_doc(rel, url, refresh=False):
    p = os.path.join(RAW, rel)
    if os.path.exists(p) and not refresh:
        return False
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(_get(url))
    _PREV[rel] = TODAY
    return True


def fetch_imf(rel, url, refresh=False):
    p = os.path.join(RAW, rel)
    if os.path.exists(p) and not refresh:
        return False
    raw = _get(url, headers=SDMX_CSV)
    df = pd.read_csv(io.BytesIO(raw), low_memory=False)
    df = df[[c for c in IMF_KEEP if c in df.columns]]
    os.makedirs(os.path.dirname(p), exist_ok=True)
    df.to_csv(p, index=False)
    _PREV[rel] = TODAY
    return True


def extract_bea(refresh=False):
    """Keep only B021RC (imports of goods & services, SAAR, $mn) from NipaDataQ."""
    big = os.path.join(RAW, BEA_Q[0])
    out = os.path.join(RAW, "bea", "B021RC.csv")
    if os.path.exists(out) and not refresh:
        return False
    fetch_doc(BEA_Q[0], BEA_Q[1], refresh)
    rows = []
    for line in open(big, encoding="utf-8", errors="replace"):
        if line.startswith("B021RC,"):
            _, per, val = line.strip().split(",", 2)
            rows.append((per, float(val.strip('"').replace(",", ""))))
    pd.DataFrame(rows, columns=["period", "B021RC_musd_saar"]).to_csv(out, index=False)
    return True


def fetch_comtrade(refresh=False):
    out = os.path.join(RAW, "comtrade", "us_imports_product_proxies.csv")
    if os.path.exists(out) and not refresh:
        return False
    os.makedirs(os.path.dirname(out), exist_ok=True)
    rows = []
    for year in COMTRADE_YEARS:
        for group, codes in PRODUCT_PROXIES.items():
            # The preview API caps results at 500 records; query a few codes at a time.
            for i in range(0, len(codes), 3):
                chunk = ",".join(codes[i:i + 3])
                url = (COMTRADE + "?reporterCode=842&period=%d&flowCode=M&cmdCode=%s"
                       "&customsCode=C00&motCode=0&partner2Code=0" % (year, chunk))
                d = json.loads(_get(url))
                data = d.get("data") or []
                if len(data) >= 500:
                    raise RuntimeError("Comtrade preview cap hit for " + url)
                for x in data:
                    rows.append(dict(year=year, group=group, cmdCode=x["cmdCode"],
                                     partnerCode=x["partnerCode"],
                                     value_usd=x["primaryValue"],
                                     classification=x.get("classificationCode"), url=url))
                time.sleep(1.2)
    pd.DataFrame(rows).to_csv(out, index=False)
    ref = os.path.join(RAW, "comtrade", "partnerAreas.json")
    if not os.path.exists(ref):
        open(ref, "wb").write(_get(COMTRADE_REF))
    return True


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true", help="re-download API extracts")
    a = ap.parse_args(argv)
    man_path = os.path.join(RAW, "source_manifest.csv")
    if os.path.exists(man_path):
        for _, r in pd.read_csv(man_path).iterrows():
            _PREV[r["file"]] = r["retrieved"]
    rows = []
    for rel, url, note in DOCS:
        fetch_doc(rel, url)
        _manifest_add(rows, rel, url, note)
    extract_bea(a.refresh)
    _manifest_add(rows, "bea/B021RC.csv", BEA_Q[1], "B021RC extracted from " + BEA_Q[2])
    for rel, url, note in IMF_QUERIES:
        fetch_imf(rel, url, a.refresh)
        _manifest_add(rows, rel, url, note)
    fetch_comtrade(a.refresh)
    _manifest_add(rows, "comtrade/us_imports_product_proxies.csv", COMTRADE,
                  "UN Comtrade public preview: US imports by partner for HS proxies "
                  + json.dumps(PRODUCT_PROXIES))
    _manifest_add(rows, "comtrade/partnerAreas.json", COMTRADE_REF, "Comtrade partner codes")
    pd.DataFrame(rows).to_csv(man_path, index=False)
    print("sources cached; manifest:", os.path.relpath(man_path))


if __name__ == "__main__":
    main()
