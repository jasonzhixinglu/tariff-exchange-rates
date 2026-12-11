# Retaliation intensity and tariff transmission: the 2025 episode

*This addendum applies the retaliation-intensity framework of `tariff_shock_RETALIATION_INTENSITY_REPORT.pdf` (2018–20) to 2025. As in the earlier follow-ups, the two episodes are analysed separately and never pooled. Inputs are the 2025 daily panel (`data/tariff_panel`) and the 2025 intraday announcement units (`data/tariff_followup`); neither is modified. Code: `code/tariff_retint/ri_2025*.py`. Results: `data/tariff_retint/results/y25_*.csv`.*

## 1. Summary

> **Does 2025 supply the variation in retaliation intensity that 2018–20 lacked? No.** Retaliation in 2025 was frequent but small relative to U.S. tariffs. Eight of the 12 daily U.S. events had matched retaliation, mostly with γ between 0.1 and 0.4. Liberation Day, which dominates τ̄, had γ = 0.12 (China's 34% only), or 0.145 once the EU's 8 May list is counted. One event carries the variation in the interaction regressor:
>
> - **Daily panel:** China's 8 April +50%, with 85% of Σγ²τ̄² under the baseline matching (γ = 2.68). Under the news convention it carries 45% (γ = 1.0).
> - **Intraday units:** Geneva, a de-escalation, with 74%.
>
> The concentration is worse than in 2018–20, where the largest event carried 23%.

> **Within 2025: what moves with tariffs, and does retaliation condition it? It does not.**
>
> - **Average dollar (λavg):** indistinguishable from zero at every horizon and in every window.
> - **Relative treatment (λrel):** positive but small. It is 0.005 per pp on impact (one-sided p = 0.015) and 0.017 at h 11–20 (p = 0.003), roughly one-seventh to one-tenth of the 2018–20 value per pp.
> - **Interaction (δavg):** has the theory's sign (negative) in every 2025 specification but is never significant at 5% in the continuous model.
>   - The best result is −0.08 in 3-hour windows, one-sided p = 0.10.
>   - The sign reverses when the two mixed units (9 April pause, Geneva) are dropped, and when only escalations are used.
> - **Fit:** interaction models predict held-out events no better than M1, except when Liberation Day is dropped.
> - **Conclusion:** the interaction is not identified in 2025 either.

> **Can the 2018–20 retaliation-conditional model account for 2025? No.** Its average-dollar predictions for 2025 are worse than predicting no move at all: out-of-sample R² is −2.2 to −6.5 for M1, M3 and M4 alike. The miss comes mostly from Liberation Day.
>
> - **Prediction vs outcome:** the models predict a dollar rise of about +3.0%. The dollar moved +0.03% in the 3-hour window and −1.1% in the daily window.
> - **δ needed at the observed γ = 0.145:** −1.1 to −1.6, about 20 times the 2018–20 impact estimate (−0.06) and the theory value (−0.06).
> - **γ needed under the theory's δ:** 2.4–3.6, i.e. retaliation of 2½–3½ times the U.S. increase.
>
> Realized retaliation intensity therefore does not explain why the dollar failed to appreciate in 2025. This agrees with the earlier follow-up's finding for anticipated retaliation.

> **What can go into the paper.** 2025 strengthens rather than relaxes the conclusion of the 2018–20 report: the data do not identify how retaliation intensity conditions transmission. The 2025 γ table belongs beside the 2018–20 one as documentation. The Liberation Day calculation (Table 9) can support a sentence of this kind: the observed retaliation was far too small for a retaliation-conditional transmission model to reproduce the dollar's response.

## 2. Retaliation intensity in 2025

**Definitions** are those of the main report: γ = s̄ᵐ/τ̄ in effective-rate units, where s̄ᵐ is the matched foreign retaliation, equal-weighted over the 14 currencies.
- **Matching:** each foreign response is assigned to exactly one U.S. event, and γ is never truncated.
- **Zeros and gaps:** a genuine zero (no response) is distinguished from undefined (τ̄ = 0).
- **De-escalations:** γ is the ratio of foreign to U.S. liberalization when the signs agree. A sign conflict sets γ = 0 and is flagged.

**Daily events.** The panel's 2025 window (2 Jan – 11 Apr) contains 12 resolved U.S. event days (Table 1). Two conventions are reported:
- **Baseline (narr):** the 2018–20 rule. Each foreign action goes to the closest preceding U.S. event with an explicit narrative link, and implementation actions count. Under this rule China's 10 April implementation of its 84% is added to its 9 April announcement, so the 8 April U.S. event gets γ = 2.68.
- **News convention:** implementations excluded. The same event gets γ = 1.0, exact matching.

The database's binary indicator R equals 1 on 11 of the 12 days (all but 26 March). The binary model M2 is therefore identified by a single event and is not interpreted.

**Table 1. 2025 daily U.S. events and matched retaliation.** τ̄ and s̄ᵐ are in pp of imports (equal-weighted). γ value = matched retaliation revenue / U.S. tariff revenue.

{{TABLE:daily_gamma}}

**Intraday units.** The 49 announcement units of the multilateral follow-up cover 31 January – 11 August 2025. 31 of them have U.S. tariff content.
- **Matching rule:** each of the 14 foreign units is assigned to one U.S. unit by the response its government stated (`inputs/y25_unit_matching.csv`, with the basis for each match). For example, the EU's 9 April vote implements the steel and aluminium countermeasures and is matched to the Section 232 extension, not to Liberation Day.
- **Simultaneous moves:** where both sides moved within one unit (Canada's 3 February pause, Geneva), the unit's own foreign content counts as matched.
- **Sign conflict:** the 9 April pause cut tariffs on most partners but raised China's. China's response (125%) and the EU's suspension leave a net positive s̄ᵐ against a negative τ̄. That is a sign conflict, so γ is set to 0 and flagged.

**Table 2. 2025 intraday U.S. units with non-zero or flagged retaliation intensity.**

{{TABLE:units_gamma}}

{{FIG:1|Retaliation intensity by announcement. 2025's identifying weight sits at low γ (Liberation Day). Only one event, China's +50% on 8 April, reaches γ ≥ 1 in the daily panel, and only the Geneva de-escalation does so among the intraday units.}}

**Table 3. How much γ variation each sample supplies.** Weights τ̄² and Στ̃² are each event's contribution to the aggregate and relative interaction regressors. The last column is the share of Σγ²τ̄² (the aggregate interaction's sum of squares) that comes from the single largest event.

{{TABLE:variation}}

2025 has a weighted standard deviation of γ similar to 2018–20's (0.15–0.36 against 0.39), but the daily panel has one-third as many events. Its interaction variation is far more concentrated: one event provides 45–85% of it, against 23% in 2018–20. Nothing in 2025 resembles China's 2018 matching rounds at γ ≈ 3.2. Liberation Day, the episode's dominant event, had γ close to zero. Even scaling its τ̄ by the 0.7 coverage factor used as robustness in the multilateral follow-up would raise its γ only to about 0.2.

## 3. Within-2025 estimates

### 3.1 Daily local projections

**Specification:** the same models, controls and estimator as for 2018–20, on the 73 business days of the 2025 panel. Outcomes run to h = 20 (9 May), which keeps Geneva (12 May) out of every window.

**Inference:** delete-one-event jackknife over the 15 announcement days (U.S. and foreign), t(14). The April events fall on consecutive days, so long horizons overlap almost completely. With 15 clusters the month-block jackknife has only four blocks and is not reported.

**Table 4. 2025 daily LP coefficients by horizon range** (jackknife s.e.; \*/\*\*/\*\*\* two-sided 10/5/1%; separate aggregate and relative regressions unless the model is M4).

{{TABLE:daily}}

{{FIG:2|λ paths under M1: 2025 against 2018–20. In 2025 the average dollar does not respond to τ̄, and relative treatment is positive but about an order of magnitude smaller per pp.}}

- **λavg:** never distinguishable from zero. Point estimates run from +0.01 to +0.03 at h ≤ 5 and from −0.05 to −0.06 at h 6–20.
- **λrel:** positive from impact. It is 0.005 (0.002) at h = 0 and 0.017 (0.005) at h 11–20, both significant one-sided. That is about one-seventh to one-tenth of the 2018–20 values (0.09–0.15). It translates to roughly 0.2% of differential dollar appreciation for a 14 pp bilateral deviation such as China's on Liberation Day.
- **δavg:** negative in every range under both conventions, as theory predicts.
  - **Baseline:** −0.01 to −0.08.
  - **News convention:** −0.08 to −0.28.
  - **Precision:** no one-sided p-value is below 0.11. The confidence intervals include both zero and the theory value.
- **δrel:** zero under the baseline. Under the news convention it is +0.04 to +0.08 at h ≥ 1 (two-sided p = 0.05–0.15), well above the theory value, which is close to zero (|δrel| ≤ 0.004).
- **M4:** fixes λrel at 0.001–0.007 (baseline), insignificant. With news-convention γ it is 0.012–0.019 at h ≥ 1 (p ≤ 0.05).

**Table 5. Theory restrictions and fit, 2025 daily.** The restriction test is the jackknife Wald test of δ = theory(λ) for both sides in the joint M3, F(2, 14). LOEO SSE is the leave-one-event-out squared prediction error of the joint model relative to M1 (below 1 = better than M1).

{{TABLE:daily_tests}}

- **Restrictions:** not rejected at 5% at any horizon, under either convention. With 15 clusters and one dominant event that says little: the test has almost no power.
- **Fit:** the continuous interaction model M3 predicts held-out events worse than M1 at every range under the baseline γ (SSE up to 2.1 times M1's). Under the news convention it is within ±20% of M1. The theory-restricted M4 ranges from 2% better to 26% worse than M1.

### 3.2 Intraday announcement units

The intraday units separate announcements that the daily panel merges. They extend through August, including the deals, Geneva and the July letters. Each unit is one observation:
- **Aggregate regression:** ē on τ̄ (and γτ̄), with a constant.
- **Relative regression:** ẽⱼ on τ̃ⱼ (and γτ̃ⱼ), within-unit deviations.
- **Inference:** delete-one-unit jackknife, G = 31, t(30).

**Table 6. 2025 intraday unit regressions by window** (jackknife s.e.; stars two-sided, except that M3 δavg is tested one-sided, δavg < 0).

{{TABLE:units}}

- **λavg:** about zero in every window (+0.005 to −0.04).
- **λrel:** 0.008–0.013, significant at 10% only in the daily window.
- **Binary interaction 1[γ > 0]:** δavg = −0.06 (p = 0.09) in the 3-hour window, −0.13 (p = 0.04) at 24 hours, and −0.13 (p = 0.26) in the daily window.
- **Continuous interaction δavg:** −0.07 to −0.10, one-sided p = 0.10 to 0.23.
- **Adding a γ main effect (M3c), 3-hour window:** δavg becomes significant (−0.07, p = 0.05), but so does the main effect (+0.19, p = 0.03). That pattern is Geneva: a de-escalation with γ = 1.3 that came with a +0.65% dollar rise.
- **δrel:** zero throughout.
- **Restrictions:** not rejected on the full sample.
- **Fit:** both interaction models predict held-out units worse than M1 (SSE ratios 1.03–1.21).

**Table 7. Sensitivity of the 3-hour unit regressions.**

{{TABLE:units_rob}}

The negative δavg does not survive the obvious sample checks:
- **Mixed units dropped** (9 April pause and Geneva): +0.01.
- **Escalations only:** +0.01 (0.33).
- **Geneva alone dropped:** −0.03 (`y25_units_influence.csv`).

The theory restrictions are rejected in two subsamples (escalations only, F = 7.2, p = 0.007; excluding mixed units, p = 0.02). Interaction models predict clearly better than M1 only when Liberation Day is dropped (SSE ratios 0.83–0.94); M4 is also marginally better when China-only units are dropped (0.93–1.00). The remaining sample is then dominated by Geneva and the 9 April pause.

{{FIG:4|Interaction estimates across samples. Every 2025 estimate of δavg is negative and every interval includes zero. The 2018–20 estimate at h 6–10 is positive. No sample pins down δrel.}}

## 4. Do the 2018–20 estimates predict 2025?

The 2018–20 joint coefficients at h = 0 and h = 1 (M1; M3 with baseline γ; M4) are applied to each 2025 unit's own τ̄, τ̃ⱼ and γ. Scores are out-of-sample R² against predicting no move: 1 − Σ(y − ŷ)²/Σy², for ē (aggregate) and ẽⱼ (relative). The 2018–20 coefficients come from daily windows, so the H.10 daily window is the like-for-like comparison.

**Table 8. Out-of-sample R², 2018–20 coefficients applied to the 2025 units** (aggregate / relative).

{{TABLE:oos}}

{{FIG:3|2025 units against the 2018–20 impact coefficient. Liberation Day lies far below the 2018–20 line in both windows, and no retaliation-intensity colour separates the units.}}

- **Aggregate:** every model does worse than predicting no move, in every window (R² from −2.2 to −6.5 with h = 0 coefficients). The retaliation-conditional M3 and the theory-restricted M4 improve on M1 only marginally (H.10: −2.3 and −2.2 against −2.5). Most 2025 units have γ near zero, so γ barely changes the predictions. Excluding Liberation Day narrows the losses (H.10: −0.42, −0.15, −0.13), but R² stays negative.
- **Relative:** the 2018–20 λrel(0) is about 0, so h = 0 predictions are about 0 (R² ≈ 0). At h = 1 the 2018–20 λrel of 0.06 overstates 2025 bilateral differentiation by a factor of 5 to 8: the slope of actual on predicted is 0.12–0.21, and R² is −0.5 to −1.1.

**Table 9. Liberation Day: observed, predicted, and what would be needed.** τ̄ = 20.1 pp, γ = 0.145 (China's 34% and the EU's 8 May list). "γ needed" solves λavg + δavg^theory·γ = ē/τ̄ with the M4 coefficients.

{{TABLE:liberation}}

- **Predicted move:** with impact coefficients, every 2018–20 model predicts a dollar rise of about 3% (M1: +3.0, jackknife s.e. 1.6). The dollar was flat over 3 hours and fell 1.1–1.4% over the day.
- **δavg needed:** at the observed γ, matching the move needs δavg between −1.1 (3-hour) and −1.6 (24-hour). The 2018–20 estimate at impact is −0.06, with a 90% interval of [−0.72, +0.59], and the theory value is −0.06.
- **γ needed under the theory's δ:** 2.4 to 3.6 at impact. At h = 1 it is 8 to 12, because the theory's δavg there is close to zero. At h = 2 it is 1.0 to 2.1. With h = 5 coefficients the theory's δavg turns positive and M4's λavg negative, so the model predicts only a small move. No non-negative γ then reproduces the 1.1–1.4% daily fall.
- **Comparison with the earlier follow-up:** this agrees with its result that at h = 0 the theory gives κavg ≈ 0, so no amount of retaliation helps.

## 5. Interpretation and limits

1. **Neither episode identifies the interaction.**
   - **2018–20:** γ variation is concentrated in China's 2018 matching rounds, and δavg has the wrong sign.
   - **2025:** γ variation is concentrated in one China event (daily) or one de-escalation (intraday). δavg has the theory's sign but is imprecise and fragile.
   - **Overall:** the sign difference between the episodes is itself within sampling error. None of this is evidence for or against the theoretical mechanism.
2. **2025's distinctive fact is not about retaliation intensity.** The dollar's failure to appreciate on Liberation Day cannot be reproduced by any model in which transmission depends on realized announced retaliation: the retaliation was too small. That leaves the explanations discussed in the multilateral and financial-controls follow-ups (expectations about policy, U.S. risk and safe-haven repricing). This addendum does not test them.
3. **Relative treatment survives in 2025 but is much smaller per pp.** It remains the one result common to both episodes. The difference in scale (λrel about 0.01–0.02 against 0.09–0.15) is consistent with nonlinearity in tariff size, coverage overstated at full Annex I rates, or anticipation. These cannot be distinguished here.
4. **Caveats.**
   - γ measures retaliation that was actually announced and matched. Anticipated retaliation is unobserved (the earlier follow-up bounds it).
   - Liberation Day is coded at full Annex I rates.
   - The daily panel stops at 11 April, so the deals and Geneva enter only the intraday analysis.
   - The intraday unit matching is by hand, with the basis for every match listed in the input file.
   - With 15 (daily) or 31 (intraday) clusters, jackknife t-tests are approximate.

## Appendix: files

- `code/tariff_retint/ri_2025.py`: γ for 2025 (via `ri_gamma.build` with the 2025 sample), daily LP replicates, unit regressions, out-of-sample and Liberation Day calculations. It takes about 25 seconds.
- `ri_2025_figures.py` and `ri_2025_report.py`, with `ri_2025_template.md`: figures and this report.
- Inputs: `data/tariff_retint/inputs/y25_unit_matching.csv` (foreign unit → U.S. unit, with basis).
- Intermediate files:
  - `gamma_y25_{narr,news}.csv` and `smatched_y25_*.csv`;
  - `rep_y25_{narr,news}_event.csv` (daily jackknife replicates);
  - `rep_y25_units_short.csv`;
  - `y25_units_smatched.csv`.
- Results:
  - `y25_gamma_events.csv`, `y25_units_gamma.csv`, `y25_variation.csv`;
  - `y25_daily_paths.csv`, `y25_daily_tests.csv`, `y25_daily_cv_*.csv`;
  - `y25_units_estimates.csv`, `y25_units_cv.csv`, `y25_units_influence.csv`;
  - `y25_oos.csv`, `y25_oos_predictions.csv`, `y25_liberation.csv`.
