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
| Unexplained | 5 Apr 2018 ($17.0bn of tariff dollars); 17 Sep 2018 ($34.0bn); 23 Mar 2018 (2.946 vs PIIE 3.32) | left `unresolved` or `approximate` |

## 3. Coding decisions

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

## 4. Open issues

The comparison is in `validation_report.md` §7 and `audit/figure2_comparison.csv`.

* **2018-20.** 27 of 35 U.S. markers and 12 of 18 RoW markers match within 0.005 pp. The misses are:
  * 5 Apr 2018 (unresolved)
  * 17 Sep 2018 (+0.52)
  * 23 Mar and 30 Apr 2018 (product-proxy values)
  * 13 Dec 2019 (0.01)
  * Aug–Sep 2020 aluminium (the authors' base is about 2.5× ours)
  * China Apr–May 2018 and Aug–Sep 2019 (tiered lists)
  * Canada 2020
* **2025.** No U.S. marker reproduces within tolerance:
  * Liberation Day: 14.17 vs 13.9988.
  * Most other days are within 0.2 pp.
  * 6 Mar: the authors code a near-full reversal of the USMCA exemption.
  * 8–10 Apr: the authors' +6.47, +10.28 and +10.28 cannot be derived from any netting of the China increase against the reciprocal pause that we tried.
  * Likely causes are data vintages (the 2025 BEA quarters have since been revised) and unpublished coding choices.
