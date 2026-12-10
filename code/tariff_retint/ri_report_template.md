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

{{TABLE:events}}

*τ̄ and s̄ are equal-weight averages over the 14 currencies, in pp. γ (value) is the revenue ratio: the foreign tariff revenue affected divided by the U.S. revenue affected.*

### 2.3 Distribution and identifying variation

{{TABLE:dist}}

{{FIG:6|Retaliation intensity against tariff size (left) and the distribution of γ across U.S. events (right).}}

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

{{TABLE:diag}}

**Diagnostics.**
- The interaction regressors are not collinear with the tariff regressors: 90% (aggregate) and 82% (relative) of their variation is not explained by τ̄ or τ̃.
- γ is negatively rank-correlated with tariff size (Spearman −0.47): large tariff shocks were mostly not retaliated, while small China rounds were matched one-for-one.
- The identification problem is therefore one of few effective observations, not of collinearity.

**Proportionality across targets.** Proportionality can be checked only for the four multi-target events with retaliation. Retaliators matched their own τ_j with ratios of 0.9–1.6 (EU, Canada, UK in 2018), but most targets did not retaliate. Event-level γ therefore averages retaliators with non-retaliators. The theory assumes s_j = γτ_j for every j; in the data that holds only for single-target events, which are 28 of the 37.

{{TABLE:prop}}

## 3. Transmission without retaliation

All results in Sections 3–5 come from the main specification M3, estimated separately as:

- **aggregate:** the panel NEER regression, with VIX, the U.S.–euro-area 10-year spread and 4 own lags;
- **relative:** the panel regression with date and currency fixed effects and 4 own lags.

The tariff regressors are zero on days without a U.S. announcement, and foreign announcements do not enter as separate shocks. λ is the coefficient at γ = 0. The joint panel (currency FE) gives the joint covariance; its estimates agree closely (Table A3).

{{FIG:1|Average protection and relative treatment without retaliation, h = 0–60: original and financially adjusted outcomes.}}

{{TABLE:gamma0}}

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

{{FIG:2|Responses at γ ∈ {0, 0.5, 1} and at the observed China-round value γ = 3.2 (M3, unrestricted).}}

{{TABLE:lamg}}

{{TABLE:inter}}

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

{{TABLE:nested}}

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

{{FIG:3|Interaction coefficients: unrestricted estimates vs theory-implied values (from the estimated λ's) and the theory-restricted model M4.}}

**4.1 No retaliation (Section 3).**
- λrel > 0: confirmed.
- λavg > 0, λavg = λrel and λrel > λavg: not determined.

**4.2 Qualitative predictions.**

{{TABLE:t42}}

*Two-sided 90% intervals. "Precisely small": the 90% CI lies inside ±0.10, about λrel itself. "Imprecise": the CI is wider than ±0.10 on both sides.*

- **δavg < 0: not supported at any horizon** (one-sided p ≥ 0.42). The point estimate is negative only on impact (−0.08).
- **δrel small relative to δavg:**
  - On impact it is *precisely* small.
  - After impact |δrel|/|δavg| is about 0.01–0.1, but only because δavg is large in absolute value; δrel itself is imprecise, not precisely small.
- **Attenuation of the effective appreciation (λavg(γ) < λavg(0)): not supported.**
- **Relative differentiation positive under partial and matching retaliation: supported for γ = 0.5** (p ≤ 0.03 at h ≥ 1) **and weakly for γ = 1** (p ≤ 0.09 at most horizons).

**4.3 Exact restrictions.**

{{TABLE:t43}}

*Joint jackknife Wald test of both restrictions, F(2, 48), M3 joint panel. The "theory" columns are the δ's implied by the estimated λ's. N−1 = 7, 4 and 30 change only the theory mapping; the panel still has 14 currencies.*

**Results.**
- The restrictions are rejected at h 6–10 and 11–20 for every N−1 ≥ 7 and for the financially adjusted outcome. At h 1–5 and 21–40 they are rejected at 10% for N−1 = 14 and 30.
- The rejection comes from δavg: the theory requires a large negative δavg, about −14 × λrel ≈ −1.5. The estimate is positive.
- δrel matches the theory in sign and size at h 6–10. This is unremarkable: the theory value is tiny and the estimate is imprecise.

**Sensitivity to N.** The predicted δavg scales almost linearly with N−1. A smaller effective number of partners (N−1 = 4, i.e. retaliation concentrated in a few partners, which is closer to the data) brings the prediction to about −0.3 to −0.6, and the restrictions are then rejected at 5% only at h 11–20 (h 6–10: p = 0.055).

**Fit of the restricted model.**

{{TABLE:m4}}

{{TABLE:fit}}

*CV: leave-one-event-out squared prediction error of the joint panel (49 events; each event's observations removed and predicted), relative to M3. Values below 1 favour the alternative model.*

- **Prediction error:** the restricted model's leave-one-event-out error is within ±1% of M3's at every horizon range. Its in-sample RSS is 0.03–0.08% higher.
- **λavg:** it changes little.
- **λrel:** it changes sign, to −0.01 to −0.05, because a positive λrel would imply a strongly negative δavg, which the data reject.
- **Model choice:** by prediction error the restrictions cost nothing, but neither do the unrestricted interactions gain anything over M1, which drops them altogether.
- **Reading:** the dependence on γ is essentially unidentified. Different restrictions on it are statistically indistinguishable in predictive terms, but the restriction feeds back into λrel.

**Implied single-partner responses.**

{{FIG:4|λ(γ) against γ at fixed horizon ranges: unrestricted M3 and the theory-restricted model M4.}}

{{FIG:5|Implied responses to a 10pp tariff on one of 14 partners under no, partial and matching retaliation.}}

{{TABLE:implied}}

*a = target, b = bystander, n = effective (equal-weight) USD; each × 10, in %. Event-jackknife s.e.; 90% intervals in Figure 5.*

**Empirical results (M1 and M3).**
- *Target:* a 10pp tariff on one partner raises the dollar against that partner by 0.8–1.1% within two weeks and by about 1.25–1.6% after three to twelve weeks. This is significant at 5% through h 11–20, and at 10% at h 41–60 in M3 (5% in M1).
- *Bystanders:* the dollar does not move against them (b ≈ 0).
- *Effective dollar:* the effective dollar response is about 0.1%, which is what τ̄ = 10/14 implies when λavg ≈ 0.1.
- *Retaliation:* at γ = 1 the target response is larger, not smaller. This is the positive δavg again, with no independent support.

**Imposed by the theory (M4).** M4's target response is exactly zero at γ = 1 by construction. At γ = 0 it is near zero because the restricted λrel is near zero. Both are properties of the restriction, not findings.

## 6. Robustness and identification limitations

{{FIG:8|M3 interaction coefficients across matching conventions, samples, weights and outcomes.}}

{{TABLE:rob}}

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

{{FIG:7|Smooth local projections: penalty sensitivity for the interaction coefficients.}}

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

{{TABLE:paths}}

**A2. Single-partner experiment across weightings (10pp tariff on China; w = China's weight).**

{{TABLE:weights}}

**A3. Joint-panel and separate estimates.** The joint-panel estimates (the "M3 (joint)" columns of the restricted-model table in Section 5) differ from the separate regressions by at most 0.02 (λavg), 0.007 (λrel) and 0.06 (δavg) at every horizon range.

**A4. Standard errors by method (M3): event jackknife / month-block jackknife / Driscoll–Kraay.**

{{TABLE:infer}}

**A5. Smooth LP: effective degrees of freedom and comparison with the LP (original outcome).**

{{TABLE:slp}}

{{TABLE:slpsum}}

**A5b. Additive decomposition of M3: original = financially adjusted + financial component.**

{{TABLE:decomp}}

**A6. Sup-t tests of whole paths (h = 0–60, 90%, jackknife covariance).**

{{TABLE:supt}}

**A7. Most influential events (M3).**

{{TABLE:infl}}

**A8. Reproduction.** Code: `code/tariff_retint/` (`ri_build.py` runs everything: `ri_gamma.py` → `ri_estimate.py` → `ri_slp.py` → `ri_results.py` → `ri_figures.py` → `ri_report.py`). Data and results: `data/tariff_retint/`. The earlier analyses' code, data and reports and the paper manuscript are unchanged.
