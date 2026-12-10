# tariff_panel: average protection and relative treatment

This package runs a bilateral USD panel exercise that extends the "Trading blows" replication (`code/tariff_shocks/`). It reads the replication's tariff databases in memory and writes only to `data/tariff_panel/`. Results are summarized in [`data/tariff_panel/REPORT.md`](../../data/tariff_panel/REPORT.md).

```bash
python code/tariff_panel/build.py            # uses the cached FX data; downloads anything missing
python code/tariff_panel/build.py --refresh  # re-downloads the FX and control series
```

The run takes about 2.5 minutes with a warm cache. It requires numpy, pandas, scipy and matplotlib, plus the replication inputs in `data/tariff_shocks/` (no rebuild of the replication is needed).

| file | role |
|---|---|
| `build.py` | Entry point: runs `fetch_fx.fetch`, then `analysis.main`. |
| `panel_paths.py` | Paths. Puts `code/tariff_shocks` on `sys.path`. |
| `fetch_fx.py` | Downloads 14 FRED H.10 currencies, TRY (BIS WS_XRU), VIX and U.S./euro-area 10y yields into `raw/fx/`. `load()` returns e = 100·log(foreign per USD). |
| `panel_data.py` | `build(cfg)` turns one replication tariff database into date × currency panels: τ (U.S. revenue on group j / U.S. imports from j), s_att, s_con (foreign retaliation revenue / j's imports from the U.S.) and day indicators (event, R, unresolved). |
| `lp_panel.py` | Panel LP estimator: WLS with currency × episode or two-way FE, Driscoll–Kraay s.e., event jackknife and Wald tests. |
| `analysis.py` | Specifications (joint, avg, rel, quant, theory, own, ostry). Also: estimation over panels, samples and weights; sign and restriction tests; implied responses; the model comparison (in-sample and leave-one-event-out); N profile; leverage; episode heterogeneity; figures. |
| `report_tables.py` | Writes `results/tables.md` from the CSV outputs. |
| `make_pdf.py` | Renders `REPORT.md` with the figures to `REPORT.pdf` (pandoc to HTML, then headless Chrome/Edge). Run it after `build.py`. |

## Panel variants

All variants are in `analysis.PANELS`. Each is a replication `CONFIGS` entry, optionally with an override:

- `corrected`, `author`: the two databases (the main results);
- `corrected+mx_tr`: adds Mexican and Turkish retaliation;
- `corrected_news`: news-only foreign actions;
- `corrected|window_rule`, `corrected|author_markers`: alternative retaliation rules;
- `corrected+TRY`: adds TRY to the panel.

## Sign convention

An increase in e is USD appreciation. The coefficients λ therefore equal −ν in the paper's notation.
