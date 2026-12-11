# Final empirical results

Builds `data/tariff_final/tariff_shock_FINAL_EMPIRICAL_RESULTS.pdf`.

`python fn_build.py` takes about two minutes. It needs the output of `code/tariff_consolidated/cs_build.py`, which is reused unchanged.

| file | content |
|---|---|
| `fn_bloc.py` | 2018–20 regressions with the 14 partners aggregated into majors, China and EM/commodity; same estimator, sample, dating and inference as the country level. Checks itself against the stored country-level replicates |
| `fn_calib.py` | Country- and bloc-level coefficients (Table 1, Figure 1); the multilateral mapping, checked against `paper/sections/tradewars.tex`; predictions for April 2, April 9 and May 12, 2025 with N = 4; fitted news shares |
| `fn_figures.py` | Figures 1–5 |
| `fn_report.py`, `fn_template.md` | Tables and PDF |

Within-bloc weights are shares in 2017 U.S. goods imports (IMF IMTS; EUR = EU27). The project data contain no U.S. exports for all partners.

Results (`data/tariff_final/results/`):

- `table1`, `paths_2018`, `reference_coefficients`: coefficients by level (`country`, `bloc`, `bloc_equal`)
- `tariffs_bloc`, `observed`: 2025 tariff changes and movements by bloc, for both weightings
- `predictions`, `news_share`: full-news and fitted predictions for both weightings, against adjusted and unadjusted 2025 movements. Outcomes: `eff` (effective dollar), `ME`, `MC`, `CE` (majors − EM, majors − China, China − EM) and the bilateral `M`, `C`, `E`, to which q is fitted. `explained_cross` is the fit of the differentials only; `sim_zero` and `sim_one` are the shares of simulated coefficient draws with q at a bound
- `predictions_country`: the same scenarios with the country-level coefficients and N = 15 (not in the PDF)
