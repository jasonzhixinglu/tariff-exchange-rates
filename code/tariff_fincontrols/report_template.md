# Financial controls and tariff transmission, 2018–20

## 1. Executive summary

This report follows up the two earlier tariff-shock reports. It covers only the 2018–20 episode and asks why average protection (λavg) and retaliation (κavg, κrel) are estimated so noisily. Four explanations are possible:
- the trade-transmission mechanism itself produces a weak average effect;
- financial-market variation unrelated to tariffs hides it;
- tariffs work partly through financial markets (endogenous financial transmission);
- 49 events provide too little identifying variation.

The tariff shocks, the equal weights over 14 currencies, the retaliation dating and the event jackknife (49 events, t(48)) are exactly as before. The previous estimates are reproduced to 4e-16 before anything is changed.

**What financial controls do not change**

- **Precision of average protection does not improve.** Contemporaneous VIX and equity controls raise the R² of the NEER regression from 0.06 to about 0.4. Yet the event-jackknife standard error of λavg is unchanged under every specification (about 0.21 per horizon). Confidence intervals are between 2% narrower and 10% wider than in the baseline.
  - The uncertainty comes from how differently the dollar reacted across a handful of large events, not from ordinary day-to-day financial noise. The controls absorb the noise, not the event-to-event heterogeneity.
- **Relative treatment is unchanged.** λrel averages 0.082–0.089 per pp over h = 0–10 in every specification (p ≤ 0.02). A 10pp tariff on one partner raises the dollar against that partner by about 1.1% after a week.
- **Retaliation is not explained by financial markets.** Quantitative retaliation is still followed by dollar appreciation, κavg ≈ +0.75 to +1.0 per pp. The controls make it larger and more precise: with VIX and equity controls the effective-dollar response to 10pp retaliation is about +0.8% at h = 5–10 (p < 0.05). The symmetric retaliation restrictions are rejected in every specification.
- **No credible bystander depreciation.** The dollar's response against untariffed partners is about zero in every specification. One-sided tests of depreciation have p ≥ 0.37 at h = 5–10.
- **The binary dampening result survives.** U.S. tariff events that were later retaliated show a lower impact effect on the effective dollar (δavg(0) ≈ −0.4 to −0.55). One-sided p is 0.01–0.06 depending on specification.

**What financial controls do change**

- **The point estimates and shape of average protection.** In the baseline, λavg dies away after day 1. Removing the dollar movement that normally accompanies the observed yield, VIX and equity moves gives a flat path instead: about 0.13 on impact and about 0.22 on average over h = 5–10 (specification D, against 0.06 in the baseline).
  - This happens because U.S. tariffs were followed by significantly lower U.S. yields: about −5.5bp for the 2-year per pp of τ̄ over h = 0–10, p < 0.01. In normal times that would weaken the dollar.
  - The adjusted path is **not statistically different** from the original, from a dissipating path, or from zero. Persistence is a possibility the data cannot rule out, not a finding.
- **What is being estimated.** The tariff-induced yield decline is plausibly a transmission channel: markets expected easier U.S. monetary policy. Specifications C and D therefore estimate the dollar response *holding that channel fixed*. That is a conditional association, not a total causal effect or a "pure trade" effect.

**Implications for the theory**

- The 2018–20 data firmly support **positive and gradually building relative treatment**.
- They do **not** identify average protection precisely. The effective-dollar response cannot be distinguished from zero, from a short-lived effect, or from an effect equal to relative treatment (the own-bilateral-exposure model).
- They are **inconsistent with the symmetric quantitative retaliation restrictions** under every financial adjustment considered.
- The noisy λavg reflects limited identifying variation more than omitted financial factors. There is no evidence that financial adjustment rescues the multilateral predictions.

{{TABLE:summary}}

*Table 1. Main coefficients across specifications (per pp; jackknife s.e. in parentheses; \*/\*\*/\*\*\* two-sided 10/5/1%). Means over horizons are of the coefficient path. Columns: λavg h0, λavg mean h0–10 and h5–10 come from the NEER regression; λrel and κrel from the date fixed-effects regression; κavg from the NEER regression. D adds the bootstrap variance of the estimated financial loadings.*

## 2. Existing specification and financial data

### 2.1 What the current local projections contain

The implementation (`code/tariff_panel/lp_panel.fit`, called by `code/tariff_followup/fu_common.py`) was inspected directly. The original report's description is accurate and the follow-up kept all of it. With e = 100 log(foreign currency per USD), H.10 noon New York rates, and h = 0, …, 10:

- **Aggregate (NEER):** ē*t+h* − ē*t−1* = a + λavg,h τ̄*t* + κavg,h s̄*t* + Σ*k=1..4* ρ*k* Δē*t−k* + φ VIX*t−1* + ψ (y¹⁰US − y¹⁰EA)*t−1* + u.
- **Relative (date fixed effects):** e*j,t+h* − e*j,t−1* = a*j* + μ*t* + λrel,h τ̃*jt* + κrel,h s̃*jt* + Σ*k* ρ*k* Δe*j,t−k* + u. The date effect absorbs everything common to all currencies, including τ̄, s̄, VIX and the spread.
- **Joint (currency fixed effects):** e*j,t+h* − e*j,t−1* on τ̄, τ̃, s̄, s̃ with own lags, VIX*t−1* and the spread*t−1*. The joint and separate estimates are nearly identical; the separate ones are reported.
- **Binary:** τ̄, R·τ̄ and R in the aggregate regression; τ̃ and R·τ̃ in the relative regression.

Controls:
- **Own lags:** four lags of noon-to-noon changes, with pooled slopes.
- **VIX:** the Cboe close of day t−1, in levels.
- **10-year spread:** FRED DGS10 minus the ECB AAA 10-year yield, end of day t−1, in levels.
- **Timing:** all of these close before the calendar day of the announcement.

Sample and events:
- **Sample:** all {{N_USED}} business days of 2018–20, with two unresolved U.S. event days dropped. Tariff shocks are zero on non-event days.
- **Horizons:** the sample is identical at every horizon, because the exchange rates extend into 2021.
- **Later announcements:** not treated in any way. An LP coefficient is therefore the *total* response, including any later tariff or retaliation news that follows systematically.
- **Jackknife events:** {{N_EVENTS_JACKKNIFE}} = {{N_US_EVENT_DAYS}} U.S. event days plus the days with foreign retaliation ({{N_FOREIGN_RETALIATION_DAYS}} days, some shared).
- **Weights:** WLS with equal weights, so date-fixed-effect demeaning matches the τ̄/τ̃ decomposition.

Appendix A1 has the control table and the reproduction check.

### 2.2 Financial variables added

- **Yields:** daily 2y and 10y government yields for the U.S. and for the partners with a keyless official daily source:
  - EUR: ECB AAA curve;
  - GBP: Bank of England curve;
  - CAD: Bank of Canada benchmarks;
  - JPY: Ministry of Finance;
  - CHF: SNB;
  - AUD: RBA;
  - CNY: ChinaBond. The 2y point comes through the eastmoney API, which matches ChinaBond's 10y exactly on all 2,002 shared dates.
- **Risk and equities:** VIX and the S&P 500.
- **Uncovered partners:** MXN, KRW, TWD, INR, BRL, THB and MYR have no acceptable daily source; Appendix A2 explains why.
  - They stay in the panel. No yield is imputed and the currency composition is unchanged.
  - The average differential d̄ = y_US − mean of partner yields is taken over the 7 covered partners. They account for most of the tariff variation, including China.
  - The relative differential d̃ is zero for uncovered currencies, so its coefficient is identified from covered currencies only.
  - In D, uncovered currencies load on U.S. yields.
  - A common-sample check on the 7 covered currencies is in Appendix A6.
- **Gaps:** holiday gaps are carried forward as in the tariff panel (yields for at most 7 business days). The counts are in Appendix A2.
- **Timing caveat:** the FX fixing is at noon New York time. U.S. yields, VIX and the S&P 500 close 3.5–4.25 hours later; European yields close at or just before noon ET; Asian yields close 7.5–10.5 hours earlier. Contemporaneous controls are built from closes, so at h = 0 their window is shifted against the FX window. We address this in two ways:
  - C5t adds the one-day-lagged window.
  - D's comovement regression includes both same-day and previous-day financial changes, which roughly doubles its explanatory power (Appendix A3).

The specifications:
- **B (predetermined):** adds the t−1 level and change of the yield differentials, then the changes in VIX and the S&P 500. In the relative regression the global variables get currency-specific loadings. The tariff coefficients keep their interpretation as reduced-form responses conditional on pre-announcement conditions.
- **C (contemporaneous):** adds the cumulative change in the same variables over the response window, introduced in steps: C1 2y, C2 10y, C3 both, C4 VIX and S&P, C5 all. C6 adds currency-specific exposures to U.S. yields, VIX and equities.
- **D (financially adjusted):** subtracts the "normal" financial comovement.
  - Currency-specific loadings come from 2014–21 trading days outside every [g−1, g+10] tariff-event window.
  - The tariff regressions of A are rerun on the adjusted and the financial components separately; the two add up to the original exactly (difference below 1e-13).

## 3. Financial-market responses to tariff announcements

The controls are only interpretable once we know whether the financial variables respond to the tariff shocks. Figure 2 and Table 2 estimate the aggregate LP with each financial variable as the outcome.

{{FIG:2|Responses of U.S. yields, average U.S.–partner yield differentials, VIX and the S&P 500 to U.S. tariffs (τ̄) and foreign retaliation (s̄).}}

{{TABLE:finresp}}

*Table 2. Financial-market responses (closes, t−1 to t+h) per 1pp τ̄ or s̄; aggregate LP with the controls of A; jackknife significance stars.*

- **U.S. tariffs lowered U.S. yields, both absolutely and relative to partners.**
  - Per pp of τ̄, the U.S. 2-year fell about 3bp on the day and 7bp after a week; the 10-year fell by similar amounts.
  - The 2-year differential against the covered partners fell about 4bp on average over h = 0–10 (p < 0.05). Partner yields fell less than U.S. yields.
  - VIX and the S&P 500 show no systematic response to τ̄.
  - This is consistent with markets pricing a more accommodative Fed in response to the trade war, as in mid-2019. It is a channel *through which* tariffs can affect the dollar, opposite in sign to the trade channel.
- **Foreign retaliation shows no significant financial response beyond impact.** Point estimates turn risk-on after a few days: equities up about 1.6% and VIX down about 1.6 points per pp of s̄. In normal times such moves weaken the dollar, so they cannot explain the dollar *appreciation* that followed retaliation.
- **No relative yield response.** Within the covered sub-panel, relative yield differentials do not respond to relative tariffs or retaliation (Appendix A4). Yield controls therefore have no channel through which to change λrel.
- **Binary specification (Appendix A4):** the yield decline is concentrated on unretaliated events. Events later retaliated show a larger VIX rise and equity fall on impact, though not significantly.

**Implication.** The tariff-induced yield decline is part of the transmission mechanism, not unrelated noise. Controlling for contemporaneous yields (C1–C3, C5, C6) or adjusting for normal yield comovement (D) removes it. Those estimates answer a different question: how much did the dollar move beyond what the accompanying yield moves would normally imply. Equity and VIX controls (C4) are less exposed to this problem, since those variables do not respond to τ̄.

## 4. Tariff IRFs with and without financial adjustment

{{FIG:1|Tariff and retaliation IRFs: existing baseline (A), predetermined financial controls (B5), contemporaneous financial controls (C5) and the financially adjusted outcome (D).}}

{{FIG:3|Decomposition of the original IRFs (black) into the component explained by normal financial comovement and the financially adjusted component.}}

**Average protection.**
- **Predetermined controls (B1–B5) change essentially nothing.** Pre-announcement financial conditions are not what makes λavg noisy.
- **Contemporaneous controls and D raise later horizons.** Under C5, C6 and D the h = 5–10 coefficients rise from about 0.06 to 0.19–0.22, while impact stays at 0.12–0.14.
- **The financial component (Figure 3a) is negative.** About −0.16 on average over h = 5–10 (s.e. 0.09). U.S. tariffs coincided with yield and risk moves that normally depreciate the dollar, mostly the yield decline from Section 3. Netting it out yields a flat, persistent path.
- **Robust to the comovement model (Appendix A3).** The rise holds with a pre-sample-only estimation (2014–17), with narrower exclusion windows, and when spring 2020 is excluded. It is smaller with same-day changes only, which fit worse.
- **No gain in precision.** Interval widths for λavg are unchanged or wider (Table 3). The h = 5–10 average under D is +0.22 with s.e. 0.21 (one-sided p = 0.15). A sup-t test cannot reject a zero path (p = 0.40), and the difference from the baseline path is itself within sampling error.

**Relative treatment.**
- Unchanged across all specifications.
- Financial adjustment and heterogeneous exposures (C6, D) shrink its intervals by about 10%. That is the only real precision gain in the exercise.
- Relative yields do not respond to relative tariffs (Section 3), so the date fixed effects were already removing nearly all of the financial variation relevant to λrel. The financial component of λrel is zero (mean −0.001, s.e. 0.010).

**Retaliation.**
- **Financial movements do not explain the positive κavg.**
  - The financial component of κavg is *negative*: −0.19 on average, s.e. 0.21. Retaliation days were risk-on days with partner currencies strengthening, which would normally lower the dollar.
  - Removing it raises κavg to about 0.95 (p < 0.05). VIX and equity controls (C4) give κavg = 1.01 with a 22% narrower interval, and a whole-path sup-t test rejects κavg = 0 (p = 0.004).
  - The dollar *appreciated* after foreign retaliation, against the retaliator and against bystanders, and more clearly so once financial conditions are taken into account (Appendix A5).
- **κrel stays small and insignificant.**
- **Influence diagnostics are uneven across events.**
  - Adjustment halves the influence of the 15 June 2018 joint U.S.–China list update on κavg.
  - It removes the influence of China's 3 June 2019 tariff increase, which coincided with a 4.8% equity rally.
  - The largest single event, China's 4 April 2018 retaliation, which lowers κavg, is unaffected.

{{TABLE:precision}}

*Table 3. Precision diagnostics, averaged over h = 0–10. "CI width vs A" is the ratio of 90% interval widths to the baseline. The NEER R² is the within R² of the aggregate LP. D's R² refers to the adjusted outcome.*

**Out-of-sample content of the financial adjustment.** The comovement regressions explain:
- 18% of daily NEER changes on training days;
- 29% of NEER changes on 2018–20 non-event days when trained on 2014–17 only;
- about 12% on average in leave-one-year-out tests.

They explain almost none of the *relative* (cross-currency) movements, with an out-of-sample R² of about zero. On the 49 event days themselves the NEER R² is negative (−0.14), so the dollar did not move with financial markets in the usual way on tariff days. Details are in Appendix A3. The adjustment therefore has real content for the common dollar and little for the cross-section, consistent with λrel being unaffected.

## 5. Sources of IRF noise

### 5.1 Subsequent tariff announcements

{{FIG:6|Later announcements inside the response window: frequency, and the systematic response of later shocks to today's shock.}}

**Later events are frequent and large.**
- 47% of events are followed by another tariff or retaliation event within 5 business days, and 71% within 10 (Appendix A7).
- The later U.S. shocks within 10 days are on average about as large (Σ|τ̄| = 0.21pp) as the event's own (|τ̄| = 0.24pp).
- They are not systematically predictable from today's shock: future τ̄ after 1pp of τ̄ is +0.11pp at h = 10 (p = 0.13), and future retaliation is insignificant.

**Holding later shocks fixed changes little (Table 4).**
- The LP holding later shocks fixed (S) gives the same picture: λavg is +0.01 at h = 5–10 instead of +0.06, and κavg and λrel are unchanged.
- The joint distributed-lag model (DL) estimates the effect of each shock holding all others fixed. It has similar point estimates but triples the standard errors of λavg and κavg, because it uses only within-window timing variation.
- Only 14 events are isolated (no other event in the 3 days before or 10 days after). Their λavg path is erratic and turns negative at longer horizons (s.e. 0.5–0.6). Many are de-escalations (the December 2018 truce, the 2019 delays, the Phase One deal) or implementations of tariffs announced earlier, so they are not a cleaner sample of comparable shocks.

**Conclusion.** The apparent disappearance of the average-protection effect in the baseline is not produced by later announcements cancelling it. The total response and the response holding later policy fixed are statistically indistinguishable. The latter is not a better causal object anyway, because later announcements partly respond to the earlier ones.

{{TABLE:dynspecs}}

*Table 4. Average-protection dynamics under alternative treatments of later shocks and under smoothing. Dissipation = λavg(0) − mean λavg(5–10).*

### 5.2 Smooth local projections

{{FIG:4|Unrestricted and smooth LP estimates for the original and the financially adjusted outcome.}}

**Method.**
- Smooth LPs restrict each coefficient path to cubic B-splines with a knot at every horizon. With no penalty they reproduce the unrestricted LP exactly (difference 9e-15).
- The penalty is on third differences, which shrinks towards a quadratic in h and so still allows humps or reversals. There is no sign, monotonicity or persistence restriction.
- The penalty is chosen by leave-one-event-out cross-validation over a grid that reaches the polynomial limit (Appendix A8).

**Results.**
- Cross-validation favours substantial smoothing for the aggregate regression; for the adjusted outcome it picks the polynomial limit.
- **Original λavg:** smoothing gives a U-shape, about 0.17 at h = 0, a trough near 0.02 at h = 5, and back to 0.17 at h = 10. Its h0 estimate looks precise (s.e. 0.06), but that precision is borrowed from neighbouring horizons and depends on the quadratic shape.
- **Adjusted λavg:** a nearly linear, gently rising path from 0.12 to 0.28.
- **Averages over horizons are unchanged and so is their precision.** Smoothing reduces the noise *between* adjacent horizons, which is what makes the unrestricted paths look jagged. It does not reduce the uncertainty about the *level* of λavg.
- **Penalty order matters for shape.** With second differences (shrinkage towards a straight line) the original path is flat at about 0.08.
- **Caveat:** smoothing lowers variance at the cost of possible bias, and the intervals hold the penalty fixed.

### 5.3 Influential events and residual variance

**A few events drive λavg at h = 5–10 (Appendix A9).**
- The 23 May 2018 auto-tariff threat (τ̄ = 2.0pp, the largest shock) and the 1 August 2018 and 1 August 2019 escalations against China raise it.
- The July and September 2018 China list announcements lower it.
- Two of the large positive-influence events came with sharp U.S. yield declines (−17bp and −27bp for the 2-year over five days). That is why D raises λavg.

**Financial adjustment changes the influence of individual events only marginally.** Event-level heterogeneity in the dollar response remains the dominant source of uncertainty.

**Residual variance and coefficient precision move independently.** Contemporaneous controls cut the residual standard deviation of the NEER regression by about 20% (0.75 to 0.59) but leave the jackknife s.e. of λavg unchanged (Table 3). The regression gets better at explaining ordinary days without learning anything more about how the dollar responds to a tariff. Driscoll–Kraay standard errors, which rely on residual variance, are about 25% smaller than the jackknife ones and give the same ranking of specifications.

## 6. Implications for the paper

{{FIG:5|Implied responses to a 10pp tariff on one partner (no retaliation): dollar against the target, against each untariffed bystander, and in effective terms.}}

{{TABLE:tests}}

*Table 5. Hypothesis tests (p-values). One-sided where the hypothesis is directional (">0", "<0", "λrel>λavg"). "mean" uses the average over h = 0–10, "h5-10" over h = 5–10. "sup-t" tests the whole path, h = 0–10, against simultaneous critical values. Restrictions = the two symmetric quantitative-retaliation restrictions (jackknife Wald, F(2, 48)).*

Answers to the six questions:

1. **Does average protection genuinely dissipate?** The data cannot tell.
   - λavg is significantly positive only at h = 1 in the baseline (0.17, p = 0.04).
   - The dissipation contrast λavg(0) − λavg(5–10) is +0.08 (s.e. 0.15) in the baseline and −0.09 (s.e. 0.16) after adjustment. Neither is significant.
   - Standard errors double after h = 2. The baseline "dissipation" is a statement about point estimates at horizons where the effect is not identified, not evidence that it disappears.
2. **Does financial adjustment reveal a more persistent effect?** It reveals a more persistent *point estimate* (0.22 at h = 5–10, flat after impact), because tariffs lowered U.S. yields, which normally weakens the dollar.
   - It is not statistically significant: one-sided p = 0.15, sup-t p = 0.40.
   - It is a conditional object. It holds fixed a yield response that is plausibly part of the transmission of tariffs.
   - It should be described as "consistent with a persistent average effect once the monetary-policy response is netted out", not as evidence of persistence.
3. **Does accounting for financial markets explain the positive retaliation coefficient?** No.
   - Retaliation days were risk-on days, and the normal financial comovement implies a *weaker* dollar.
   - Every adjustment raises κavg (to about 0.95–1.0) and sharpens it. The symmetric restrictions are rejected throughout (p ≤ 0.02 for the mean over h = 0–10, p ≤ 0.03 at h0).
   - The positive κavg reflects few, heterogeneous retaliation events: 20 days, dominated by China in 2018–19. Endogenous retaliation timing may also contribute. It is not an artefact of omitted financial factors.
4. **Is relative treatment unchanged by financial adjustment?** Yes. λrel moves by less than 0.01 and its precision improves by at most 10%.
5. **Stronger evidence against the own-bilateral-exposure model (λavg = λrel)?** No.
   - Equality is not rejected in any specification: p ≥ 0.6 for the mean, sup-t p ≥ 0.45.
   - Neither is dominance of relative treatment (λrel > λavg, p ≥ 0.37).
   - After adjustment the point estimates of λavg actually exceed λrel at h = 5–10.
   - The data cannot discriminate between the own-exposure model and the multilateral model on this dimension.
6. **Credible evidence of bystander depreciation?** No. The implied response against untariffed partners to a 10pp tariff is −0.03% (90% CI −0.28 to +0.23) in the baseline and +0.08% (−0.19 to +0.36) after adjustment at h = 5–10. The one-sided p ≥ 0.37 and the sup-t test of the whole path p ≥ 0.45. The intervals rule out bystander moves larger than about ±0.3% per 10pp; they do not establish that the effect is zero.

**Pointwise versus whole-path evidence.**
- Whole-path tests based on the full 11-dimensional jackknife covariance (Wald) reject λavg = 0 in every specification. The sup-t tests do not (p = 0.10–0.68).
- With 49 replicates the jackknife covariance of 11 highly correlated coefficients is close to singular, and the Wald statistic loads on that near-singularity (Appendix A10). We rely on the sup-t tests and on averages over horizons.
- For λrel both tests reject, so the relative-treatment path is supported pointwise, on average and as a whole.

**How the evidence differs from the previous report.**
- The previous report's conclusions hold, and are strengthened in two places.
  - The relative-treatment result is now shown to be insensitive to financial conditions.
  - The rejection of the retaliation restrictions is now shown not to be driven by financial-market co-movement.
- One nuance is new. The previous reading of average protection as "front-loaded then gone" should be dropped. The 2018–20 data are equally consistent with a persistent average effect of the same size as relative treatment, once the yield response to tariffs is netted out.

**Suggested treatment in the paper.**
- Present positive, gradually building relative treatment as the robust empirical result.
- Report average protection as imprecisely estimated at all horizons beyond impact, adding that its point estimates depend on whether the monetary-policy response to tariffs is netted out.
- Do not claim support for bystander depreciation or for the symmetric quantitative-retaliation restrictions.
- Keep the binary dampening result (lower impact effect when retaliation follows), labelled as a reduced-form association.
- Do not present financially adjusted or smoothed estimates as structural trade effects.

<div class="pb"></div>

## Appendix

### A1. Current specification: controls and reproduction

{{TABLE:controls}}

{{TABLE:reproduction}}

*Reproduction: every coefficient and every delete-one-event replicate of the previous report's estimates for 2018–20, recomputed with the same code path.*

### A2. Financial data: coverage and timing

{{TABLE:coverage}}

*Observations in 2017-06 to 2021-03 on the business-day calendar. "Carried forward" are holiday gaps filled with the last close (at most 3 business days for VIX and equities, 7 for yields). No series is otherwise interpolated.*

{{TABLE:timing}}

Partners with no acceptable keyless daily 2y and 10y source:
- **TWD:** the TPEx 2y benchmark comes from an earlier day's trade on 786 of 940 days.
- **MYR:** no 2y benchmark; the BNM benchmark yields are traded-only with gaps.
- **BRL:** individual Tesouro Direto bonds only, no constant maturity.
- **MXN:** Banxico secondary-market data require a token.
- **KRW:** BOK ECOS requires a key; KOFIA and KRX were unreachable or need a login.
- **INR:** CCIL requires sign-in; FBIL uses reCAPTCHA.
- **THB:** ThaiBMA serves a bot challenge; BOT requires a key.

No daily 2-year OIS history for these partners is available without a subscription, so government yields are used throughout. A further 0.12 log-point difference between Yahoo and FRED S&P 500 closes on the overlap is immaterial.

### A3. Financially adjusted responses (specification D): fit, loadings and robustness

{{TABLE:dfit}}

*R² of the fitted financial component for daily changes. The event-day row is a diagnostic only; event days were never used to estimate or select the loadings.*

{{TABLE:dvariants}}

{{TABLE:loadings}}

*Loadings (bootstrap s.e.) of daily bilateral changes on the daily change of the 2y and 10y differential (U.S. yields only for uncovered currencies), VIX and the S&P 500, same day (l0) and previous day (l1). Positive x2/x10 loadings: a higher U.S. yield relative to the partner strengthens the dollar.*

### A4. Financial responses: binary specification and relative yields

{{TABLE:finresp_binary}}

{{TABLE:relyields}}

*Relative yield responses: date fixed-effects LP on the 7 yield-covered currencies (τ̃ and s̃ relative to their average), in bp per pp.*

### A5. Implied responses

{{TABLE:implied}}

*Per 10pp tariff on one of 14 equally weighted partners (no retaliation), %.*

{{TABLE:retal_implied}}

*Per 10pp retaliation by one partner, using the estimated κavg and κrel, %.*

### A6. Sequential controls, binary retaliation and common sample

{{TABLE:sequential}}

{{TABLE:binary}}

{{TABLE:cov}}

*Common-sample check: the panel restricted to the yield-covered currencies (this changes N − 1 and the τ̄/τ̃ decomposition, so the economic object is different).*

### A7. Subsequent announcements

{{TABLE:subsequent}}

### A8. Smooth LP: cross-validation

{{TABLE:slpcv}}

*"CV loss: unrestricted LP − chosen" is the reduction in leave-one-event-out squared prediction error relative to no smoothing (scale: % squared). The relative-treatment regression gains little from smoothing.*

### A9. Influential events

{{TABLE:influence}}

*Influence = full-sample statistic minus the statistic without the event. The financial moves are the cumulative changes from the close of t−1 to t+5.*

### A10. Whole-path tests: Wald versus sup-t

{{TABLE:pathwald}}

*Wald: jackknife covariance of the 11 (or 22) coefficients with the Hotelling small-sample correction, F(q, G−q). Sup-t: the maximum absolute t-ratio over h = 0–10 against simulated simultaneous critical values from the jackknife correlation matrix (Montiel Olea and Plagborg-Møller, 2019). The two disagree mainly where the covariance matrix is ill-conditioned; we rely on sup-t.*

### A11. Precision by horizon

{{TABLE:sehorizon}}

*Jackknife standard errors by horizon (D including loading uncertainty).*

### A12. Reproducibility

All code is in `code/tariff_fincontrols/`. Run `python build.py --fetch` to download the data and rerun everything (about 25 minutes). Data, results and figures are in `data/tariff_fincontrols/`; see the README there for the pipeline, sources (with SHA-256 hashes in `raw/manifest.csv`) and conventions. The previous analyses and the paper manuscript were not modified.
