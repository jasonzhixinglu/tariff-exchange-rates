# Financial controls and tariff transmission, 2018-20

This is a follow-up to `data/tariff_followup/tariff_shock_FOLLOWUP_REPORT.pdf`. It asks whether the
noisy average-protection and retaliation IRFs from 2018-20 come from one of four sources:

- the trade-transmission mechanism itself;
- financial-market variation unrelated to it;
- financial transmission set off by the tariffs themselves;
- too little identifying variation.

The study covers the 2018-20 episode only. It changes nothing in the earlier analysis: `code/tariff_panel`,
`code/tariff_followup`, their outputs, and `paper/` are only read.

- Code: `code/tariff_fincontrols/`
- Data, results and figures: `data/tariff_fincontrols/{raw,intermediate,results,figures}`
- Report: `data/tariff_fincontrols/tariff_shock_FINANCIAL_CONTROLS_REPORT.{md,pdf}`

## Reproduce

```
cd code/tariff_fincontrols
set PYTHONIOENCODING=utf-8
python build.py --fetch     # downloads raw/ (about 50 MB), then runs every step (about 25 min)
python build.py             # same, using the raw files already downloaded
python build.py --from slp  # restart at one step
```

You need Python 3.11+ with numpy, pandas, scipy, matplotlib, openpyxl and yfinance (yfinance is used
only for the S&P 500 pre-sample). Rendering the PDF also needs pandoc and Chrome or Edge.

The tariff panel is rebuilt in memory from `code/tariff_shocks` by the previous follow-up's
`fu_common.py`. Nothing has to be pre-computed.

## Pipeline

| step | module | what it does | main outputs (`results/`) |
|---|---|---|---|
| 0 | `fetch_fin.py` | downloads yields, VIX, S&P 500 and H.10 FX for 2014-21 | `raw/*`, `raw/manifest.csv` (URLs, SHA-256) |
| 1 | `fin_data.py` | aligns everything to the panel's business-day calendar; reports coverage, timing and consistency | `intermediate/fin_daily.csv`, `fin_coverage.csv`, `fin_timing.csv`, `fin_consistency.csv` |
| 2 | `audit.py` | reproduces the previous 2018-20 estimates (max difference 4e-16) and records sample facts | `audit_reproduction.csv`, `audit_sample.csv`, `audit_controls.csv` |
| 3 | `adjust.py` | specification D: normal-comovement loadings, in-sample and out-of-sample fit, decomposition, loading bootstrap, variants | `D_loadings.csv`, `D_fit.csv`, `rep_D*.csv`, `boot_D.csv` |
| 4 | `estimate.py` | specifications A, B1-B5, C1-C6 and C5t with the event jackknife; common-sample check; summary of all specifications | `rep_<spec>.csv`, `diag_<spec>.csv`, `stats_all.csv`, `tests_all.csv`, `stats_cov.csv` |
| 5 | `fin_resp.py` | LPs of the financial variables on tariffs and retaliation | `finresp_stats.csv` |
| 6 | `dynamics.py` | subsequent announcements, the "policy IRF", LPs holding later shocks fixed (S, DS), joint distributed lag (DL, DDL), isolated events (ISO) | `sub_*.csv`, `rep_S/DS/DL/DDL/ISO.csv` |
| 7 | `slp.py` | smooth LPs, with the penalty chosen by leave-one-event-out cross-validation | `rep_SLP_*.csv`, `slp_cv.csv`, `slp_check.csv` |
| 8 | `influence.py` | influential events, the financial moves on those dates, noise by horizon | `infl_events.csv`, `infl_finmoves.csv`, `noise_by_h.csv` |
| 9 | `fc_figures.py`, `fc_report.py` | figures and the report | `figures/*.png`, report |

`lp_fc.py` holds the specification builders, jackknife replicates and tests. It calls the unchanged
estimator `code/tariff_panel/lp_panel.fit`.

## Conventions

- e = 100 log(foreign currency per USD), so an increase is a USD appreciation. Noon New York H.10 rates are used.
- Panel: 14 currencies, equal weights, corrected tariff database. Quantitative retaliation is dated on
  its own announcement day (s_con); binary retaliation (R) is the database indicator.
- Sample: 782 business days, 2018-01-01 to 2020-12-31, with 2 unresolved U.S. event days dropped. The sample is the same at every horizon.
- Inference: event jackknife over 49 events (37 U.S. event days plus foreign retaliation days), t(48).
  - Joint tests use the jackknife covariance. Whole-path tests (q = 11 or 22) use the Hotelling small-sample correction, F(q, G - q).
  - For D, the bootstrap variance of the loadings (300 moving-block draws over the training days) is added to the jackknife variance.
- Yields are percentages, and responses are reported in basis points. VIX is in index points; the S&P 500 is in 100 log points.

## Financial data: coverage and timing

Daily 2y and 10y government yields come from keyless sources for 7 of the 14 partners:

| partner | source |
|---|---|
| U.S. | FRED DGS2, DGS10 |
| EUR | ECB AAA euro-area curve |
| GBP | Bank of England GLC nominal spot curve |
| CAD | Bank of Canada benchmark yields |
| JPY | MoF JGB constant-maturity yields |
| CHF | SNB Confederation bond spot rates |
| AUD | RBA table F2 |
| CNY | ChinaBond government curve. The 10y is the official download. The 2y is the same curve's 2y point, fetched through eastmoney's public API because the official yearly file has no 2y tenor. Eastmoney's 10y equals ChinaBond's on all 2,002 shared dates. |

The other seven partners are not covered:

| partner | why not |
|---|---|
| TWD | The TPEx 2y benchmark is stale on most days. |
| MYR | BNM has no 2y benchmark, and its benchmark bonds are traded-only. |
| BRL | Tesouro Direto gives individual bonds only. |
| MXN, KRW, INR, THB | No daily source without an API key, login or bot challenge. |

These currencies stay in the panel with no partner yield, and none is imputed:

- The average differential, dbar, is taken over the covered partners.
- The relative differential, d~, is zero for uncovered currencies, so the pooled coefficient is identified from covered currencies only.
- In D, an uncovered currency loads on U.S. yields alone.
- `estimate.common_sample` repeats A and C5 on the covered sub-panel as a check.

Filling and checks:

- Gaps on local holidays are forward-filled for at most 3 business days for FX, VIX and the S&P 500, as in the tariff panel.
- Yields are filled for at most 7 business days, to cover Japan's 2019 Golden Week and Chinese holiday weeks. The counts are in `fin_coverage.csv`.
- The S&P 500 comes from Yahoo (^GSPC) because FRED keeps only 10 years. It matches FRED to within 0.12 log points on the overlap.
- The H.10 rates and VIX match the panel's own inputs exactly.

Timing, relative to the noon ET FX fixing (`fin_timing.csv`):

- Most U.S. variables close 3.5-4.25 hours after noon, and so does the Canadian yield.
- European yields close at or shortly before noon ET.
- JGB, Australian and Chinese yields close 7.5-10.5 hours before noon ET.
- Contemporaneous controls use closes, so at h = 0 their window is (close t-1, close t] while the FX window is (noon t-1, noon t].
- C5t adds the one-day-lagged window, and D uses both same-day and previous-day changes in the
  comovement regression to absorb this mismatch.
- Predetermined controls (B) use closes of t-1, which fall before the calendar day of the announcement.

No 2-year OIS series with daily history for these partners is available without a subscription, so
government yields are used throughout.
