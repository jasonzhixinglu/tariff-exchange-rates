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

| Date | U.S. announcement | τ̄ | Matched foreign actions (narr) | s̄ᵐ | γ narr | γ news | γ value | R (db) | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 2025-01-31 | Feb 1 IEEPA tariffs confirmed: 25% Canada (10% energy), 25% Mexico, 10% China | 3.94 | CA250201a;CA250201b | 0.66 | 0.17 | 0.17 | 0.11 | 1 | – |
| 2025-02-03 | 30-day pause for Canada and Mexico | -3.23 | CA250203a;CA250203b | -0.66 | 0.21 | 0.21 | 0.13 | 1 | de-escalation |
| 2025-02-04 | 10% on China takes effect (implementation) | 0.71 | CN250204 | 0.08 | 0.11 | 0.11 | 0.04 | 1 | impl. |
| 2025-03-03 | Canada/Mexico 25% goes ahead Mar 4; China +10% (to 20%) | 3.94 | CA250303a;CA250303b;CN250303;CN250310 | 0.89 | 0.23 | 0.16 | 0.13 | 1 | – |
| 2025-03-06 | USMCA-compliant imports exempted | -1.34 | CA250306 | -0.53 | 0.40 | 0.40 | 0.24 | 1 | de-escalation |
| 2025-03-26 | 25% Section 232 tariff on autos and parts | 2.29 | none | 0.00 | 0.00 | 0.00 | 0.00 | 0 | – |
| 2025-04-02 | Liberation Day: 10% baseline + Annex I reciprocal rates | 20.14 | CN250404 | 2.43 | 0.12 | 0.12 | 0.11 | 1 | – |
| 2025-04-03 | Auto tariff takes effect (implementation) | 1.69 | CA250403;CA250409 | 0.00 | 0.00 | 0.00 | 0.00 | 1 | impl., unresolved |
| 2025-04-07 | 10% baseline in force (implementation, weekend roll-forward) | 8.57 | none | 0.00 | 0.00 | 0.00 | 0.00 | 1 | impl. |
| 2025-04-08 | Additional 50% on China (to 104%) | 3.57 | CN250409;CN250410 | 9.57 | 2.68 | 1.00 | 0.99 | 1 | – |
| 2025-04-09 | China raised to 125%; 104% in force | 8.21 | CN250411;EU250410 | 2.81 | 0.34 | 0.34 | 0.12 | 1 | – |
| 2025-04-10 | 90-day pause on Annex I rates above 10% (non-China) | -6.93 | none | 0.00 | 0.00 | 0.00 | 0.00 | 1 | impl., de-escalation |

Unmatched foreign actions (no explicit narrative link to a resolved U.S. event): CA250312 (CA, 2025-03-12, s = 1.78); EU250312 (EU, 2025-03-12, s = 1.92); EU250409 (EU, 2025-04-09, s = 1.68). They answer the Section 232 steel/aluminium extension, whose U.S. dates (10 Feb, 12 Mar) are unresolved in the panel.

**Intraday units.** The 49 announcement units of the multilateral follow-up cover 31 January – 11 August 2025. 31 of them have U.S. tariff content.
- **Matching rule:** each of the 14 foreign units is assigned to one U.S. unit by the response its government stated (`inputs/y25_unit_matching.csv`, with the basis for each match). For example, the EU's 9 April vote implements the steel and aluminium countermeasures and is matched to the Section 232 extension, not to Liberation Day.
- **Simultaneous moves:** where both sides moved within one unit (Canada's 3 February pause, Geneva), the unit's own foreign content counts as matched.
- **Sign conflict:** the 9 April pause cut tariffs on most partners but raised China's. China's response (125%) and the EU's suspension leave a net positive s̄ᵐ against a negative τ̄. That is a sign conflict, so γ is set to 0 and flagged.

**Table 2. 2025 intraday U.S. units with non-zero or flagged retaliation intensity.**

| Unit | Time (ET) | Kind | τ̄ | Matched foreign units | s̄ᵐ | γ | Flags |
|---|---|---|---|---|---|---|---|
| U01_jan31_confirm | 2025-01-31 13:04 | us escalation | 3.94 | U02_feb1_weekend;U05_feb4_china_retal | 0.74 | 0.19 | – |
| U04_feb3_canada_pause | 2025-02-03 16:41 | us deescalation | -1.44 | U04_feb3_canada_pause (own) | -0.66 | 0.46 | – |
| U06_feb9_steel | 2025-02-09 15:25 | us escalation | 0.40 | U17_mar12_eu_retal;U18_mar12_canada_retal;U27_apr9_eu_vote | 0.38 | 0.96 | – |
| U08_feb27_mar4_cn10 | 2025-02-27 08:46 | us escalation | 0.71 | U11_mar4_china_retal | 0.11 | 0.16 | – |
| U09_mar3_reinstate | 2025-03-03 14:38 | us escalation | 3.23 | U10_mar3_canada_retal | 0.66 | 0.21 | – |
| U13_mar6_usmca | 2025-03-06 11:29 | us deescalation | -1.34 | U14_mar6_canada_delay | -0.53 | 0.40 | – |
| U20_mar26_autos | 2025-03-26 17:16 | us escalation | 2.29 | U22_apr3_canada_autos | 0.00 | 0.00 | unresolved magnitude |
| U21_apr2_liberation | 2025-04-02 16:05 | us escalation | 20.14 | U23_apr4_china_34;U32_may8_eu_list | 2.93 | 0.15 | – |
| U25_apr8_china_104 | 2025-04-08 13:09 | us escalation | 3.57 | U26_apr9_china_84 | 3.57 | 1.00 | – |
| U28_apr9_pause | 2025-04-09 13:18 | mixed | -6.93 | U29_apr10_eu_pause;U30_apr11_china_125 | 2.81 | 0.00 | sign conflict → γ = 0 |
| U34_may12_geneva | 2025-05-12 03:02 | mixed | -6.36 | U34_may12_geneva (own) | -8.21 | 1.29 | – |

The other 20 U.S. units have no matched foreign response (γ = 0). All 14 foreign units are matched to exactly one U.S. unit; none is left unmatched.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/y25_fig1_gamma.png"><figcaption><b>Figure 1.</b> Retaliation intensity by announcement. 2025's identifying weight sits at low γ (Liberation Day). Only one event, China's +50% on 8 April, reaches γ ≥ 1 in the daily panel, and only the Geneva de-escalation does so among the intraday units.</figcaption></figure>

**Table 3. How much γ variation each sample supplies.** Weights τ̄² and Στ̃² are each event's contribution to the aggregate and relative interaction regressors. The last column is the share of Σγ²τ̄² (the aggregate interaction's sum of squares) that comes from the single largest event.

| Sample | U.S. events | γ > 0 | max γ | mean γ (w: τ̄²) | s.d. γ (w: τ̄²) | mean γ (w: Στ̃²) | s.d. γ (w: Στ̃²) | largest event's share of Σγ²τ̄² |
|---|---|---|---|---|---|---|---|---|
| 2018-20 daily (narr) | 36 | 16 | 3.55 | 0.13 | 0.39 | 0.25 | 0.53 | 23% |
| 2025 daily (narr) | 12 | 8 | 2.68 | 0.17 | 0.36 | 0.48 | 0.74 | 85% |
| 2025 daily (news) | 12 | 8 | 1.00 | 0.14 | 0.15 | 0.31 | 0.26 | 45% |
| 2025 intraday units | 31 | 9 | 1.29 | 0.22 | 0.32 | 0.53 | 0.58 | 74% |

2025 has a weighted standard deviation of γ similar to 2018–20's (0.15–0.36 against 0.39), but the daily panel has one-third as many events. Its interaction variation is far more concentrated: one event provides 45–85% of it, against 23% in 2018–20. Nothing in 2025 resembles China's 2018 matching rounds at γ ≈ 3.2. Liberation Day, the episode's dominant event, had γ close to zero. Even scaling its τ̄ by the 0.7 coverage factor used as robustness in the multilateral follow-up would raise its γ only to about 0.2.

## 3. Within-2025 estimates

### 3.1 Daily local projections

**Specification:** the same models, controls and estimator as for 2018–20, on the 73 business days of the 2025 panel. Outcomes run to h = 20 (9 May), which keeps Geneva (12 May) out of every window.

**Inference:** delete-one-event jackknife over the 15 announcement days (U.S. and foreign), t(14). The April events fall on consecutive days, so long horizons overlap almost completely. With 15 clusters the month-block jackknife has only four blocks and is not reported.

**Table 4. 2025 daily LP coefficients by horizon range** (jackknife s.e.; \*/\*\*/\*\*\* two-sided 10/5/1%; separate aggregate and relative regressions unless the model is M4).

| Coefficient | impact | h 1-5 | h 6-10 | h 11-20 |
|---|---|---|---|---|
| M1: λavg | +0.014 (0.032) | +0.026 (0.039) | -0.046 (0.062) | -0.062 (0.043) |
| M1: λrel | +0.005** (0.002) | +0.014 (0.008) | +0.015 (0.012) | +0.017*** (0.005) |
| M3: δavg (narr) | -0.011 (0.328) | -0.056 (0.524) | -0.045 (0.038) | -0.079 (0.062) |
| M3: δavg (news) | -0.129 (0.333) | -0.284 (0.310) | -0.081 (0.149) | -0.211 (0.253) |
| M3: λavg(γ=1) (news) | -0.102 (0.292) | -0.228 (0.277) | -0.118 (0.155) | -0.251 (0.217) |
| M3: δrel (narr) | +0.001 (0.016) | +0.012 (0.051) | +0.023 (0.095) | +0.014 (0.020) |
| M3: δrel (news) | +0.005 (0.014) | +0.041 (0.027) | +0.078 (0.048) | +0.042* (0.020) |
| M3c: δavg (narr) | -0.209 (0.388) | -0.181 (0.538) | +0.008 (0.235) | -0.387 (0.302) |
| M3: δavg, theory value (narr) | -0.053 (0.050) | -0.113 (0.178) | -0.073 (0.344) | -0.158 (0.106) |
| M4: λavg (narr) | +0.017 (0.046) | +0.032 (0.050) | -0.037 (0.062) | -0.050 (0.048) |
| M4: λrel (narr) | +0.001 (0.013) | +0.006 (0.019) | +0.005 (0.006) | +0.007 (0.007) |
| M4: λrel (news) | +0.007 (0.011) | +0.019** (0.008) | +0.012** (0.005) | +0.016** (0.006) |

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/y25_fig2_daily.png"><figcaption><b>Figure 2.</b> λ paths under M1: 2025 against 2018–20. In 2025 the average dollar does not respond to τ̄, and relative treatment is positive but about an order of magnitude smaller per pp.</figcaption></figure>

- **λavg:** never distinguishable from zero. Point estimates run from +0.01 to +0.03 at h ≤ 5 and from −0.05 to −0.06 at h 6–20.
- **λrel:** positive from impact. It is 0.005 (0.002) at h = 0 and 0.017 (0.005) at h 11–20, both significant one-sided. That is about one-seventh to one-tenth of the 2018–20 values (0.09–0.15). It translates to roughly 0.2% of differential dollar appreciation for a 14 pp bilateral deviation such as China's on Liberation Day.
- **δavg:** negative in every range under both conventions, as theory predicts.
  - **Baseline:** −0.01 to −0.08.
  - **News convention:** −0.08 to −0.28.
  - **Precision:** no one-sided p-value is below 0.11. The confidence intervals include both zero and the theory value.
- **δrel:** zero under the baseline. Under the news convention it is +0.04 to +0.08 at h ≥ 1 (two-sided p = 0.05–0.15), well above the theory value, which is close to zero (|δrel| ≤ 0.004).
- **M4:** fixes λrel at 0.001–0.007 (baseline), insignificant. With news-convention γ it is 0.012–0.019 at h ≥ 1 (p ≤ 0.05).

**Table 5. Theory restrictions and fit, 2025 daily.** The restriction test is the jackknife Wald test of δ = theory(λ) for both sides in the joint M3, F(2, 14). LOEO SSE is the leave-one-event-out squared prediction error of the joint model relative to M1 (below 1 = better than M1).

| γ | Horizon | Restriction test (M3 joint, N−1 = 14): F (p) | LOEO SSE, M3 / M1 | LOEO SSE, M4 / M1 |
|---|---|---|---|---|
| narr | impact | 0.82 (0.460) | 1.92 | 1.26 |
| narr | h 1-5 | 2.29 (0.138) | 2.07 | 1.25 |
| narr | h 6-10 | 0.17 (0.849) | 1.20 | 0.99 |
| narr | h 11-20 | 1.55 (0.247) | 1.20 | 1.05 |
| news | impact | 0.56 (0.581) | 1.19 | 1.04 |
| news | h 1-5 | 3.43 (0.061) | 1.06 | 0.98 |
| news | h 6-10 | 1.70 (0.218) | 0.99 | 0.97 |
| news | h 11-20 | 2.89 (0.089) | 1.04 | 1.00 |

- **Restrictions:** not rejected at 5% at any horizon, under either convention. With 15 clusters and one dominant event that says little: the test has almost no power.
- **Fit:** the continuous interaction model M3 predicts held-out events worse than M1 at every range under the baseline γ (SSE up to 2.1 times M1's). Under the news convention it is within ±20% of M1. The theory-restricted M4 ranges from 2% better to 26% worse than M1.

### 3.2 Intraday announcement units

The intraday units separate announcements that the daily panel merges. They extend through August, including the deals, Geneva and the July letters. Each unit is one observation:
- **Aggregate regression:** ē on τ̄ (and γτ̄), with a constant.
- **Relative regression:** ẽⱼ on τ̃ⱼ (and γτ̃ⱼ), within-unit deviations.
- **Inference:** delete-one-unit jackknife, G = 31, t(30).

**Table 6. 2025 intraday unit regressions by window** (jackknife s.e.; stars two-sided, except that M3 δavg is tested one-sided, δavg < 0).

| Coefficient | 3-hour | 24-hour | H.10 daily |
|---|---|---|---|
| M1: λavg | +0.005 (0.019) | -0.042 (0.064) | -0.030 (0.062) |
| M1: λrel | +0.009 (0.006) | +0.008 (0.007) | +0.013* (0.006) |
| Binary 1[γ>0]: δavg | -0.062* (0.035) | -0.130** (0.061) | -0.133 (0.115) |
| Binary 1[γ>0]: δrel | +0.009 (0.017) | +0.017 (0.015) | +0.019 (0.012) |
| M3: λavg | +0.024 (0.041) | -0.027 (0.100) | -0.007 (0.104) |
| M3: δavg | -0.082* (0.062) | -0.065 (0.086) | -0.101 (0.078) |
| M3: λavg(γ=1) | -0.058 (0.050) | -0.092 (0.060) | -0.108** (0.041) |
| M3: λrel | +0.009 (0.013) | +0.005 (0.013) | +0.010 (0.011) |
| M3: δrel | +0.000 (0.011) | +0.004 (0.012) | +0.004 (0.010) |
| M3c: δavg | -0.065** (0.031) | -0.054 (0.171) | -0.102 (0.087) |
| M3c: γ main effect | +0.185** (0.080) | +0.115 (0.312) | -0.015 (0.226) |
| M3 joint: δavg − theory | +0.041 (0.206) | +0.009 (0.230) | +0.044 (0.210) |
| M3 joint: δrel − theory | +0.001 (0.013) | +0.002 (0.017) | +0.003 (0.016) |
| M4: λavg | +0.024 (0.039) | -0.027 (0.096) | -0.006 (0.099) |
| M4: λrel | +0.006** (0.003) | +0.005 (0.004) | +0.008* (0.004) |
| Restriction test, F(2, 30) (p) | 0.76 (0.477) | 0.03 (0.969) | 0.68 (0.516) |
| LOUO SSE, M3 / M1 | 1.11 | 1.21 | 1.17 |
| LOUO SSE, M4 / M1 | 1.03 | 1.15 | 1.13 |

- **λavg:** about zero in every window (+0.005 to −0.04).
- **λrel:** 0.008–0.013, significant at 10% only in the daily window.
- **Binary interaction 1[γ > 0]:** δavg = −0.06 (p = 0.09) in the 3-hour window, −0.13 (p = 0.04) at 24 hours, and −0.13 (p = 0.26) in the daily window.
- **Continuous interaction δavg:** −0.07 to −0.10, one-sided p = 0.10 to 0.23.
- **Adding a γ main effect (M3c), 3-hour window:** δavg becomes significant (−0.07, p = 0.05), but so does the main effect (+0.19, p = 0.03). That pattern is Geneva: a de-escalation with γ = 1.3 that came with a +0.65% dollar rise.
- **δrel:** zero throughout.
- **Restrictions:** not rejected on the full sample.
- **Fit:** both interaction models predict held-out units worse than M1 (SSE ratios 1.03–1.21).

**Table 7. Sensitivity of the 3-hour unit regressions.**

| Sample (3-hour window) | Units | M1 λavg | M1 λrel | M3 δavg | M3 δrel | Restriction F (p) | SSE M3/M1 | SSE M4/M1 |
|---|---|---|---|---|---|---|---|---|
| all U.S. units | 31 | +0.005 (0.019) | +0.009 (0.006) | -0.082* (0.062) | +0.000 (0.011) | 0.76 (0.477) | 1.11 | 1.03 |
| excl. mixed (Apr 9 pause, Geneva) | 28 | +0.007 (0.039) | +0.018*** (0.006) | +0.007 (0.061) | -0.018 (0.040) | 4.46 (0.021) | 1.09 | 1.23 |
| escalations only | 16 | -0.003 (0.018) | +0.017** (0.006) | +0.011 (0.326) | -0.020 (0.034) | 7.15 (0.007) | 2.04 | 1.37 |
| excl. China-only units | 28 | +0.013 (0.043) | +0.010 (0.012) | -0.128 (0.341) | +0.086 (0.064) | 2.05 (0.148) | 1.12 | 0.93 |
| excl. Liberation Day | 30 | +0.020 (0.041) | +0.007 (0.007) | -0.107* (0.077) | +0.001 (0.012) | 0.97 (0.393) | 0.94 | 0.86 |

The negative δavg does not survive the obvious sample checks:
- **Mixed units dropped** (9 April pause and Geneva): +0.01.
- **Escalations only:** +0.01 (0.33).
- **Geneva alone dropped:** −0.03 (`y25_units_influence.csv`).

The theory restrictions are rejected in two subsamples (escalations only, F = 7.2, p = 0.007; excluding mixed units, p = 0.02). Interaction models predict clearly better than M1 only when Liberation Day is dropped (SSE ratios 0.83–0.94); M4 is also marginally better when China-only units are dropped (0.93–1.00). The remaining sample is then dominated by Geneva and the 9 April pause.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/y25_fig4_deltas.png"><figcaption><b>Figure 4.</b> Interaction estimates across samples. Every 2025 estimate of δavg is negative and every interval includes zero. The 2018–20 estimate at h 6–10 is positive. No sample pins down δrel.</figcaption></figure>

## 4. Do the 2018–20 estimates predict 2025?

The 2018–20 joint coefficients at h = 0 and h = 1 (M1; M3 with baseline γ; M4) are applied to each 2025 unit's own τ̄, τ̃ⱼ and γ. Scores are out-of-sample R² against predicting no move: 1 − Σ(y − ŷ)²/Σy², for ē (aggregate) and ẽⱼ (relative). The 2018–20 coefficients come from daily windows, so the H.10 daily window is the like-for-like comparison.

**Table 8. Out-of-sample R², 2018–20 coefficients applied to the 2025 units** (aggregate / relative).

| Window | Units | M1 h=0: R² avg / rel | M3 h=0: R² avg / rel | M4 h=0: R² avg / rel | M1 h=1: R² avg / rel | M3 h=1: R² avg / rel | M4 h=1: R² avg / rel |
|---|---|---|---|---|---|---|---|
| 3-hour | all U.S. units | -6.55 / 0.01 | -5.76 / -0.00 | -5.45 / -0.03 | -8.84 / -1.13 | -12.87 / -0.91 | -7.95 / -0.07 |
| 3-hour | excl. Liberation Day | -1.64 / 0.01 | -0.94 / -0.00 | -0.85 / -0.04 | -2.28 / -1.18 | -6.02 / -0.93 | -1.83 / -0.08 |
| 24-hour | all U.S. units | -3.70 / 0.01 | -3.40 / 0.01 | -3.27 / -0.03 | -4.69 / -0.86 | -6.11 / -0.72 | -4.33 / -0.06 |
| 24-hour | excl. Liberation Day | -0.81 / 0.00 | -0.42 / 0.01 | -0.38 / -0.04 | -1.14 / -1.11 | -3.15 / -0.94 | -0.90 / -0.07 |
| H.10 daily | all U.S. units | -2.53 / 0.01 | -2.28 / 0.02 | -2.18 / -0.03 | -3.24 / -0.55 | -4.40 / -0.47 | -2.97 / -0.06 |
| H.10 daily | excl. Liberation Day | -0.42 / 0.01 | -0.15 / 0.02 | -0.13 / -0.04 | -0.60 / -0.69 | -1.88 / -0.59 | -0.45 / -0.07 |

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/y25_fig3_units.png"><figcaption><b>Figure 3.</b> 2025 units against the 2018–20 impact coefficient. Liberation Day lies far below the 2018–20 line in both windows, and no retaliation-intensity colour separates the units.</figcaption></figure>

- **Aggregate:** every model does worse than predicting no move, in every window (R² from −2.2 to −6.5 with h = 0 coefficients). The retaliation-conditional M3 and the theory-restricted M4 improve on M1 only marginally (H.10: −2.3 and −2.2 against −2.5). Most 2025 units have γ near zero, so γ barely changes the predictions. Excluding Liberation Day narrows the losses (H.10: −0.42, −0.15, −0.13), but R² stays negative.
- **Relative:** the 2018–20 λrel(0) is about 0, so h = 0 predictions are about 0 (R² ≈ 0). At h = 1 the 2018–20 λrel of 0.06 overstates 2025 bilateral differentiation by a factor of 5 to 8: the slope of actual on predicted is 0.12–0.21, and R² is −0.5 to −1.1.

**Table 9. Liberation Day: observed, predicted, and what would be needed.** τ̄ = 20.1 pp, γ = 0.145 (China's 34% and the EU's 8 May list). "γ needed" solves λavg + δavg^theory·γ = ē/τ̄ with the M4 coefficients.

| Window | 2018–20 coefficients at h | Observed ē (%) | Predicted, M1 | Predicted, M3 | Predicted, M4 | 2018–20 δavg (M3) | δavg needed at γ = 0.145 | theory δavg (M4 λ) | γ needed with theory δavg |
|---|---|---|---|---|---|---|---|---|---|
| 3-hour | 0 | +0.03 | +3.00 (1.65) | +2.97 | +2.90 | -0.06 | -1.07 | -0.06 | 2.4 |
| 3-hour | 1 | +0.03 | +3.46 (1.84) | +3.53 | +3.34 | +0.17 | -1.02 | -0.02 | 8.2 |
| 3-hour | 2 | +0.03 | +1.31 (2.27) | +1.39 | +1.09 | +0.20 | -0.27 | -0.06 | 1.0 |
| 3-hour | 5 | +0.03 | +0.46 (3.76) | +0.76 | +0.29 | +0.68 | +0.43 | +0.31 | 0.1 |
| 24-hour | 0 | -1.41 | +3.00 (1.65) | +2.97 | +2.90 | -0.06 | -1.56 | -0.06 | 3.6 |
| 24-hour | 1 | -1.41 | +3.46 (1.84) | +3.53 | +3.34 | +0.17 | -1.51 | -0.02 | 11.7 |
| 24-hour | 2 | -1.41 | +1.31 (2.27) | +1.39 | +1.09 | +0.20 | -0.76 | -0.06 | 2.1 |
| 24-hour | 5 | -1.41 | +0.46 (3.76) | +0.76 | +0.29 | +0.68 | -0.06 | +0.31 | none (wrong sign) |
| H.10 daily | 0 | -1.13 | +3.00 (1.65) | +2.97 | +2.90 | -0.06 | -1.46 | -0.06 | 3.3 |
| H.10 daily | 1 | -1.13 | +3.46 (1.84) | +3.53 | +3.34 | +0.17 | -1.42 | -0.02 | 11.1 |
| H.10 daily | 2 | -1.13 | +1.31 (2.27) | +1.39 | +1.09 | +0.20 | -0.66 | -0.06 | 1.9 |
| H.10 daily | 5 | -1.13 | +0.46 (3.76) | +0.76 | +0.29 | +0.68 | +0.04 | +0.31 | none (wrong sign) |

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
