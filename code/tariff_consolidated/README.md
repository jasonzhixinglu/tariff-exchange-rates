# Consolidated empirical application: multilateral tariffs and exchange rates

This folder consolidates the earlier tariff-shock analyses into one empirical application. The result is `data/tariff_consolidated/tariff_shock_CONSOLIDATED_EMPIRICAL_REPORT.pdf` (and `.md`).

The two episodes play different roles and are never pooled:

- **2018–20** is estimated. U.S. tariff announcements are decomposed into average protection and relative treatment, with the original BoE binary retaliation classification as the interaction.
- **2025** is described: broad dollar indices, phases, major announcements with contemporaneous evidence on retaliation expectations, a cross-episode comparison and relative treatment.

Baseline outcomes are **financially adjusted**: exchange rate changes net of normal comovement with yield differentials, equity prices and the VIX. Unadjusted results are in the appendix of the report.

The code reuses the earlier analyses without modifying them: `tariff_retint` (estimator and jackknife), `tariff_fincontrols` (financial adjustment), `tariff_followup` (2025 unit database, hourly FX, narrative evidence), `tariff_panel` and `tariff_shocks`. All outputs go to `data/tariff_consolidated/`.

## Run

```
cd code/tariff_consolidated
set PYTHONIOENCODING=utf-8
python cs_build.py          # everything, about 12 minutes
python cs_build.py report   # figures and report only
python cs_fetch2025.py      # only to refresh the downloaded financial data
```

Rendering uses pandoc and headless Chrome, as in the earlier reports.

## Pipeline

| step | file | output |
|---|---|---|
| – | `cs_fetch2025.py` | Yields, VIX, equities and exchange rates for October 2021 to December 2025, in `raw/` with `manifest.csv`. |
| – | `cs_common.py`, `cs_adjust.py` | Paths, event times, first-fixing dating; financial loadings, adjusted outcomes and bootstrap loadings. |
| 1 | `cs_events.py` | Classification (`r_*.csv`), event-level dollar moves (`ev2018_dollar.csv`, `ev2025_dollar.csv`, `ev_compare.csv`) and all 2025 files (`y25_*.csv`). Runs first because `cs_estimate.py` reads `r_classification.csv`. |
| 2 | `cs_estimate.py` | Replicate tables for h = 0..60 for M1 (no interaction) and M2 (binary R), `intermediate/rep_<set>_{event,month}.csv`, and 200 loading-bootstrap draws, `boot_<set>.csv`. |
| 3 | `cs_results.py` | Paths, tests, implied responses, robustness, inference, influence, adjusted vs unadjusted, checks against the earlier reports. |
| 4 | `cs_finresp.py` | Responses of yields, VIX and equities by retaliation status (`finresp_r.csv`). |
| 5 | `cs_timing.py` | Timing of retaliation (`tm_*.csv`): lags, pre-news movement, paths, changes across horizons, realignment, overlap, influence. |
| 6 | `cs_theory.py` | Verifies the retaliation restrictions of `paper/sections/tradewars.tex` and compares signs, timing and the joint pattern with the estimates (`th_*.csv`). Nothing is imposed in estimation. |
| 7 | `cs_figures.py` | `figures/fig*.png`. |
| 8 | `cs_report.py` + `cs_report_template.md` | The report. Estimates in the text are read from `results/` through placeholders, documented at the top of `cs_report.py`. |

## Hand-coded inputs (`data/tariff_consolidated/inputs/`)

- `cs_us_times_2018.csv`: time of each 2018–20 U.S. announcement, first noon fixing after it, confidence and source. Ten times are not verified (`confidence = low`).
- `cs_retaliation_times_2018.csv`: the foreign announcement matched to each retaliated event, its time, type (new measure, implementation, not a response) and source.
- `cs_2025_major_events.csv`: content and expectation codes for the major 2025 announcements (A announced, T threatened, E expected, X exemptions or de-escalation). Rows cite `data/tariff_followup/inputs/narrative_evidence.csv`.

## Conventions

- **Exchange rates.** e = 100·log(foreign currency per USD), so + is USD appreciation. The panel has 14 H.10 currencies, equally weighted unless stated.
- **Dating.** The baseline dates news by announcement day. The `fix` sets place it on the first noon fixing after the news. For 21 of 37 events the baseline day-0 window closes before the news.
- **Standard errors.** Delete-one-event jackknife variance plus the bootstrap variance of the financial loadings.
- **BoE retaliation indicator.** The authors' filled Figure 2 marker. Four corrected-database events the authors did not chart use their 7-day window rule.
- **Module names.** Modules here carry the prefix `cs_`, because the code folders share `sys.path`.
