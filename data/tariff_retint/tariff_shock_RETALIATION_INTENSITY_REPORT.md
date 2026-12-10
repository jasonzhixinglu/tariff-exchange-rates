# Tariff transmission conditional on retaliation intensity, 2018–20

## 1. Executive summary

This is the third follow-up to the tariff-shock report and covers only the 2018–20 episode. It asks whether the dollar's response to a U.S. tariff announcement depends on how strongly the targeted partners retaliated. Retaliation intensity is measured as

- γ = s̄ / τ̄: the matched foreign retaliation, as an average effective tariff rate, divided by the U.S. tariff shock;
- for a single-target event this is s_j / τ_j.

The study then compares the estimated dependence on γ with the theory's restrictions.

The tariff shocks, the 14 equally weighted currencies, the predetermined controls, the 782-day sample and the event jackknife (49 events, t(48)) are as in the earlier reports. γ is *realised, associated* retaliation, so every result is a conditional reduced-form response, not a causal effect of retaliation.

**Answers to the questions posed**

1. **Can economically reasonable λ's be estimated in the absence of retaliation?**
   - **Relative treatment (λrel): yes.** At γ = 0, λrel ≈ 0.09–0.15 per pp of τ̃ from day 1 onwards (M3: p < 0.10 at every range from h 1–5 to h 21–40, p < 0.05 at h 6–20; without the interaction, M1: p < 0.05 at every range up to h 41–60). A 10pp tariff on one of 14 partners, with no retaliation, raises the dollar against that partner by about 1.0–1.1% at h 6–10 and 1.3–1.5% at h 11–20.
   - **Average protection (λavg): no.** λavg(0) is +0.16 on impact (one-sided p = 0.07) and is indistinguishable from zero at every later horizon. The standard error is 0.25 at h 6–10 and above 1 at h 41–60. The theory's ordering λrel > λavg > 0 can be neither confirmed nor rejected.
2. **Do the effects persist beyond 10 days?**
   - **λrel: yes.** Its point estimates rise gently from 0.10 (h 6–10) to 0.12–0.15 (h 11–60). The sup-t band over h = 0–60 excludes zero at h 8–9 and 17–22, and the zero path is rejected jointly. Beyond 40 days the estimates remain positive but are no longer individually significant.
   - **λavg and the interactions:** nothing can be said beyond 10 days. Their uncertainty grows roughly in proportion to the horizon.
   - **Caveat:** 70% of U.S. events are followed by another U.S. announcement within 20 days, and 95% within 60. Long-horizon responses are therefore conditional dynamic responses that include typical follow-on escalation. Controlling for later tariffs leaves them unchanged.
3. **Does retaliation attenuate or reverse average protection?**
   - **The data do not show attenuation.** The continuous interaction δavg is *positive* at every horizon after impact: +0.34 (h 1–5), +1.02 (h 6–10, p = 0.10 two-sided), +0.86 (h 11–20). The one-sided test of δavg < 0 has p ≥ 0.42 at every horizon.
   - **But the sign is not robust:**
     - the binary indicators give negative interactions;
     - adding a γ main effect turns δavg negative;
     - trade weights give δavg ≈ 0.
   - **Conclusion:** the variation in γ does not identify δavg.
4. **Is relative treatment comparatively stable?**
   - **Yes.** λrel(γ) = λrel + γδrel is positive at γ = 0.5 at every horizon from h 1 (p ≤ 0.03). It is about the same at γ = 1 (p 0.05–0.12).
   - δrel is precisely small on impact (90% CI [−0.01, +0.04]) and imprecise later.
   - λrel is the same in every robustness variant (0.09–0.13 at h 6–10, all p < 0.05).
5. **Is continuous γ more informative than a binary retaliation indicator?**
   - **No.** Neither the continuous nor the binary interaction improves leave-one-event-out prediction over the model without interactions (M1). M1 has the lowest or equal-lowest prediction error at every horizon range.
   - Nesting the two gives a negative binary and a positive continuous coefficient, each imprecise. This pattern says the five γ > 3 events (China's dollar-for-dollar matching in 2018) behave differently from the partial-retaliation events. It does not show a linear dose–response.
   - The previous report's binary result (δavg(0) = −0.43, p = 0.04, database R) is reproduced but is not strengthened by intensity information.
6. **How closely does the dependence on γ match the theory?**
   - **Poorly where it is identified.** The theory implies δavg = −14λrel + (λrel − λavg)/14 ≈ −1.3 to −2.0 at h ≥ 1, given the estimated λrel. The estimate is +0.4 to +1.3.
   - The exact restrictions are rejected jointly at h 6–10 and 11–20 (F(2,48) = 5.4 and 6.6, p ≤ 0.007). This holds for N−1 = 7, 14 and 30, and for the financially adjusted outcome; it is weaker for N−1 = 4.
   - **This rejects the exact restrictions, not the qualitative prediction.** The qualitative prediction (δavg < 0) is simply not supported. Given how thin the γ variation is, a sign test this weak has low power against the theory.
7. **Do the restrictions worsen fit?**
   - **In-sample and out-of-sample fit: hardly.** The residual sum of squares rises by less than 0.1%, and leave-one-event-out prediction error is within ±1% of the unrestricted model.
   - **But the restrictions distort the one robust coefficient.** To reconcile a non-negative δavg with δavg ≈ −14λrel, the restricted model sets λrel ≈ −0.01 to −0.05 (unrestricted: +0.09 to +0.14). Equal fit plus an implausible λrel is itself evidence that γ carries little information.
8. **What can credibly go into the paper?**
   - The relative-treatment coefficient without retaliation: λrel ≈ 0.10 per pp at one to two weeks, persistent and stable to about 20–40 days.
   - Its single-partner translation: about 1% against the targeted currency per 10pp, no detectable bystander depreciation.
   - The γ event table as documentation: retaliation was concentrated in a few China rounds, and most U.S. events had none.
   - What should *not* be presented as evidence for or against the theory: any statement about how average protection depends on retaliation intensity, and any estimate of λavg at horizons beyond a few days.

## 2. Retaliation intensity

### 2.1 Construction

**Matching.** Each foreign retaliation action in the corrected database is matched to one U.S. announcement, never to more than one:

- the narrative link from `retaliation_links.csv` is used, excluding links rated "weak";
- the matched U.S. announcement is the closest preceding one;
- foreign actions with no preceding narrative link are listed as unmatched. There are two: CN180417, which the narrative ties to sorghum and solar only weakly, and CN180518, a removal.

**Retaliation.** s_j is the effective tariff rate, in pp of country j's imports from the United States, that the matched action implies, dated on the foreign announcement. It is scaled exactly like τ_j, which is in pp of U.S. imports from j. So γ compares like with like: the average foreign tariff rate on U.S. exports against the average U.S. tariff rate on the partners' exports.

**Coding rules.**
- Implementation dates are flagged (column "flags"). A foreign action is matched to the U.S. announcement or implementation that its narrative link names; the news-only variant in Section 6 drops implementations on both sides.
- De-escalations: γ is the matched foreign liberalisation divided by the U.S. liberalisation when the signs agree, i.e. a reciprocal removal (2019-05-17: Canada's removal of its steel retaliation; 2020-09-15: Canada aluminium). Both τ̄ and s̄ are negative there, so γ > 0. A sign conflict would be flagged and γ set to 0; none occurs.
- γ is not truncated at 1.
- An event with an unresolved part (2019-08-13: CN190823b; 2019-09-11: CN190911) keeps its resolved magnitudes and is flagged.
- Events with |τ̄| < 0.06pp are flagged as small denominators.
- 2018-08-10 has τ̄ = 0, so γ is undefined; it is excluded from the γ statistics but kept in the regressions with zero regressors.

**Genuine zero versus missing.** γ = 0 means no foreign retaliation action is recorded in the database that answers the U.S. event. Two database events, 2019-05-06 and 2019-08-23, have R = 1 in the earlier binary coding but no matched action. China's responses in those episodes are attributed to the U.S. announcements the narrative names (2019-05-10 and 2019-08-13), so each foreign action is counted once. On 2019-08-23 the U.S. move was itself a reply to China's retaliation announced the same morning.

**Coverage gaps.**
- India's and Turkey's 2018 steel retaliation are not in the database, so γ for 2018-03-01 understates actual retaliation.
- Mexico's 2018 retaliation is absent from the corrected baseline and is added in a robustness variant.

### 2.2 Event-level table

| U.S. announcement | description | targets (largest) | τ̄ (pp) | matched retaliation | retaliation dates | s̄ matched (pp) | γ | γ (value) | flags |
|---|---|---|---|---|---|---|---|---|---|
| 2018-01-22 | U.S. imposes safeguard tariffs on solar panels and washing mac… | 14 (MYR) | 0.257 | none | – | 0.000 | 0.00 | 0.00 | implementation |
| 2018-03-01 | U.S. announces future tariffs of 25% on steel and 10% on alumi… | 14 (BRL) | 0.520 | EU180307 | 2018-03-07 | 0.052 | 0.10 | 0.12 |  |
| 2018-03-08 | U.S. temporarily exempts Canada and Mexico from steel and alum… | 2 (CAD) | -0.060 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2018-03-22 | Investigation finds China uses unfair trade practices; U.S. in… | 1 (CNY) | 0.208 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2018-03-23 | U.S. steel and aluminum tariffs come into effect. | 7 (TWD) | 0.150 | CN180402 | 2018-04-02 | 0.022 | 0.14 | 0.30 | implementation |
| 2018-04-03 | U.S. threatens tariffs on China, at 25% on 50bn USD, largely o… | 1 (CNY) | 0.159 | CN180404 | 2018-04-04 | 0.564 | 3.55 | 1.08 |  |
| 2018-04-30 | U.S. extends tariff exemptions for EU, Canada and Mexico; Arge… | 7 (BRL) | -0.300 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2018-05-23 | U.S. considers 25% tariffs on autos and parts. | 14 (JPY) | 2.038 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2018-05-29 | U.S. says it will impose tariffs on 50bn USD of Chinese goods … | 1 (CNY) | 0.172 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2018-06-01 | U.S. ends tariff exemptions for EU, Canada, Mexico. | 4 (CAD) | 0.102 | CA180701, EU180622 | 2018-06-22, 2018-07-02 | 0.112 | 1.10 | 0.72 |  |
| 2018-06-15 | U.S. amends list of tariffed 50bn goods from China; China also… | 1 (CNY) | 0.171 | CN180615 | 2018-06-15 | 0.551 | 3.22 | 1.00 |  |
| 2018-06-18 | U.S. looks into another 200bn USD of Chinese imports to tariff… | 1 (CNY) | 0.273 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2018-07-06 | First stage of U.S. and Chinese 50bn USD tariffs, totalling 34… | 1 (CNY) | 0.116 | CN180706 | 2018-07-06 | 0.371 | 3.21 | 1.00 | implementation |
| 2018-07-10 | U.S. publishes list of additional 200bn USD worth of Chinese i… | 1 (CNY) | 0.272 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2018-07-20 | U.S. threatens to tariff all Chinese imports. | 1 (CNY) | 0.356 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2018-08-01 | U.S. considers 25% tariff on 200bn USD of Chinese imports, up … | 1 (CNY) | 0.676 | CN180803 | 2018-08-03 | 0.388 | 0.57 | 0.18 |  |
| 2018-08-07 | U.S. finalizes second tranche of 50bn USD tariff plan. | 1 (CNY) | 0.054 | CN180808 | 2018-08-08 | 0.173 | 3.19 | 1.00 | small τ̄ |
| 2018-08-10 | U.S. doubles steel tariffs on Turkey to 50%, aluminum to 20%. | 0 (–) | 0.000 | none | – | 0.000 | undef. | – | small τ̄ |
| 2018-08-23 | Second tranches of U.S. and China 50bn USD tariffs come into e… | 1 (CNY) | 0.054 | CN180823 | 2018-08-23 | 0.173 | 3.19 | 1.00 | small τ̄; implementation |
| 2018-09-17 | U.S. finalizes 200bn USD tariff list, with 10% tariff rising t… | 1 (CNY) | 0.673 | CN180918 | 2018-09-18 | 0.181 | 0.27 | 0.08 |  |
| 2018-09-24 | US (200B at 10%) and China (60B at 7%) tariffs come into effec… | 1 (CNY) | 0.269 | CN180924 | 2018-09-24 | 0.181 | 0.67 | 0.21 | implementation |
| 2018-12-03 | U.S.: Planned Jan 1 increase on $200bn halted | 1 (CNY) | -0.399 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2019-02-25 | U.S.: Mar 1 increase on $200bn delayed | 1 (CNY) | -0.401 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2019-05-06 | U.S.: $200bn list; remaining $325bn | 1 (CNY) | 0.414 | none | – | 0.000 | 0.00 | 0.00 | database R=1, no matched action |
| 2019-05-10 | U.S. tariffs of 25% on 200bn USD of Chinese goods come into ef… | 1 (CNY) | 0.414 | CN190513, CN190601 | 2019-05-13, 2019-06-03 | 0.497 | 1.20 | 0.32 |  |
| 2019-05-17 | U.S. lifts steel and aluminum tariffs on Canada and Mexico. | 2 (CAD) | -0.057 | CA190517 | 2019-05-17 | -0.062 | 1.10 | 0.84 | small τ̄; de-escalation |
| 2019-05-30 | U.S. announces 5% tariffs on all imports from Mexico due to bo… | 1 (MXN) | 0.357 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2019-06-07 | U.S calls off Mexico tariffs. | 1 (MXN) | -0.357 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2019-08-01 | U.S. announces 10% tariffs on all remaining Chinese exports, s… | 1 (CNY) | 0.428 | none | – | 0.000 | 0.00 | 0.00 |  |
| 2019-08-13 | U.S. plans two new tariff rollouts, 112bn USD and 160bn USD. | 1 (CNY) | 0.388 | CN190823a, CN190823b | 2019-08-23 | 0.312 | 0.80 | 0.21 | unresolved part |
| 2019-08-23 | China retaliates with 75bn USD tariffs. U.S. raises tariffs to… | 1 (CNY) | 0.760 | none | – | 0.000 | 0.00 | 0.00 | database R=1, no matched action |
| 2019-09-11 | China removes some tariffs; U.S. delays increase. | 1 (CNY) | -0.181 | CN190911 | 2019-09-11 | 0.000 | 0.00 | 0.00 | unresolved part; de-escalation; database R=1, no matched action |
| 2019-10-11 | U.S. cancels October tariffs in anticipation of trade deal. | 1 (CNY) | -0.184 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2019-12-13 | U.S. cancels December tariffs after trade deal. | 1 (CNY) | -0.501 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2020-02-14 | U.S.: List 4A 15->7.5% | 1 (CNY) | -0.136 | none | – | 0.000 | 0.00 | 0.00 | de-escalation |
| 2020-08-06 | U.S. reinstates Canadian steel tariffs. Canada retaliates. | 1 (CAD) | 0.007 | CA200806 | 2020-08-06 | 0.009 | 1.31 | 1.00 | small τ̄; implementation |
| 2020-09-15 | U.S. ends tariffs on Canadian steel. | 1 (CAD) | -0.007 | CA200915 | 2020-09-15 | -0.009 | 1.31 | 1.00 | small τ̄; de-escalation |

*τ̄ and s̄ are equal-weight averages over the 14 currencies, in pp. γ (value) is the revenue ratio: the foreign tariff revenue affected divided by the U.S. revenue affected.*

### 2.3 Distribution and identifying variation

| weighting | events | share γ = 0 | mean | p75 | p90 | max |
|---|---|---|---|---|---|---|
| unweighted | 36 | 0.56 | 0.69 | 1.10 | 3.19 | 3.55 |
| weight: taubar^2 (avg) | 36 | 0.79 | 0.13 | 0.00 | 0.57 | 3.55 |
| weight: sum tau~^2 (rel) | 36 | 0.66 | 0.25 | 0.27 | 0.67 | 3.55 |

Counts by category (36 events with defined γ): zero: 20, partial (<0.9): 6, matching (0.9-1.1): 2, more than matching (>1.1): 8.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig6_gamma.png"><figcaption><b>Figure 6.</b> Retaliation intensity against tariff size (left) and the distribution of γ across U.S. events (right).</figcaption></figure>

**Units.** The effective-rate γ of China's 2018 responses is 3.2–3.6 although China matched the U.S. dollar-for-dollar; the value ratio is 1.0. The reason is that China's imports from the United States are about a third of its exports to it, so the same dollar amount is a much higher tariff rate on the smaller base. In the theory's units (effective tariff rates) these events are *more than matching* retaliation. In a revenue-based reading they are exactly matching. The value-unit variant in Section 6 rescales the γ axis by about 1/3 for these events.

**Support of γ.**
- 20 of the 36 defined events have γ = 0.
- 11 events lie in (0, 1.31].
- 5 lie at 3.19–3.55: the China rounds of 2018-04-03, 06-15, 07-06, 08-07 and 08-23. The last two are small-denominator implementation events.
- No event lies between 1.31 and 3.19.

**Identifying variation.**
- Weighting by τ̄², the variation that identifies average effects, 79% of the weight is on γ = 0. Weighting by Στ̃² it is 66%.
- Most of the identifying variation for the tariff coefficients therefore comes from events without retaliation.
- The interaction is identified by a handful of events: three events supply 62% of Σ(γτ̄)², and the γ > 3 China rounds supply 59%.

| diagnostic | value |
|---|---|
| Share of Σ(γτ̄)² not explained by τ̄ (projection without constant, U.S. event days) | 0.90 |
| Share of Σ(γτ̃)² not explained by τ̃ (pooled, U.S. event days) | 0.82 |
| corr(γ, τ̄) across events | -0.06 |
| corr(γ, |τ̄|); Spearman | -0.33; -0.47 |
| Share of Σ(γτ̄)² from the 3 largest events | 0.62 |
| Share of Σ(γτ̄)² from events with γ > 3 (China 2018 rounds) | 0.59 |
| Share of U.S. events followed by another U.S. event within 5 days (mean number) | 0.30 (0.3) |
| Share of U.S. events followed by another U.S. event within 10 days (mean number) | 0.57 (0.7) |
| Share of U.S. events followed by another U.S. event within 20 days (mean number) | 0.70 (1.5) |
| Share of U.S. events followed by another U.S. event within 40 days (mean number) | 0.81 (2.8) |
| Share of U.S. events followed by another U.S. event within 60 days (mean number) | 0.95 (4.3) |

**Diagnostics.**
- The interaction regressors are not collinear with the tariff regressors: 90% (aggregate) and 82% (relative) of their variation is not explained by τ̄ or τ̃.
- γ is negatively rank-correlated with tariff size (Spearman −0.47): large tariff shocks were mostly not retaliated, while small China rounds were matched one-for-one.
- The identification problem is therefore one of few effective observations, not of collinearity.

**Proportionality across targets.** Proportionality can be checked only for the four multi-target events with retaliation. Retaliators matched their own τ_j with ratios of 0.9–1.6 (EU, Canada, UK in 2018), but most targets did not retaliate. Event-level γ therefore averages retaliators with non-retaliators. The theory assumes s_j = γτ_j for every j; in the data that holds only for single-target events, which are 28 of the 37.

| U.S. event | targets | retaliating | s/τ of retaliators | event γ (s̄/τ̄) |
|---|---|---|---|---|
| 2018-03-01 | 14 | EUR, GBP | EUR 0.94, GBP 1.61 | 0.10 |
| 2018-03-23 | 7 | CNY | CNY 3.49 | 0.14 |
| 2018-06-01 | 4 | EUR, CAD, GBP | EUR 0.89, CAD 1.43, GBP 1.51 | 1.10 |
| 2019-05-17 | 2 | CAD | CAD 1.42 | 1.10 |

## 3. Transmission without retaliation

All results in Sections 3–5 come from the main specification M3, estimated separately as:

- **aggregate:** the panel NEER regression, with VIX, the U.S.–euro-area 10-year spread and 4 own lags;
- **relative:** the panel regression with date and currency fixed effects and 4 own lags.

The tariff regressors are zero on days without a U.S. announcement, and foreign announcements do not enter as separate shocks. λ is the coefficient at γ = 0. The joint panel (currency FE) gives the joint covariance; its estimates agree closely (Table A3).

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig1_gamma0.png"><figcaption><b>Figure 1.</b> Average protection and relative treatment without retaliation, h = 0–60: original and financially adjusted outcomes.</figcaption></figure>

| horizon | λavg, M1 | λrel, M1 | λavg, M3 | λrel, M3 | λavg, M3 adj. | λrel, M3 adj. | p: λavg = λrel | p: λrel > λavg |
|---|---|---|---|---|---|---|---|---|
| impact | +0.15 (0.10) | +0.002 (0.013) | +0.16 (0.11) | -0.001 (0.016) | +0.15 (0.14) | -0.002 (0.016) | 0.176 | 0.912 |
| h 1-5 | +0.09 (0.17) | +0.083** (0.038) | +0.05 (0.24) | +0.090* (0.046) | +0.15 (0.26) | +0.091** (0.037) | 0.871 | 0.435 |
| h 6-10 | +0.13 (0.18) | +0.108*** (0.039) | +0.00 (0.25) | +0.107** (0.045) | +0.17 (0.24) | +0.105** (0.041) | 0.696 | 0.348 |
| h 11-20 | +0.31 (0.22) | +0.133*** (0.043) | +0.20 (0.34) | +0.120** (0.049) | +0.23 (0.50) | +0.123** (0.047) | 0.813 | 0.593 |
| h 21-40 | +0.35 (0.48) | +0.166** (0.067) | +0.23 (0.70) | +0.142* (0.081) | +0.04 (0.94) | +0.162** (0.079) | 0.907 | 0.546 |
| h 41-60 | -0.02 (0.72) | +0.176** (0.073) | -0.18 (1.04) | +0.148 (0.089) | -0.63 (1.59) | +0.197* (0.098) | 0.768 | 0.384 |

*Event-jackknife s.e. in parentheses; \*, \*\*, \*\*\* = 10, 5, 1% (two-sided). Tests at γ = 0 from M3. Horizon-range averages are averages of the h-specific coefficients; their s.e. come from the jackknife distribution of the average, so they account for correlation across horizons.*

**Average protection.**
- **Without the interaction (M1),** λavg is between +0.09 and +0.35 at every range up to h 40, but never significant.
- **With it (M3),** λavg(γ = 0) is smaller after impact, because the γ > 0 China rounds with large later appreciation are now assigned to δavg.
- **Precision:** the s.e. is 0.11 on impact, 0.24–0.34 at h 1–20 and 0.7–1.0 beyond. It is the same with the month-block jackknife; Driscoll–Kraay is about half as large at long horizons (Table A4).
- **Financial adjustment** uses the previous report's loadings, unchanged and with no new specification search. It raises λavg(0) at h 1–10 to about +0.15–0.17, because tariffs lowered U.S. yields. This remains insignificant, and the adjusted response is an accounting object (the response holding the normal comovement with yields, VIX and equities fixed), not a structural effect.

**Relative treatment.**
- λrel is zero on impact and builds over the first two days.
- It rises to about 0.09 within two days and to 0.10–0.12 at h 6–20, and stays positive to h 60.
- The financial adjustment does not change it.

**Persistence beyond 10 days.**
- *λrel:* the sup-t band rejects the zero path (Table A6) and covers several horizons after 10 days.
- *λavg:* no horizon is informative.
- *Smooth LP.* The cross-validated smooth LP (Figure 1, dashed) shrinks every path essentially to a line in log(1+h), with about 2 effective degrees of freedom. For λrel this line rises steadily from about 0.05 to 0.15–0.20 at h 60.
  - Its standard errors at mid-horizon are not materially smaller than the LP's (Table A5). The persistence of λrel is therefore supported by the unrestricted LP itself, not created by smoothing.

**Theory at γ = 0.**
- The model requires λavg > 0, λrel > 0 and λrel > λavg (Section 4.1 of the specification).
- Only λrel > 0 is established. λavg = λrel cannot be rejected at any horizon (p ≥ 0.17), and neither can λrel > λavg.
- The data are consistent with the theory's ordering but do not support it independently.

## 4. How retaliation changes transmission

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig2_lambda_gamma.png"><figcaption><b>Figure 2.</b> Responses at γ ∈ {0, 0.5, 1} and at the observed China-round value γ = 3.2 (M3, unrestricted).</figcaption></figure>

| horizon | λavg(0) | λavg(0.5) | λavg(1) | λavg(3.2) | λrel(0) | λrel(0.5) | λrel(1) | λrel(3.2) |
|---|---|---|---|---|---|---|---|---|
| impact | +0.16 (0.11) | +0.12 (0.18) | +0.08 (0.35) | -0.09 (1.18) | -0.001 (0.016) | +0.006 (0.012) | +0.013 (0.013) | +0.044 (0.044) |
| h 1-5 | +0.05 (0.24) | +0.22 (0.22) | +0.38 (0.34) | +1.13 (1.14) | +0.090* (0.046) | +0.075** (0.034) | +0.060* (0.035) | -0.006 (0.120) |
| h 6-10 | +0.00 (0.25) | +0.51 (0.32) | +1.02* (0.56) | +3.25* (1.84) | +0.107** (0.045) | +0.110** (0.046) | +0.113 (0.077) | +0.125 (0.259) |
| h 11-20 | +0.20 (0.34) | +0.63* (0.35) | +1.06* (0.59) | +2.95 (1.97) | +0.120** (0.049) | +0.148** (0.065) | +0.176 (0.127) | +0.300 (0.433) |
| h 21-40 | +0.23 (0.70) | +0.72 (0.87) | +1.21 (1.60) | +3.36 (5.34) | +0.142* (0.081) | +0.191* (0.101) | +0.241 (0.205) | +0.456 (0.717) |
| h 41-60 | -0.18 (1.04) | +0.46 (1.20) | +1.09 (2.14) | +3.89 (7.18) | +0.148 (0.089) | +0.205** (0.097) | +0.262 (0.191) | +0.513 (0.676) |

| horizon | δavg M3 | δrel M3 | δavg M2 (database R) | δrel M2 | δavg M2g (1[γ>0]) | δavg M3c (+ γ main effect) | γ main effect |
|---|---|---|---|---|---|---|---|
| impact | -0.08 (0.38) | +0.014 (0.017) | -0.43** (0.20) | +0.016 (0.027) | -0.44 (0.29) | -0.52 (0.50) | +0.08 (0.08) |
| h 1-5 | +0.34 (0.39) | -0.030 (0.046) | -0.33 (0.57) | -0.049 (0.083) | -0.88* (0.52) | -0.39 (0.55) | +0.13 (0.09) |
| h 6-10 | +1.02* (0.60) | +0.006 (0.087) | -0.56 (0.80) | -0.081 (0.083) | -0.94 (1.16) | -0.27 (1.09) | +0.24 (0.14) |
| h 11-20 | +0.86 (0.65) | +0.056 (0.142) | -0.92 (0.68) | -0.091 (0.084) | -0.81 (0.97) | +0.08 (0.96) | +0.14 (0.14) |
| h 21-40 | +0.98 (1.75) | +0.098 (0.237) | -0.75 (1.14) | -0.042 (0.146) | -1.09 (1.53) | +0.16 (2.43) | +0.15 (0.27) |
| h 41-60 | +1.27 (2.36) | +0.114 (0.226) | -0.60 (1.73) | -0.020 (0.159) | -0.10 (2.12) | +0.68 (3.13) | +0.11 (0.32) |

*M2 uses the earlier reports' binary database indicator R (with an R main effect in the aggregate regression); M2g uses 1[γ > 0]; M3c adds a γ main effect to M3.*

**Aggregate response.**
- λavg(γ) increases with γ after impact. At γ = 1 it is +1.0 per pp at h 6–20 (p ≈ 0.08), against roughly zero at γ = 0.
- Read literally, a retaliated U.S. tariff is followed by *more* effective-dollar appreciation, not less.
- This is driven by the γ > 3 events, where the dollar appreciated strongly in the following weeks of the 2018 China escalation. When those events and the small-denominator events are dropped (Section 6), δavg falls to about zero at h 1–5 and h 11–20 (+0.03 and +0.21), although h 6–10 stays positive and imprecise (+1.17, s.e. 0.83). At γ = 3.2 the implied response (+3 per pp of τ̄) is an in-sample fit to five events, not a dose–response.

**Binary and continuous.**
- **Binary.** The database indicator (M2) reproduces the earlier finding that retaliated events have a smaller impact effect (δavg = −0.43, p = 0.04). The negative sign persists at later horizons but is insignificant.
- **Matched indicator.** The indicator built from the matched γ, 1[γ > 0] (M2g), gives δavg = −0.4 to −1.1, also insignificant except at h 1–5 (p = 0.10).
- **Nested (table below).** The binary term is negative (−0.8 at h 1–5, p = 0.06) and the continuous term positive (+1.5 at h 11–20, p = 0.04).
- **γ main effect.** Adding a γ main effect (M3c) flips δavg to negative and insignificant: the "retaliation day" effect then absorbs the China rounds.
- **Conclusion.** The sign of the interaction depends on which nonlinearity is allowed. With 16 events with γ > 0, mostly from one partner, the data cannot discriminate between these specifications. Leave-one-event-out prediction does not favour any of them over no interaction (Section 5).

| horizon | binary × τ̄ | γ × τ̄ | binary × τ̃ | γ × τ̃ |
|---|---|---|---|---|
| impact | -0.26 (0.28) | +0.10 (0.52) | -0.035 (0.025) | +0.035* (0.017) |
| h 1-5 | -0.81* (0.41) | +0.87 (0.53) | -0.109* (0.065) | +0.034 (0.025) |
| h 6-10 | -0.50 (0.91) | +1.35 (0.93) | -0.184* (0.108) | +0.113 (0.111) |
| h 11-20 | -0.95 (0.61) | +1.48** (0.71) | -0.195 (0.153) | +0.171 (0.215) |
| h 21-40 | -1.16 (1.30) | +1.74 (2.20) | -0.230 (0.253) | +0.233 (0.369) |
| h 41-60 | -0.14 (2.63) | +1.37 (3.40) | -0.219 (0.229) | +0.242 (0.353) |

**Relative response.**
- δrel is small on impact (+0.014, 90% CI [−0.01, +0.04]) and imprecise later (90% CI roughly ±0.15 at h 6–10, ±0.25 at h 11–20).
- λrel(γ) stays positive under partial retaliation (γ = 0.5) at every horizon after impact (p ≤ 0.03).
- Under matching retaliation (γ = 1) it is about the same size but less precise (p = 0.05–0.12).

**Long horizons.** Beyond 20 days every interaction coefficient has a standard error of 1.7–2.7 (δavg) or 0.2 (δrel). Neither the sign nor the size of retaliation's effect at 1–3 months is identified.

## 5. Comparison with theory

The theory's restrictions, from the paper's linear symmetric-retaliation model with s_j = γτ_j, are:

- δavg = −(N−1)λrel + (λrel − λavg)/(N−1)
- δrel = (λrel − λavg)/(N−1)

**Verification.** With s_j = γτ_j, the retaliation terms κavg·s̄ and κrel·s̃ become γ·κavg·τ̄ and γ·κrel·τ̃, so δ = κ. The κ formulas were verified against the paper (to 9e-16) in the first follow-up. The signs follow the report's convention: e is foreign currency per USD, so an increase is USD appreciation.

**Implications at γ = 1.** At γ = 1 the target-currency response a = (λavg(1) + 13λrel(1))/14 is exactly zero for any λ's. This is a property of the restriction, not an empirical result: matching retaliation exactly offsets the bilateral effect.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig3_deltas.png"><figcaption><b>Figure 3.</b> Interaction coefficients: unrestricted estimates vs theory-implied values (from the estimated λ's) and the theory-restricted model M4.</figcaption></figure>

**4.1 No retaliation (Section 3).**
- λrel > 0: confirmed.
- λavg > 0, λavg = λrel and λrel > λavg: not determined.

**4.2 Qualitative predictions.**

| horizon | δavg (p, H1: δavg<0) | δrel [90% CI] | δrel verdict (band ±0.10) | λrel(0.5) (p, >0) | λrel(1) (p, >0) |
|---|---|---|---|---|---|
| impact | -0.08 (0.421) | +0.014 [-0.01, +0.04] | precisely small | +0.006 (0.307) | +0.013 (0.154) |
| h 1-5 | +0.34 (0.805) | -0.030 [-0.11, +0.05] | not small | +0.075 (0.016) | +0.060 (0.049) |
| h 6-10 | +1.02 (0.953) | +0.006 [-0.14, +0.15] | imprecise | +0.110 (0.010) | +0.113 (0.075) |
| h 11-20 | +0.86 (0.902) | +0.056 [-0.18, +0.29] | imprecise | +0.148 (0.013) | +0.176 (0.085) |
| h 21-40 | +0.98 (0.711) | +0.098 [-0.30, +0.49] | imprecise | +0.191 (0.032) | +0.241 (0.123) |
| h 41-60 | +1.27 (0.704) | +0.114 [-0.26, +0.49] | imprecise | +0.205 (0.020) | +0.262 (0.088) |

*Two-sided 90% intervals. "Precisely small": the 90% CI lies inside ±0.10, about λrel itself. "Imprecise": the CI is wider than ±0.10 on both sides.*

- **δavg < 0: not supported at any horizon** (one-sided p ≥ 0.42). The point estimate is negative only on impact (−0.08).
- **δrel small relative to δavg:**
  - On impact it is *precisely* small.
  - After impact |δrel|/|δavg| is about 0.01–0.1, but only because δavg is large in absolute value; δrel itself is imprecise, not precisely small.
- **Attenuation of the effective appreciation (λavg(γ) < λavg(0)): not supported.**
- **Relative differentiation positive under partial and matching retaliation: supported for γ = 0.5** (p ≤ 0.03 at h ≥ 1) **and weakly for γ = 1** (p ≤ 0.09 at most horizons).

**4.3 Exact restrictions.**

| horizon | δavg: est vs theory | δrel: est vs theory | F (p), N−1=14 | F (p), N−1=7 | F (p), N−1=4 | F (p), N−1=30 | F (p), adjusted |
|---|---|---|---|---|---|---|---|
| impact | -0.06 vs +0.01 | +0.015 vs -0.011 | 1.49 (0.236) | 1.46 (0.243) | 1.47 (0.239) | 1.51 (0.232) | 1.18 (0.316) |
| h 1-5 | +0.38 vs -1.26 | -0.028 vs +0.005 | 2.68 (0.079) | 2.03 (0.143) | 1.46 (0.242) | 2.88 (0.066) | 4.06 (0.024) |
| h 6-10 | +1.03 vs -1.52 | +0.008 vs +0.009 | 5.44 (0.007) | 4.11 (0.022) | 3.08 (0.055) | 5.62 (0.006) | 5.80 (0.006) |
| h 11-20 | +0.88 vs -1.70 | +0.057 vs -0.005 | 6.59 (0.003) | 5.26 (0.009) | 3.98 (0.025) | 6.51 (0.003) | 7.20 (0.002) |
| h 21-40 | +1.01 vs -1.96 | +0.098 vs -0.007 | 2.77 (0.072) | 1.90 (0.161) | 1.23 (0.300) | 3.29 (0.046) | 3.62 (0.034) |
| h 41-60 | +1.33 vs -1.95 | +0.113 vs +0.022 | 2.10 (0.134) | 1.11 (0.337) | 0.56 (0.575) | 2.94 (0.063) | 1.78 (0.179) |

*Joint jackknife Wald test of both restrictions, F(2, 48), M3 joint panel. The "theory" columns are the δ's implied by the estimated λ's. N−1 = 7, 4 and 30 change only the theory mapping; the panel still has 14 currencies.*

**Results.**
- The restrictions are rejected at h 6–10 and 11–20 for every N−1 ≥ 7 and for the financially adjusted outcome. At h 1–5 and 21–40 they are rejected at 10% for N−1 = 14 and 30.
- The rejection comes from δavg: the theory requires a large negative δavg, about −14 × λrel ≈ −1.5. The estimate is positive.
- δrel matches the theory in sign and size at h 6–10. This is unremarkable: the theory value is tiny and the estimate is imprecise.

**Sensitivity to N.** The predicted δavg scales almost linearly with N−1. A smaller effective number of partners (N−1 = 4, i.e. retaliation concentrated in a few partners, which is closer to the data) brings the prediction to about −0.3 to −0.6, and the restrictions are then rejected at 5% only at h 11–20 (h 6–10: p = 0.055).

**Fit of the restricted model.**

| horizon | λavg M3 (joint) | λavg M4 | λrel M3 (joint) | λrel M4 | implied δavg M4 | implied δrel M4 |
|---|---|---|---|---|---|---|
| impact | +0.16* (0.09) | +0.15* (0.08) | -0.002 (0.016) | +0.004 (0.022) | -0.06 | -0.011 |
| h 1-5 | +0.03 (0.21) | +0.05 (0.18) | +0.090* (0.046) | -0.007 (0.025) | +0.10 | -0.004 |
| h 6-10 | -0.02 (0.25) | +0.02 (0.22) | +0.109** (0.045) | -0.041 (0.034) | +0.57 | -0.004 |
| h 11-20 | +0.19 (0.33) | +0.22 (0.30) | +0.121** (0.049) | -0.028 (0.044) | +0.38 | -0.018 |
| h 21-40 | +0.24 (0.65) | +0.26 (0.59) | +0.139* (0.082) | -0.031 (0.103) | +0.42 | -0.021 |
| h 41-60 | -0.16 (0.94) | -0.13 (0.86) | +0.141 (0.090) | -0.049 (0.137) | +0.69 | +0.006 |

| horizon | CV M1 | CV M2 | CV M2g | CV M3b | CV M3c | CV M4 | CV M4 (N−1=7) | in-sample RSS M4/M3 | RSS M1/M3 |
|---|---|---|---|---|---|---|---|---|---|
| impact | 0.972 | 0.972 | 0.983 | 1.004 | 1.009 | 0.992 | 0.984 | 1.0000 | 1.0000 |
| h 1-5 | 0.988 | 1.014 | 0.991 | 0.990 | 0.997 | 1.004 | 1.000 | 1.0006 | 1.0003 |
| h 6-10 | 1.000 | 1.004 | 1.004 | 1.011 | 1.001 | 1.008 | 1.010 | 1.0008 | 1.0007 |
| h 11-20 | 0.992 | 0.995 | 0.998 | 0.995 | 1.002 | 1.004 | 1.003 | 1.0005 | 1.0003 |
| h 21-40 | 0.979 | 0.990 | 0.996 | 1.002 | 1.006 | 0.998 | 0.994 | 1.0004 | 1.0002 |
| h 41-60 | 0.974 | 0.991 | 1.004 | 1.023 | 1.007 | 0.997 | 0.990 | 1.0003 | 1.0002 |

*CV: leave-one-event-out squared prediction error of the joint panel (49 events; each event's observations removed and predicted), relative to M3. Values below 1 favour the alternative model.*

- **Prediction error:** the restricted model's leave-one-event-out error is within ±1% of M3's at every horizon range. Its in-sample RSS is 0.03–0.08% higher.
- **λavg:** it changes little.
- **λrel:** it changes sign, to −0.01 to −0.05, because a positive λrel would imply a strongly negative δavg, which the data reject.
- **Model choice:** by prediction error the restrictions cost nothing, but neither do the unrestricted interactions gain anything over M1, which drops them altogether.
- **Reading:** the dependence on γ is essentially unidentified. Different restrictions on it are statistically indistinguishable in predictive terms, but the restriction feeds back into λrel.

**Implied single-partner responses.**

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig4_lambda_vs_gamma.png"><figcaption><b>Figure 4.</b> λ(γ) against γ at fixed horizon ranges: unrestricted M3 and the theory-restricted model M4.</figcaption></figure>

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig5_implied.png"><figcaption><b>Figure 5.</b> Implied responses to a 10pp tariff on one of 14 partners under no, partial and matching retaliation.</figcaption></figure>

| model | γ | a×10, h 1-5 | a×10, h 6-10 | b×10, h 6-10 | n×10, h 6-10 | a×10, h 11-20 | a×10, h 41-60 | b×10, h 41-60 | n×10, h 41-60 |
|---|---|---|---|---|---|---|---|---|---|
| M1, equal weights | 0.0 | +0.83** (0.32) | +1.10*** (0.36) | +0.01 (0.13) | +0.09 (0.13) | +1.46*** (0.43) | +1.62*** (0.57) | -0.14 (0.55) | -0.01 (0.52) |
| M3, equal weights | 0.0 | +0.87** (0.36) | +0.99** (0.40) | -0.07 (0.19) | +0.00 (0.18) | +1.26** (0.51) | +1.25* (0.68) | -0.23 (0.78) | -0.13 (0.74) |
| M3, equal weights | 0.5 | +0.85*** (0.32) | +1.38*** (0.46) | +0.29 (0.23) | +0.36 (0.23) | +1.82*** (0.59) | +2.23** (0.84) | +0.18 (0.90) | +0.33 (0.86) |
| M3, equal weights | 1.0 | +0.83* (0.44) | +1.77** (0.87) | +0.65 (0.40) | +0.73* (0.40) | +2.39** (1.10) | +3.22** (1.56) | +0.59 (1.61) | +0.78 (1.53) |
| M4 (theory-restricted) | 0.0 | -0.03 (0.30) | -0.37 (0.38) | +0.04 (0.15) | +0.01 (0.15) | -0.11 (0.53) | -0.54 (1.59) | -0.06 (0.59) | -0.09 (0.61) |
| M4 (theory-restricted) | 0.5 | -0.02 (0.15) | -0.19 (0.19) | +0.25 (0.21) | +0.22 (0.19) | -0.05 (0.27) | -0.27 (0.80) | +0.19 (0.82) | +0.15 (0.74) |
| M4 (theory-restricted) | 1.0 | -0.00 (0.00) | -0.00 (0.00) | +0.46 (0.36) | +0.42 (0.33) | -0.00 (0.00) | -0.00 (0.00) | +0.43 (1.39) | +0.40 (1.29) |
| M3, financially adjusted | 0.0 | +0.95*** (0.30) | +1.10*** (0.36) | +0.05 (0.18) | +0.12 (0.17) | +1.30** (0.53) | +1.37* (0.81) | -0.59 (1.19) | -0.45 (1.14) |
| M3, financially adjusted | 0.5 | +0.95*** (0.28) | +1.52*** (0.44) | +0.36 (0.25) | +0.45* (0.24) | +1.84*** (0.59) | +2.27** (0.90) | -0.56 (0.94) | -0.36 (0.90) |
| M3, financially adjusted | 1.0 | +0.94** (0.42) | +1.93** (0.85) | +0.68 (0.44) | +0.77* (0.43) | +2.37** (1.11) | +3.17* (1.67) | -0.53 (1.26) | -0.26 (1.21) |

*a = target, b = bystander, n = effective (equal-weight) USD; each × 10, in %. Event-jackknife s.e.; 90% intervals in Figure 5.*

**Empirical results (M1 and M3).**
- *Target:* a 10pp tariff on one partner raises the dollar against that partner by 0.8–1.1% within two weeks and by about 1.25–1.6% after three to twelve weeks. This is significant at 5% through h 11–20, and at 10% at h 41–60 in M3 (5% in M1).
- *Bystanders:* the dollar does not move against them (b ≈ 0).
- *Effective dollar:* the effective dollar response is about 0.1%, which is what τ̄ = 10/14 implies when λavg ≈ 0.1.
- *Retaliation:* at γ = 1 the target response is larger, not smaller. This is the positive δavg again, with no independent support.

**Imposed by the theory (M4).** M4's target response is exactly zero at γ = 1 by construction. At γ = 0 it is near zero because the restricted λrel is near zero. Both are properties of the restriction, not findings.

## 6. Robustness and identification limitations

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig8_robustness.png"><figcaption><b>Figure 8.</b> M3 interaction coefficients across matching conventions, samples, weights and outcomes.</figcaption></figure>

| variant | λavg h 6-10 | λrel h 6-10 | δavg h 1-5 | δavg h 6-10 | δavg h 11-20 | δrel h 6-10 | δrel h 11-20 |
|---|---|---|---|---|---|---|---|
| baseline (narrative, closest preceding) | +0.00 (0.25) | +0.107** (0.045) | +0.34 (0.39) | +1.02* (0.60) | +0.86 (0.65) | +0.006 (0.087) | +0.056 (0.142) |
| drop foreign-only announcement days | +0.01 (0.25) | +0.107** (0.045) | +0.34 (0.39) | +1.03* (0.60) | +0.87 (0.65) | +0.007 (0.086) | +0.057 (0.141) |
| narrative, earliest U.S. event | +0.07 (0.19) | +0.090** (0.042) | +0.20 (0.57) | +0.53 (0.71) | +0.77 (0.73) | +0.084 (0.072) | +0.135 (0.130) |
| narrative incl. weak links | +0.01 (0.24) | +0.107** (0.045) | +0.28 (0.40) | +0.96 (0.59) | +0.84 (0.66) | +0.006 (0.087) | +0.055 (0.142) |
| database link rule | -0.01 (0.27) | +0.107** (0.048) | +0.46 (0.46) | +1.07 (0.72) | +0.67 (0.77) | +0.003 (0.107) | +0.043 (0.175) |
| γ as revenue (value) ratio | +0.01 (0.24) | +0.107** (0.045) | +0.73 (1.33) | +2.87 (1.88) | +2.96 (2.09) | +0.017 (0.298) | +0.194 (0.484) |
| + Mexico 2018 retaliation | +0.00 (0.25) | +0.107** (0.045) | +0.33 (0.39) | +1.01* (0.59) | +0.88 (0.65) | +0.005 (0.087) | +0.055 (0.142) |
| news only (no implementations) | +0.04 (0.22) | +0.111** (0.047) | +0.48 (0.49) | +1.05 (0.86) | +1.27** (0.53) | -0.002 (0.121) | -0.007 (0.198) |
| drop γ > 3 and small-τ̄ events | -0.01 (0.28) | +0.129** (0.050) | +0.03 (0.42) | +1.17 (0.83) | +0.21 (1.01) | -0.137 (0.139) | -0.099 (0.170) |
| single-target U.S. events only | +0.13 (0.43) | +0.134*** (0.049) | +0.36 (0.43) | +0.96 (0.66) | +0.74 (0.76) | -0.013 (0.092) | +0.051 (0.146) |
| escalations only | +0.05 (0.24) | +0.095** (0.047) | +0.35 (0.41) | +1.00 (0.60) | +0.88 (0.72) | +0.015 (0.086) | +0.052 (0.147) |
| trade weights | +0.14 (0.10) | +0.112** (0.053) | +0.01 (0.11) | +0.11 (0.20) | +0.04 (0.14) | +0.048 (0.120) | +0.110 (0.195) |
| 7 major currencies | +0.06 (0.10) | +0.099** (0.047) | +0.21 (0.16) | +0.45 (0.36) | +0.40 (0.25) | +0.026 (0.087) | +0.078 (0.135) |
| + later U.S. tariffs over (t, t+h] | -0.01 (0.25) | +0.094** (0.042) | +0.33 (0.38) | +1.01* (0.59) | +0.80 (0.71) | -0.012 (0.077) | +0.022 (0.116) |
| financially adjusted outcome | +0.17 (0.24) | +0.105** (0.041) | +0.46 (0.36) | +0.90 (0.61) | +0.55 (0.59) | +0.020 (0.088) | +0.072 (0.134) |

**Matching conventions.** The variants change δavg little except:
- earliest instead of closest U.S. event: δavg halves at h 6–10;
- value units: the China rounds get γ ≈ 1, so δavg triples. This is the expected rescaling of the γ axis by about 3, not a different result.
- adding Mexico: no change;
- news only: a larger δavg at h 11–20.

**Samples.**
- Dropping foreign-only announcement days changes nothing. Foreign retaliation days enter only through the controls and the jackknife.
- Single-target and escalation-only samples give the same results.
- Dropping the γ > 3 and small-τ̄ events removes the positive δavg at h 1–5 and h 11–20 and turns δrel negative (insignificant). This confirms that the continuous interaction is driven by those events.

**Weights and currencies.**
- With trade weights, China is 25% of the basket and τ̄ is dominated by China. The interaction is then essentially zero (+0.01 to +0.11, s.e. 0.1–0.2).
- The 7 major currencies give half the equal-weight δavg.
- λrel is unaffected by either.

**Same tariff experiment across weightings (Table A2).** Compared on the same experiment (a 10pp tariff on China, w = its basket weight), the target response at h 6–10 is:
- 1.0% with equal weights;
- 0.9% with the 7 majors;
- 1.2% with trade weights (larger because China's weight raises the average-protection contribution).

These are not different results. The raw coefficients differ because τ̄ and τ̃ mean different things under different weights.

**Later U.S. tariffs.** Controlling for cumulative later U.S. tariff shocks over (t, t+h] leaves every coefficient unchanged.

**Financial adjustment.**
- The previous loadings are reused without a new specification search. Original = adjusted + financial component holds exactly for every coefficient, λ's and δ's alike (Table A5b, discrepancy below 1e-14).
- The financial component of δavg is small up to h 20 (−0.1 to +0.3) and insignificant.
- Retaliated events did not have systematically different financial-market moves.
- The loading-bootstrap variance (200 moving-block draws) is at most 10% of the jackknife s.e., so adding it changes standard errors by less than 1%.

**Inference.**
- **Event jackknife:** the baseline, and conservative.
- **Month-block jackknife:** deleting all announcements of a calendar month (19 blocks) gives almost the same standard errors. Dependence between nearby announcements therefore does not affect inference.
- **Driscoll–Kraay:** standard errors are similar up to h 10 but about half as large beyond h 20. The jackknife is reported throughout because Driscoll–Kraay relies on many effective time periods, while the long-horizon estimates rest on a few overlapping event windows.

**Smooth LP.**
- **CV choice.** Cross-validation chooses the most heavily penalised path on both axes, about 2 effective degrees of freedom: essentially a straight line in log(1+h), or in h on the h-axis check. With 49 events the data cannot support a more flexible horizon profile than a level and a trend.
- **Sensitivity.** 0.1× the CV penalty gives 2–4 effective degrees of freedom, and 10× gives 2. The paths barely change (Figure 7).
- **Precision.** Smoothing does not create precision here: smooth-LP standard errors at mid-horizon are close to the LP's (Table A5). The persistence of λrel and the imprecision of δavg are both features of the unrestricted estimates.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_retint/figures/fig7_slp.png"><figcaption><b>Figure 7.</b> Smooth local projections: penalty sensitivity for the interaction coefficients.</figcaption></figure>

**Event influence (Table A7).**
- δavg is moved most by four events: 2018-04-03 (γ 3.55, −0.43 at h 6–10), 2018-06-15 (γ 3.22, +0.27), 2018-08-01 (γ 0.58, +0.21) and 2019-05-10 (γ 1.20).
- No single event drives λrel; the largest influence is 0.02.

**Identification limits, summarised.**
1. γ is realised associated retaliation, not an exogenous retaliation shock. Events China chose to match may differ in other ways, such as size and the expected path of the trade war.
2. The non-zero γ support is 16 events. 11 are partial and 5 are China rounds at γ ≈ 3.2, with nothing between 1.31 and 3.19.
3. Most retaliating events are from one country in one year. Partner heterogeneity and the 2018 China escalation are confounded with γ.
4. Retaliation by multi-target events is not proportional across targets, so the theory's symmetric s_j = γτ_j holds only for single-target events.
5. India and Turkey are missing from the database; Mexico is outside the baseline.

## 7. Implications for the paper

- **Use:** the relative-treatment coefficient without retaliation, λrel ≈ 0.10 per pp at one to two weeks, rising to about 0.12–0.15 at one to two months.
  - Translated into a single-partner experiment: about +1% against the targeted currency per 10pp and no bystander depreciation.
  - It is the one coefficient that is stable across retaliation conventions, weights, outcomes and inference methods, and it persists beyond 10 days.
- **Use with care:** the binary result that retaliated events have a smaller *impact* effect on the effective dollar (δavg(0) ≈ −0.43 with the database indicator).
  - It is reproduced, but it does not extend into a dose–response in γ.
  - Present it as a conditional association.
- **Do not use as evidence:** the γ-dependence of average protection, in either direction.
  - The point estimates contradict the theory's δavg < 0, but they are driven by five China events, reverse sign under reasonable alternative specifications, and do not improve out-of-sample prediction.
  - The exact restrictions are rejected, but imposing them barely worsens predictive fit.
  - Both facts say the variation in retaliation intensity is too thin to test the theory's mechanism for average protection. The paper should say this explicitly rather than claim support or rejection.
- **Long horizons:** they can be reported for λrel as conditional dynamic responses that include typical follow-on escalation; 95% of events see another U.S. announcement within 60 days. λavg and the interactions have no informative long-horizon estimates.
- **The γ event table** (Section 2.2) documents a substantive point useful for the narrative: most U.S. tariff announcements in 2018–20 were not retaliated. The retaliated ones were dominated by China's dollar-for-dollar matching, which in effective-rate units is retaliation of about three times the U.S. rate.

## Appendix

**A1. M3 by horizon (displayed horizons; every h = 0–60 estimated).**

| h | λavg | δavg | λrel | δrel | λavg adj. | δavg adj. | λrel adj. | δrel adj. |
|---|---|---|---|---|---|---|---|---|
| 0 | +0.16 (0.11) | -0.08 (0.38) | -0.001 (0.016) | +0.014 (0.017) | +0.15 (0.14) | -0.02 (0.42) | -0.002 (0.016) | +0.013 (0.018) |
| 1 | +0.16* (0.08) | +0.15 (0.37) | +0.074* (0.039) | -0.045 (0.044) | +0.17 (0.12) | +0.22 (0.38) | +0.070** (0.032) | -0.047 (0.040) |
| 2 | +0.06 (0.17) | +0.18 (0.42) | +0.097** (0.047) | -0.031 (0.047) | +0.09 (0.21) | +0.34 (0.40) | +0.093** (0.036) | -0.036 (0.042) |
| 3 | -0.04 (0.29) | +0.35 (0.39) | +0.087** (0.041) | -0.023 (0.043) | +0.06 (0.26) | +0.55 (0.34) | +0.083** (0.034) | -0.031 (0.042) |
| 4 | +0.09 (0.41) | +0.38 (0.53) | +0.083 (0.050) | -0.021 (0.049) | +0.26 (0.42) | +0.48 (0.51) | +0.093** (0.038) | -0.032 (0.050) |
| 5 | -0.04 (0.32) | +0.64 (0.46) | +0.109* (0.059) | -0.030 (0.063) | +0.17 (0.35) | +0.72 (0.48) | +0.115** (0.050) | -0.036 (0.064) |
| 6 | -0.06 (0.38) | +0.56 (0.55) | +0.115** (0.054) | -0.022 (0.075) | +0.15 (0.35) | +0.57 (0.51) | +0.123** (0.050) | -0.024 (0.081) |
| 7 | +0.03 (0.23) | +0.84* (0.49) | +0.089* (0.048) | +0.008 (0.088) | +0.22 (0.22) | +0.76 (0.49) | +0.093** (0.042) | +0.017 (0.091) |
| 8 | -0.08 (0.29) | +1.35* (0.72) | +0.112** (0.044) | -0.022 (0.086) | +0.07 (0.27) | +1.17 (0.74) | +0.109** (0.041) | +0.000 (0.088) |
| 9 | +0.06 (0.27) | +1.35* (0.74) | +0.116** (0.043) | +0.008 (0.092) | +0.20 (0.25) | +1.18 (0.78) | +0.109*** (0.039) | +0.030 (0.091) |
| 10 | +0.06 (0.20) | +0.98 (0.65) | +0.101** (0.044) | +0.057 (0.099) | +0.22 (0.20) | +0.83 (0.68) | +0.091** (0.040) | +0.079 (0.096) |
| 15 | +0.08 (0.27) | +1.00* (0.59) | +0.101** (0.048) | +0.059 (0.151) | +0.12 (0.38) | +0.55 (0.56) | +0.106** (0.047) | +0.080 (0.140) |
| 20 | +0.23 (0.66) | +0.71 (1.26) | +0.158** (0.060) | +0.053 (0.178) | +0.15 (0.86) | +0.51 (0.91) | +0.158*** (0.058) | +0.068 (0.159) |
| 30 | +0.33 (0.65) | +1.05 (1.93) | +0.143 (0.087) | +0.101 (0.261) | +0.09 (0.85) | +0.76 (1.26) | +0.167* (0.087) | +0.120 (0.250) |
| 40 | +0.16 (0.92) | +1.23 (2.15) | +0.161** (0.077) | +0.110 (0.231) | -0.14 (1.33) | +0.98 (1.71) | +0.200** (0.080) | +0.116 (0.217) |
| 60 | +0.13 (1.22) | +1.60 (2.67) | +0.125 (0.098) | +0.158 (0.183) | -0.51 (2.01) | -0.19 (2.57) | +0.199* (0.117) | +0.249 (0.176) |

**A2. Single-partner experiment across weightings (10pp tariff on China; w = China's weight).**

| panel / weights | model | γ | target, h 1-5 | target, h 6-10 | bystander, h 6-10 | effective, h 6-10 | target, h 11-20 |
|---|---|---|---|---|---|---|---|
| equal | M1 | 0.0 | +0.83** (0.32) | +1.10*** (0.36) | +0.01 (0.13) | +0.09 (0.13) | +1.46*** (0.43) |
| equal | M3 | 0.0 | +0.87** (0.36) | +0.99** (0.40) | -0.07 (0.19) | +0.00 (0.18) | +1.26** (0.51) |
| equal | M3 | 1.0 | +0.83* (0.44) | +1.77** (0.87) | +0.65 (0.40) | +0.73* (0.40) | +2.39** (1.10) |
| 7 major (w=1/7) | M1 | 0.0 | +0.70** (0.27) | +1.12*** (0.40) | +0.06 (0.17) | +0.21 (0.17) | +1.41*** (0.51) |
| 7 major (w=1/7) | M3 | 0.0 | +0.68** (0.31) | +0.93** (0.46) | -0.06 (0.14) | +0.08 (0.14) | +1.11* (0.59) |
| 7 major (w=1/7) | M3 | 1.0 | +0.81** (0.39) | +1.79** (0.85) | +0.54 (0.47) | +0.72 (0.47) | +2.35** (1.08) |
| trade (China weight 0.25) | M1 | 0.0 | +0.95*** (0.31) | +1.36*** (0.39) | +0.11 (0.26) | +0.43* (0.22) | +1.65*** (0.56) |
| trade (China weight 0.25) | M3 | 0.0 | +0.97*** (0.35) | +1.19** (0.48) | +0.07 (0.28) | +0.36 (0.25) | +1.40** (0.65) |
| trade (China weight 0.25) | M3 | 1.0 | +0.89* (0.47) | +1.82* (0.93) | +0.22 (0.55) | +0.63 (0.47) | +2.33* (1.19) |

**A3. Joint-panel and separate estimates.** The joint-panel estimates (the "M3 (joint)" columns of the restricted-model table in Section 5) differ from the separate regressions by at most 0.02 (λavg), 0.007 (λrel) and 0.06 (δavg) at every horizon range.

**A4. Standard errors by method (M3): event jackknife / month-block jackknife / Driscoll–Kraay.**

| h | λavg: event / month / DK | δavg: event / month / DK | λrel: event / month / DK | δrel: event / month / DK |
|---|---|---|---|---|
| 0 | 0.107 / 0.119 / 0.074 | 0.382 / 0.369 / 0.304 | 0.016 / 0.015 / 0.015 | 0.017 / 0.015 / 0.014 |
| 5 | 0.324 / 0.332 / 0.195 | 0.464 / 0.440 / 0.355 | 0.059 / 0.062 / 0.057 | 0.063 / 0.058 / 0.055 |
| 10 | 0.200 / 0.140 / 0.171 | 0.654 / 0.675 / 0.604 | 0.044 / 0.041 / 0.037 | 0.099 / 0.088 / 0.072 |
| 20 | 0.664 / 0.707 / 0.359 | 1.264 / 1.248 / 0.880 | 0.060 / 0.044 / 0.044 | 0.178 / 0.151 / 0.127 |
| 40 | 0.920 / 0.976 / 0.492 | 2.152 / 2.052 / 1.309 | 0.077 / 0.044 / 0.047 | 0.231 / 0.186 / 0.136 |
| 60 | 1.221 / 1.311 / 0.607 | 2.670 / 2.601 / 1.527 | 0.098 / 0.077 / 0.066 | 0.183 / 0.138 / 0.102 |

**A5. Smooth LP: effective degrees of freedom and comparison with the LP (original outcome).**

| outcome | penalty axis | regression | edf λ / δ, CV | edf λ / δ, x0.1 | edf λ / δ, x10 |
|---|---|---|---|---|---|
| original | log(1+h) (baseline) | avg | 2.1 / 2.0 | 2.5 / 2.1 | 2.0 / 2.0 |
| original | log(1+h) (baseline) | rel | 2.0 / 2.0 | 2.1 / 2.0 | 2.0 / 2.0 |
| original | h (check) | avg | 3.0 / 2.3 | 4.5 / 3.2 | 2.2 / 2.0 |
| original | h (check) | rel | 2.3 / 2.1 | 3.2 / 2.6 | 2.0 / 2.0 |
| adjusted | log(1+h) (baseline) | avg | 2.7 / 2.2 | 4.0 / 2.9 | 2.1 / 2.0 |
| adjusted | log(1+h) (baseline) | rel | 2.0 / 2.0 | 2.1 / 2.0 | 2.0 / 2.0 |
| adjusted | h (check) | avg | 3.0 / 2.3 | 4.5 / 3.2 | 2.2 / 2.0 |
| adjusted | h (check) | rel | 2.0 / 2.0 | 2.0 / 2.0 | 2.0 / 2.0 |

| coefficient | LP h 6-10 | SLP h 6-10 (mean of h, se at mid h) | LP h 11-20 | SLP h 11-20 (mean of h, se at mid h) | LP h 41-60 | SLP h 41-60 (mean of h, se at mid h) |
|---|---|---|---|---|---|---|
| λavg | +0.003 (0.247) | +0.134 (0.330) | +0.200 (0.336) | +0.091 (0.528) | -0.177 (1.039) | -0.006 (0.904) |
| δavg | +1.016* (0.596) | +0.715 (0.543) | +0.860 (0.654) | +0.885 (1.092) | +1.272 (2.363) | +1.205 (2.175) |
| λrel | +0.107** (0.045) | +0.105 (0.045) | +0.120** (0.049) | +0.121 (0.059) | +0.148 (0.089) | +0.152 (0.086) |
| δrel | +0.006 (0.087) | +0.028 (0.106) | +0.056 (0.142) | +0.058 (0.155) | +0.114 (0.226) | +0.116 (0.244) |

**A5b. Additive decomposition of M3: original = financially adjusted + financial component.**

| horizon | coefficient | original | adjusted | financial component | check: orig − adj − fin |
|---|---|---|---|---|---|
| h 1-5 | λavg | +0.045 (0.242) | +0.150 (0.263) | -0.105* (0.060) | 2.5e-15 |
| h 1-5 | δavg | +0.339 (0.391) | +0.461 (0.360) | -0.122 (0.124) | -7.6e-15 |
| h 1-5 | λrel | +0.090* (0.046) | +0.091** (0.037) | -0.001 (0.012) | -7.0e-16 |
| h 1-5 | δrel | -0.030 (0.046) | -0.036 (0.044) | +0.006 (0.011) | 2.0e-15 |
| h 6-10 | λavg | +0.003 (0.247) | +0.173 (0.236) | -0.170 (0.106) | 1.9e-15 |
| h 6-10 | δavg | +1.016* (0.596) | +0.904 (0.612) | +0.112 (0.193) | -9.8e-15 |
| h 6-10 | λrel | +0.107** (0.045) | +0.105** (0.041) | +0.002 (0.016) | -9.0e-16 |
| h 6-10 | δrel | +0.006 (0.087) | +0.020 (0.088) | -0.015 (0.014) | 2.5e-15 |
| h 11-20 | λavg | +0.200 (0.336) | +0.225 (0.498) | -0.025 (0.240) | 2.4e-15 |
| h 11-20 | δavg | +0.860 (0.654) | +0.553 (0.592) | +0.306 (0.506) | -6.3e-15 |
| h 11-20 | λrel | +0.120** (0.049) | +0.123** (0.047) | -0.003 (0.021) | -1.0e-15 |
| h 11-20 | δrel | +0.056 (0.142) | +0.072 (0.134) | -0.016 (0.024) | 2.0e-15 |
| h 41-60 | λavg | -0.177 (1.039) | -0.632 (1.589) | +0.454 (0.652) | 1.7e-15 |
| h 41-60 | δavg | +1.272 (2.363) | +0.262 (2.094) | +1.009 (1.242) | -5.1e-15 |
| h 41-60 | λrel | +0.148 (0.089) | +0.197* (0.098) | -0.048 (0.033) | -7.9e-16 |
| h 41-60 | δrel | +0.114 (0.226) | +0.173 (0.208) | -0.059 (0.070) | 2.1e-15 |

**A6. Sup-t tests of whole paths (h = 0–60, 90%, jackknife covariance).**

| path (h = 0..60) | sup-t 90% critical value | max |t| | zero path rejected at 10% | horizons outside the band |
|---|---|---|---|---|
| delta_avg (M3, aggregate) | 2.53 | 2.42 | no | – |
| delta_rel (M3, relative) | 2.40 | 1.02 | no | – |
| lam_avg (M3) | 2.48 | 1.95 | no | – |
| lam_rel (M3) | 2.49 | 2.77 | yes | 8,9,17,18,19,20,21,22 |
| lam_avg (M1) | 2.57 | 2.24 | no | – |
| lam_rel (M1) | 2.50 | 3.36 | yes | 8,9,10,11,14,15,16,17,18,19,20,21,22,23,37,38,39,40,41,42,43,44,45,49,50,53 |

**A7. Most influential events (M3).**

| statistic | event | influence (full − without event) | γ of event | τ̄ |
|---|---|---|---|---|
| δavg, h 6-10 | 2018-04-03 | -0.432 | 3.55 | 0.16 |
| δavg, h 6-10 | 2018-06-15 | +0.270 | 3.22 | 0.17 |
| δavg, h 6-10 | 2018-08-01 | +0.211 | 0.57 | 0.68 |
| δavg, h 6-10 | 2018-05-23 | -0.132 | 0.00 | 2.04 |
| δavg, h 11-20 | 2018-04-03 | +0.378 | 3.55 | 0.16 |
| δavg, h 11-20 | 2019-05-10 | -0.320 | 1.20 | 0.41 |
| δavg, h 11-20 | 2018-07-06 | -0.284 | 3.21 | 0.12 |
| δavg, h 11-20 | 2018-05-23 | -0.197 | 0.00 | 2.04 |
| λavg, h 6-10 | 2018-05-23 | +0.178 | 0.00 | 2.04 |
| λavg, h 6-10 | 2019-08-01 | +0.072 | 0.00 | 0.43 |
| λavg, h 6-10 | 2018-07-20 | -0.060 | 0.00 | 0.36 |
| λavg, h 6-10 | 2018-09-17 | -0.059 | 0.27 | 0.67 |
| λrel, h 6-10 | 2019-06-07 | +0.021 | -0.00 | -0.36 |
| λrel, h 6-10 | 2018-05-23 | -0.021 | 0.00 | 2.04 |
| λrel, h 6-10 | 2019-12-13 | -0.014 | -0.00 | -0.50 |
| λrel, h 6-10 | 2018-08-01 | -0.014 | 0.57 | 0.68 |
| δrel, h 6-10 | 2018-06-15 | +0.072 | 3.22 | 0.17 |
| δrel, h 6-10 | 2018-07-06 | +0.026 | 3.21 | 0.12 |
| δrel, h 6-10 | 2018-08-01 | -0.023 | 0.57 | 0.68 |
| δrel, h 6-10 | 2019-06-07 | -0.015 | -0.00 | -0.36 |

**A8. Reproduction.** Code: `code/tariff_retint/` (`ri_build.py` runs everything: `ri_gamma.py` → `ri_estimate.py` → `ri_slp.py` → `ri_results.py` → `ri_figures.py` → `ri_report.py`). Data and results: `data/tariff_retint/`. The earlier analyses' code, data and reports and the paper manuscript are unchanged.
