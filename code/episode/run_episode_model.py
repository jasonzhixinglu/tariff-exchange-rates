"""Section 4.2: what the nested-CES model predicts for the dollar in each phase.

Seven regions: US, euro area, China, Canada, Mexico, Vietnam, rest of world.
Common parameters (the paper's benchmark): alpha_T = 0.4, alpha_D = 0.8,
eta = 1.5, rho = 3, equal origin weights beta_ij = 1/6.  Endowments L_i are
calibrated so that the free-trade equilibrium reproduces 2024 US import
shares by partner (IMF IMTS) and combined foreign income relative to the US
(F = (world GDP - US GDP) / US GDP, IMF WEO 2024).

Tariffs are the headline rates of data/raw/tariffs2025/tariff_timeline.csv at
the phase endpoints of Table 1 (daily columns).  The exact model is solved at
both endpoints; the predicted change is nu(end) - nu(start), nu_j = log e_{US,j}
(positive = dollar depreciation).  Model indices use the Federal Reserve H.10
weights (2025 vintage), aggregated to the six regions; the ex-China index
drops China and renormalizes, as in the data.

Run from code/:  python episode/run_episode_model.py
Writes code/results/episode_model.json.
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.optimize import root

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
ROOT = os.path.dirname(CODE)
sys.path.insert(0, CODE)
from model import nested_ces as nc  # noqa: E402

REGIONS = ["US", "EA", "CN", "CA", "MX", "VN", "ROW"]
IMF = {"EA": "G163", "CN": "CHN", "CA": "CAN", "MX": "MEX", "VN": "VNM"}
H10 = {"EA": "Euro Area", "CN": "China", "CA": "Canada", "MX": "Mexico", "VN": "Vietnam"}
PARAMS = dict(aT=0.4, aD=0.8, eta=1.5, rho=3.0)

# Phase endpoints (Table 1, daily columns) and headline tariffs in force (percent).
DATES = ["2025-01-31", "2025-04-02", "2025-05-12", "2025-08-06", "2025-12-31"]
# Phase 1 (Jan 31 - Apr 2) is the initial state: every comparison starts from the
# April 2 configuration (tariffs in force on Apr 2; noon H.10 rates on Apr 2).
PHASES = {"apr2_may12": (1, 2), "may12_aug6": (2, 3), "aug6_dec31": (3, 4)}
GENEVA = ("2025-05-12", "2025-05-14")   # announced (endpoint) / effective
FX_DAILY = os.path.join(ROOT, "data", "processed", "fx2025_daily.csv")
FX_KEYS = {"broad": "broad_index", "broad_exCN": "broad_exCN_index", "CNY": "usd_per_cny"}
# Canada's 25% surtax covers listed goods only: C$59.8bn from Mar 13, C$15.6bn
# after Sep 1, converted at 0.70 US$/C$ and divided by 2024 US exports to Canada.
CAD_USD = 0.70
CA_LIST_CAD = [0.0, 59.8, 59.8, 59.8, 15.6]


RAW = os.path.join(ROOT, "data", "raw", "episode_model")
YALE = os.path.join(RAW, "yale_tracker")
EA_MEMBERS = {"AUT": "Austria", "BEL": "Belgium", "HRV": "Croatia", "CYP": "Cyprus",
              "EST": "Estonia", "FIN": "Finland", "FRA": "France", "DEU": "Germany (Federal Republic of Germany)",
              "GRC": "Greece", "IRL": "Ireland", "ITA": "Italy", "LVA": "Latvia",
              "LTU": "Lithuania", "LUX": "Luxembourg", "MLT": "Malta", "NLD": "Netherlands",
              "PRT": "Portugal", "SVK": "Slovakia", "SVN": "Slovenia", "ESP": "Spain"}


def _asof(df, col, date):
    s = df[df.Date <= date].sort_values("Date")
    return float(s[col].iloc[-1])


def effective_rates():
    """Average (import-weighted) tariff rates, percent, at each endpoint.

    US on partner: Yale Budget Lab Tariff Rate Tracker, daily statutory rates
    weighted by 2024 imports (weighted_etr).  The euro area aggregates its 20
    members with IMF 2024 US-import weights; the rest of the world is the
    residual of the tracker's economy-wide rate.
    China on US: Bown (PIIE), trade-weighted average tariff on US exports.
    Canada on US: 25% surtax times listed value / 2024 US exports to Canada.
    """
    yc = pd.read_csv(os.path.join(YALE, "daily_by_country_2026-06-09.csv"), parse_dates=["date"])
    yo = pd.read_csv(os.path.join(YALE, "daily_overall_2026-06-09.csv"), parse_dates=["date"])
    yc = yc[yc.date.isin(pd.to_datetime(DATES))].pivot(index="country_name", columns="date",
                                                        values="weighted_etr") * 100
    overall = yo.set_index("date").loc[pd.to_datetime(DATES), "weighted_etr"].values * 100
    m, x = imf()
    ea = pd.read_csv(os.path.join(RAW, "imf_imts_us_euroarea_members_2024.csv"))
    ea = ea.set_index("COUNTERPART_COUNTRY").OBS_VALUE / 1e9
    ea_rate = sum(ea[c] * yc.loc[n].values for c, n in EA_MEMBERS.items()) / ea.sum()
    us_on = {"EA": ea_rate, "CN": yc.loc["China"].values, "CA": yc.loc["Canada"].values,
             "MX": yc.loc["Mexico"].values, "VN": yc.loc["Vietnam"].values}
    named = sum(m[IMF[r]] * us_on[r] for r in us_on)
    row_imp = m["G001"] - sum(m[IMF[r]] for r in us_on)
    us_on["ROW"] = (overall * m["G001"] - named) / row_imp
    px = pd.read_excel(os.path.join(RAW, "piie", "us-china-trade-war-tariffs.xlsx"),
                       sheet_name="Panel a", header=3)
    cn_on_us = np.array([_asof(px, "Chinese tariffs on US exports", d) for d in DATES])
    # May 12: the Geneva joint statement was released before the noon H.10 fixing,
    # so the US-China pair takes the announced rates, in force from May 14.
    k = DATES.index(GENEVA[0])
    full = pd.read_csv(os.path.join(YALE, "daily_by_country_2026-06-09.csv"), parse_dates=["date"])
    us_on["CN"] = us_on["CN"].copy()
    us_on["CN"][k] = 100 * float(full[(full.country_name == "China") &
                                      (full.date == GENEVA[1])].weighted_etr.iloc[0])
    cn_on_us[k] = _asof(px, "Chinese tariffs on US exports", GENEVA[1])
    ca_on_us = np.array([100 * 0.25 * v * CAD_USD / x["CAN"] for v in CA_LIST_CAD])
    return dict(us_on={r: v.tolist() for r, v in us_on.items()}, cn_on_us=cn_on_us.tolist(),
                ca_on_us=ca_on_us.tolist(), overall=overall.tolist())


def imf():
    d = pd.read_csv(os.path.join(ROOT, "data", "raw", "episode_model", "imf_imts_us_partners_2024.csv"))
    d = d.assign(bn=d.OBS_VALUE / 1e9)
    m = d[d.INDICATOR == "MG_CIF_USD"].set_index("COUNTERPART_COUNTRY").bn
    x = d[d.INDICATOR == "XG_FOB_USD"].set_index("COUNTERPART_COUNTRY").bn
    return m, x


def targets():
    m, _ = imf()
    v = {r: m[c] for r, c in IMF.items()}
    v["ROW"] = m["G001"] - sum(v.values())
    shares = np.array([v[r] for r in REGIONS[1:]]) / m["G001"]
    g = pd.read_csv(os.path.join(ROOT, "data", "raw", "trade2024", "imf_weo_gdp_2024.csv"))
    g = g[g.INDICATOR == "NGDPD"].set_index("COUNTRY").OBS_VALUE
    F = (g["G001"] - g["USA"]) / g["USA"]
    return shares, F, m["G001"] / (g["USA"] / 1e9)


_RATES = {}


def tariffs(k, gamma=None):
    """7x7 tariff matrix at endpoint k (row = importer, column = exporter): the
    increase in each average rate since January 31, which is the free-trade
    baseline.  With gamma = {region: g}, that region's tariff on the US is
    replaced by g times the US tariff increase on it (expected retaliation)."""
    if not _RATES:
        _RATES.update(effective_rates())
    R = _RATES
    t = np.zeros((7, 7))
    for r, v in R["us_on"].items():
        t[0, REGIONS.index(r)] = (v[k] - v[0]) / 100
    t[2, 0] = (R["cn_on_us"][k] - R["cn_on_us"][0]) / 100
    t[3, 0] = (R["ca_on_us"][k] - R["ca_on_us"][0]) / 100
    for r, g in (gamma or {}).items():
        j = REGIONS.index(r)
        t[j, 0] = max(t[j, 0], g * t[0, j])
    return t


def calibrate(p=PARAMS):
    shares, F, _ = targets()

    def make(logL):
        return nc.Primitives(N=7, L=np.exp(np.concatenate([[0.0], logL])), **p)

    def resid(logL):
        P = make(logL)
        nu = nc.solve(P)
        a = nc.allocation(nc.full(nu), P, np.zeros((7, 7)))
        b = nc.import_weights(P, nu)[1:]
        It = a["It"].real
        return np.concatenate([b[:5] - shares[:5], [It[1:].sum() / It[0] - F]])

    x0 = np.log(F * shares)
    sol = root(resid, x0, tol=1e-13)
    assert sol.success and np.abs(resid(sol.x)).max() < 1e-10, sol.message
    P = make(sol.x)
    return P, nc.solve(P)


def h10():
    with open(os.path.join(ROOT, "data", "raw", "fx2025", "h10_china_weight.json")) as fh:
        tab = json.load(fh)["full_table_current_vintage_2024_2025_pct"]
    w = {r: tab[k]["2025"] for r, k in H10.items()}
    w["ROW"] = tab["TOTAL"]["2025"] - sum(w.values())
    return np.array([w[r] for r in REGIONS[1:]])


def outcomes(dnu, w):
    ex = w.copy(); ex[1] = 0.0
    return dict(broad=float(w @ dnu / w.sum()), broad_exCN=float(ex @ dnu / ex.sum()),
                CNY=float(dnu[1]))


def predict(P, nu0, w):
    sol = [nc.solve(P, tau=tariffs(k), nu0=nu0) for k in range(5)]
    return {ph: outcomes(100 * (sol[b] - sol[a]), w) for ph, (a, b) in PHASES.items()}


def predict_expected(P, nu0, w, phase, gamma):
    """Phase change when, at the phase's end, the partners in gamma are expected
    to retaliate by gamma times the US tariff increase on them."""
    a, b = PHASES[phase]
    n0 = nc.solve(P, tau=tariffs(a), nu0=nu0)
    n1 = nc.solve(P, tau=tariffs(b, gamma), nu0=n0)
    return outcomes(100 * (n1 - n0), w)


def data_changes():
    """Observed percent changes between endpoints (last noon observation on or
    before each date), positive = dollar depreciation, as in Table 1."""
    d = pd.read_csv(FX_DAILY, parse_dates=["date"]).set_index("date")
    out = {}
    for ph, (a, b) in PHASES.items():
        row = {}
        for k, col in FX_KEYS.items():
            s = d[col].dropna()
            x0, x1 = s.loc[:DATES[a]].iloc[-1], s.loc[:DATES[b]].iloc[-1]
            row[k] = float(100 * (x1 / x0 - 1) if col.startswith("usd_per") else 100 * (x0 / x1 - 1))
        out[ph] = row
    return out


def main():
    w = h10()
    keys = FX_KEYS
    data = data_changes()
    shares, F, m_us = targets()
    P, nu0 = calibrate()
    a = nc.allocation(nc.full(nu0), P, np.zeros((7, 7)))
    out = dict(params=PARAMS, F=F, L=P.L.tolist(),
               us_import_shares=dict(zip(REGIONS[1:], shares.tolist())),
               us_imports_to_income_model=float(a["f"][0].real.sum() / a["It"][0].real),
               us_imports_to_gdp_data=float(m_us),
               effective_rates_pct=dict(_RATES) or effective_rates(),
               tariffs_pct={DATES[k]: (100 * tariffs(k)).round(2).tolist() for k in range(5)},
               data=data, model=predict(P, nu0, w), sensitivity={}, expected_retaliation={})
    # expected retaliation: Phase 1 by the partners the US tariffed (China, Canada,
    # Mexico); Phase 2 by everyone other than China, which had already retaliated
    for ph, who in (("apr2_may12", ("EA", "CA", "MX", "VN", "ROW")),):
        out["expected_retaliation"][ph] = {
            "%.2f" % g: predict_expected(P, nu0, w, ph, {r: g for r in who})
            for g in (0.0, 0.25, 0.5, 0.75, 1.0)}
    for lab, kw in [("rho=2", dict(rho=2.0)), ("rho=5", dict(rho=5.0)),
                    ("eta=1", dict(eta=1.0)), ("eta=2.5", dict(eta=2.5))]:
        p = dict(PARAMS); p.update(kw)
        Ps, n0 = calibrate(p)
        out["sensitivity"][lab] = predict(Ps, n0, w)
    with open(os.path.join(CODE, "results", "episode_model.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("phase       outcome      data   model")
    for ph in PHASES:
        for k in keys:
            print("%-10s  %-10s  %5.1f  %6.1f" % (ph, k, data[ph][k], out["model"][ph][k]))
    for lab, s in out["sensitivity"].items():
        print(lab, {ph: {k: round(v, 1) for k, v in s[ph].items()} for ph in PHASES})
    print("US imports/income: model %.3f, data %.3f" % (out["us_imports_to_income_model"], m_us))
    R = out["effective_rates_pct"]
    print("effective rates (pct) at", DATES)
    for r, v in R["us_on"].items():
        print("  US on %-3s" % r, np.round(v, 1))
    print("  CN on US ", np.round(R["cn_on_us"], 1))
    print("  CA on US ", np.round(R["ca_on_us"], 1))
    for ph, tab in out["expected_retaliation"].items():
        print("expected retaliation", ph)
        for g, o in tab.items():
            print("  gamma=%s  broad %5.1f  exCN %5.1f  CNY %5.1f" % (g, o["broad"], o["broad_exCN"], o["CNY"]))


if __name__ == "__main__":
    main()
