# Source and decision log

## 1. Sources and versions

* **Authors' data.** No event file, code or replication package is public. The authors' sites link only the papers. All four versions are archived in `raw/eui_wp/`, `raw/cepr_dp/` and `raw/boe_swp/`, and their hashes are in `raw/source_manifest.csv`:
  * EUI WP, June 2025
  * CEPR DP v1, July 2025
  * BoE SWP 1139, August 2025
  * CEPR DP v2, November 2025
* **Baseline.** BoE SWP 1139: Table A.1 (pp. 24–25 of the PDF) and Figure 2 (p. 12).
* **Material from later versions.** Only CEPR v2 adds anything we use:
  * The 2025 counts (16 days / 13 U.S. / 11 RoW), which agree with the BoE table rather than the BoE text.
  * A categorical classification of 41 U.S. events and a continuous retaliation-ratio robustness check. Both are recorded here; neither is used in the baseline.
* **Event descriptions and dates** come from the PIIE trade-war timeline (Bown & Kolb, PDF), the PIIE 2025 Datawrapper timeline (chart NaAq8, archived versions v40, v51, v57 and v142) and the Federal Register (EO 14257 and Annex I, EO 14259, EO 14266). The full registry is in `inputs/sources.csv`.
* **Trade data:**
  * BEA NIPA B021RC (vintage: download date in the manifest)
  * IMF BOP quarterly imports
  * IMF IMTS monthly bilateral imports
  * IMF exchange rates
  * Eurostat P7 (euro area)
  * UN Comtrade (public preview API) HS-level U.S. imports, 2017 and 2024, used as product proxies
* **Not available to the build.** The Census API now requires a key, and FRED was unreachable. IMF IMTS replaces Census for bilateral flows, and the BEA bulk file replaces FRED.

## 2. Recovered author conventions

These were reverse-engineered from the exact Figure 2 vector coordinates. Values are accurate to about 1e-4 pp.

| Item | Convention | Evidence |
|---|---|---|
| Eq. (1) numerator | signed rate × affected imports, using the round narrative values from the announcement (e.g. $29bn steel, $17bn aluminium, $50bn China list 1, $200bn list 3) | e.g. 1 Mar 2018: 0.25×29 + 0.10×17 = 8.95 → 0.295 pp |
| U.S. denominator | BEA B021RC (imports of goods and services, SAAR), the quarter before the event | 2017Q4 3,034.0; 2018Q1 3,093.3; … matched exactly |
| China denominator | IMF BOP goods-and-services imports, previous quarter × 4 | 2018Q1 2,441.6; 2018Q2 2,558.8 |
| Euro-area denominator | Eurostat EA19 P7 for the year (2018: 5,045 **EUR** bn) divided into US$ numerators | EU 7 Mar 2018 and 22 Jun 2018 match only with EUR denominators. This units mismatch is reproduced in `shock_pp`, with a US$ alternative in `shock_alt_pp` |
| Canada denominator | **not recovered** | 2020 values imply about US$1.7tn (GDP-like); the 2025 values are inconsistent with any single convention |
| Rate ranges | midpoint of the announced range, unless Table A.1 prints a single rate | China 3 Aug 2018: 5–25% → 15% on $60bn; 18 Sep 2018: 7% as printed in Table A.1 (tiers 5/10%) |
| Staged increases | the increment, coded on the announcement date | 10 May 2019 coded as +15 pp (10→25%) |
| Implementations | an implementation is coded as a separate event at full value, repeating the announcement | 29 May and 15 Jun 2018 both 0.4041; 9 and 10 Apr 2025 both +10.28 |
| Unexplained | 5 Apr 2018 ($17.0bn of tariff dollars); 17 Sep 2018 ($34.0bn); 23 Mar 2018 (2.946 vs PIIE 3.32) | left `unresolved` or `approximate` |

## 3. Base coding decisions (shared by both databases unless §4 says otherwise)

1. **Event date = first news.** Following Table A.1, an action is dated on its first credible announcement. `news_date` and `effective_date` are kept separately. When an action already announced takes effect, that is a separate row only if Table A.1 lists it.
2. **Business days.** Weekend-dated actions are not rolled forward, because the authors do not (Figure 2b omits China's Saturday 1 Jun 2019 action rather than moving it to Monday). They stay in `event_actions.csv` with `exclusion_reason`, and the daily series skip them. The weekend actions that change the calendar are U.S. 1 Feb 2025 (content coded on Fri 31 Jan, as in Table A.1), U.S. 5 Apr 2025, China 12 Apr 2025 and Canada 1 Feb 2025.
3. **Sample.** 2018-01-01 to 2020-12-31, and 2025-01-01 to 2025-04-11 (the last Table A.1 date).
4. **China-only vs global.** An event is `China` if every U.S. component targets only China. Otherwise it is `World`, which includes the Section 232 and 201 measures with a Chinese share. This gives 21 China and 14 world events for 2018-20, matching Figure 2a.
5. **Partner allocation.**
   * Product actions are spread across partners using HS-level Comtrade shares for the year before the action (2017 for 2018-20, 2024 for 2025), scaled to the narrative total. Shares are not rescaled after exclusions, so exempt partners drop out at their true weight.
   * EO 14257 uses the Annex I rates parsed from the White House PDF (57 countries and EU members → 83 ISO codes) and 10% elsewhere; Canada and Mexico are exempt.
   * The 9 Apr pause is coded as −(rate − 10) for Annex I partners other than China.
6. **Bilateral denominators.** Bilateral shocks use the imposing economy's trailing-12-month imports from that partner (IMF IMTS), ending the month before the event. The EU aggregate uses EU28 to 2019 and EU27 from 2020. Foreign responses use the responder's imports from the U.S. Contributions to the aggregate use the total-import denominator, so they sum to the aggregate exactly.
7. **Zero vs missing.** 0 means either a business day with no in-sample event, or a partner confirmed outside an action's scope. Missing means an unresolved magnitude or an unallocated component; it is never filled with zero.
8. **Phase One (13 Dec 2019).** Only the List 4B cancellation (−15% on $160bn) is in the baseline, matching the authors' value. The List 4A halving (15→7.5% on $112bn) is kept but excluded.
9. **Retaliation.** All three measures sit side by side, and none is chosen as "the" measure:
   * `retaliation_window` is the mechanical rule: a Table A.1 action by China, the EU or Canada at t+0 to t+7 calendar days, same day included.
   * `retaliation_narrative` requires documentary evidence.
   * `retaliation_baseline` uses the authors' digitized markers where they exist.
   * The window rule matches the authors on 46 of 48 U.S. days. The exceptions are 15 and 18 Jun 2018, which the authors leave hollow.
   * Each foreign action keeps one ID. `primary_link_for_foreign_action` prevents double counting when windows overlap.
   * No intensity measure is defined.
10. **Canada status.** Canadian magnitudes are capped at `approximate` because the authors' denominator is unknown.

## 4. Author-matched vs corrected database

**`author/`** follows the published sequence:
* Events and China/world labels: Table A.1 and Figure 2.
* Retaliation: the authors' filled markers (`retaliation_baseline`).
* Denominators: the authors' conventions, including the EUR euro-area denominator.
* Overrides that make the coding consistent with the published values:
  * The reciprocal pause is dropped on 9 and 10 Apr 2025.
  * The 6 Mar 2025 USMCA exemption is coded as a full reversal.
* Remaining gaps are closed by **calibration**. A marker's resolved components are scaled by the factor that makes the event equal the digitized value (`author-calibrated`, factor in `calibration_factor`). Where no component can carry it, the digitized value is used at event level only (`author-digitized`).
* Every factor is in `author/audit/author_calibration.csv`. A factor far from 1 means we cannot explain the authors' number:

| Factor | Events |
|---|---|
| 0.11–0.25 | Canada |
| 0.68 | 17 Sep 2018 |
| 2.5 | Aug–Sep 2020 aluminium |
| 2.56 | 9–10 Apr 2025 |

**`corrected/`** applies the authors' rules consistently. Each change has a reason in `inputs/variant_overrides.csv` or `inputs/action_coding_additions.csv` (rows carry a `group`, one per switch in `build_shocks.CONFIGS`, §6); it is also echoed in the `variant_change` column.

1. **Weekend actions roll to the next business day** rather than being dropped, since markets first trade them then. Affected actions:
   * China 1 Jun 2019 (to 3 Jun)
   * Canada 1 Jul 2018 (to 2 Jul)
   * G20 truce 1 Dec 2018 (to 3 Dec)
   * Delay 24 Feb 2019 (to 25 Feb)
   * Tweet 5 May 2019 (to 6 May)
   * Canada 1 Feb 2025 (to 3 Feb, where it nets against the same-day pause)
   * The 10% baseline 5 Apr 2025 (to 7 Apr)

   U.S. 1 Feb 2025 stays excluded: its content is the 31 Jan announcement. China 12 Apr 2025 rolls to 14 Apr, outside the sample.
2. **Missed actions added:**
   * The Phase One List 4A halving (13 Dec 2019) and its implementation (14 Feb 2020).
   * Canada's removal of its countermeasures (17 May 2019).
   * The implementation on 9 Apr 2025 of the country-specific reciprocal rates and China's 34% and +50. Under the authors' own convention of implementation events, these belong in the record.
3. **Mixed U.S. days are split** into a China leg and a world leg (`leg`, `event_id`).
   * 9 Apr 2025, China leg: +11.3 (34% and +50 take effect, +41 announced).
   * 9 Apr 2025, world leg: 0.0 (implementation and pause on the same day).
   * 10 Apr 2025, China leg: +4.0.
   * 10 Apr 2025, world leg: −6.2 (pause in force).
   * 3 Mar 2025 also splits, into a China +10 leg and a Canada/Mexico leg.
4. **News-only shock** (`shock_news_pp`, daily `*_shock_news_pp`). This excludes pure implementation components; for example, 9 Apr 2025 world becomes −6.2 and 10 Apr becomes 0. The two conventions bracket how markets might price an implementation that was already announced.
5. **Euro-area denominator in US$.** IMF BOP extra-euro-area goods and services imports, previous quarter × 4. This is both the correct unit and the correct concept, since intra-euro-area trade is not imports of the euro area. Euro-area shocks rise by about 60% relative to the authors' EUR-denominated P7.
6. **Retaliation is targeted and direction-matched** (`retaliation_targeted` = `retaliation_baseline`). A U.S. event counts as retaliated only if, within 0–7 calendar days, an economy it targeted (one with positive affected imports) acts in the same direction. A reciprocated de-escalation counts, consistent with γ in the model. The authors' any-responder rule stays available as `retaliation_window`. Partner-split days get one flag per leg, and eq. (3) uses leg-specific interactions.

What is *not* changed in `corrected/` (it is the same as the base coding):
* 17 Sep 2018 at 25% on $200bn.
* 6 Mar 2025 at the USMCA share (an assumption, pending CBP data).
* The Canada denominator.
* 5 Apr 2018 left unresolved (no rate was announced).

## 5. Local projections: Figures 3, 4 and B.1 (`lp.py`, `lp_figures.py`)

* **Specification.** Equations (2) and (3) of the paper, estimated on business days 2018–2020 with the shock equal to 0 on non-event days. Horizons h = 0–60 business days. Newey–West (Bartlett, 4 lags); 4 lags of the daily change of the dependent variable. Bands are 68% and 90%. `lp.py` computes OLS and the HAC covariance directly; it reproduces statsmodels `OLS(...).fit(cov_type="HAC", maxlags=4)` to 1e-14, and is fast enough for the leave-one-out runs.
* **Exchange rates:**
  * BIS daily nominal broad effective rates for the USD, CNY and euro area.
  * CNY per USD (FRED DEXCHUS, noon NY) as a proxy for CNH/USD. No free CNH history back to 2018 was found.
  * EUR per USD = 1 / FRED DEXUSEU, so a decline is a USD depreciation, as in the paper's Figure 4.
* **Controls.** The authors use five controls; only two are freely available, so spec `controls` uses lagged VIX and the lagged U.S. minus euro-area AAA 10-year yield, and spec `lags_only` uses none. Not reproduced:
  * the Stavrakeva–Tang macro-news index
  * the China 10-year yield
  * Du–Tepper–Verdelhan 3-month CIP deviations
* **Retaliated shock.** εᴿᵉᵗ = ε × Ret on single-leg days. On split days in `corrected/` it is Σ legs ε_leg × Ret_leg.
* **Global sample (Figures 4 and B.1).** "Restricting our sample to these 14 global events": ε is the world leg and Ret its retaliation flag. China-only event days are dropped from the regression sample (`global_mode="drop"`). Keeping them as non-event days (`"zero"`) gives practically identical estimates (`robustness/tables.md`), so the published figures cannot tell the two apart; we use the literal reading.
* **Benchmark.** The published lines and bands of all three figures are digitized from the vector paths (`digitize_lp_figures.py` → `digitized/figure{3,4,B1}_digitized.csv`; tick-fit residuals ≤ 1.4e-3). The fit is in `lp/lp_fit_to_published.csv`.

## 6. Correction switches and ablations (`build_shocks.CONFIGS`, `robustness.py`)

* Each correction in §4 is a switch, so the two databases are two settings of the same builder:
  * `weekend_roll`
  * `missed_us`
  * `missed_foreign`
  * `impl_2025`
  * `author_sequence_2025`
  * `leg_split`
  * `eu_usd_den`
  * `calibrate`
  * `author_labels`
  * `retaliation` (author_markers / window / targeted)
  * `mx_tr`
* Missed actions are split into U.S. and foreign actions, because the two act through different channels: the shock series vs the retaliation flags.
* **One at a time.** Each switch is turned on alone starting from the author database, and off alone starting from the corrected database.
* **Calibration in single-switch runs.** Single-switch runs from the author side use `calibrate="stored"`. This applies the author calibration factors per `action_id`, plus the author's event-level values, and follows any roll. Added actions therefore enter at their rebuilt size, instead of being absorbed by re-calibrating the day to the Figure 2 value. `robustness.py` checks that stored calibration reproduces the author database exactly.
* **Missed actions on weekends.** Missed weekend actions are rolled forward even when `weekend_roll` is off; otherwise they could never enter the business-day sample.
* **Methodological variants:** `lags_only`, the news-only shock, and the global `zero` mode.
* **Leave-one-event-out.** Each U.S. event day in the Figure 3 or global sample is dropped from the regression sample in turn (author and corrected, controls spec).
* **Summary statistic.** The average response over h = 5–25, plus the number of horizons at which the 90% band excludes zero (`lp.summarize`).

## 7. Mexico and Turkey (switch `mx_tr`)

* **Sources.** Actions are from the official gazettes and press (sources `DOF_MX`, `USTR_MX2019`, `KPMG_TR`, `DAILYSABAH_TR`, `BAKERMCK_TR`, `REUTERS_TR`). Denominators are IMF BOP goods and services imports × 4, as for China. MEX and TUR were added to the IMF queries; existing values are unchanged.
* **Mexico:**
  * 5 Jun 2018: decree published and in force. 7–25% by line, midpoint 16% (the range convention) on about $3bn.
  * 20 May 2019: removal.

  Mexico's 2025 statements (1 Feb, 4 Mar, 9 Mar) were threats or decisions not to act, so they are not coded.
* **Turkey.** Turkish sources give duty amounts, not trade values, so the rate is set so that rate × $1.8bn equals the stated duty.
  * 21 Jun 2018: $266.5m of duty on $1.8bn → 14.8pp.
  * 15 Aug 2018: doubling, +14.8pp. The $533m is total duty, not a trade value.
  * 22 May 2019: halving, −14.5pp.

  The U.S. actions Turkey's 2019 cut answers (Proclamation 9886; the end of GSP status) are not in Table A.1 and are not added.
* **How they enter the retaliation flag.** They count as responders under the targeted rule. In the author database they are added on top of the published markers, since the markers cannot be re-derived. They flip the following events to "retaliated":
  * 1 Jun 2018 (via Mexico)
  * 10 Aug 2018 (via Turkey)
  * 17 May 2019 (via Mexico; author database only, since the corrected database already flags it)
* **Not part of `corrected/`.** The `mx_tr` switch stays a sensitivity case, because the authors' design restricts responders to China, the EU and Canada (`author+mx_tr`, `corrected+mx_tr`).

## 8. Open issues

* 2018-20 magnitudes not explained by any coding: 5 Apr 2018, 17 Sep 2018, Aug–Sep 2020 aluminium (U.S.), Canada's denominator, and the Chinese tiered lists of Aug–Sep 2019.
* 2025: the authors' 8–10 Apr values (+6.47, +10.28, +10.28) are close to the corrected China leg (+4.9, +11.3, +4.0) only on 9 Apr. Their world label and the absence of the pause are not recoverable from the paper.
* The CNH, macro-news, China yield and CIP inputs would be needed to match the published Figures 3, 4 and B.1 exactly. The Figure 4 EUR/USD β1 and the Figure B.1 USD average are the weakest matches.
