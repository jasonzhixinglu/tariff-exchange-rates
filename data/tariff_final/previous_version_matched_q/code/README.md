# Final empirical results

Builds `data/tariff_final/tariff_shock_FINAL_EMPIRICAL_RESULTS.pdf` (three pages, three figures).

`python fn_build.py` takes about a minute. It needs the output of `code/tariff_consolidated/cs_build.py`, which is reused unchanged.

| file | content |
|---|---|
| `fn_bloc.py` | 2018–20 regressions with the 14 partners aggregated into majors, China and EM/commodity; same estimator, sample, dating and inference as the country level. Also estimates the equal-weighted blocs, which the PDF no longer uses |
| `fn_calib.py` | Bloc-level coefficients; the multilateral mapping, checked against `paper/sections/tradewars.tex`; predictions for April 2, April 9 and May 12, 2025 with N = 4; news shares matched to the effective dollar |
| `fn_figures.py` | Figures 1–3 |
| `fn_report.py`, `fn_template.md` | PDF |

Within-bloc weights are shares in 2017 U.S. goods imports (IMF IMTS; EUR = EU27).

Results (`data/tariff_final/results/`): `paths_2018`, `reference_coefficients`, `tariffs_bloc`, `news_share` (with `status`: whether an admissible share matches the effective dollar), `predictions` (`model` at the calibrated q, `model_full_news` at q = 1; outcomes `eff`, `ME`, `MC`, `CE` and the bilateral `M`, `C`, `E`).

`data/tariff_final/previous_version/` holds the preceding five-page PDF with its results, figures and code: country-level and equal-weighted estimates, tables, and news shares fitted to the bilateral responses.
