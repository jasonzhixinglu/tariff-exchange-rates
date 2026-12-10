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

| specification | λavg h0 | λavg mean h0-10 | λavg mean h5-10 | λrel mean h0-10 | κavg mean h0-10 | κrel mean h0-10 |
|---|---|---|---|---|---|---|
| A existing baseline | +0.14 (0.11) | +0.08 (0.17) | +0.06 (0.20) | +0.084\*\* (0.035) | +0.75 (0.47) | +0.029 (0.041) |
| B5 predetermined: yields, VIX, equities | +0.12 (0.09) | +0.05 (0.18) | +0.03 (0.20) | +0.086\*\* (0.035) | +0.81\* (0.47) | +0.026 (0.042) |
| C3 contemporaneous yields | +0.14 (0.11) | +0.07 (0.18) | +0.05 (0.20) | +0.085\*\* (0.034) | +0.75 (0.49) | +0.030 (0.055) |
| C4 contemporaneous VIX, equities | +0.11 (0.15) | +0.06 (0.18) | +0.09 (0.19) | +0.088\*\* (0.035) | +1.01\*\*\* (0.30) | +0.025 (0.046) |
| C5 contemporaneous all | +0.12 (0.15) | +0.15 (0.19) | +0.19 (0.21) | +0.089\*\* (0.035) | +0.95\*\* (0.37) | +0.025 (0.058) |
| C6 C5 + heterogeneous exposures | +0.12 (0.15) | +0.16 (0.19) | +0.21 (0.20) | +0.082\*\*\* (0.030) | +0.96\*\* (0.39) | +0.020 (0.055) |
| D financially adjusted | +0.13 (0.14) | +0.19 (0.19) | +0.22 (0.21) | +0.085\*\*\* (0.031) | +0.95\*\* (0.39) | +0.026 (0.043) |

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
- **Sample:** all 782 business days of 2018–20, with two unresolved U.S. event days dropped. Tariff shocks are zero on non-event days.
- **Horizons:** the sample is identical at every horizon, because the exchange rates extend into 2021.
- **Later announcements:** not treated in any way. An LP coefficient is therefore the *total* response, including any later tariff or retaliation news that follows systematically.
- **Jackknife events:** 49 = 37 U.S. event days plus the days with foreign retaliation (20 days, some shared).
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

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_fincontrols/figures/fig2_finresp.png"><figcaption><b>Figure 2.</b> Responses of U.S. yields, average U.S.–partner yield differentials, VIX and the S&P 500 to U.S. tariffs (τ̄) and foreign retaliation (s̄).</figcaption></figure>

| variable | per 1pp τ̄ h0 | per 1pp τ̄ h5 | per 1pp τ̄ mean h0-10 | per 1pp s̄ h0 | per 1pp s̄ h5 | per 1pp s̄ mean h0-10 |
|---|---|---|---|---|---|---|
| U.S. 2y yield (bp) | -3.2\*\* | -7.0\*\*\* | -5.5\*\*\* | -6.9\* | +2.2 | +2.3 |
| U.S. 10y yield (bp) | -2.2 | -7.9\*\* | -5.7\*\* | -4.7 | +0.1 | +0.9 |
| 2y differential, U.S. − partner avg. (bp) | -2.6\*\* | -4.3\*\* | -4.1\*\* | -5.2 | +2.2 | +2.5 |
| 10y differential (bp) | -1.3 | -2.9\*\* | -2.5 | -3.1 | +0.3 | +1.0 |
| VIX (points) | +0.6 | -0.1 | -0.2 | -0.5 | -1.1 | -1.6 |
| S&P 500 (%) | -0.5 | -0.1 | -0.1 | +0.2 | +1.8 | +1.6 |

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

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_fincontrols/figures/fig1_irfs.png"><figcaption><b>Figure 1.</b> Tariff and retaliation IRFs: existing baseline (A), predetermined financial controls (B5), contemporaneous financial controls (C5) and the financially adjusted outcome (D).</figcaption></figure>

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_fincontrols/figures/fig3_decomp.png"><figcaption><b>Figure 3.</b> Decomposition of the original IRFs (black) into the component explained by normal financial comovement and the financially adjusted component.</figcaption></figure>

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

| specification | resid. s.d. NEER, mean h | R² NEER, mean h | jk s.e. λavg, mean h | DK s.e. λavg, mean h | CI width λavg vs A | CI width κavg vs A | jk s.e. λrel, mean h | CI width λrel vs A |
|---|---|---|---|---|---|---|---|---|
| A | 0.750 | 0.06 | 0.212 | 0.157 | 1.00 | 1.00 | 0.038 | 1.00 |
| B5 | 0.743 | 0.08 | 0.215 | 0.157 | 1.00 | 1.01 | 0.038 | 0.98 |
| C3 | 0.741 | 0.08 | 0.207 | 0.152 | 0.98 | 1.04 | 0.037 | 0.98 |
| C4 | 0.609 | 0.36 | 0.205 | 0.153 | 1.02 | 0.78 | 0.038 | 1.00 |
| C5 | 0.590 | 0.39 | 0.212 | 0.157 | 1.05 | 0.87 | 0.038 | 0.99 |
| C6 | 0.586 | 0.40 | 0.211 | 0.161 | 1.04 | 0.91 | 0.033 | 0.88 |
| D | 0.603 | 0.06 | 0.222 | 0.166 | 1.10 | 0.90 | 0.034 | 0.89 |

*Table 3. Precision diagnostics, averaged over h = 0–10. "CI width vs A" is the ratio of 90% interval widths to the baseline. The NEER R² is the within R² of the aggregate LP. D's R² refers to the adjusted outcome.*

**Out-of-sample content of the financial adjustment.** The comovement regressions explain:
- 18% of daily NEER changes on training days;
- 29% of NEER changes on 2018–20 non-event days when trained on 2014–17 only;
- about 12% on average in leave-one-year-out tests.

They explain almost none of the *relative* (cross-currency) movements, with an out-of-sample R² of about zero. On the 49 event days themselves the NEER R² is negative (−0.14), so the dollar did not move with financial markets in the usual way on tariff days. Details are in Appendix A3. The adjustment therefore has real content for the common dollar and little for the cross-section, consistent with λrel being unaffected.

## 5. Sources of IRF noise

### 5.1 Subsequent tariff announcements

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_fincontrols/figures/fig6_subsequent.png"><figcaption><b>Figure 6.</b> Later announcements inside the response window: frequency, and the systematic response of later shocks to today's shock.</figcaption></figure>

**Later events are frequent and large.**
- 47% of events are followed by another tariff or retaliation event within 5 business days, and 71% within 10 (Appendix A7).
- The later U.S. shocks within 10 days are on average about as large (Σ|τ̄| = 0.21pp) as the event's own (|τ̄| = 0.24pp).
- They are not systematically predictable from today's shock: future τ̄ after 1pp of τ̄ is +0.11pp at h = 10 (p = 0.13), and future retaliation is insignificant.

**Holding later shocks fixed changes little (Table 4).**
- The LP holding later shocks fixed (S) gives the same picture: λavg is +0.01 at h = 5–10 instead of +0.06, and κavg and λrel are unchanged.
- The joint distributed-lag model (DL) estimates the effect of each shock holding all others fixed. It has similar point estimates but triples the standard errors of λavg and κavg, because it uses only within-window timing variation.
- Only 14 events are isolated (no other event in the 3 days before or 10 days after). Their λavg path is erratic and turns negative at longer horizons (s.e. 0.5–0.6). Many are de-escalations (the December 2018 truce, the 2019 delays, the Phase One deal) or implementations of tariffs announced earlier, so they are not a cleaner sample of comparable shocks.

**Conclusion.** The apparent disappearance of the average-protection effect in the baseline is not produced by later announcements cancelling it. The total response and the response holding later policy fixed are statistically indistinguishable. The latter is not a better causal object anyway, because later announcements partly respond to the earlier ones.

| specification | λavg h0 | λavg mean h0-10 | λavg mean h5-10 | dissipation λavg(0)−λavg(5-10) | κavg mean h0-10 | λrel mean h0-10 |
|---|---|---|---|---|---|---|
| A: LP, total response | +0.14 (0.11) | +0.08 (0.17) | +0.06 (0.20) | +0.08 (0.15) | +0.75 (0.47) | +0.084\*\* (0.035) |
| S: LP holding later shocks fixed | +0.14 (0.11) | +0.04 (0.20) | +0.01 (0.23) | +0.13 (0.16) | +0.78\* (0.46) | +0.081\*\* (0.035) |
| DL: joint distributed lag | +0.17 (0.15) | -0.02 (0.50) | -0.09 (0.65) | +0.25 (0.53) | +1.08 (0.92) | +0.081 (0.053) |
| ISO: isolated events only (14) | +0.17 (0.24) | -0.35 (0.49) | -0.63 (0.64) | +0.80 (0.58) | +1.68\* (0.93) | +0.137 (0.105) |
| D: adjusted, LP | +0.13 (0.14) | +0.19 (0.19) | +0.22 (0.21) | -0.09 (0.16) | +0.95\*\* (0.39) | +0.085\*\*\* (0.031) |
| DS: adjusted, holding later shocks | +0.13 (0.14) | +0.15 (0.23) | +0.16 (0.25) | -0.03 (0.16) | +0.97\*\* (0.39) | +0.080\*\*\* (0.030) |
| DDL: adjusted, distributed lag | +0.16 (0.19) | +0.09 (0.53) | +0.06 (0.67) | +0.09 (0.51) | +1.35 (0.99) | +0.085\* (0.050) |
| smooth LP, original | +0.17\*\*\* (0.06) | +0.08 (0.17) | +0.07 (0.20) | +0.10 (0.17) | +0.75 (0.46) | +0.084\*\* (0.035) |
| smooth LP, adjusted | +0.12 (0.10) | +0.19 (0.19) | +0.23 (0.21) | -0.10 (0.16) | +0.95\*\* (0.39) | +0.085\*\*\* (0.031) |
| smooth LP, original, r = 2 | +0.09 (0.18) | +0.08 (0.17) | +0.08 (0.19) | +0.01 (0.17) | +0.75 (0.46) | +0.084\*\* (0.035) |
| smooth LP, adjusted, r = 2 | +0.12 (0.20) | +0.19 (0.19) | +0.23 (0.21) | -0.11 (0.18) | +0.95\*\* (0.39) | +0.085\*\*\* (0.031) |

*Table 4. Average-protection dynamics under alternative treatments of later shocks and under smoothing. Dissipation = λavg(0) − mean λavg(5–10).*

### 5.2 Smooth local projections

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_fincontrols/figures/fig4_slp.png"><figcaption><b>Figure 4.</b> Unrestricted and smooth LP estimates for the original and the financially adjusted outcome.</figcaption></figure>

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

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_fincontrols/figures/fig5_implied.png"><figcaption><b>Figure 5.</b> Implied responses to a 10pp tariff on one partner (no retaliation): dollar against the target, against each untariffed bystander, and in effective terms.</figcaption></figure>

| specification | λavg>0, h5-10 | λavg path=0, sup-t | λrel path=0, sup-t | κavg path=0, sup-t | λrel>0, h5-10 | λavg=λrel, mean | λavg=λrel path, sup-t | λrel>λavg, h5-10 | κavg<0, mean | δavg(0)<0 (binary) | restrictions, mean (2) | restrictions, h0 (2) | bystander path=0, sup-t | bystander<0, h5-10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 0.373 | 0.122 | 0.015 | 0.249 | 0.007 | 0.967 | 0.580 | 0.427 | 0.943 | 0.020 | 0.016 | 0.001 | 0.580 | 0.427 |
| B5 | 0.437 | 0.213 | 0.010 | 0.189 | 0.005 | 0.838 | 0.630 | 0.369 | 0.954 | 0.057 | 0.013 | 0.002 | 0.630 | 0.369 |
| C3 | 0.403 | 0.095 | 0.010 | 0.294 | 0.004 | 0.939 | 0.454 | 0.399 | 0.934 | 0.018 | 0.022 | 0.011 | 0.454 | 0.399 |
| C4 | 0.317 | 0.683 | 0.010 | 0.004 | 0.006 | 0.905 | 0.888 | 0.462 | 0.999 | 0.008 | <0.001 | 0.004 | 0.888 | 0.462 |
| C5 | 0.180 | 0.369 | 0.006 | 0.073 | 0.004 | 0.759 | 0.705 | 0.639 | 0.994 | 0.013 | 0.002 | 0.010 | 0.705 | 0.639 |
| C6 | 0.153 | 0.247 | 0.011 | 0.093 | 0.003 | 0.690 | 0.506 | 0.690 | 0.991 | 0.016 | 0.002 | 0.024 | 0.506 | 0.690 |
| D | 0.148 | 0.403 | 0.010 | 0.122 | 0.004 | 0.606 | 0.769 | 0.696 | 0.990 | 0.034 | 0.002 | 0.006 | 0.769 | 0.696 |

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

| control | definition and timing | enters | notes |
|---|---|---|---|
| own lags | Delta e_{j,t-k}, k=1..4 (noon-to-noon, H.10) | joint, aggregate (NEER lags), relative | pooled slopes; predetermined (end at noon t-1) |
| VIX | level VIX_{t-1} (Cboe close 16:15 ET of day t-1) | joint, aggregate | absorbed by date FE in relative; predetermined |
| US-EA 10y spread | level (DGS10 - ECB AAA 10y)_{t-1}, end of day t-1 | joint, aggregate | absorbed by date FE in relative; predetermined |
| currency FE | a_j (one episode) | joint, relative | aggregate: constant |
| date FE | mu_t | relative | absorbs every common shock incl. tau_bar, s_bar |

| spec | coefficient series | G | max diff, full sample | max diff, 49 replicates |
|---|---|---|---|---|
| Q_joint | 44 | 49 | 1e-16 | 4e-16 |
| Q_avg | 22 | 49 | 1e-16 | 2e-16 |
| Q_rel | 22 | 49 | 1e-16 | 1e-16 |
| B_joint | 55 | 49 | 9e-17 | 2e-16 |
| B_avg | 33 | 49 | 1e-16 | 2e-16 |
| B_rel | 22 | 49 | 8e-17 | 1e-16 |

*Reproduction: every coefficient and every delete-one-event replicate of the previous report's estimates for 2018–20, recomputed with the same code path.*

### A2. Financial data: coverage and timing

| series | first | last | obs 2017-06..2021-03 | carried forward | missing |
|---|---|---|---|---|---|
| us2 | 2014-01-02 | 2021-12-31 | 958 | 42 | 0 |
| us10 | 2014-01-02 | 2021-12-31 | 958 | 42 | 0 |
| vix | 2014-01-02 | 2021-12-31 | 965 | 35 | 0 |
| spx | 2014-01-02 | 2021-12-31 | 965 | 35 | 0 |
| y2_EUR | 2014-01-02 | 2021-12-31 | 974 | 26 | 0 |
| y10_EUR | 2014-01-02 | 2021-12-31 | 974 | 26 | 0 |
| y2_CAD | 2014-01-02 | 2021-12-31 | 958 | 42 | 0 |
| y10_CAD | 2014-01-02 | 2021-12-31 | 958 | 42 | 0 |
| y2_JPY | 2014-01-06 | 2021-12-31 | 935 | 65 | 0 |
| y10_JPY | 2014-01-06 | 2021-12-31 | 935 | 65 | 0 |
| y2_CHF | 2014-01-03 | 2021-12-31 | 961 | 39 | 0 |
| y10_CHF | 2014-01-03 | 2021-12-31 | 961 | 39 | 0 |
| y2_GBP | 2014-01-02 | 2021-12-31 | 972 | 28 | 0 |
| y10_GBP | 2014-01-02 | 2021-12-31 | 972 | 28 | 0 |
| y2_CNY | 2014-01-02 | 2021-12-31 | 936 | 64 | 0 |
| y10_CNY | 2014-01-02 | 2021-12-31 | 936 | 64 | 0 |
| y2_AUD | 2014-01-02 | 2021-12-31 | 966 | 34 | 0 |
| y10_AUD | 2014-01-02 | 2021-12-31 | 966 | 34 | 0 |

*Observations in 2017-06 to 2021-03 on the business-day calendar. "Carried forward" are holiday gaps filled with the last close (at most 3 business days for VIX and equities, 7 for yields). No series is otherwise interpolated.*

| series | source | observation_time | close minus noon ET (h) |
|---|---|---|---|
| FX (all) | FRB H.10 noon buying rates, New York | 12:00 ET | 0.0 |
| U.S. 2y/10y | FRED DGS2/DGS10 (Treasury par curve, bid quotes near 15:30 ET) | ~15:30 ET | 3.5 |
| VIX | FRED VIXCLS, Cboe close | 16:15 ET | 4.25 |
| S&P 500 | Yahoo ^GSPC close (= FRED SP500 on overlap) | 16:00 ET | 4.0 |
| EUR 2y/10y | ECB AAA euro-area spot curve, end of day | ~17:00-18:00 CET = 11:00-12:00 ET | -0.5 |
| GBP 2y/10y | Bank of England nominal spot curve (GLC), close of business | ~16:15 London = 11:15 ET | -0.75 |
| CAD 2y/10y | Bank of Canada benchmark bond yields, end of day | late afternoon ET (source does not state the cut-off) | 4.0 |
| JPY 2y/10y | MoF JGB constant-maturity yields, Tokyo close | ~15:00 JST = 01:00-02:00 ET | -10.5 |
| CHF 2y/10y | SNB spot rates of Confederation bonds, end of day | ~17:30 CET = 11:30 ET | -0.5 |
| AUD 2y/10y | RBA table F2, RBA assessment of closing yields | ~16:30 Sydney = 01:30-02:30 ET | -10.0 |
| CNY 2y/10y | ChinaBond government curve, end of day (2y via eastmoney) | ~17:00 Beijing = 04:00-05:00 ET | -7.5 |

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

| sample | days | NEER R² | relative R² | bilateral R², median | bilateral R², min | bilateral R², max |
|---|---|---|---|---|---|---|
| D: in-sample (training days) | 1663 | 0.18 | 0.10 | 0.10 | 0.04 | 0.24 |
| D: event days 2018-20 (diagnostic only) | 49 | -0.14 | 0.10 | 0.00 | -0.39 | 0.26 |
| D_pre: in-sample (training days) | 980 | 0.13 | 0.11 | 0.11 | 0.01 | 0.28 |
| D_pre: out-of-sample, 2018-20 non-event days | 434 | 0.29 | -0.03 | 0.02 | -0.43 | 0.27 |
| D_x0: in-sample (training days) | 1928 | 0.17 | 0.10 | 0.10 | 0.04 | 0.24 |
| D_x2: in-sample (training days) | 1822 | 0.17 | 0.10 | 0.10 | 0.04 | 0.24 |
| D_ex2020: in-sample (training days) | 1577 | 0.12 | 0.09 | 0.08 | 0.03 | 0.24 |
| D_lag0: in-sample (training days) | 1663 | 0.09 | 0.09 | 0.06 | 0.02 | 0.21 |
| D: leave-one-year-out, average over 2014-21 test years | 1663 | 0.12 | 0.05 | 0.07 |  |  |
| D: leave-one-year-out, test 2014 | 229 | 0.03 | 0.08 | 0.03 | -0.10 | 0.28 |
| D: leave-one-year-out, test 2015 | 251 | 0.02 | 0.06 | 0.06 | -0.12 | 0.15 |
| D: leave-one-year-out, test 2016 | 251 | 0.17 | 0.11 | 0.12 | 0.05 | 0.22 |
| D: leave-one-year-out, test 2017 | 249 | 0.07 | 0.07 | 0.02 | -0.08 | 0.29 |
| D: leave-one-year-out, test 2018 | 78 | 0.11 | -0.05 | 0.07 | -0.13 | 0.13 |
| D: leave-one-year-out, test 2019 | 141 | 0.11 | 0.05 | 0.06 | -0.16 | 0.36 |
| D: leave-one-year-out, test 2020 | 215 | 0.37 | 0.10 | 0.12 | -0.18 | 0.31 |
| D: leave-one-year-out, test 2021 | 249 | 0.11 | 0.01 | 0.04 | -0.13 | 0.23 |

*R² of the fitted financial component for daily changes. The event-day row is a diagnostic only; event days were never used to estimate or select the loadings.*

| variant | λavg mean h0-10 | λavg mean h5-10 | κavg mean h0-10 | λrel mean h0-10 |
|---|---|---|---|---|
| baseline: 2014-21, excl. [g-1, g+10], lags 0-1 | +0.19 (0.19) | +0.22 (0.21) | +0.95\*\* (0.39) | +0.085\*\*\* (0.031) |
| pre-sample only, 2014-17 | +0.26 (0.20) | +0.29 (0.22) | +0.84\* (0.46) | +0.082\*\* (0.031) |
| exclude event days only | +0.18 (0.19) | +0.21 (0.20) | +0.96\*\* (0.38) | +0.084\*\*\* (0.031) |
| exclude [g-1, g+2] | +0.19 (0.19) | +0.22 (0.21) | +0.95\*\* (0.39) | +0.085\*\*\* (0.031) |
| also exclude Feb 15 - Jun 30 2020 | +0.23 (0.19) | +0.25 (0.21) | +0.88\*\* (0.43) | +0.083\*\* (0.031) |
| same-day changes only (no lag) | +0.14 (0.18) | +0.15 (0.20) | +0.85\*\* (0.40) | +0.086\*\* (0.032) |

| ccy | x2_l0 | x2_l1 | x10_l0 | x10_l1 | vix_l0 | vix_l1 | spx_l0 | spx_l1 |
|---|---|---|---|---|---|---|---|---|
| CNY | 0.18 (0.21) | 0.25 (0.20) | 0.19 (0.17) | 0.36 (0.15) | 0.01 (0.01) | 0.00 (0.01) | -0.03 (0.01) | -0.02 (0.01) |
| EUR | 4.31 (0.73) | 2.10 (0.54) | 0.79 (0.55) | 0.92 (0.42) | -0.04 (0.02) | -0.01 (0.01) | -0.09 (0.02) | -0.06 (0.02) |
| CAD | 3.67 (0.66) | 2.58 (0.69) | 2.46 (0.61) | 0.41 (0.62) | -0.01 (0.01) | 0.01 (0.01) | -0.14 (0.02) | -0.07 (0.02) |
| MXN | 0.81 (1.08) | 0.64 (1.09) | 1.10 (1.09) | 1.14 (0.74) | 0.02 (0.02) | -0.05 (0.03) | -0.29 (0.04) | -0.24 (0.07) |
| JPY | 3.64 (0.69) | 1.14 (0.70) | 2.94 (0.54) | 1.58 (0.49) | -0.04 (0.02) | -0.02 (0.01) | -0.01 (0.04) | -0.04 (0.03) |
| KRW | 1.70 (0.69) | 2.08 (0.74) | -0.53 (0.52) | 0.74 (0.45) | -0.01 (0.01) | 0.01 (0.01) | -0.15 (0.02) | -0.09 (0.03) |
| TWD | 1.17 (0.35) | 1.27 (0.42) | -0.27 (0.25) | 0.18 (0.23) | 0.01 (0.01) | 0.00 (0.01) | -0.05 (0.02) | -0.02 (0.01) |
| INR | 0.98 (0.41) | 1.10 (0.57) | -0.47 (0.31) | 0.40 (0.34) | 0.01 (0.01) | 0.00 (0.01) | -0.06 (0.02) | -0.04 (0.02) |
| GBP | 5.01 (0.80) | 1.31 (0.71) | 0.38 (0.56) | 1.14 (0.61) | -0.02 (0.02) | -0.00 (0.02) | -0.15 (0.03) | -0.10 (0.02) |
| CHF | 2.02 (0.56) | 1.41 (0.53) | 0.84 (0.51) | 0.88 (0.38) | -0.04 (0.02) | -0.02 (0.01) | -0.05 (0.03) | -0.07 (0.02) |
| BRL | 2.18 (1.30) | 1.36 (1.53) | -0.63 (1.02) | 0.97 (1.11) | 0.03 (0.03) | -0.00 (0.03) | -0.22 (0.05) | -0.13 (0.05) |
| AUD | 4.54 (0.92) | 1.24 (0.75) | -1.27 (0.60) | 0.61 (0.55) | -0.02 (0.02) | 0.03 (0.02) | -0.21 (0.03) | -0.09 (0.03) |
| THB | 1.28 (0.37) | 0.69 (0.38) | 0.19 (0.27) | 0.71 (0.26) | 0.00 (0.01) | -0.00 (0.01) | -0.06 (0.02) | -0.04 (0.01) |
| MYR | -0.15 (0.48) | 2.11 (0.56) | -0.38 (0.34) | 0.54 (0.41) | 0.01 (0.01) | -0.01 (0.01) | -0.05 (0.02) | -0.12 (0.02) |

*Loadings (bootstrap s.e.) of daily bilateral changes on the daily change of the 2y and 10y differential (U.S. yields only for uncovered currencies), VIX and the S&P 500, same day (l0) and previous day (l1). Positive x2/x10 loadings: a higher U.S. yield relative to the partner strengthens the dollar.*

### A4. Financial responses: binary specification and relative yields

| variable | τ̄ (R=0) h0 | τ̄ (R=0) mean h0-10 | R·τ̄ h0 | R·τ̄ mean h0-10 |
|---|---|---|---|---|
| U.S. 2y (bp) | -3.2\* | -5.9\*\* | -2.8 | -1.2 |
| U.S. 10y (bp) | -2.1 | -6.8\*\*\* | -3.4 | +0.8 |
| 2y differential (bp) | -2.4 | -4.0\* | -3.2 | -2.6 |
| VIX | +0.2 | -0.1 | +2.4 | +0.1 |
| S&P 500 (%) | -0.2 | -0.0 | -1.8 | +0.3 |

| differential | coefficient | h | estimate (bp) |
|---|---|---|---|
| 2y | lam_rel | 0 | +0.1 (0.1) |
| 2y | kap_rel | 0 | +0.2 (0.1) |
| 2y | lam_rel | 5 | -0.0 (0.3) |
| 2y | kap_rel | 5 | -0.2 (0.6) |
| 2y | lam_rel | 10 | +0.0 (0.5) |
| 2y | kap_rel | 10 | +0.7 (1.9) |
| 10y | lam_rel | 0 | +0.1 (0.1) |
| 10y | kap_rel | 0 | +0.0 (0.2) |
| 10y | lam_rel | 5 | -0.1 (0.2) |
| 10y | kap_rel | 5 | -0.0 (0.5) |
| 10y | lam_rel | 10 | +0.2 (0.4) |
| 10y | kap_rel | 10 | +0.6 (1.5) |
| 10y | kap_rel mean h0-10 | mean | +0.0 (0.6) |
| 10y | lam_rel mean h0-10 | mean | -0.0 (0.2) |
| 2y | kap_rel mean h0-10 | mean | -0.0 (0.7) |
| 2y | lam_rel mean h0-10 | mean | -0.0 (0.2) |

*Relative yield responses: date fixed-effects LP on the 7 yield-covered currencies (τ̃ and s̃ relative to their average), in bp per pp.*

### A5. Implied responses

| spec | response | h0 | h1 | h5 | h10 | mean h5-10 |
|---|---|---|---|---|---|---|
| A | vs target | +0.09 (0.10) | +0.70\*\* (0.32) | +0.93\*\* (0.39) | +1.12\*\*\* (0.42) | +1.00\*\*\* (0.36) |
| A | vs bystander | +0.10 (0.08) | +0.07 (0.06) | -0.07 (0.20) | +0.03 (0.17) | -0.03 (0.15) |
| A | effective | +0.10 (0.08) | +0.12\*\* (0.05) | -0.00 (0.17) | +0.11 (0.17) | +0.05 (0.14) |
| C5 | vs target | +0.07 (0.10) | +0.64\*\* (0.28) | +1.10\*\*\* (0.41) | +1.23\*\*\* (0.39) | +1.16\*\*\* (0.34) |
| C5 | vs bystander | +0.09 (0.12) | +0.05 (0.09) | +0.00 (0.19) | +0.14 (0.14) | +0.06 (0.16) |
| C5 | effective | +0.09 (0.11) | +0.09 (0.07) | +0.08 (0.17) | +0.21 (0.15) | +0.14 (0.15) |
| D | vs target | +0.08 (0.11) | +0.68\*\*\* (0.24) | +1.13\*\*\* (0.36) | +1.16\*\*\* (0.36) | +1.13\*\*\* (0.32) |
| D | vs bystander | +0.09 (0.11) | +0.08 (0.09) | +0.07 (0.21) | +0.13 (0.17) | +0.08 (0.16) |
| D | effective | +0.09 (0.10) | +0.12 (0.08) | +0.15 (0.19) | +0.20 (0.17) | +0.16 (0.15) |
| smooth LP, original | vs target | +0.23\* (0.13) | +0.55\*\* (0.23) | +0.91\*\* (0.35) | +1.10\*\*\* (0.40) | +1.01\*\*\* (0.35) |
| smooth LP, original | vs bystander | +0.11\*\* (0.05) | +0.04 (0.11) | -0.05 (0.19) | +0.04 (0.18) | -0.02 (0.15) |
| smooth LP, original | effective | +0.12\*\*\* (0.04) | +0.07 (0.10) | +0.01 (0.17) | +0.12 (0.18) | +0.05 (0.14) |
| smooth LP, adjusted | vs target | +0.19 (0.12) | +0.56\*\*\* (0.18) | +1.06\*\*\* (0.32) | +1.10\*\*\* (0.35) | +1.14\*\*\* (0.32) |
| smooth LP, adjusted | vs bystander | +0.08 (0.08) | +0.07 (0.13) | +0.06 (0.18) | +0.13 (0.18) | +0.09 (0.16) |
| smooth LP, adjusted | effective | +0.09 (0.07) | +0.10 (0.12) | +0.13 (0.17) | +0.20 (0.18) | +0.16 (0.15) |

*Per 10pp tariff on one of 14 equally weighted partners (no retaliation), %.*

| spec | response to 10pp retaliation | h0 | h1 | h5 | h10 |
|---|---|---|---|---|---|
| A | vs retaliator | +0.44\*\* (0.19) | +0.20 (0.24) | +0.70 (0.62) | +1.11 (1.11) |
| A | vs bystander | +0.11 (0.25) | +0.20 (0.27) | +0.62 (0.41) | +0.48 (0.41) |
| A | effective | +0.13 (0.24) | +0.20 (0.27) | +0.62 (0.41) | +0.52 (0.43) |
| C4 | vs retaliator | +0.46\*\* (0.18) | +0.28 (0.21) | +0.88 (0.59) | +1.36 (1.01) |
| C4 | vs bystander | +0.12 (0.24) | +0.32 (0.22) | +0.84\*\* (0.35) | +0.79\*\* (0.30) |
| C4 | effective | +0.14 (0.23) | +0.32 (0.21) | +0.84\*\* (0.35) | +0.83\*\*\* (0.29) |
| C5 | vs retaliator | +0.46\*\* (0.19) | +0.27 (0.22) | +0.87 (0.76) | +1.08 (1.52) |
| C5 | vs bystander | +0.16 (0.22) | +0.34\* (0.20) | +0.80\*\* (0.37) | +0.74\*\* (0.35) |
| C5 | effective | +0.18 (0.21) | +0.34\* (0.20) | +0.81\*\* (0.38) | +0.76\* (0.40) |
| D | vs retaliator | +0.46\*\* (0.18) | +0.28 (0.21) | +0.81 (0.61) | +1.29 (1.08) |
| D | vs bystander | +0.24 (0.24) | +0.43\* (0.22) | +0.79\* (0.40) | +0.62 (0.39) |
| D | effective | +0.25 (0.23) | +0.42\* (0.21) | +0.80\*\* (0.40) | +0.67\* (0.40) |

*Per 10pp retaliation by one partner, using the estimated κavg and κrel, %.*

### A6. Sequential controls, binary retaliation and common sample

| spec | λavg h0 | λavg mean h5-10 | κavg mean h0-10 | λrel mean h0-10 | κrel mean h0-10 | δavg h0 (binary) | λavg(R=0) h0 (binary) |
|---|---|---|---|---|---|---|---|
| A baseline | +0.14 (0.11) | +0.06 (0.20) | +0.75 (0.47) | +0.084\*\* (0.035) | +0.029 (0.041) | -0.43\*\* (0.20) | +0.20\*\* (0.09) |
| B1 pre 2y | +0.15 (0.10) | +0.07 (0.19) | +0.76 (0.47) | +0.083\*\* (0.035) | +0.027 (0.041) | -0.41\* (0.21) | +0.21\*\* (0.08) |
| B2 pre 10y | +0.15 (0.10) | +0.06 (0.20) | +0.76 (0.46) | +0.085\*\* (0.035) | +0.033 (0.041) | -0.41\* (0.20) | +0.21\*\* (0.08) |
| B3 pre yields | +0.14 (0.11) | +0.05 (0.20) | +0.75 (0.46) | +0.086\*\* (0.035) | +0.035 (0.042) | -0.41\* (0.21) | +0.21\*\* (0.08) |
| B4 pre global | +0.11 (0.11) | +0.04 (0.20) | +0.82\* (0.47) | +0.084\*\* (0.035) | +0.020 (0.041) | -0.41\* (0.21) | +0.17\* (0.10) |
| B5 pre all | +0.12 (0.09) | +0.03 (0.20) | +0.81\* (0.47) | +0.086\*\* (0.035) | +0.026 (0.042) | -0.36 (0.22) | +0.17\*\* (0.08) |
| C1 con 2y | +0.14 (0.11) | +0.03 (0.19) | +0.79\* (0.44) | +0.085\*\* (0.036) | +0.029 (0.053) | -0.43\*\* (0.20) | +0.20\*\* (0.09) |
| C2 con 10y | +0.14 (0.11) | +0.03 (0.19) | +0.78\* (0.46) | +0.085\*\* (0.034) | +0.030 (0.052) | -0.43\*\* (0.20) | +0.20\*\* (0.09) |
| C3 con yields | +0.14 (0.11) | +0.05 (0.20) | +0.75 (0.49) | +0.085\*\* (0.034) | +0.030 (0.055) | -0.43\*\* (0.20) | +0.21\*\* (0.09) |
| C4 con global | +0.11 (0.15) | +0.09 (0.19) | +1.01\*\*\* (0.30) | +0.088\*\* (0.035) | +0.025 (0.046) | -0.56\*\* (0.22) | +0.19\* (0.11) |
| C5 con all | +0.12 (0.15) | +0.19 (0.21) | +0.95\*\* (0.37) | +0.089\*\* (0.035) | +0.025 (0.058) | -0.51\*\* (0.22) | +0.20 (0.14) |
| C6 con all + hetero | +0.12 (0.15) | +0.21 (0.20) | +0.96\*\* (0.39) | +0.082\*\*\* (0.030) | +0.020 (0.055) | -0.50\*\* (0.22) | +0.20 (0.14) |
| C5t con all, timing | +0.10 (0.14) | +0.15 (0.21) | +0.97\*\* (0.37) | +0.090\*\* (0.035) | +0.021 (0.059) | -0.46\* (0.24) | +0.17 (0.12) |
| D fin-adjusted | +0.13 (0.14) | +0.22 (0.21) | +0.95\*\* (0.39) | +0.085\*\*\* (0.031) | +0.026 (0.043) | -0.45\* (0.24) | +0.21\* (0.11) |

| specification | λavg(R=0) h0 | λavg(R=0) mean h0-10 | δavg h0 | δavg mean h0-10 | λavg(R=1) h0 | λavg(R=1) mean h0-10 | λrel(R=0) h0 | λrel(R=0) mean h0-10 | δrel h0 | δrel mean h0-10 |
|---|---|---|---|---|---|---|---|---|---|---|
| A | +0.20\*\* (0.09) | +0.06 (0.32) | -0.43\*\* (0.20) | -0.45 (0.59) | -0.22 (0.18) | -0.39 (0.49) | -0.01 (0.03) | +0.12 (0.07) | +0.02 (0.03) | -0.06 (0.07) |
| B5 | +0.17\*\* (0.08) | +0.02 (0.35) | -0.36 (0.22) | -0.40 (0.63) | -0.19 (0.21) | -0.38 (0.52) | -0.00 (0.03) | +0.12\* (0.07) | +0.01 (0.03) | -0.07 (0.07) |
| C3 | +0.21\*\* (0.09) | +0.06 (0.33) | -0.43\*\* (0.20) | -0.51 (0.58) | -0.23 (0.18) | -0.45 (0.47) | -0.00 (0.03) | +0.12\* (0.07) | +0.01 (0.03) | -0.06 (0.07) |
| C4 | +0.19\* (0.11) | +0.05 (0.33) | -0.56\*\* (0.22) | -0.34 (0.56) | -0.36\* (0.19) | -0.28 (0.45) | -0.01 (0.03) | +0.12\* (0.07) | +0.02 (0.03) | -0.05 (0.07) |
| C5 | +0.20 (0.14) | +0.14 (0.37) | -0.51\*\* (0.22) | -0.32 (0.58) | -0.31\* (0.18) | -0.17 (0.45) | -0.01 (0.03) | +0.12\* (0.07) | +0.01 (0.03) | -0.05 (0.07) |
| C6 | +0.20 (0.14) | +0.15 (0.37) | -0.50\*\* (0.22) | -0.33 (0.56) | -0.30\* (0.18) | -0.18 (0.42) | -0.00 (0.02) | +0.11\* (0.06) | +0.01 (0.03) | -0.05 (0.06) |
| D | +0.21\* (0.11) | +0.18 (0.32) | -0.45\* (0.24) | -0.22 (0.64) | -0.24 (0.22) | -0.03 (0.55) | -0.00 (0.02) | +0.12\*\* (0.06) | +0.01 (0.03) | -0.06 (0.06) |

| specification | λavg mean h0-10 | λrel mean h0-10 | κavg mean h0-10 | κrel mean h0-10 |
|---|---|---|---|---|
| A on the 7 yield-covered currencies (CNY, EUR, CAD, JPY, GBP, CHF, AUD) | +0.08 (0.08) | +0.08\*\* (0.03) | +0.32 (0.28) | +0.04 (0.04) |
| C5 on the 7 yield-covered currencies (CNY, EUR, CAD, JPY, GBP, CHF, AUD) | +0.14 (0.10) | +0.08\*\* (0.03) | +0.41 (0.27) | +0.04 (0.05) |

*Common-sample check: the panel restricted to the yield-covered currencies (this changes N − 1 and the τ̄/τ̃ decomposition, so the economic object is different).*

### A7. Subsequent announcements

| h | share of events followed by another | mean number of later events | mean Σ/τ̄/ later (pp) | mean Σ/s̄/ later (pp) | mean /τ̄/ of the event itself | mean /s̄/ of the event itself |
|---|---|---|---|---|---|---|
| 1 | 16% | 0.16 | 0.01 | 0.03 | 0.24 | 0.08 |
| 2 | 27% | 0.29 | 0.02 | 0.05 | 0.24 | 0.08 |
| 5 | 47% | 0.69 | 0.10 | 0.08 | 0.24 | 0.08 |
| 10 | 71% | 1.29 | 0.21 | 0.15 | 0.24 | 0.08 |

### A8. Smooth LP: cross-validation

| outcome | penalty order r | regression | chosen λ (relative) | top of grid? | CV loss: unrestricted LP − chosen |
|---|---|---|---|---|---|
| adj | 2 | avg | 1e+07 | yes | 2.046 |
| adj | 2 | rel | 398 | no | 0.062 |
| adj | 3 | avg | 1e+07 | yes | 1.158 |
| adj | 3 | rel | 1.58e+05 | no | 0.043 |
| orig | 2 | avg | 6.31e+03 | no | 2.246 |
| orig | 2 | rel | 1e+03 | no | 0.085 |
| orig | 3 | avg | 1e+03 | no | 1.201 |
| orig | 3 | rel | 6.31e+03 | no | 0.052 |

*"CV loss: unrestricted LP − chosen" is the reduction in leave-one-event-out squared prediction error relative to no smoothing (scale: % squared). The relative-treatment regression gains little from smoothing.*

### A9. Influential events

| statistic | event | description | τ̄ / s̄ (pp) | influence, A | influence, D | NEER h5 (%) | U.S. 2y h5 (bp) | VIX h5 | S&P h5 (%) |
|---|---|---|---|---|---|---|---|---|---|
| lam_avg mean h5-10 | 2018-05-23 | U.S. considers 25% tariffs on autos and parts. | 2.04 / 0.00 | +0.093 | +0.094 | +0.36 | -17 | +1.7 | -0.0 |
| lam_avg mean h5-10 | 2018-08-01 | U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10% | 0.68 / 0.00 | +0.084 | +0.104 | +0.30 | +1 | -2.0 | +1.5 |
| lam_avg mean h5-10 | 2019-08-01 | U.S. announces 10% tariffs on all remaining Chinese exports, starting  | 0.43 / 0.00 | +0.062 | +0.077 | +1.04 | -27 | +0.8 | -1.4 |
| lam_avg mean h5-10 | 2018-07-20 | U.S. threatens to tariff all Chinese imports. | 0.36 / 0.00 | -0.056 | -0.064 | -1.17 | +7 | +0.2 | +0.5 |
| lam_avg mean h5-10 | 2018-09-17 | U.S. finalizes 200bn USD tariff list, with 10% tariff rising to 25% in | 0.67 / 0.00 | -0.055 | -0.069 | -0.45 | +5 | +0.1 | +0.5 |
| kap_avg mean h0-10 | 2018-04-04 | China retaliates with threat of tariffs on 50bn USD imports, mostly on | 0.00 / 0.56 | -0.281 | -0.301 | -0.08 | +4 | -0.9 | +1.1 |
| kap_avg mean h0-10 | 2018-06-15 | U.S. amends list of tariffed 50bn goods from China; China also updates | 0.17 / 0.55 | +0.254 | +0.115 | +0.78 | -3 | +1.7 | -1.0 |
| kap_avg mean h0-10 | 2019-06-03 | CN: \$36bn of the \$60bn list | 0.00 / 0.19 | -0.137 | -0.007 | -0.84 | -5 | -2.8 | +4.8 |
| kap_avg mean h0-10 | 2018-08-08 | China removes crude oil from 50bn USD tariff list, but maintains 25% o | 0.00 / 0.17 | +0.120 | +0.123 | +1.71 | -7 | +3.7 | -1.4 |
| kap_avg mean h0-10 | 2018-07-06 | First stage of U.S. and Chinese 50bn USD tariffs, totalling 34bn USD,  | 0.12 / 0.37 | -0.118 | -0.073 | +0.12 | +4 | -2.8 | +2.3 |

*Influence = full-sample statistic minus the statistic without the event. The financial moves are the cumulative changes from the close of t−1 to t+5.*

### A10. Whole-path tests: Wald versus sup-t

| specification | lam_avg(h)=0 all h | lam_rel(h)=0 all h | kap_avg(h)=0 all h | lam_avg(h)=lam_rel(h) all h | bystander(h)=0 all h | retaliation restrictions, all h (22) |
|---|---|---|---|---|---|---|
| A | Wald p <0.001; sup-t p 0.122 | Wald p <0.001; sup-t p 0.015 | Wald p 0.350; sup-t p 0.249 | Wald p 0.001; sup-t p 0.580 | Wald p 0.001; sup-t p 0.580 | Wald p <0.001; sup-t p – |
| B5 | Wald p 0.002; sup-t p 0.213 | Wald p <0.001; sup-t p 0.010 | Wald p 0.280; sup-t p 0.189 | Wald p 0.003; sup-t p 0.630 | Wald p 0.003; sup-t p 0.630 | Wald p <0.001; sup-t p – |
| C3 | Wald p 0.003; sup-t p 0.095 | Wald p 0.005; sup-t p 0.010 | Wald p 0.755; sup-t p 0.294 | Wald p 0.002; sup-t p 0.454 | Wald p 0.002; sup-t p 0.454 | Wald p <0.001; sup-t p – |
| C4 | Wald p 0.034; sup-t p 0.683 | Wald p 0.002; sup-t p 0.010 | Wald p <0.001; sup-t p 0.004 | Wald p 0.064; sup-t p 0.888 | Wald p 0.064; sup-t p 0.888 | Wald p <0.001; sup-t p – |
| C5 | Wald p 0.031; sup-t p 0.369 | Wald p 0.003; sup-t p 0.006 | Wald p <0.001; sup-t p 0.073 | Wald p 0.034; sup-t p 0.705 | Wald p 0.034; sup-t p 0.705 | Wald p <0.001; sup-t p – |
| C6 | Wald p 0.023; sup-t p 0.247 | Wald p 0.025; sup-t p 0.011 | Wald p <0.001; sup-t p 0.093 | Wald p 0.034; sup-t p 0.506 | Wald p 0.034; sup-t p 0.506 | Wald p <0.001; sup-t p – |
| D | Wald p <0.001; sup-t p 0.403 | Wald p 0.018; sup-t p 0.010 | Wald p 0.012; sup-t p 0.122 | Wald p 0.002; sup-t p 0.769 | Wald p 0.002; sup-t p 0.769 | Wald p <0.001; sup-t p – |

*Wald: jackknife covariance of the 11 (or 22) coefficients with the Hotelling small-sample correction, F(q, G−q). Sup-t: the maximum absolute t-ratio over h = 0–10 against simulated simultaneous critical values from the jackknife correlation matrix (Montiel Olea and Plagborg-Møller, 2019). The two disagree mainly where the covariance matrix is ill-conditioned; we rely on sup-t.*

### A11. Precision by horizon

| coefficient | spec | h0 | h1 | h2 | h3 | h5 | h7 | h10 |
|---|---|---|---|---|---|---|---|---|
| lam_avg | A | 0.109 | 0.076 | 0.146 | 0.238 | 0.245 | 0.191 | 0.245 |
| lam_avg | C5 | 0.153 | 0.103 | 0.170 | 0.206 | 0.235 | 0.191 | 0.203 |
| lam_avg | D | 0.141 | 0.115 | 0.176 | 0.209 | 0.273 | 0.208 | 0.234 |
| kap_avg | A | 0.337 | 0.372 | 0.471 | 0.439 | 0.579 | 0.580 | 0.608 |
| kap_avg | C5 | 0.298 | 0.275 | 0.352 | 0.369 | 0.538 | 0.596 | 0.565 |
| kap_avg | D | 0.320 | 0.296 | 0.376 | 0.393 | 0.554 | 0.572 | 0.555 |
| lam_rel | A | 0.013 | 0.034 | 0.040 | 0.035 | 0.050 | 0.042 | 0.038 |
| lam_rel | C5 | 0.014 | 0.033 | 0.040 | 0.037 | 0.051 | 0.041 | 0.037 |
| lam_rel | D | 0.013 | 0.028 | 0.033 | 0.030 | 0.044 | 0.039 | 0.036 |

*Jackknife standard errors by horizon (D including loading uncertainty).*

### A12. Reproducibility

All code is in `code/tariff_fincontrols/`. Run `python build.py --fetch` to download the data and rerun everything (about 25 minutes). Data, results and figures are in `data/tariff_fincontrols/`; see the README there for the pipeline, sources (with SHA-256 hashes in `raw/manifest.csv`) and conventions. The previous analyses and the paper manuscript were not modified.
