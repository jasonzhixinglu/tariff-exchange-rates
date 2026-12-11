# Retaliation intensity follow-up (2018–20)

This analysis asks whether the exchange-rate response to U.S. tariff announcements depends on retaliation intensity, γ = s̄_matched / τ̄. It compares that dependence with the paper's theory restrictions. The result is `data/tariff_retint/tariff_shock_RETALIATION_INTENSITY_REPORT.pdf` (and `.md`).

The analysis reuses the code of the earlier analyses (`tariff_panel`, `tariff_followup`, `tariff_fincontrols`, `tariff_shocks`) without modifying it. All outputs go to `data/tariff_retint/`.

## Run

```
cd code/tariff_retint
set PYTHONIOENCODING=utf-8
python ri_build.py          # everything, about 15 minutes on 32 cores
python ri_build.py report   # re-render both reports only
```

Rendering uses pandoc and headless Chrome, exactly as in the earlier reports.

## Pipeline

| step | file | output |
|---|---|---|
| 1 | `ri_gamma.py` | Matches each foreign retaliation action to one U.S. announcement under each convention (narr, narr_early, narr_weak, panel, mx, news, value). Writes the event table `results/gamma_events.csv`, the distribution, categories, proportionality and unmatched actions, plus `intermediate/gamma_*.csv` and `smatched_*.csv`. |
| 2 | `ri_estimate.py` (models in `ri_models.py`) | LP replicate tables for h = 0..60, computed in parallel. Covers M1–M4, M2g, M3b, M3c and M3m; the original, financially adjusted and financial-component outcomes; and the robustness sets. Outputs: `intermediate/rep_<set>_{event,month}.csv`, `dk_<set>.csv`, leave-one-event-out CV in `cv_models.csv`, and the loading bootstrap in `boot_adj.csv`. |
| 3 | `ri_slp.py` | Smooth LP of M3 over h = 0..60: B-splines in log(1+h), an O'Sullivan penalty and CV. Outputs: `intermediate/rep_SLP_*.csv`, `results/slp_{cv,edf,check}.csv`. |
| 4 | `ri_results.py` | Paths, horizon-range averages, tests 4.1–4.3, sup-t, implied single-partner responses, fit comparison, diagnostics, influence and robustness, all in `results/*.csv`. |
| 5 | `ri_figures.py` | `figures/fig1..fig8*.png` |
| 6 | `ri_report.py` + `ri_report_template.md` | The report (md and pdf). |
| 7 | `ri_2025.py` | 2025 addendum (episodes never pooled). Builds 2025 γ (`ri_gamma.build` with the 2025 sample; conventions narr and news) and daily LPs on the panel's 2025 window (h = 0..20, jackknife G = 15). It also builds γ for the intraday units, hand-matched in `data/tariff_retint/inputs/y25_unit_matching.csv`, and runs unit regressions in the 3h, 24h and H.10 windows (G = 31). Finally it applies the 2018–20 coefficients out of sample and computes what Liberation Day would need. Outputs: `results/y25_*.csv` and `intermediate/{gamma,smatched,rep}_y25_*.csv`. Runs in about 25 seconds. |
| 8 | `ri_2025_figures.py`, `ri_2025_report.py` + `ri_2025_template.md` | `figures/y25_fig1..4*.png`; `tariff_shock_RETALIATION_INTENSITY_2025.{md,pdf}`. |

## Conventions

- e = 100·log(foreign per USD), so an increase is USD appreciation. The panel has 14 equally weighted currencies and 782 business days, 2018-01-01 to 2020-12-31. FX data run beyond 2020, so the sample is common at every h ≤ 60.
- γ is in effective-rate units: s is in pp of the partner's imports from the U.S., τ is in pp of U.S. imports from the partner. It is not truncated. It is undefined when τ̄ = 0 (2018-08-10), and is 0 on days without a U.S. announcement.
- M3 is estimated as two separate regressions:
  - aggregate: the panel NEER regression with VIX_{t−1}, the 10y spread_{t−1} and 4 own lags;
  - relative: currency and date fixed effects plus own lags.

  The joint panel (currency fixed effects) provides the joint covariance and the theory-restricted model M4.
- Inference uses the delete-one-event jackknife (49 events, t(48)). Checks: a month-block jackknife (19 blocks) and Driscoll–Kraay (lag h+4).
- Name every module here with an `ri_` prefix, or another name unique across the code folders. Several folders put each other on `sys.path`, and generic names such as `figures` or `build` have collided before.
