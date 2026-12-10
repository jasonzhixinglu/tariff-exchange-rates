# Follow-up: multilateral tariff transmission and expected retaliation

Code for `data/tariff_followup/tariff_shock_FOLLOWUP_REPORT.pdf`. The previous analysis in
`code/tariff_panel/` and `data/tariff_panel/` is reused (its database parsing, shock construction, FX data and
local-projection code) but not modified. The paper manuscript is not touched.

## Reproduce

```
cd code/tariff_followup
set PYTHONIOENCODING=utf-8
python build.py              # all estimates, tables and figures (about 25 minutes)
python build.py --report     # also renders the PDF (pandoc -> HTML -> headless Chrome)
python build.py --fetch      # re-downloads hourly FX first (yfinance serves only the last 730 days;
                             # the cached files in data/tariff_followup/raw/hourly are the reference copy)
```

Requirements: the Python environment of `code/tariff_panel` (pandas, numpy, scipy, statsmodels,
matplotlib), plus `yfinance` for `--fetch` and pandoc + Google Chrome for `--report`.

## Pipeline

| Step | Script | Output (under `data/tariff_followup/`) |
|---|---|---|
| Per-action bilateral shocks (tau_j, s_j) from the corrected database | `actions.py` | `intermediate/action_bilateral_corrected.csv` |
| 2018-20: lambda_avg, lambda_rel, kappa_avg, kappa_rel by horizon; event jackknife; restriction tests; dynamics | `est_2018.py` | `results/est2018_*.csv` |
| 2025 announcement units, tariff content, hourly and daily FX windows | `events_2025.py` | `intermediate/events_2025*.csv`, `units_2025_content.csv` |
| Validation (counts, construction, signs, algebra, timing, foreign-only dates) | `validate.py` | `results/validation.md` |
| Retaliation announcements, 2018-20 vs 2025 | `retaliation_compare.py` | `results/retaliation_events.csv`, `retaliation_summary.csv` |
| Models A/B/C/C' with 2018-20 coefficients; gamma*, theta*; cumulative April | `run_counterfactual.py` (uses `counterfactual.py`) | `results/cf_*.csv` |
| Figures | `figures_2018.py`, `figures_2025.py` | `figures/fig1-5*.png` |
| Report | `make_report.py` | `tariff_shock_FOLLOWUP_REPORT.{md,pdf}` |

Shared helpers: `fu_common.py` (paths, panels, specifications, jackknife tools, theory mapping),
`fx_hourly.py` (hourly FX cache).

## Hand-built inputs (`data/tariff_followup/inputs/`)

- `units_2025.csv`: one row per 2025 announcement unit. It gives the release time (ET) and an optional pre-quote
  time, used where the time is only an upper bound or the news came in stages. It also gives the database
  actions the unit carries, manual tariff coding for events outside the database, what cannot be separated,
  and the retaliation and isolation flags. The flags were assigned from contemporaneous information only.
  Post-April units are coded approximately (rate change x coverage, vs the Apr 2 headline rate); see the
  `separable` column.
- `announcement_times.csv`: sourced release times (2018-20 retaliation and 2025), with confidence and URLs.
- `events_2025_post_april.csv`: post-April 2025 events with rates and coverage (coverage figures marked
  "verify" are approximate).
- `narrative_evidence.csv`, `narrative_classification.md`: contemporaneous statements and commentary, with the
  classification of each announcement (bilateral / multilateral escalation / de-escalation).

## Conventions

- e = 100 log(foreign currency per USD): an increase is a USD appreciation. tau_j is the U.S. tariff
  revenue change as pp of U.S. imports from j; s_j is j's retaliation as pp of j's imports from the U.S.
- 14 partner currencies, equal weights (baseline); trade weights as robustness. Corrected database
  (baseline); author database as robustness.
- 2018-20 inference: event-cluster jackknife (U.S. event days and foreign announcement days), t(G-1);
  joint tests use the jackknife Wald F(q, G-1).
- 2025 windows: short = 3 hours after the first quote following the release (baseline); 1h, 8h, 24h and the
  H.10 noon-to-noon window as robustness. Every window is cut off before the next unit starts. CNH is used for
  CNY in 2025.
