# Trading Blows reconstruction: tariff-shock databases and the Figure 3, 4 and B.1 replication

This code rebuilds the event calendar and tariff-shock series in Ostry, Lloyd and Corsetti, "Trading Blows" (Bank of England Staff Working Paper 1139, August 2025). It then re-estimates their exchange-rate local projections (Figures 3, 4 and B.1), tests which database corrections drive the differences, adds Mexican and Turkish retaliation, and runs leave-one-event-out checks. Results: `data/tariff_shocks/REPLICATION_REPORT.md`. The authors have not published their data or code. Their published values are digitized from the paper's vector figures and kept apart from rebuilt values.

The code does not touch the manuscript (`paper/`) or the existing 2025 episode analysis.

## Two databases

Both are built from the same base coding, `inputs/action_coding.csv`:

* **`data/tariff_shocks/author/`** matches the authors' published sequence. It uses their event list, China/world labels, retaliation markers and denominator conventions. Where the rebuild differs from Figure 2, magnitudes are calibrated to the digitized published values, and the factor is recorded. It reproduces all 77 Figure 2 markers.
* **`data/tariff_shocks/corrected/`** is our preferred construction: the authors' rules applied consistently.
  * Weekend actions are rolled to the next business day.
  * Actions the authors missed are added.
  * U.S. days that mix China-only and global measures are split into two legs.
  * The euro-area denominator is in US$.
  * Retaliation requires a response by a targeted economy in the same direction.
  * A news-only shock, which excludes pure implementations, is reported alongside.

Each difference is a switch in `build_shocks.CONFIGS`; its coding lives in `inputs/variant_overrides.csv` and `inputs/action_coding_additions.csv` (column `group`), and each change carries a reason. `robustness.py` turns the switches on and off one at a time.

## Build

```
python code/tariff_shocks/build.py            # cached raw data; downloads anything missing
python code/tariff_shocks/build.py --refresh  # re-download the API extracts first
```

Requires Python 3.10+ with `pandas`, `numpy`, `matplotlib`, `pymupdf` and `openpyxl`. A full build takes a few minutes; the robustness step runs about 300 local-projection sets.

| Step | Script | Output (under `data/tariff_shocks/`) |
|---|---|---|
| Fetch sources | `fetch_sources.py` | `raw/` plus `raw/source_manifest.csv` |
| Transcribe Table A.1 | `extract_table_a1.py` | `events_as_published.csv` |
| Digitize Figure 2 and Figures 3, 4, B.1 | `digitize_figure2.py`, `digitize_lp_figures.py` | `digitized/` |
| Build both databases | `build_shocks.py` (with `data_loaders.py`) | `author/`, `corrected/`: event, daily, bilateral, coverage and retaliation files, plus `audit/` |
| Figure 2 per database | `figures.py` | `<db>/figures/figure2_<db>.png` |
| Validate | `validate.py` | `validation_report.md`, `<db>/audit/figure2_comparison.csv` |
| Market data | `fetch_market_data.py` | `raw/market/` (BIS daily effective rates, FRED, ECB) |
| Local projections, Figures 3, 4, B.1 | `lp_figures.py` (estimator in `lp.py`) | `lp/lp_estimates.csv`, `lp/lp_summary.csv`, `lp/lp_fit_to_published.csv`, `lp/<figure>_<db>_<spec>.png` |
| Robustness | `robustness.py` | `robustness/`: ablations, Mexico/Turkey, leave-one-event-out, `tables.md` |

## Documentation

* `data/tariff_shocks/REPLICATION_REPORT.md`: published vs replicated vs corrected results; what is robust.
* `data/tariff_shocks/DATA_DICTIONARY.md`: every column.
* `data/tariff_shocks/DECISION_LOG.md`: sources, recovered author conventions, the author/corrected differences, the local-projection specification, the correction switches, and the Mexico/Turkey coding.
* `data/tariff_shocks/validation_report.md`: checks for both databases and an event-by-event comparison.
