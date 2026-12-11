# Final empirical results

Builds `data/tariff_final/tariff_shock_FINAL_EMPIRICAL_RESULTS.pdf` (three pages, three figures).

`python fn_build.py` takes about a minute. It needs the output of `code/tariff_consolidated/cs_build.py`, which is reused unchanged.

| file | content |
|---|---|
| `fn_bloc.py` | 2018–20 regressions with the 14 partners aggregated into majors, China and EM/commodity; same estimator, sample, dating and inference as the country level. Also estimates the equal-weighted blocs, which the PDF no longer uses |
| `fn_calib.py` | Bloc-level coefficients; the multilateral mapping, checked against `paper/sections/tradewars.tex`; predictions for April 2, April 9 and May 12, 2025 with N = 4; fixed news shares per event from outside sources (`NEWS`) |
| `fn_figures.py` | Figures 1–3 |
| `fn_robust.py` | Robustness variants for the online supplement (equal within-bloc weights, no financial adjustment, first-fixing dating, day-1 coefficients for April 2) and the pooled fit measures (`fit.csv`) |
| `fn_report.py`, `fn_template.md` | PDF |
| `fn_paper.py` | Supplement tables `paper/tables/tabS_*.tex`, and a check that every number quoted in `paper/sections/tradewars.tex` and the supplement statements match the results |

The paper's Figures 5–7 (Section 4.2) are drawn from these results by `code/figures/fig5_tariff_episodes.py`.

Within-bloc weights are shares in 2017 U.S. goods imports (IMF IMTS; EUR = EU27).

Results (`data/tariff_final/results/`): `paths_2018`, `reference_coefficients`, `tariffs_bloc`, `news_share` (fixed q and the range implied by the source), `predictions` (`model` at the fixed q; `observed_unadjusted` is without the financial adjustment; outcomes `eff`, `ME`, `MC`, `CE` and the bilateral `M`, `C`, `E`).

`data/tariff_final/previous_version_matched_q/` holds the three-page version whose news shares matched the effective dollar. `data/tariff_final/previous_version/` holds the earlier five-page PDF with its results, figures and code: country-level and equal-weighted estimates, tables, and news shares fitted to the bilateral responses.
