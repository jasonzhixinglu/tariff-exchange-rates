# Data dictionary: `data/tariff_shocks/`

**Layout.**
* Shared, at the top level: `events_as_published.csv`, `digitized/`, `inputs/`, `raw/`, `validation_report.md`.
* Per database: `author/` (matches the published sequence) and `corrected/` (our preferred construction; see DECISION_LOG §4). Each holds the same files: `event_actions.csv`, `event_tariff_shocks.csv`, `daily_tariff_shocks.csv`, `bilateral_tariff_shocks.csv`, `daily_bilateral_tariff_shocks.csv`, `bilateral_tariff_coverage.csv`, `retaliation_links.csv`, `audit/` and `figures/`.
* Local projections: `lp/` (Figures 3, 4 and B.1). Robustness: `robustness/`. Report: `REPLICATION_REPORT.md`.

**Units.** Shocks (`*_pp`) are percentage points of the imposing economy's total imports. Trade values (`*_usd_bn`) are US$ billions. Dates are ISO `YYYY-MM-DD`.

**Economy codes.** `imposing` is one of US, CN, EU, CA, MX or TR (MX and TR only with the `mx_tr` switch); `economy` is US, CN, EA (euro area), CA, MX or TR. The daily files carry `mx_*` and `tr_*` columns, which are zero in `author/` and `corrected/`. Partners are ISO-3 codes; `EU` is the EU aggregate (EU28 before 2020, EU27 after).

**`magnitude_status`** takes one of four values:
* `author-provided`: taken directly from the authors. No value has this status, because no author data file exists; their values appear only as digitized reference columns.
* `reconstructed`: rebuilt with the authors' recovered method; it matches the digitized value where one exists.
* `approximate`: rebuilt with a documented proxy or assumption.
* `unresolved`: no defensible magnitude, so the value stays missing (never zero).
* `author-calibrated` (`author/` only): components scaled so the event equals the digitized published value; the factor is in `calibration_factor`.
* `author-digitized` (`author/` only): the published value is used at event level and not allocated to partners.

## Hand-coded inputs (`inputs/`)

### `action_coding.csv` (one row per action or component)

| column | meaning |
|---|---|
| action_id | unique ID: U = U.S., CN / EU / CA / MX / TR = foreign, then yymmdd and a component letter |
| row_id | Table A.1 row (`A1_Ann` 2018-20, `A1_Bnn` 2025); blank if the action is not in the table |
| side, imposing, us_scope | US or RoW; imposing economy; for U.S. actions, `China` (China-only) or `World` |
| event_date / news_date / effective_date | date used in the event study (first news, as in Table A.1) / announcement / entry into force |
| action_type, direction | imposition, increase, cancellation, rate_cut, exemption, pause, …; +1 escalation, −1 de-escalation |
| component, products | short description; products covered |
| rate_prior_pct, rate_new_pct, rate_signed_pp | prior and new ad valorem rate; signed change used in eq. (1) |
| affected_value, affected_currency, affected_basis | narrative trade value and currency; basis (`narrative`, `proxy`, `imports`, …) |
| proxy_world_total_bn | narrative world total used to scale HS proxy shares |
| coverage_share | share of the allocated base that is covered (default 1) |
| allocation | partner-allocation rule; syntax below |
| in_table, in_baseline | 1 if in Table A.1; 1 if part of the baseline shock |
| exclusion_reason | why a component is outside the baseline or the sample |
| magnitude_status | see the status definitions above |
| coding_note, source | reasoning; `sources.csv` keys separated by `;` |

**Allocation syntax:**
* `single:ISO`: the whole value goes to one partner.
* `imports:ISO`: the partner's trailing-12-month U.S. imports.
* `imports_less:ISO:groups:year`: as `imports`, less HS proxy groups already tariffed.
* `row_imports:CHN`: the responder's trailing-12-month imports from the U.S.
* `proxy:groups:year[:only=..|except=..]`: Comtrade HS proxy partner shares, scaled to `affected_value` or `proxy_world_total_bn`.
* `proxy_value:…`: raw proxy values.
* `annex1:impose|pause`: EO 14257 Annex I rates (10% otherwise; Canada and Mexico exempt); `pause` gives −(rate − 10) and excludes China.
* `aggregate_only`: no partner split.

### `variant_overrides.csv` and `action_coding_additions.csv`
* `variant_overrides.csv`: `group`, `action_id`, `field`, `value`, `reason`. Sets one field of one base row when the switch named by `group` is on.
* `action_coding_additions.csv`: `group` plus all `action_coding.csv` columns. Rows that exist only when that switch is on.
* Groups: `missed_us`, `missed_foreign`, `impl_2025` (on in `corrected/`), `author_sequence_2025` (on in `author/`), `mx_tr` (sensitivity only). See `build_shocks.CONFIGS` and DECISION_LOG §6.

### `retaliation_narrative.csv`

| column | meaning |
|---|---|
| foreign_action_id | an `action_id` with side = RoW |
| us_action_ids | the U.S. action(s) it answered, separated by `;` |
| link_strength | `explicit` (the official notice names the U.S. measure), `weak` (contemporaneous press only) or `author_narrative` (the paper's text) |
| evidence, source | quote or summary; source keys |

## Outputs

### `events_as_published.csv`: literal transcription of Table A.1 (62 rows)
`row_id`, `pdf_page`, `printed_date`, `description` (as printed), `us_event_printed` and `row_event_printed` (cells as printed), `panel` (A = 2018-20, B = 2025), `date`, `weekday`, `is_business_day`, `us_code` and `row_code` (as printed), `has_us_action`, `has_row_action`, `has_both`, `source`.

### `event_actions.csv`: component level (135 rows)
All `action_coding.csv` columns, plus:

| column | meaning |
|---|---|
| economy | eq. (1) economy |
| rate_increment_pp | new − prior rate |
| affected_imports_usd_bn | allocated affected imports, US$ |
| tariff_revenue_usd_bn | Σ rate × affected imports (the eq. (1) numerator) |
| denominator_usd_bn, denominator_source | total imports, author convention (DECISION_LOG §2) |
| shock_pp | 100 × revenue / denominator |
| denominator_alt_usd_bn, shock_alt_pp | alternative: U.S. trailing-12-month goods imports; China, EA and Canada US$ BOP previous quarter × 4 |
| n_partners, allocation_note | partners allocated; FX and proxy notes |
| is_retaliation_window | RoW only: falls in [t, t+7] of some U.S. event |
| is_retaliation_narrative | RoW only: a narrative link exists |
| original_event_date, rolled_from_weekend | date before a weekend roll-forward (`corrected/`) |
| is_implementation | `action_type` = implementation (excluded from news-only shocks) |
| calibration_factor | `author/`: scale applied to match the published value (1 = none) |
| variant_change | overrides and additions applied in this database, with reasons |

### `event_tariff_shocks.csv`: one row per event date × imposing economy (× U.S. leg in `corrected/`)
| column | meaning |
|---|---|
| event_id, leg | `date_imposer[_leg]`; leg is China or World on split U.S. days (`corrected/`) |
| shock_news_pp | sum of non-implementation components |
| author_value_pp, author_value_unallocated | digitized published value; event-level override flag (`author/`) |
| retaliation_targeted, targeted_responders | targeted, direction-matched 7-day rule |
| shock_pp | sum over baseline components; NaN only if every component is unresolved |
| shock_pp_complete | NaN if any baseline component is unresolved |
| has_unresolved_component | flag |
| shock_alt_pp, tariff_revenue_usd_bn | alternative-denominator shock; numerator |
| us_scope | China if all U.S. components are China-only, else World |
| sample, is_business_day, in_sample | sample is `2018-2020` or `2025` (to Apr 11); in_sample = in Table A.1, on a business day, and within a sample |
| author_marker_series, author_marker_filled | digitized Figure 2 marker (reference only) |
| retaliation_window | U.S. rows: a Table A.1 action by CN, EU or CA within 0–7 calendar days |
| retaliation_window_incl_nontable | as above, with non-table foreign actions |
| retaliation_narrative | a documentary link exists |
| retaliation_baseline | the authors' filled marker where digitized, else `retaliation_window` (`retaliation_baseline_source` says which) |
| n_window_foreign_actions, window_responders, n_narrative_links | counts and responders |

### `daily_tariff_shocks.csv`: business days, 2018-01-02 to 2020-12-31 and 2025-01-01 to 2025-04-11
| column | meaning |
|---|---|
| us_shock_pp, us_china_shock_pp, us_world_shock_pp, cn_shock_pp, ea_shock_pp, ca_shock_pp | in-sample shocks. 0 = verified no-event day; NaN = event with an unresolved magnitude |
| *_alt_pp | alternative denominators |
| us_event, row_event, us_event_scope, us_has_unresolved_component | event indicators |
| retaliation_baseline, retaliation_window, retaliation_targeted, retaliation_narrative | 0/1 on U.S. event days; empty otherwise |
| retaliation_baseline_us_china, retaliation_baseline_us_world | baseline flag per U.S. leg |
| *_shock_news_pp | news-only shocks |

### `bilateral_tariff_shocks.csv`: action × partner
| column | meaning |
|---|---|
| partner, eu_member | ISO-3 code (USA for foreign actions) |
| affected_imports_usd_bn, rate_signed_pp, tariff_revenue_usd_bn | allocated base, rate and revenue |
| partner_imports_ttm_usd_bn | imposing economy's trailing-12-month imports from the partner, ending the month before the event (IMF IMTS) |
| bilateral_shock_pp | 100 × revenue / partner imports |
| aggregate_denominator_usd_bn, contribution_to_aggregate_pp | 100 × revenue / total imports. Summed over partners, this equals the component's `shock_pp` exactly |

### `daily_bilateral_tariff_shocks.csv`: business day × imposing × partner
The U.S. rows cover 18 core partners, with EU members combined as `EU`. Foreign rows have partner USA.

`status` is one of:
* `event`: a tariffed partner on an event day.
* `confirmed_untariffed`: an event day, but this partner's exposure is zero.
* `verified_zero`: no event that day.
* `unresolved_exposure`: an event with unallocated components; the value is NaN.

### `bilateral_tariff_coverage.csv`: action × partner coverage class
`coverage_status` is one of:
* `confirmed_target`
* `confirmed_target_magnitude_unresolved`
* `confirmed_untariffed`: an explicit exemption, or `ALL_OTHER` for partner-specific actions.
* `unresolved`: `UNALLOCATED`, for `aggregate_only` components.

### `retaliation_links.csv`: candidate U.S. → foreign links
Each row pairs a U.S. event day with a foreign action in its 7-day window, or with a narrative link.

| column | meaning |
|---|---|
| day_gap | foreign date − U.S. date, in calendar days; weekends count |
| in_7day_window, same_day | 0 ≤ gap ≤ 7; gap = 0 |
| narrative_* | link from `retaliation_narrative.csv` |
| other_candidate_us_events | other in-sample U.S. events in the 7 days before the response (overlaps) |
| attribution_uncertainty | low = explicit narrative; medium = weak narrative or a unique window candidate; high = window only, with competing U.S. events |
| foreign_shock_pp, foreign_shock_alt_pp, foreign_tariff_revenue_usd_bn | magnitudes of the response |
| primary_link_for_foreign_action | marks the earliest link for each foreign action. Filter on it so that each response counts once when aggregating |
| n_links_for_foreign_action | number of links for that foreign action |

De-escalations (`foreign_direction` = −1) are kept and flagged, and they count towards `retaliation_window`. This matches the authors: both the 15 Sep 2020 U.S. rollback and Canada's same-day rollback are filled markers.

### `digitized/figure2_digitized.csv`: the authors' Figure 2 values
Recovered from the PDF vector paths:
* `panel` (a–d), `series`, `filled` (filled marker = retaliated)
* `date` (snapped to the day; the residual is in `date_snap_residual_days`) and `value_pp`
* the axis-fit diagnostics
* `value_status` = digitized

### `audit/`
* `excluded_or_added_actions.csv`: components outside the baseline, not in Table A.1, or added in this database.
* `author_calibration.csv` (`author/` only): marker-by-marker calibration factors and treatment.
* `unresolved_actions.csv`: components with unresolved magnitudes.
* `figure2_comparison.csv`: reconstructed vs digitized values, marker by marker.

### `retaliation_links.csv`, additional columns
`us_event_id`, `us_leg`, `us_direction`, `us_targets` (responders with exposure), `responder_targeted`, `same_direction`, `qualifies_window` (the authors' rule), `qualifies_targeted` (the corrected rule), `foreign_original_date`, `foreign_rolled_from_weekend`. `primary_link_for_foreign_action` marks the first *qualifying* link under the database's own rule.

### `digitized/figure{3,4,B1}_digitized.csv`: published local projections
* `figure`: figure3 (PDF page 15), figure4 (page 18) or figureB1 (page 26).
* `panel`: A_average, B1_no_retaliation, B2_marginal_retaliation, or B1plusB2_retaliation. Figure 4 has the last three; B.1 has A_average only.
* `column`: effective or bilateral.
* `series`: Figure 3 has effective_usd, effective_cny, and cny_per_usd (published as CNH/USD). Figures 4 and B.1 have effective_usd, effective_eur, and eur_per_usd (published as "EUR/USD", where a decline = USD depreciation).
* Values: `h` (0–60), `beta`, and the bands `lo68`, `hi68`, `lo90`, `hi90`, in % per 1pp shock.
* Diagnostics: `ytick_fit_maxres` (max residual of the axis fit), `n_ticks`, `n_bands`.

### `lp/`
* `lp_estimates.csv`: one row per `figure`, `db` (author, corrected, corrected_news), `spec` (controls, lags_only), `outcome`, `panel` and `h`. Values: `beta`, `se`, the bands, `nobs`, `n_events` and `n_ret_events`.
* `lp_fit_to_published.csv`: per figure, db, spec, panel and outcome. Columns:
  * `corr`: correlation with the published line
  * `mean_abs_gap`: mean absolute gap
  * `same_sign_share`: share of horizons with the same sign
  * `pub_inside_our90_share`: share of horizons where the published estimate lies inside our 90% band
  * `avg_h5_25` and `pub_avg_h5_25`
* `lp_summary.csv`: per figure, db (including `published`), spec, panel and outcome. Columns:
  * `avg_h5_25`, `beta_h20`, `peak`
  * `n_sig90`: horizons where the 90% band excludes zero; split into `n_sig90_pos` and `n_sig90_neg`
  * `n_events`, `n_ret_events`
* `lp_sample.csv`: sample sizes.
* `<figure>_<db>_<spec>.png`: replication (solid, with bands) over the published lines (dashed).

### `robustness/`
* `configurations.csv`: every configuration and its switches (`build_shocks.CONFIGS` keys), with a description and group.
* `event_inputs.csv`: per configuration, sample (`all` = Figure 3, `global` = Figures 4/B.1) and event day: `eps`, `eps_ret`, `ret`.
* `ablation_summary.csv`: `lp_summary` statistics for every configuration. `method` is controls, lags_only, news_only_shock or global_zero; non-baseline methods appear as `<db>|<method>`.
* `headline.csv`: the eleven headline statistics (`statistic`) per configuration.
* `loo_summary.csv`: statistics with each event day dropped (`dropped`, plus that day's `dropped_eps` and `dropped_ret`; `none` = full sample).
* `loo_influence.csv`: per statistic and db, the full-sample value, the leave-one-out range, the most influential day, and the drops that flip the sign.
* `tables.md`: the report tables. `ablation_headline.png` and `loo_ranges.png` show the same information as charts.
