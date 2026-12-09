# Trading Blows event and tariff-shock reconstruction

This code rebuilds the event calendar and tariff-shock series used by Ostry, Lloyd and Corsetti, "Trading Blows" (Bank of England Staff Working Paper 1139, August 2025; also EUI WP June 2025 and CEPR DP v1 July 2025 / v2 November 2025). The authors have not published their event file or code. Every value here is therefore either rebuilt from public sources or digitized from the paper's own figures, and the two are kept apart.

This code does not touch the manuscript (`paper/`) or the existing 2025 episode analysis.

## Build

```
python code/tariff_shocks/build.py            # cached raw data; downloads anything missing
python code/tariff_shocks/build.py --refresh  # re-download the API extracts first
```

Requires Python 3.10+ with `pandas`, `numpy`, `matplotlib`, `pymupdf` and `openpyxl`. The build takes about 30 s with a warm cache.

| Step | Script | Output |
|---|---|---|
| 1 Fetch sources | `fetch_sources.py` | `data/tariff_shocks/raw/` plus `raw/source_manifest.csv` (URL, date, SHA-256) |
| 2 Transcribe Table A.1 | `extract_table_a1.py` | `events_as_published.csv` |
| 3 Digitize Figure 2 | `digitize_figure2.py` | `digitized/figure2_digitized.csv` |
| 4 Build shocks | `build_shocks.py` (with `data_loaders.py`) | `event_actions.csv`, `event_tariff_shocks.csv`, `daily_tariff_shocks.csv`, `bilateral_tariff_shocks.csv`, `daily_bilateral_tariff_shocks.csv`, `bilateral_tariff_coverage.csv`, `retaliation_links.csv` |
| 5 Audit | `build.py` | `audit/excluded_actions.csv`, `audit/unresolved_actions.csv` |
| 6 Figure 2 | `figures.py` | `figures/figure2_reconstructed.{png,pdf}`, `figures/figure2_reconstructed_markers.csv` |
| 7 Validate | `validate.py` | `validation_report.md`, `audit/figure2_comparison.csv` |

## Hand-coded inputs (`data/tariff_shocks/inputs/`)

* `action_coding.csv`: one row per tariff action or component. It records the rates, the affected-trade basis, a partner-allocation rule, the status and the sources. This is the only file where judgement enters the build.
* `retaliation_narrative.csv`: documentary links from each foreign action to the U.S. action(s) it answered.
* `sources.csv`: the source registry referenced by the `source` columns.

## Documentation

* `data/tariff_shocks/DATA_DICTIONARY.md`: every output column.
* `data/tariff_shocks/DECISION_LOG.md`: sources, recovered author conventions, coding decisions and open issues.
* `data/tariff_shocks/validation_report.md`: counts, business days, units, aggregation, retaliation, benchmarks, comparison with the digitized values, and remaining inputs.
