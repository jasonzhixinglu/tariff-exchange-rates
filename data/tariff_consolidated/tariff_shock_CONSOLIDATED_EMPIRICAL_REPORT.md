# Multilateral tariffs and exchange rates: consolidated empirical application

## 1. Executive summary

The two tariff episodes are used differently and never pooled. U.S. announcements in **2018–20** were relatively discrete and form the estimation sample. **2025** is described only.

All exchange-rate responses in the main text are **financially adjusted**: they are exchange rate movements net of normal comovement with yield differentials, equity prices and the VIX, where "normal" is estimated on non-announcement days. They are not identified structural trade effects. Unadjusted results are in Appendix A2.

**Main findings**

1. **Relative treatment is the robust channel.** A U.S. tariff on one partner appreciates the dollar against that partner relative to others. The response is +0.08% per pp over days 1–5, +0.14 over days 11–20 and +0.24 over days 41–60.
2. **Broad appreciation from average protection is not established.**
   - Dated by announcement day, the response is positive for several weeks but imprecise (+0.21 over days 1–5, p = 0.257).
   - The same-day effect for unretaliated announcements (+0.23) mostly reflects movement *before* the news: 21 of the 37 announcements came after that day's noon exchange-rate fixing. Dated at the first fixing after the news, the effect is -0.01 (p = 0.863).
   - **This withdraws the main average-protection result of the earlier version**, the "robust" same-day contrast between retaliated and unretaliated announcements.
3. **Relative treatment stays positive after retaliation. Attenuation of average protection is only suggestive.**
   - With first-fixing dating, the slope δavg is close to zero over the first ten fixings.
   - At fixings 11–20 the response per pp is lower after retaliated announcements (δavg = -1.38, one-sided p = 0.058).
   - At a typical tariff size the gap is only -0.21% (p = 0.495).
4. **The timing does not point to retaliation news.**
   - Every foreign response came within 5 fixings, and 8 of the 12 in the *same* fixing window as the U.S. announcement. The slope difference opens up one to three weeks later.
   - Around the retaliation dates that can be separated from the U.S. news, the dollar rose rather than fell.
   - Nor is there evidence that retaliation was already priced in at the U.S. announcement, although only four events can speak to this.
5. **The joint behaviour of the two channels is compatible with the theory, but does not confirm it.** In the symmetric benchmark retaliation lowers the average-protection response, and moves relative treatment in the direction of λrel − λavg for unretaliated announcements.
   - δavg has the predicted negative sign at most horizons, but emerges later than retaliation.
   - For relative treatment the predicted sign itself is uncertain. Through day 20 it matches the estimate in three of four ranges when news is dated by announcement day and in one of four when dated by first fixing. No comparison is significant.
   - The theory also implies a change too small to detect here, so a near-zero δrel is what it predicts, not evidence against it.
6. **2018–20 does not strengthen the reading of 2025 as anticipated retaliation.** Over the six fixings after a 2025 U.S. escalation the adjusted dollar moved by -0.76% on average. After *retaliated* 2018–20 escalations it moved by +0.47%. Anticipated retaliation remains possible in 2025, but it rests on the narrative record alone.

**Strength of the evidence**

| | Finding | Basis |
|---|---|---|
| **Robust** | Relative treatment is positive and persistent | One-sided p ≤ 0.006 at every range from day 1 to 60; similar in every set of Appendix A1; visible at the first fixing once news is dated correctly (+0.07, p = 0.013) |
| **Robust** | Relative treatment stays positive after retaliated announcements | +0.11 at days 11–20 (one-sided p = 0.039); positive in every set, with p below 0.10 |
| Supported | U.S. tariffs lower the 2-year U.S.–partner yield differential | -4.0 bp per pp over days 0–10 (p = 0.010) |
| Suggestive | Average protection is followed by a broadly stronger dollar for some weeks | Positive in every set, but significant (one-sided) mainly with trade weights; close to zero with first-fixing dating |
| Suggestive | The 10-year differential falls more per pp after retaliated announcements | Difference -6.7 bp (p = 0.074) |
| Suggestive | Lower average-protection slope after retaliation at days 11–20 | Negative in every set. The change from fixings 6–10 is -1.15 (p = 0.014), but there is no significant gap at a typical tariff size |
| Not determined | Sign of the retaliation effect on relative treatment | The predicted sign, λrel(0) − λavg(0), changes with dating, and δrel is never significant (Section 4.3) |
| Not supported | Broad appreciation on impact after unretaliated announcements | Disappears with first-fixing dating |
| Not supported | Dollar depreciation when retaliation is announced | Mean change over five fixings +0.59% (3 dates) |
| Interpretation | 2025 dollar weakness reflects anticipated retaliation | Narrative evidence only |

## 2. Data and empirical specification

**Tariff announcements.** The sample is the corrected BoE *Trading Blows* event database: 39 U.S. event days in 2018–20, of which 37 have a resolved partner allocation.

**Decomposition.** τj,t is the change in the average U.S. tariff on goods from partner j, in pp, for 14 partners. Each announcement splits into average protection τ̄t = Σj wj τj,t (equal weights) and relative treatment τ̃j,t = τj,t − τ̄t.

**Financially adjusted outcome.** The exchange rate is e = 100·log(foreign currency per USD), so + is USD appreciation.

- *Step 1.* Each currency's daily change is regressed on current and lagged daily changes in the 2- and 10-year yield differentials, the VIX and the S&P 500. The regression uses 2014–21 and leaves out the days around tariff announcements.
- *Step 2.* The fitted component is cumulated and subtracted. The outcome is the adjusted change from t−1 to t+h.
- *Coverage.* Partner yields are available for CNY, EUR, CAD, JPY, GBP, CHF and AUD. For the other seven currencies only U.S. yields enter.
- *Fit.* The factors explain 18% of daily changes in the broad dollar on ordinary days, but almost none of the relative movements across currencies. On tariff days they do not explain the broad dollar either. The adjustment removes what usual comovement would imply, not every financial influence.

**Why adjust.** The trade model concerns how tariffs move exchange rates abstracting from monetary and financial transmission. Tariff announcements also moved U.S. yields, which move the dollar for other reasons. The adjustment removes that part, including yield changes that the tariffs themselves caused.

**Specifications.**

- *Average protection:* the equal-weighted dollar on τ̄t, with the lagged VIX, the lagged U.S.–euro area 10-year spread and four own lags.
- *Relative treatment:* a currency panel on τ̃j,t with currency and date effects and own lags.
- *Retaliation:* M1 has no interaction. M2 interacts both regressors with the BoE indicator R and adds a retaliated-day intercept d_R to the average regression. λ(0) = λ for unretaliated and λ(1) = λ + δ for retaliated announcements.
- *Exclusions:* foreign announcements never enter as shocks, and no continuous retaliation measure is used.

**Binary classification.** R is the filled marker in the authors' Figure 2. Four events the authors do not chart follow their stated rule: a foreign action within 0–7 calendar days.

| U.S. event days | n | escalations / de-escalations | China-only / incl. world leg | implementation only | mean τ̄ (pp) | mean abs(τ̄) | max τ̄ | Σ τ̄² (avg. variation) | Σ τ̃² (rel. variation) |
|---|---|---|---|---|---|---|---|---|---|
| All | 37 | 25 / 11 | 24 / 13 | 6 | +0.18 | 0.32 | 2.04 | 8.19 | 748 |
| Unretaliated (R = 0) | 22 | 12 / 9 | 13 / 9 | 2 | +0.11 | 0.33 | 2.04 | 5.81 | 361 |
| Retaliated (R = 1) | 15 | 13 / 2 | 11 / 4 | 4 | +0.29 | 0.31 | 0.76 | 2.38 | 387 |

*Table 1. U.S. event days by BoE classification, 2018–20 (resolved days). Σ τ̄² and Σ τ̃² measure identifying variation.*

**Two ways of dating the news.** Exchange rates are noon New York fixings.

- *By announcement day* (the baseline, as in the BoE paper and the earlier version). The window starts at the previous day's fixing.
- *At the first fixing after the news.* Announcement times were collected for every event (Appendix A6), and the window starts at the last fixing before the news.

The two differ for 22 of the 37 events. For the 21 announcements made after noon, the first window of the baseline closes *before* the news. First-fixing dating is therefore the one to rely on at short horizons, and all of Section 4.2 uses it. Beyond a few days the choice matters less.

**Inference.** Standard errors come from deleting one event at a time (49 events; 45 with first-fixing dating). The sampling variance of the financial loadings, from a block bootstrap, is added. Averages over horizons and differences between horizons are computed on every replicate, so they account for covariance across horizons. p-values are two-sided unless stated. Month-block and Driscoll–Kraay checks are in Appendix A3.

## 3. 2018–20: average protection and relative treatment

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/fig1_channels.png"><figcaption><b>Figure 1.</b> Average protection and relative treatment, 2018–20 (financially adjusted).</figcaption></figure>

*Dated by announcement day*

|  | h = 0 | h 1–5 | h 6–10 | h 11–20 | h 21–40 | h 41–60 |
|---|---|---|---|---|---|---|
| **No interaction (M1)** |  |  |  |  |  |  |
| λavg | +0.15 (0.12) | +0.21 (0.18) | +0.29 (0.20) | +0.29 (0.38) | +0.12 (0.71) | -0.60 (1.28) |
| λrel | +0.00 (0.01) | +0.08** (0.03) | +0.11*** (0.04) | +0.14*** (0.04) | +0.19*** (0.07) | +0.24*** (0.08) |
| λavg − λrel | +0.14 (0.13) | +0.13 (0.20) | +0.18 (0.21) | +0.15 (0.39) | -0.07 (0.76) | -0.84 (1.33) |
| **Binary retaliation (M2)** |  |  |  |  |  |  |
| λavg(0): unretaliated | +0.23** (0.09) | +0.23 (0.28) | +0.18 (0.34) | +0.55** (0.25) | +0.49 (0.66) | -0.17 (1.88) |
| λavg(1): retaliated | -0.12 (0.21) | +0.03 (0.54) | -0.19 (0.80) | -0.95 (0.87) | -0.62 (1.17) | -0.83 (1.08) |
| δavg = λavg(1) − λavg(0) | -0.35 (0.23) | -0.20 (0.61) | -0.36 (0.86) | -1.50 (0.90) | -1.11 (1.35) | -0.66 (2.16) |
| d_R (retaliated-day intercept) | +0.04 (0.10) | +0.06 (0.20) | +0.42* (0.23) | +0.34 (0.23) | -0.11 (0.40) | -0.48 (0.54) |
| λrel(0): unretaliated | +0.00 (0.02) | +0.08 (0.06) | +0.14** (0.06) | +0.17*** (0.06) | +0.22 (0.13) | +0.26 (0.18) |
| λrel(1): retaliated | -0.00 (0.01) | +0.08** (0.04) | +0.08* (0.05) | +0.11* (0.06) | +0.16** (0.08) | +0.22*** (0.07) |
| δrel = λrel(1) − λrel(0) | -0.01 (0.03) | +0.00 (0.07) | -0.06 (0.08) | -0.06 (0.09) | -0.05 (0.15) | -0.04 (0.19) |

*Dated at the first fixing after the news*

|  | h = 0 | h 1–5 | h 6–10 | h 11–20 | h 21–40 | h 41–60 |
|---|---|---|---|---|---|---|
| **No interaction (M1)** |  |  |  |  |  |  |
| λavg | +0.03 (0.09) | +0.06 (0.13) | +0.15 (0.20) | +0.13 (0.34) | -0.02 (0.61) | -0.75 (1.09) |
| λrel | +0.07** (0.03) | +0.10** (0.04) | +0.12*** (0.04) | +0.16*** (0.05) | +0.20*** (0.07) | +0.25*** (0.08) |
| λavg − λrel | -0.04 (0.09) | -0.04 (0.14) | +0.04 (0.21) | -0.03 (0.35) | -0.22 (0.65) | -1.00 (1.15) |
| **Binary retaliation (M2)** |  |  |  |  |  |  |
| λavg(0): unretaliated | -0.01 (0.08) | +0.00 (0.28) | -0.02 (0.30) | +0.34 (0.24) | +0.27 (0.62) | -0.45 (1.75) |
| λavg(1): retaliated | +0.10 (0.36) | -0.02 (0.56) | -0.25 (0.75) | -1.04 (0.82) | -0.53 (1.09) | -0.58 (0.97) |
| δavg = λavg(1) − λavg(0) | +0.11 (0.37) | -0.03 (0.63) | -0.23 (0.81) | -1.38 (0.86) | -0.80 (1.26) | -0.13 (1.99) |
| d_R (retaliated-day intercept) | +0.02 (0.15) | +0.14 (0.21) | +0.48** (0.21) | +0.37 (0.23) | -0.12 (0.42) | -0.52 (0.53) |
| λrel(0): unretaliated | +0.07* (0.04) | +0.11* (0.06) | +0.15** (0.06) | +0.19*** (0.06) | +0.23* (0.13) | +0.28 (0.18) |
| λrel(1): retaliated | +0.06* (0.04) | +0.09 (0.06) | +0.08 (0.05) | +0.13* (0.07) | +0.17** (0.08) | +0.23*** (0.08) |
| δrel = λrel(1) − λrel(0) | -0.01 (0.06) | -0.02 (0.08) | -0.07 (0.08) | -0.07 (0.10) | -0.06 (0.16) | -0.05 (0.19) |

*Table 2. Financially adjusted responses, % per pp of tariff, averages over horizon ranges. Standard errors in parentheses; two-sided stars (\* 10%, \*\* 5%, \*\*\* 1%).*

**Relative treatment** is positive at every range after the announcement day and grows with the horizon. First-fixing dating makes it visible immediately (+0.07). It was zero on impact in the earlier version because most windows closed before the news.

**Average protection** is positive at short and medium horizons but imprecise.

- *By announcement day:* the estimates are +0.21 at days 1–5 and +0.29 at days 6–10 (one-sided p = 0.129 and 0.076). With trade weights the estimate at days 1–5 is +0.14 (one-sided p = 0.034).
- *By first fixing:* they fall to +0.06 and +0.15.
- *One event matters most.* Without the 23 May 2018 autos investigation, the largest τ̄ in the sample, the announcement-day estimate at days 1–5 is +0.08 (Appendix A4).
- *Beyond day 20* the path is uninformative.

**What the same-day effect was.**

- For unretaliated announcements made *after* noon, the day-0 coefficient is +0.27. That window ends before the news.
- For those made *before* noon, whose window does contain the news, it is +0.03, with a large standard error (0.39).
- So the dollar rose in the day *before* larger unretaliated announcements. Leaks or anticipation could explain this. So could unrelated news: the window before the 1 August 2019 announcement contains the Federal Reserve decision of 31 July. Either way, it is not a response to the announcement.

**Does the adjustment strengthen a persistent average-protection channel?** Only partly (details in Appendix A2).

- It raises λavg by +0.12 at days 1–5 (p = 0.048) and +0.16 at days 6–10. This is the expected direction if falling U.S. yields erode the appreciation. The adjusted level is still not significant.
- The gain does not come from *unretaliated* announcements, where the adjustment adds only +0.09 at days 1–5. For *retaliated* ones it adds +0.55 at days 6–10 (p = 0.031), because yield differentials fell more after those.
- Unretaliated announcements do show +0.55 at days 11–20 (p = 0.031). With first-fixing dating this falls to +0.34 (p = 0.162). It is suggestive, not robust.

**Implied bilateral and effective responses.** Consider a 10pp tariff on one partner with weight 1/14.

| Specification | USD response | h = 0 | h 1–5 | h 11–20 | h 41–60 |
|---|---|---|---|---|---|
| No interaction (M1) | vs the tariffed partner | +0.12 (0.10) | +0.91*** (0.27) | +1.51*** (0.42) | +1.79*** (0.65) |
| No interaction (M1) | vs an untariffed bystander | +0.10 (0.09) | +0.09 (0.14) | +0.11 (0.28) | -0.60 (0.95) |
| No interaction (M1) | nominal effective (14 ccy) | +0.10 (0.09) | +0.15 (0.13) | +0.21 (0.27) | -0.43 (0.91) |
| Unretaliated (M2, R = 0) | vs the tariffed partner | +0.21 (0.20) | +0.92** (0.42) | +1.98*** (0.58) | +2.30*** (0.81) |
| Unretaliated (M2, R = 0) | vs an untariffed bystander | +0.16** (0.07) | +0.11 (0.23) | +0.27 (0.19) | -0.30 (1.46) |
| Unretaliated (M2, R = 0) | nominal effective (14 ccy) | +0.16** (0.06) | +0.17 (0.20) | +0.39** (0.18) | -0.12 (1.34) |
| Retaliated (M2, R = 1) | vs the tariffed partner | -0.11 (0.18) | +0.79 (0.51) | +0.36 (0.56) | +1.44 (1.16) |
| Retaliated (M2, R = 1) | vs an untariffed bystander | -0.09 (0.15) | -0.04 (0.39) | -0.76 (0.65) | -0.75 (0.75) |
| Retaliated (M2, R = 1) | nominal effective (14 ccy) | -0.09 (0.15) | +0.02 (0.39) | -0.68 (0.62) | -0.59 (0.77) |

*Table 3. Implied USD responses (%) to a 10pp tariff on a single partner, dated by announcement day.*

The dollar appreciates against the target by +1.51% at days 11–20, mostly through relative treatment. The response against bystanders is small and insignificant at that horizon. Equality of the two channels, λavg = λrel, is not rejected up to day 20 (joint p = 0.357).

## 4. 2018–20: the role of retaliation

### 4.1 The binary contrast

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/fig2_retaliation.png"><figcaption><b>Figure 2.</b> Retaliated and unretaliated announcements, 2018–20 (financially adjusted, dated by announcement day).</figcaption></figure>

**Average protection.**

- *By announcement day*, δavg is -0.35 on the day (one-sided p = 0.066), small and imprecise for two weeks, and -1.50 at days 11–20 (one-sided p = 0.051).
- *By first fixing*, the initial contrast is +0.11, so it too came from before the news. Only the later difference remains.
- A joint test across all ranges does not reject δavg = 0 (p = 0.344).

**Relative treatment.** λrel(1) is positive at every range after the announcement day: +0.08, +0.11 and +0.22 at days 1–5, 11–20 and 41–60. From day 6 the point estimates are somewhat below the unretaliated ones, but δrel is imprecise (90% interval [-0.21, 0.09] at days 11–20). Relative treatment survives retaliation; the data cannot say whether it is weaker.

**Financial variables respond differently too** (Appendix A2).

- Over days 0–10 the 10-year U.S.–partner differential changes by -8.4 bp per pp after retaliated announcements and by -1.6 bp after unretaliated ones (difference p = 0.074).
- The 2-year differential changes by -8.9 and -3.2 bp (difference p = 0.158).
- On the day itself, equities fell and the VIX rose after retaliated announcements but not after unretaliated ones.
- Part of the early attenuation in unadjusted exchange rates is therefore a yield effect, which the adjusted estimates remove.

### 4.2 Does the timing of retaliation explain the dynamics?

**When did retaliation arrive?**

| U.S. event | time (ET) | τ̄ | Foreign | Type | Lag, fixings | Earlier signal |
|---|---|---|---|---|---|---|
| 2018‑03‑01 | 12:17 | +0.52 | EU, 03-07, n/a | new measure | +3 | 2 Mar: Juncker names Harley-Davidson, bourbon and jeans |
| 2018‑04‑03 | 17:00 | +0.16 | China, 04-04, 03:50 | new measure | 0 |  |
| 2018‑07‑06 | 00:01 | +0.12 | China, 07-06, 00:34 | implementation | 0 | 15 Jun: list announced |
| 2018‑08‑01 | n/a | +0.68 | China, 08-03, 08:30 | new measure | +1 |  |
| 2018‑08‑07 | 17:21 | +0.05 | China, 08-08, 08:39 | new measure | 0 |  |
| 2018‑08‑23 | 00:01 | +0.05 | China, 08-23, 00:01 | implementation | 0 | 8 Aug: list announced |
| 2018‑09‑17 | 18:57 | +0.67 | China, 09-18, 09:08 | new measure | 0 | 3 Aug: list threatened |
| 2018‑09‑24 | 00:01 | +0.27 | China, 09-24, 00:01 | implementation | 0 | 18 Sep: announced |
| 2019‑05‑06 | 12:08 | +0.41 | China, 05-13, 08:07 | new measure | +5 | 8 May: ministry threatens countermeasures (repeated 10 May) |
| 2019‑05‑10 | 00:01 | +0.41 | China, 05-13, 08:07 | new measure | +1 | 8 May: ministry threatens countermeasures (repeated 10 May) |
| 2019‑05‑30 | 19:30 | +0.36 | China, 05-31, 12:00 | implementation, not a response | 0 | 13 May: announced |
| 2019‑08‑23 | 17:00 | +0.76 | China, 08-23, 07:52 | new measure, not a response | -1 |  |
| 2019‑09‑11 | 19:17 | -0.18 | China, 09-11, 06:14 | exemption, not a response | -1 |  |
| 2020‑08‑06 | n/a | +0.01 | Canada, 08-06, n/a | new measure | 0 |  |
| 2020‑09‑15 | n/a | -0.01 | Canada, 09-15, n/a | withdrawal | 0 |  |

*Table 4. Foreign announcements matched to the 15 retaliated U.S. events. Lag: number of noon fixings between the first fixing after the U.S. news and the first fixing after the foreign news. New York time; n/a = not verified. Sources: `inputs/cs_retaliation_times_2018.csv`.*

- **Most retaliation shares a window with the U.S. news.** Eight of the 12 responses have a lag of zero. With daily data their effect cannot be separated from that of the U.S. announcement.
- **Three events marked as retaliated were not followed by a response.** On 30 May 2019 (the Mexico threat), the nearest foreign action was China implementing measures announced on 13 May. On 23 August and 11 September 2019 the Chinese announcement came *before* the U.S. one.
- **Three responses only implemented measures already announced** (July, August and September 2018).
- **Four events have new retaliation in a later window:** 1 March 2018, 1 August 2018, and 6 and 10 May 2019, which share one retaliation date. All evidence that separates the two announcements rests on these.

**When does the attenuation appear?**

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/fig3_timing.png"><figcaption><b>Figure 3.</b> Average-protection responses over the first 20 fixings and the arrival of retaliation (financially adjusted).</figcaption></figure>

| Sample | fixing 0 | 1–5 | 6–10 | 11–20 | 6–10 minus 0 | 11–20 minus 6–10 |
|---|---|---|---|---|---|---|
| Dated at first fixing (timing baseline) | +0.11 (0.37) | -0.03 (0.63) | -0.23 (0.81) | -1.38 (0.86) | -0.35 (0.68) | -1.15** (0.45) |
| Dated by announcement day | -0.35 (0.23) | -0.20 (0.61) | -0.36 (0.86) | -1.50 (0.90) | -0.01 (0.77) | -1.14** (0.54) |
| Re-dated only where the time is verified | -0.07 (0.39) | +0.04 (0.60) | -0.24 (0.80) | -1.37 (0.92) | -0.18 (0.69) | -1.13** (0.48) |
| Retaliated events: new foreign measures only | -0.56 (0.56) | -1.30 (0.92) | -0.44 (1.59) | -2.19 (1.73) | +0.12 (1.42) | -1.75** (0.67) |
| Retaliated events: same-fixing responses only | +0.17 (0.45) | +0.02 (0.90) | -0.65 (0.97) | -1.93*** (0.65) | -0.82 (0.70) | -1.28** (0.49) |
| Without implementation dates | +0.36 (0.31) | -0.09 (0.77) | -0.34 (0.93) | -1.82* (1.04) | -0.70 (0.77) | -1.48** (0.57) |
| Controlling for later U.S. tariffs | +0.11 (0.37) | -0.03 (0.63) | -0.21 (0.83) | -1.29 (0.88) | -0.33 (0.70) | -1.08** (0.44) |
| Without 23 May 2018 | +0.09 (0.45) | +0.22 (0.74) | +0.02 (0.96) | -1.33 (1.17) | -0.07 (0.75) | -1.35** (0.57) |
| Without 1 March 2018 | +0.21 (0.36) | +0.10 (0.63) | -0.05 (0.83) | -1.09 (0.86) | -0.26 (0.71) | -1.04** (0.46) |
| Without August–September 2019 | -0.26 (0.48) | -0.65 (0.84) | -0.62 (1.42) | -1.38 (1.57) | -0.36 (1.24) | -0.77 (0.55) |

*Table 5. δavg by fixing range and its change between ranges. Standard errors of the changes use the covariance across horizons.*

- **No significant difference while retaliation arrives.** δavg is +0.11 at the first fixing, -0.03 over fixings 1–5 and -0.23 over fixings 6–10. It does not become significantly more negative once retaliation is known: the change from the first fixing to 6–10 is -0.35 (p = 0.612).
- **The slope difference grows later.** From fixings 6–10 to 11–20 it changes by -1.15 (p = 0.014).
  - It survives controls for later U.S. tariffs and dropping implementation dates or the largest event.
  - It is insignificant without August–September 2019 (p = 0.174) and in unadjusted data (p = 0.299).
  - The horizons were compared after seeing the path, so the p-value overstates the evidence.
- **It is a difference in slopes, not in levels.** It compares large with small retaliated announcements. At a typical tariff size the gap between the groups is insignificant and changes sign: it is positive at fixings 6–10 (significantly so for small tariffs) and negative at 11–20 (Table 6). After retaliated escalations the dollar was on average *higher* at fixings 11–20 than before the news.

| Fixing-aligned, adjusted | h = 0 | h 1–5 | h 6–10 | h 11–20 | h 21–40 | h 41–60 |
|---|---|---|---|---|---|---|
| Unretaliated escalations, mean change (%), n = 12 | +0.04 (0.13) | -0.00 (0.20) | +0.14 (0.23) | +0.52 (0.29) | +1.21 (0.28) | +1.67 (0.46) |
| Retaliated escalations, mean change (%), n = 10 | +0.06 (0.08) | +0.18 (0.10) | +0.51 (0.18) | +0.30 (0.28) | +0.76 (0.41) | +1.25 (0.48) |
| Fitted gap at τ̄ = 0.2 pp | +0.04 (0.10) | +0.13 (0.15) | +0.43** (0.17) | +0.09 (0.20) | -0.28 (0.33) | -0.55 (0.54) |
| Fitted gap at the mean τ̄ (0.42 pp) | +0.07 (0.09) | +0.12 (0.18) | +0.38 (0.26) | -0.21 (0.31) | -0.45 (0.43) | -0.57 (0.81) |
| Fitted gap at τ̄ = 0.7 pp | +0.10 (0.16) | +0.12 (0.32) | +0.31 (0.46) | -0.60 (0.52) | -0.68 (0.71) | -0.61 (1.30) |

*Table 6. Mean event-level changes after escalations above 0.1 pp, and the gap between retaliated and unretaliated announcements implied by M2 (d_R + τ̄·δavg). Standard errors in parentheses.*

**Was the attenuation there before retaliation was announced?** In the four events with distinct windows, the dollar moved by -0.63%, +0.34%, +0.17% and -0.19% between the U.S. and the foreign announcement. Two rises and two falls show no systematic pattern. The test is also weak: with first-fixing dating, unretaliated announcements show no appreciation over the same fixings, so there is nothing for anticipated retaliation to attenuate. A slope estimated on these four events alone is uninformative.

**What happened around the foreign announcement?**

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/fig4_realigned.png"><figcaption><b>Figure 4.</b> Broad dollar and relative responses realigned around the foreign announcement (financially adjusted).</figcaption></figure>

- **No additional broad depreciation.** After the three retaliation dates the dollar moved by +0.59% over five fixings and +0.77% over ten. Before them, after the U.S. news, it had moved by -0.04%. The rise is not unusual: 12% of random sets of non-announcement dates show a five-fixing move at least as large.
- **Two more dates give the same picture.** China also answered the U.S. announcements of 15 June 2018 and 13 August 2019, which the BoE marks as unretaliated. With them the five-fixing change is +0.48%.
- **Relative treatment shows no clear break.** The relative response is higher five fixings later after four of the five foreign announcements. It also builds after unretaliated announcements, however, and net of that path there is no clear change (Section 4.3).

**Contamination.** Windows overlap heavily.

- Within 20 fixings, 11 of the 15 retaliated announcements were followed by another U.S. tariff announcement (Appendix A5).
- Every separable retaliation date except 18 June 2018 shares its window with other major news: the Cohn resignation, U.S. payrolls, Trump's tweets, or Powell at Jackson Hole.
- No single event drives the slope difference at fixings 11–20. Deleting one event at a time moves it between −2.0 and −1.1.

### 4.3 Relative treatment: what does the theory predict?

That relative treatment stays positive after retaliation is not by itself a test of the theory. The manuscript's symmetric benchmark makes sharper predictions.

**Restrictions.** Country A taxes partner B, and B matches a fraction γ of the increase. The manuscript's bilateral and effective responses (Section 4.1, "Retaliation and trade wars") imply, for N countries:

- *Relative treatment:* δrel = γ(λrel − λavg)/(N−1). Retaliation **reduces** relative treatment if λavg > λrel, **increases** it if λrel > λavg, and leaves it unchanged if they are equal. The expression is also −γ times A's unilateral response against a bystander.
- *Average protection:* δavg = −γ[λavg + N(N−2)λrel]/(N−1). This is negative whenever both coefficients are positive, and always larger in absolute value than δrel.
- *Full matching (γ = 1):* the A–B rate does not move, so λavg(1) and λrel(1) have **opposite signs**. λrel(1) stays positive if λrel/λavg > 1/N.

These were checked against the manuscript's equations, and numerically by adding up the responses to each country's tariffs. They hold in the report's sign convention too. Only signs and orderings are compared with the data, and nothing is imposed in estimation: R does not measure γ, and the countries are not symmetric.

**Does the sign of δrel match?**

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/fig_theory.png"><figcaption><b>Figure 5.</b> The retaliation interaction for relative treatment: predicted sign and estimate, 2018–20 (financially adjusted).</figcaption></figure>

| Dating | Horizon | λavg(0) | λrel(0) | λrel(0) − λavg(0) | predicted δrel | δrel | signs agree | p: same / opposite |
|---|---|---|---|---|---|---|---|---|
| Announcement day | h = 0 | +0.23 (0.09) | +0.00 (0.02) | -0.22** (0.10) | − | -0.007 (0.029) | yes | 0.40 / 0.60 |
|  | h 1–5 | +0.23 (0.28) | +0.08 (0.06) | -0.15 (0.32) | − | +0.001 (0.068) | no | 0.51 / 0.49 |
|  | h 6–10 | +0.18 (0.34) | +0.14 (0.06) | -0.03 (0.38) | − | -0.063 (0.078) | yes | 0.47 / 0.53 |
|  | h 11–20 | +0.55 (0.25) | +0.17 (0.06) | -0.38 (0.26) | − | -0.059 (0.088) | yes | 0.25 / 0.75 |
|  | h 21–40 | +0.49 (0.66) | +0.22 (0.13) | -0.28 (0.76) | − | -0.053 (0.154) | yes | 0.37 / 0.63 |
|  | h 41–60 | -0.17 (1.88) | +0.26 (0.18) | +0.43 (2.04) | + | -0.042 (0.190) | no | 0.58 / 0.42 |
| First fixing | h = 0 | -0.01 (0.08) | +0.07 (0.04) | +0.08 (0.09) | + | -0.005 (0.055) | no | 0.54 / 0.46 |
|  | h 1–5 | +0.00 (0.28) | +0.11 (0.06) | +0.10 (0.31) | + | -0.015 (0.079) | no | 0.57 / 0.43 |
|  | h 6–10 | -0.02 (0.30) | +0.15 (0.06) | +0.17 (0.33) | + | -0.070 (0.077) | no | 0.70 / 0.30 |
|  | h 11–20 | +0.34 (0.24) | +0.19 (0.06) | -0.15 (0.26) | − | -0.069 (0.097) | yes | 0.29 / 0.71 |
|  | h 21–40 | +0.27 (0.62) | +0.23 (0.13) | -0.04 (0.72) | − | -0.057 (0.155) | yes | 0.48 / 0.52 |
|  | h 41–60 | -0.45 (1.75) | +0.28 (0.18) | +0.72 (1.90) | + | -0.050 (0.194) | no | 0.60 / 0.40 |

*Table 7. Predicted sign of δrel (from the coefficients for unretaliated announcements) and estimate. p (same): evidence that the two signs agree; p (opposite): evidence that they differ. Each is the larger of the two one-sided p-values, so a small value needs both signs to be clear.*

- **The prediction depends on how the news is dated.** By announcement day, λavg(0) exceeds λrel(0) up to day 40, so retaliation should *reduce* relative treatment. δrel is indeed negative at days 6–40, and about zero before. By first fixing, the ordering reverses over the first ten fixings, so retaliation should *increase* it, while the estimate is slightly negative. The signs agree again from fixings 11–20.
- **The only significant gap is not usable.** It is the same-day gap by announcement day (-0.22, p = 0.037), which comes from movement before the news (Section 3).
- **Agreement is never significant, and neither is disagreement.** At days 11–20, where both datings agree on a negative sign, p (same) is 0.25 by announcement day and 0.29 by first fixing. Sampling error in λrel(0) enters the gap and δrel with opposite signs, which tilts the comparison towards disagreement.
- **The predicted effect is too small to detect.** With 14 partners, even full matching would change relative treatment by at most about 0.03 through day 20, and by 0.1 with only four effective partners. The standard error of δrel is 0.03 on the day and 0.09 at days 11–20. This is a statement about power, not a restriction used in estimation.

**Does relative treatment change when retaliation arrives?** No change can be detected.

- *Across horizons.* δrel is -0.01 at the first fixing, -0.02 at fixings 1–5 and -0.07 at fixings 6–10, after all retaliation has arrived. The change from the first fixing to 6–10 is -0.06 (p = 0.216), and there is none afterwards. A constant δrel is not rejected (p = 0.563).
- *Timing compared with average protection.* This small drift comes right after retaliation, whereas the drop in δavg comes at fixings 11–20. The theory attributes both to the same news, so they should move together. The point estimates do not.
- *Same-window events.* Where retaliation falls in the same fixing window as the U.S. news, its effect should be there from the first fixing. δrel is then +0.02 (standard error 0.08).
- *Around separate foreign announcements.* Net of the path after unretaliated announcements, the relative response over five fixings changes by +0.11 on average (p = 0.624), or -0.08 when events are weighted by the size of their relative tariffs (p = 0.152). The sign depends on the weighting.

**Is the joint pattern consistent with the theory?**

| Dating | Horizon | δavg (predicted −) | δrel (predicted sign) | δavg larger than δrel | λavg(1) | λrel(1) | λavg(1), λrel(1) opposite |
|---|---|---|---|---|---|---|---|
| Announcement day | h = 0 | -0.35 (0.23) | -0.01 (0.03)  [−] | yes | -0.12 (0.21) | -0.00 (0.01) | no |
|  | h 1–5 | -0.20 (0.61) | +0.00 (0.07)  [−] | yes | +0.03 (0.54) | +0.08** (0.04) | no |
|  | h 6–10 | -0.36 (0.86) | -0.06 (0.08)  [−] | yes | -0.19 (0.80) | +0.08* (0.05) | yes |
|  | h 11–20 | -1.50 (0.90) | -0.06 (0.09)  [−] | yes | -0.95 (0.87) | +0.11* (0.06) | yes |
|  | h 21–40 | -1.11 (1.35) | -0.05 (0.15)  [−] | yes | -0.62 (1.17) | +0.16** (0.08) | yes |
|  | h 41–60 | -0.66 (2.16) | -0.04 (0.19)  [+] | yes | -0.83 (1.08) | +0.22*** (0.07) | yes |
| First fixing | h = 0 | +0.11 (0.37) | -0.01 (0.06)  [+] | yes | +0.10 (0.36) | +0.06* (0.04) | no |
|  | h 1–5 | -0.03 (0.63) | -0.02 (0.08)  [+] | yes | -0.02 (0.56) | +0.09 (0.06) | yes |
|  | h 6–10 | -0.23 (0.81) | -0.07 (0.08)  [+] | yes | -0.25 (0.75) | +0.08 (0.05) | yes |
|  | h 11–20 | -1.38 (0.86) | -0.07 (0.10)  [−] | yes | -1.04 (0.82) | +0.13* (0.07) | yes |
|  | h 21–40 | -0.80 (1.26) | -0.06 (0.16)  [−] | yes | -0.53 (1.09) | +0.17** (0.08) | yes |
|  | h 41–60 | -0.13 (1.99) | -0.05 (0.19)  [+] | yes | -0.58 (0.97) | +0.23*** (0.08) | yes |

*Table 8. Joint pattern of the two channels. Standard errors in parentheses; two-sided stars. In brackets: predicted sign of δrel. The opposite-sign condition applies to full matching only.*

| Prediction | Evidence | Assessment |
|---|---|---|
| δavg < 0 | Negative at every range by announcement day, and at all but the first fixing when dated by fixing; close to zero until fixings 11–20 | Sign consistent; timing later than predicted |
| Sign of δrel = sign of λrel(0) − λavg(0) | Agrees at four of six ranges by announcement day and two of six by first fixing | Not determined |
| δavg larger in absolute value than δrel | Holds at every range, but the early δavg estimates are themselves near zero and imprecise | Consistent |
| λavg(1) and λrel(1) of opposite sign (full matching) | Holds from days 6–10 by announcement day and from fixings 1–5 by first fixing; λavg(1) is never significant | Consistent; weak |
| λrel(1) > 0 | Holds at every range after the first | Consistent |

- **What fits.** The theory says that retaliation works mainly through average protection and leaves relative treatment largely intact. At fixings 11–20 all five predictions hold under both datings.
- **What does not fit.** λrel(0) is clearly positive within the first ten fixings, when retaliation is already known. The theory then implies a negative δavg at that point, but the estimate is close to zero, although with a wide interval.
- **Limits.** The pattern is compatible with the theory but not a confirmation, because it would also arise if retaliation had no effect and the estimates were noisy. The mapping also needs the retaliating partner to be the relatively targeted one. This holds for 13 of the 15 retaliated events; the exceptions are the 2018 metals tariffs (EU) and the Mexico threat (China). Finally, if retaliation was expected for "unretaliated" announcements too, λ(0) is not the no-retaliation response.

### 4.4 Which explanation fits?

| Explanation | Prediction | Evidence |
|---|---|---|
| 1. Retaliation is anticipated at the U.S. announcement | Attenuation at the first fixing | Not found: δavg = +0.11 (90% interval [-0.51, 0.74]). The interval is wide and there is no initial appreciation to attenuate, so this is only weak evidence against |
| 2. The retaliation announcement is itself news | Further attenuation or reversal at fixings 0–5 and around the foreign date | Not found: no significant change by fixings 6–10, and the dollar rose after retaliation; relative treatment shows no detectable change either |
| 3. Other developments or sampling uncertainty | Differences not tied to either announcement | Fits best: the slope difference appears one to three weeks later, when most windows contain further tariff news, and is insignificant at a typical tariff size |

A slow reaction to retaliation, or to the escalation that followed it, cannot be excluded. Nothing in the timing points to it specifically.

## 5. 2025: broad-based tariffs, expected retaliation and exchange rates

The 2018–20 coefficients are not applied to 2025. Tariff changes were up to ten times larger, hit most partners at once and were often reversed.

**Adjustment in 2025.** The 2018–20 loadings are applied to daily 2025 rates, with yields, VIX and equity data extended to 31 July 2025. Two limits matter.

- *Intraday moves cannot be adjusted*, because the database has no intraday partner yields or VIX. The 3-hour moves are labelled unadjusted.
- *Normal comovement broke down.* The loadings explain 23% of daily changes in the broad dollar in 2022–24 but none in 2025, with or without announcement windows. Re-estimating them on 2022–24 changes little (Appendix A7). The adjusted series therefore shows how far the dollar departed from its usual relation to yields and risk, not a clean trade component.

### 5.1 Broad exchange-rate movements

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/fig5_2025_chronology.png"><figcaption><b>Figure 6.</b> Exchange-rate movements during the 2025 tariff episode.</figcaption></figure>

| Phase (noon to noon) | Equal-wtd | Trade-wtd | Majors | EM/comm. | CNY | EUR | JPY | MXN | USD up vs |
|---|---|---|---|---|---|---|---|---|---|
| Jan 2 - Apr 2: escalation before Liberation Day | -1.34 | -1.28 | -1.68 | -1.34 | +0.00 | -2.73 | +1.34 | -1.12 | 4 of 14 |
| Apr 2-8: Liberation Day to the eve of China 104% | -0.96 | -1.45 | -1.44 | -0.86 | +0.12 | -0.35 | -2.09 | -4.53 | 4 of 14 |
| Apr 8-10: China 104%, then pause (China 125%) | -1.01 | -0.97 | -3.02 | -0.21 | -0.12 | -3.91 | -2.99 | +1.42 | 5 of 14 |
| Apr 10-21: broad depreciation | -2.72 | -2.89 | -3.38 | -2.69 | -0.34 | -3.73 | -2.89 | -5.54 | 0 of 14 |
| Apr 21-May 13: partial recovery, Geneva | +1.45 | +2.09 | +3.24 | +0.89 | -0.65 | +3.60 | +3.73 | +4.30 | 12 of 14 |
| May 13-Jul 31: letters and deals | +1.18 | +1.10 | +0.98 | +1.36 | +0.41 | -0.22 | +4.09 | +1.17 | 10 of 14 |

*Table 9. Financially adjusted USD changes (%) by phase; + = USD appreciation. Unadjusted changes are in Appendix A7.*

- **The adjusted dollar fell in every phase up to 21 April.** The cumulative decline is about 6% against the equal-weighted basket and 9.5% against the major currencies.
- **Liberation Day to 8 April:** -0.96%. In a sell-off of this kind the dollar would normally have gained. It did not gain what normal comovement implies.
- **The largest decline followed the pause**: -2.72% from 10 to 21 April, against all 14 currencies.
- **A little under half was recovered by the end of July.**

### 5.2 Major announcements

| Announcement | Δτ̄ (pp) | Broad $ adjusted | Majors adjusted | EM/comm. adjusted | Broad $ 3h, unadjusted | Retaliation expectations at the time |
|---|---|---|---|---|---|---|
| **Jan 31: CA/MX 25% and CN 10% confirmed**. 25% on Canada and Mexico (10% energy), 10% on China from Feb 1 | +3.9 | +0.05 | +0.01 | +0.09 | +0.43 | [ATE] Canada announced C$155bn of counter-tariffs the next evening; Mexico and China pledged countermeasures; the EU, not yet targeted, said it would 'respond firmly'. |
| **Feb 3: CA/MX 30-day pauses**. Canada and Mexico tariffs paused 30 days for border pledges (China 10% takes effect) | -1.4 | -0.66 | -0.51 | -0.80 | -0.23 | [X] Pause read as temporary relief; analysts expected the EU to be targeted next. Mexico pause (10:28) and Canada pause (16:41) fall in different H.10 windows. |
| **Feb 9: 25% steel/aluminium on all origins**. Section 232 steel and aluminium at 25%, exemptions revoked | +0.4 | +0.00 | -0.08 | +0.03 | +0.30 | [–] No evidence dated at the announcement was collected. At implementation (Mar 12) the EU (EUR26bn) and Canada retaliated, while the UK and (reportedly) Australia declined (rows 14-16). |
| **Feb 27: Mar 4 start and +10pp on China confirmed**. CA/MX 25% confirmed for Mar 4; China raised to 20% | +0.7 | +0.39 | +0.53 | +0.34 | +0.36 | [TE] Expectations evidence is dated at implementation (Mar 4): Canada and China retaliated the same day and Mexico threatened to. |
| **Mar 3: 'no room left' for Canada/Mexico**. Confirms CA/MX 25% from Mar 4 | +3.2 | -0.21 | -0.65 | -0.01 | +0.06 | [ATE] Canada announced retaliation the same evening and China the next morning (separate units); Mexico conditional threat. |
| **Mar 6: USMCA-compliant goods exempted**. Exemption for USMCA-compliant goods until Apr 2 | -1.3 | -0.13 | +0.04 | -0.20 | +0.03 | [X] Mexico said the exemption made its retaliation unnecessary; an exemption removed a planned retaliation. |
| **Mar 26: 25% on autos (all origins)**. Section 232 autos and parts at 25% | +2.3 | -0.22 | -0.44 | -0.13 | +0.14 | [TE] Carney promised a response, Ishiba kept 'all options' open, the EU would assess; Trump threatened 'far larger' tariffs on coordinated EU-Canada retaliation. |
| **Apr 2: 'Liberation Day' reciprocal tariffs**. 10% baseline on all partners plus country-specific rates up to 50% | +20.1 | -1.30 | -1.64 | -1.30 | +0.03 | [TEX] Canada, China and the EU were expected to retaliate (EU 'strong plan'); Mexico, the UK and most of Asia were not. Bessent: 'do not retaliate', the rates are a 'high watermark'. Korea chose talks. Canada's auto counter-tariffs followed on Apr 3 and China's 34% on Apr 4. |
| **Apr 8: China rate to 104% confirmed**. Additional 50pp on China | +3.6 | -0.03 | -2.13 | +0.86 | +0.07 | [EX] Aimed only at China; about 70 countries were queuing for talks and Korea refused to join China. China's 84% followed the next morning (separate unit). |
| **Apr 9: 90-day pause; China to 125%**. Reciprocal rates above 10% paused for 90 days; China raised to 125% | -6.9 | -0.98 | -0.90 | -1.07 | -0.48 | [X] Pause explicitly conditioned on non-retaliation; the EU suspended its just-approved countermeasures the next day. Same announcement escalated against China. |
| **Apr 11: electronics exemption**. Smartphones, computers and chips exempted from reciprocal tariffs | -3.0 | -0.11 | -0.39 | -0.04 | +0.03 | [X] Read as a significant softening of the China conflict. |
| **May 12: Geneva US-China truce**. US cuts China rate from 145% to 30%, China from 125% to 10% for 90 days | -6.4 | +1.10 | +1.57 | +1.06 | +0.65 | [X] Bilateral de-escalation; recession odds cut (JPMorgan, Goldman). |
| **Jul 12: 30% letters to the EU and Mexico**. Letters setting 30% from Aug 1 | +0.9 | +0.16 | +0.19 | +0.18 | +0.03 | [–] No evidence dated at the announcement was collected; the EU's EUR93bn countermeasure package was in place but suspended (row 66). |
| **Jul 27: US-EU Turnberry deal**. 15% on most EU goods instead of the threatened 30% | -1.1 | +0.45 | +0.62 | +0.41 | +0.01 | [X] Removed the largest remaining retaliation threat (EUR93bn list). |

*Table 10. Major 2025 announcements. Adjusted moves run from the last noon fixing before to the first after the announcement, and several announcements share a window. Δτ̄: equal-weighted change in U.S. tariffs. Codes, as documented at the time: A retaliation announced; T threatened; E expected; X exemptions or de-escalation expected or delivered. Evidence: `tariff_followup/inputs/narrative_evidence.csv`.*

### 5.3 Comparison with 2018–20

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/fig6_episodes.png"><figcaption><b>Figure 7.</b> Broad dollar responses to U.S. tariff escalations: 2018–20 by retaliation status and 2025 (financially adjusted).</figcaption></figure>

In both episodes windows start at the last fixing before the news (other weights and unadjusted versions in Appendix A7).

- **First fixing.** No group shows a clear broad move: +0.04% (unretaliated), +0.13% (retaliated) and -0.13% (2025).
- **Five fixings later** the groups separate, but not as a retaliation story would predict. The dollar moved by +0.47% after retaliated 2018–20 escalations and -0.76% after 2025 escalations.
- **The earlier version's reading is withdrawn.** It said that 2025 resembled retaliated rather than unretaliated 2018–20 announcements on the day. That rested on day-0 windows that mostly closed before the news.

### 5.4 Expected retaliation

The contemporaneous record shows that retaliation by several partners was announced, threatened or expected around the main U.S. announcements from February to early April (Table 10).

- *Announced within hours:* Canada (1 February, 4 March, 3 April), China (4 February, 4 March, 4, 9 and 11 April) and the EU (12 March).
- *Expected at Liberation Day:* press coverage expected Canada, China and the EU to respond, and U.S. officials warned against it.
- *The opposite also mattered:* from 3 April many partners chose negotiation, and the 9 April pause was conditioned on not retaliating.

The record supports the view that *U.S. announcements* raised expectations of retaliation by several partners. It does not show that *Chinese retaliation* raised expectations about others.

**Does the 2018–20 timing evidence strengthen this reading?** No.

- 2018–20 shows neither attenuation at the U.S. announcement nor a dollar decline when retaliation was announced. It offers no mechanism that could be carried to 2025.
- It does not refute the reading either. Retaliation in 2018–20 was mostly bilateral, while in 2025 it was threatened by many partners at once.

**Competing explanations** are documented for the same dates: erosion of the dollar's haven role, the U.S. growth scare and Fed repricing, Treasury-market stress (7–9 April), euro-area fiscal news (4–5 March) and doubts that the tariffs would last. The breakdown of normal comovement fits haven erosion at least as well as anticipated retaliation. No expectations parameter is estimated, and anticipated retaliation is not independently identified.

### 5.5 Relative treatment in 2025

| Horizon | λrel 2018–20 | λrel 2025 | λavg 2018–20 | λavg 2025 |
|---|---|---|---|---|
| h = 0 | +0.00 (0.01) | +0.004 (0.003) | +0.15 (0.12) | +0.015 (0.024) |
| h 1–5 | +0.08** (0.03) | +0.018*** (0.003) | +0.21 (0.18) | -0.014 (0.059) |
| h 6–10 | +0.11*** (0.04) | +0.016 (0.011) | +0.29 (0.20) | -0.088* (0.050) |
| h 11–20 | +0.14*** (0.04) | +0.010 (0.006) | +0.29 (0.38) | -0.072*** (0.019) |

*Table 11. Financially adjusted daily panels (M1), dated by announcement day: 2 January – 11 April 2025 and 2018–20.*

- **Positive, but roughly one-fifth of the 2018–20 size per pp at days 1–5 and less later.** Across noon windows with a U.S. tariff change the estimate is +0.017 (p = 0.023). It is insignificant without China-only changes (p = 0.219).
- **Interpretation.** A smaller coefficient need not mean weaker transmission. Announced rates in 2025 were a poor guide to expected treatment, because negotiations, pauses and exemptions were expected for many partners.

## 6. Implications for the paper

**Answers to the five questions**

1. *How strong and persistent are the two channels after financial adjustment?* Relative treatment is about +0.14% per pp after two to four weeks and persists to day 60. Average protection has positive point estimates of 0.2–0.3 for about 20 days. They are not statistically distinguishable from zero and are smaller when the news is dated at the first fixing.
2. *Does retaliation primarily affect average protection while preserving relative treatment?* Relative treatment is preserved. The effect on average protection is suggestive at best: a lower slope at days 11–20, with no significant gap at a typical tariff size. The theory predicts this division, but the direction in which retaliation shifts relative treatment cannot be determined from the data.
3. *Does the timing of the attenuation align with the arrival of retaliation news?* No. Retaliation arrives within 5 fixings, mostly in the same window. The attenuation appears at fixings 11–20.
4. *Is there evidence that retaliation was already anticipated?* No, but with four usable events the test has little power.
5. *Does the timing evidence strengthen the 2025 interpretation?* No. That interpretation rests on the narrative record.

**Can be stated with statistical support**

- Relative tariff treatment appreciates the dollar against more heavily tariffed partners, persistently, and continues to do so after retaliated announcements.
- U.S. tariff announcements lowered short-term U.S. yields relative to partners.

**Suggestive**

- Average protection is associated with a broadly stronger dollar for some weeks, net of normal financial comovement.
- Larger retaliated announcements are followed by a weaker dollar after two to four weeks.
- Long-term yield differentials fell more after retaliated announcements.
- Relative treatment was positive but much smaller per pp in 2025.

**Should not be stated**

- That unretaliated tariffs appreciate the dollar broadly on impact.
- That retaliation announcements reversed the dollar's response.
- That the estimated δrel confirms, or rejects, the predicted effect of retaliation on relative treatment.
- That 2018–20 shows markets anticipating retaliation, or supports this reading of 2025.

**Proposed narrative for the empirical section**

> We use U.S. tariff announcements in 2018–20 to separate average protection from relative treatment, and study exchange rate movements net of their normal comovement with yields, equity prices and volatility. Relative treatment is the robust channel: a tariff on one partner appreciates the dollar against that partner relative to others, from the first fixing after the news and for at least 60 business days (statistically supported). It continues to operate after announcements that met with retaliation (statistically supported). The response to average protection is positive but imprecise, so the data neither establish nor reject the broad appreciation the framework predicts (suggestive). After two to four weeks, larger retaliated announcements are followed by a weaker dollar, as the framework would suggest. This difference does not emerge when retaliation is announced, however, and is not significant at a typical tariff size (suggestive). Most retaliation fell in the same daily window as the U.S. measure, so daily data cannot separate its anticipation from its arrival. In the framework, retaliation acts mainly on average protection and changes relative treatment only slightly, in a direction that depends on which channel is stronger. The estimates are compatible with this pattern, but the predicted change in relative treatment is too small to verify (interpretation).
>
> In 2025 tariffs on most partners changed at once, with retaliation widely threatened. The dollar fell relative to what its usual relation to yields and risk implies (descriptive). The framework offers one reading, in which expected multilateral retaliation offsets the gain from average protection. The evidence does not favour it over haven erosion or doubts about U.S. growth and policy (interpretation; not identified). Relative treatment remains visible but is much smaller per point of announced tariff, as would be expected if announced rates were a noisy guide to expected treatment (suggestive).

**What would help.** Intraday exchange rates around the 2018–20 announcements would separate U.S. from foreign news in the eight same-window events, which is the main limit of this design.

## Appendix

### A1. Robustness of the key 2018–20 statistics

| Statistic | Base | First fixing | First fixing, verified | Author db | Trade wts | News only | R targeted | R window | R narr. | Loadings 2014–17 | Loadings ex Covid | No lags |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| λavg, impact | +0.15 | +0.03 | +0.04 | +0.14 | +0.05 | +0.15 | = | = | = | +0.18* | +0.17* | +0.17 |
| λavg, 1-5 | +0.21 | +0.06 | +0.10 | +0.23 | +0.14** | +0.25* | = | = | = | +0.30* | +0.25* | +0.16 |
| λavg, 11-20 | +0.29 | +0.13 | +0.17 | +0.25 | +0.22* | +0.40 | = | = | = | +0.25 | +0.29 | +0.31 |
| λrel, impact | +0.00 | +0.07*** | +0.07*** | -0.01 | +0.01 | +0.00 | = | = | = | +0.00 | +0.00 | +0.00 |
| λrel, 11-20 | +0.14*** | +0.16*** | +0.16*** | +0.15*** | +0.16*** | +0.13*** | = | = | = | +0.14*** | +0.14*** | +0.14*** |
| λrel, 41-60 | +0.24*** | +0.25*** | +0.25*** | +0.23** | +0.24*** | +0.23*** | = | = | = | +0.26*** | +0.23*** | +0.21*** |
| λavg(0), impact | +0.23*** | -0.01 | +0.02 | +0.23** | +0.13** | +0.24*** | +0.21** | +0.21** | +0.20** | +0.26*** | +0.25*** | +0.26*** |
| λavg(0), 11-20 | +0.55** | +0.34* | +0.37* | +0.50* | +0.43** | +0.64** | +0.53** | +0.54** | +0.38 | +0.50** | +0.53** | +0.57** |
| δavg, impact | -0.35* | +0.11 | -0.07 | -0.37* | -0.16** | -0.36** | -0.45** | -0.46** | -0.32 | -0.35* | -0.34* | -0.42** |
| δavg, 1-5 | -0.20 | -0.03 | +0.04 | -0.08 | -0.08 | -0.24 | -0.20 | -0.21 | -0.20 | -0.16 | -0.20 | -0.33 |
| δavg, 11-20 | -1.50* | -1.38* | -1.37* | -1.43* | -0.48* | -1.20 | -1.41* | -1.41* | -0.79 | -1.38* | -1.42* | -1.54** |
| λavg(1), 11-20 | -0.95 | -1.04 | -1.00 | -0.93 | -0.05 | -0.55 | -0.88 | -0.86 | -0.42 | -0.88 | -0.89 | -0.97 |
| λrel(0), 11-20 | +0.17*** | +0.19*** | +0.19*** | +0.20*** | +0.24*** | +0.17*** | +0.17*** | +0.13*** | +0.15*** | +0.17** | +0.18*** | +0.18*** |
| λrel(1), 11-20 | +0.11** | +0.13** | +0.13** | +0.10* | +0.09* | +0.09* | +0.11** | +0.15** | +0.13* | +0.12** | +0.10** | +0.10** |
| δrel, 11-20 | -0.06 | -0.07 | -0.07 | -0.10 | -0.15 | -0.08 | -0.06 | +0.03 | -0.02 | -0.05 | -0.07 | -0.09 |

*Financially adjusted throughout. Stars: one-sided for λ > 0 and δavg < 0, two-sided for λavg(1) and δrel. "=": does not depend on the classification. Verified times: re-dates only events with a documented time. Author database: the authors' own events and markers. New information only: implementation dates carry no shock. The alternative R rules are described in Appendix A8. The last three sets estimate the financial loadings on 2014–17, without February–June 2020, and without lagged factors.*

With trade weights, the slope difference at days 11–20 is about a third of the baseline.

### A2. Unadjusted results and the financial adjustment

*Unadjusted counterpart of Table 2, dated by announcement day*

|  | h = 0 | h 1–5 | h 6–10 | h 11–20 | h 21–40 | h 41–60 |
|---|---|---|---|---|---|---|
| **No interaction (M1)** |  |  |  |  |  |  |
| λavg | +0.15 (0.10) | +0.09 (0.17) | +0.13 (0.18) | +0.31 (0.22) | +0.35 (0.48) | -0.02 (0.72) |
| λrel | +0.00 (0.01) | +0.08** (0.04) | +0.11*** (0.04) | +0.13*** (0.04) | +0.17** (0.07) | +0.18** (0.07) |
| λavg − λrel | +0.15 (0.11) | +0.00 (0.19) | +0.02 (0.19) | +0.17 (0.23) | +0.18 (0.52) | -0.20 (0.77) |
| **Binary retaliation (M2)** |  |  |  |  |  |  |
| λavg(0): unretaliated | +0.22*** (0.07) | +0.14 (0.21) | +0.12 (0.18) | +0.55 (0.40) | +0.75*** (0.27) | +0.32 (0.72) |
| λavg(1): retaliated | -0.10 (0.17) | -0.25 (0.52) | -0.74 (0.80) | -0.92 (0.60) | -0.87 (1.14) | -0.95 (1.48) |
| δavg = λavg(1) − λavg(0) | -0.32* (0.19) | -0.39 (0.56) | -0.86 (0.82) | -1.47** (0.72) | -1.63 (1.17) | -1.27 (1.65) |
| d_R (retaliated-day intercept) | +0.03 (0.09) | +0.12 (0.21) | +0.51 (0.30) | +0.35 (0.23) | +0.13 (0.56) | +0.05 (0.63) |
| λrel(0): unretaliated | +0.00 (0.03) | +0.08 (0.07) | +0.15* (0.08) | +0.19*** (0.07) | +0.22 (0.14) | +0.21 (0.15) |
| λrel(1): retaliated | +0.00 (0.01) | +0.09** (0.04) | +0.07* (0.04) | +0.08 (0.05) | +0.12* (0.07) | +0.15** (0.07) |
| δrel = λrel(1) − λrel(0) | -0.00 (0.03) | +0.01 (0.08) | -0.08 (0.09) | -0.12 (0.09) | -0.10 (0.15) | -0.06 (0.17) |

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/figS2_unadjusted.png"><figcaption><b>Figure S2.</b> Adjusted and unadjusted responses.</figcaption></figure>

| Statistic | Outcome | h = 0 | h 1–5 | h 6–10 | h 11–20 | h 21–40 | h 41–60 |
|---|---|---|---|---|---|---|---|
| λavg (M1) | unadjusted | +0.15 (0.10) | +0.09 (0.17) | +0.13 (0.18) | +0.31 (0.22) | +0.35 (0.48) | -0.02 (0.72) |
|  | adjusted | +0.15 (0.12) | +0.21 (0.18) | +0.29 (0.20) | +0.29 (0.38) | +0.12 (0.71) | -0.60 (1.28) |
|  | difference | -0.00 (0.04) | +0.12** (0.06) | +0.16 (0.10) | -0.01 (0.24) | -0.23 (0.35) | -0.58 (0.68) |
| λrel (M1) | unadjusted | +0.00 (0.01) | +0.08** (0.04) | +0.11*** (0.04) | +0.13*** (0.04) | +0.17** (0.07) | +0.18** (0.07) |
|  | adjusted | +0.00 (0.01) | +0.08** (0.03) | +0.11*** (0.04) | +0.14*** (0.04) | +0.19*** (0.07) | +0.24*** (0.08) |
|  | difference | -0.00 (0.00) | -0.00 (0.01) | +0.00 (0.01) | +0.01 (0.02) | +0.02 (0.03) | +0.06* (0.03) |
| λavg(0) | unadjusted | +0.22*** (0.07) | +0.14 (0.21) | +0.12 (0.18) | +0.55 (0.40) | +0.75*** (0.27) | +0.32 (0.72) |
|  | adjusted | +0.23** (0.09) | +0.23 (0.28) | +0.18 (0.34) | +0.55** (0.25) | +0.49 (0.66) | -0.17 (1.88) |
|  | difference | +0.00 (0.05) | +0.09 (0.09) | +0.06 (0.23) | -0.00 (0.42) | -0.26 (0.65) | -0.48 (1.22) |
| λavg(1) | unadjusted | -0.10 (0.17) | -0.25 (0.52) | -0.74 (0.80) | -0.92 (0.60) | -0.87 (1.14) | -0.95 (1.48) |
|  | adjusted | -0.12 (0.21) | +0.03 (0.54) | -0.19 (0.80) | -0.95 (0.87) | -0.62 (1.17) | -0.83 (1.08) |
|  | difference | -0.03 (0.11) | +0.29 (0.18) | +0.55** (0.25) | -0.03 (0.45) | +0.25 (0.91) | +0.12 (1.25) |
| δavg | unadjusted | -0.32* (0.19) | -0.39 (0.56) | -0.86 (0.82) | -1.47** (0.72) | -1.63 (1.17) | -1.27 (1.65) |
|  | adjusted | -0.35 (0.23) | -0.20 (0.61) | -0.36 (0.86) | -1.50 (0.90) | -1.11 (1.35) | -0.66 (2.16) |
|  | difference | -0.03 (0.11) | +0.19 (0.20) | +0.49 (0.34) | -0.03 (0.61) | +0.51 (1.12) | +0.60 (1.74) |
| λrel(0) | unadjusted | +0.00 (0.03) | +0.08 (0.07) | +0.15* (0.08) | +0.19*** (0.07) | +0.22 (0.14) | +0.21 (0.15) |
|  | adjusted | +0.00 (0.02) | +0.08 (0.06) | +0.14** (0.06) | +0.17*** (0.06) | +0.22 (0.13) | +0.26 (0.18) |
|  | difference | +0.00 (0.01) | +0.00 (0.02) | -0.01 (0.02) | -0.02 (0.03) | -0.00 (0.03) | +0.05 (0.04) |
| λrel(1) | unadjusted | +0.00 (0.01) | +0.09** (0.04) | +0.07* (0.04) | +0.08 (0.05) | +0.12* (0.07) | +0.15** (0.07) |
|  | adjusted | -0.00 (0.01) | +0.08** (0.04) | +0.08* (0.05) | +0.11* (0.06) | +0.16** (0.08) | +0.22*** (0.07) |
|  | difference | -0.00 (0.01) | -0.01 (0.01) | +0.01 (0.02) | +0.03 (0.03) | +0.05 (0.05) | +0.07 (0.06) |
| δrel | unadjusted | -0.00 (0.03) | +0.01 (0.08) | -0.08 (0.09) | -0.12 (0.09) | -0.10 (0.15) | -0.06 (0.17) |
|  | adjusted | -0.01 (0.03) | +0.00 (0.07) | -0.06 (0.08) | -0.06 (0.09) | -0.05 (0.15) | -0.04 (0.19) |
|  | difference | -0.01 (0.01) | -0.01 (0.02) | +0.02 (0.03) | +0.06 (0.04) | +0.05 (0.06) | +0.02 (0.07) |

*Unadjusted and adjusted estimates and their difference on paired replicates.*

*Responses of financial variables by retaliation status*

| Per 1pp τ̄ | Announcements | h = 0 | h 1–5 | h 6–10 | h 11–20 |
|---|---|---|---|---|---|
| U.S. 2y yield (bp) | all | -3.5** (1.5) | -7.1*** (1.9) | -4.1* (2.4) | +3.3 (5.4) |
|  | unretaliated | -3.2* (1.7) | -7.0*** (2.1) | -3.5 (4.0) | +3.8 (11.4) |
|  | retaliated | -6.6 (4.3) | -11.6** (5.2) | -10.2 (7.1) | -1.8 (15.4) |
|  | difference | -3.4 (4.6) | -4.6 (5.6) | -6.7 (8.2) | -5.6 (19.1) |
| U.S. 10y yield (bp) | all | -2.4 (1.4) | -6.9*** (2.5) | -5.0 (3.1) | +1.2 (6.8) |
|  | unretaliated | -1.9 (2.0) | -7.8*** (2.3) | -5.7 (3.6) | -1.0 (8.0) |
|  | retaliated | -6.4 (5.2) | -11.2 (8.0) | -9.5 (7.6) | -1.8 (16.3) |
|  | difference | -4.5 (5.6) | -3.3 (8.3) | -3.7 (8.4) | -0.7 (18.1) |
| 2y differential, U.S. − partners (bp) | all | -2.9** (1.4) | -4.8*** (1.4) | -3.5* (1.7) | +1.9 (3.4) |
|  | unretaliated | -2.3 (1.5) | -4.3*** (1.5) | -2.2 (2.5) | +3.7 (9.8) |
|  | retaliated | -6.1* (3.4) | -8.6*** (3.1) | -9.7* (4.9) | -5.4 (11.7) |
|  | difference | -3.8 (3.7) | -4.3 (3.5) | -7.4 (5.5) | -9.0 (15.2) |
| 10y differential (bp) | all | -1.5 (1.5) | -2.9** (1.3) | -2.1 (2.1) | +1.2 (2.6) |
|  | unretaliated | -0.2 (1.8) | -2.4* (1.3) | -1.2 (2.1) | +1.1 (3.5) |
|  | retaliated | -6.9 (4.2) | -7.6** (3.8) | -9.5** (3.9) | -2.6 (9.5) |
|  | difference | -6.7 (4.6) | -5.2 (4.0) | -8.3* (4.5) | -3.7 (10.1) |
| VIX (points) | all | +0.6 (1.1) | +0.2 (0.6) | -0.9 (0.7) | -1.9 (1.2) |
|  | unretaliated | +0.2 (1.4) | +0.4 (0.6) | -0.4 (1.0) | -2.2 (2.2) |
|  | retaliated | +3.1** (1.5) | +1.1 (2.0) | -0.3 (1.7) | -0.3 (2.7) |
|  | difference | +2.9 (2.1) | +0.8 (2.1) | +0.0 (2.0) | +1.9 (3.4) |
| S&P 500 (%) | all | -0.5 (0.7) | -0.3 (0.4) | +0.4 (0.5) | +0.9 (0.9) |
|  | unretaliated | -0.3 (0.8) | -0.4 (0.6) | +0.1 (0.8) | +1.3 (1.1) |
|  | retaliated | -2.4** (1.0) | -0.8 (1.2) | +0.7 (1.4) | -1.0 (2.6) |
|  | difference | -2.2 (1.3) | -0.4 (1.3) | +0.6 (1.6) | -2.3 (2.8) |

*Per 1pp of τ̄; market closes, dated by announcement day; event jackknife. Relative yields across partners do not respond to relative treatment.*

### A3. Hypothesis tests and dependence-robust inference

| Hypothesis (H1) | h = 0 | 1-5 | 6-10 | 11-20 | 21-40 | 41-60 |
|---|---|---|---|---|---|---|
| λavg > 0 (M1) | 0.117 / 0.149 | 0.129 / 0.167 | 0.076 / 0.109 | 0.221 / 0.236 | 0.433 / 0.435 | 0.680 / 0.676 |
| λrel > 0 (M1) | 0.463 / 0.461 | 0.006 / 0.018 | 0.002 / 0.012 | <0.001 / 0.006 | 0.003 / 0.005 | 0.003 / 0.002 |
| λavg = λrel (M1) | 0.265 / 0.327 | 0.524 / 0.587 | 0.409 / 0.478 | 0.697 / 0.719 | 0.927 / 0.929 | 0.533 / 0.538 |
| λavg(0) > 0 | 0.006 / 0.049 | 0.206 / 0.229 | 0.304 / 0.322 | 0.015 / 0.037 | 0.228 / 0.254 | 0.535 / 0.534 |
| δavg < 0 | 0.066 / 0.068 | 0.371 / 0.358 | 0.339 / 0.313 | 0.051 / 0.054 | 0.206 / 0.231 | 0.380 / 0.389 |
| λavg(1) = 0 | 0.563 / 0.441 | 0.954 / 0.951 | 0.815 / 0.779 | 0.279 / 0.262 | 0.600 / 0.640 | 0.446 / 0.553 |
| λrel(0) > 0 | 0.422 / 0.435 | 0.074 / 0.085 | 0.013 / 0.032 | 0.004 / 0.015 | 0.056 / 0.047 | 0.076 / 0.050 |
| λrel(1) > 0 | 0.559 / 0.574 | 0.023 / 0.070 | 0.047 / 0.117 | 0.039 / 0.076 | 0.017 / 0.032 | <0.001 / 0.002 |
| δrel = 0 | 0.806 / 0.844 | 0.987 / 0.989 | 0.420 / 0.516 | 0.509 / 0.565 | 0.734 / 0.726 | 0.827 / 0.801 |

| Joint Wald test | F (event jackknife) | p | F (month-block) | p  |
|---|---|---|---|---|
| λavg = λrel jointly at h = 0, 1–5, 6–10, 11–20 | 1.12 | 0.357 | 1.55 | 0.232 |
| λavg = λrel jointly at all six ranges | 2.79 | 0.021 | 4.81 | 0.004 |
| δavg = 0 jointly at all six ranges | 1.16 | 0.344 | 1.12 | 0.392 |
| δrel = 0 jointly at all six ranges | 0.89 | 0.507 | 2.27 | 0.083 |

*p-values: event jackknife / month-block jackknife. ">" and "<" are one-sided. Dated by announcement day.*

| Statistic | Horizon | Estimate | s.e. event JK (G=49) | p | s.e. month JK (G=19) | p  | s.e. Driscoll–Kraay |
|---|---|---|---|---|---|---|---|
| λavg | impact | +0.146 | 0.121 | 0.233 | 0.136 | 0.299 | 0.085 |
| λavg | 1-5 | +0.207 | 0.181 | 0.257 | 0.208 | 0.333 | – |
| λavg | 11-20 | +0.294 | 0.379 | 0.442 | 0.400 | 0.472 | – |
| λavg | 41-60 | -0.599 | 1.275 | 0.640 | 1.290 | 0.648 | – |
| λrel | impact | +0.001 | 0.013 | 0.925 | 0.012 | 0.922 | 0.013 |
| λrel | 11-20 | +0.141 | 0.042 | 0.002 | 0.050 | 0.012 | – |
| λrel | 41-60 | +0.239 | 0.082 | 0.006 | 0.073 | 0.004 | – |
| λavg(0) | impact | +0.227 | 0.086 | 0.011 | 0.130 | 0.097 | 0.078 |
| λavg(0) | 1-5 | +0.232 | 0.280 | 0.412 | 0.306 | 0.457 | – |
| λavg(0) | 11-20 | +0.551 | 0.247 | 0.031 | 0.290 | 0.074 | – |
| δavg | impact | -0.351 | 0.229 | 0.132 | 0.225 | 0.137 | 0.201 |
| δavg | 1-5 | -0.201 | 0.608 | 0.743 | 0.542 | 0.715 | – |
| δavg | 11-20 | -1.499 | 0.901 | 0.103 | 0.885 | 0.107 | – |
| λavg(1) | impact | -0.124 | 0.213 | 0.563 | 0.157 | 0.441 | – |
| λavg(1) | 11-20 | -0.948 | 0.867 | 0.279 | 0.820 | 0.262 | – |
| λrel(0) | 11-20 | +0.171 | 0.063 | 0.009 | 0.072 | 0.030 | – |
| λrel(1) | 11-20 | +0.112 | 0.062 | 0.078 | 0.075 | 0.153 | – |
| δrel | 11-20 | -0.059 | 0.088 | 0.509 | 0.100 | 0.565 | – |
| δrel | 41-60 | -0.042 | 0.190 | 0.827 | 0.163 | 0.801 | – |

*Driscoll–Kraay standard errors use lag h + 4, do not include the loading variance and are available only at single horizons.*

### A4. Influential events and paths

| Statistic | Horizon | Full sample | Most influential event | Without it |
|---|---|---|---|---|
| λavg | impact | +0.146 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | +0.045 |
| λavg | 1-5 | +0.207 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | +0.082 |
| λavg | 11-20 | +0.294 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | +0.015 |
| λavg | 41-60 | -0.599 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | -1.827 |
| λrel | impact | +0.001 | 2018-12-03 (Added U.S. event (corrected database): delay, Planned Jan 1 increase o) | -0.005 |
| λrel | 11-20 | +0.141 | 2018-08-01 (U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%) | +0.167 |
| λrel | 41-60 | +0.239 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | +0.303 |
| λavg(0) | impact | +0.227 | 2018-07-20 (U.S. threatens to tariff all Chinese imports.) | +0.278 |
| λavg(0) | 1-5 | +0.232 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | -0.009 |
| λavg(0) | 11-20 | +0.551 | 2019-08-01 (U.S. announces 10% tariffs on all remaining Chinese exports, starting ) | +0.412 |
| δavg | impact | -0.351 | 2018-08-01 (U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%) | -0.447 |
| δavg | 1-5 | -0.201 | 2019-09-11 (China removes some tariffs; U.S. delays increase.) | -0.528 |
| δavg | 11-20 | -1.499 | 2018-08-01 (U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%) | -2.198 |
| λavg(1) | impact | -0.124 | 2018-08-01 (U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%) | -0.220 |
| λavg(1) | 11-20 | -0.948 | 2018-08-01 (U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%) | -1.647 |
| λrel(0) | 11-20 | +0.171 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | +0.198 |
| λrel(1) | 11-20 | +0.112 | 2018-08-01 (U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%) | +0.163 |
| δrel | 11-20 | -0.059 | 2018-08-01 (U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%) | -0.008 |
| δrel | 41-60 | -0.042 | 2018-05-23 (U.S. considers 25% tariffs on autos and parts.) | -0.201 |

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_consolidated/figures/figS1_differences.png"><figcaption><b>Figure S1.</b> Differences δavg,h and δrel,h.</figcaption></figure>

| h | λavg | λrel | λavg(0) | λavg(1) | λrel(0) | λrel(1) |
|---|---|---|---|---|---|---|
| 0 | +0.146 (0.121) | +0.001 (0.013) | +0.227** (0.086) | -0.124 (0.213) | +0.005 (0.025) | -0.002 (0.015) |
| 1 | +0.194* (0.100) | +0.059** (0.027) | +0.212* (0.106) | +0.173 (0.428) | +0.057 (0.050) | +0.061* (0.031) |
| 2 | +0.135 (0.152) | +0.084** (0.031) | +0.190 (0.164) | +0.151 (0.512) | +0.083 (0.055) | +0.085** (0.041) |
| 3 | +0.129 (0.183) | +0.076** (0.029) | +0.147 (0.253) | +0.106 (0.638) | +0.069 (0.052) | +0.083** (0.036) |
| 4 | +0.322 (0.294) | +0.085** (0.033) | +0.403 (0.437) | -0.179 (0.646) | +0.090 (0.057) | +0.080* (0.043) |
| 5 | +0.257 (0.224) | +0.106** (0.042) | +0.208 (0.540) | -0.095 (0.656) | +0.108 (0.069) | +0.104* (0.061) |
| 6 | +0.221 (0.237) | +0.117** (0.044) | +0.151 (0.618) | -0.153 (0.662) | +0.140** (0.063) | +0.096 (0.068) |
| 7 | +0.315 (0.210) | +0.097** (0.038) | +0.185 (0.325) | +0.083 (0.795) | +0.123* (0.068) | +0.073 (0.049) |
| 8 | +0.217 (0.222) | +0.109*** (0.036) | +0.044 (0.452) | -0.159 (0.909) | +0.153** (0.065) | +0.067 (0.044) |
| 9 | +0.347* (0.204) | +0.116*** (0.035) | +0.253 (0.268) | -0.335 (0.897) | +0.159** (0.061) | +0.076* (0.043) |
| 10 | +0.325 (0.241) | +0.110*** (0.035) | +0.243 (0.200) | -0.373 (0.891) | +0.137** (0.064) | +0.085** (0.038) |
| 15 | +0.188 (0.308) | +0.125*** (0.041) | +0.448 (0.380) | -0.970 (0.855) | +0.150** (0.059) | +0.102* (0.059) |
| 20 | +0.216 (0.665) | +0.175*** (0.054) | +0.643 (0.435) | -1.525 (1.197) | +0.208*** (0.078) | +0.143 (0.086) |
| 30 | +0.183 (0.635) | +0.196*** (0.073) | +0.479 (0.631) | -0.294 (1.214) | +0.220 (0.147) | +0.173** (0.079) |
| 40 | -0.021 (0.983) | +0.229*** (0.066) | +0.495 (0.978) | -0.978 (1.151) | +0.256* (0.141) | +0.202*** (0.055) |
| 60 | -0.535 (1.676) | +0.260** (0.102) | -0.124 (2.889) | -0.171 (1.193) | +0.287 (0.211) | +0.234** (0.100) |

### A5. Timing of retaliation: details

*Movement before the news, % per pp of τ̄*

| Outcome | Announcements | day-0 response, news after the fixing | day-0 response, news before the fixing | last fixing-to-fixing change before the news |
|---|---|---|---|---|
| adjusted | all (M1) | +0.17 (0.13) | +0.04 (0.28) | +0.17* (0.10) |
| adjusted | unretaliated | +0.27* (0.14) | +0.03 (0.39) | +0.26*** (0.06) |
| adjusted | retaliated | -0.13 (0.21) | -0.04 (0.65) | -0.33 (0.20) (δavg) |
| unadjusted | all (M1) | +0.17* (0.10) | +0.04 (0.29) | +0.19** (0.07) |
| unadjusted | unretaliated | +0.25** (0.12) | +0.12 (0.40) | +0.27** (0.10) |
| unadjusted | retaliated | -0.08 (0.17) | -0.27 (0.61) | -0.32* (0.17) (δavg) |

*Day-0 response: change from the fixing of t−1 to that of t, split by whether the news came after or before the fixing of t.*

*Separable foreign announcements, event by event (adjusted)*

| U.S. event → foreign | BoE R | τ̄ | fixings before | $ before | $ first fixing | $ +5 | $ +10 | $ +20 | rel. before | rel. +5 | rel. +20 | Other news |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2018-03-01 → EU 2018-03-07 | 1 | 0.52 | 3 | -0.63 | +0.28 | +0.29 | +0.36 | -0.68 | +0.20 | +0.56 | +1.01 | Cohn resigns (evening of 6 March) |
| 2018-08-01 → China 2018-08-03 | 1 | 0.68 | 1 | +0.34 | -0.08 | +0.33 | +1.31 | +1.69 | -0.00 | -0.06 | -0.14 | U.S. payrolls, 08:30 ET |
| 2019-05-06 → China 2019-05-13 | 1 | 0.41 | 5 | +0.17 | +0.32 | +1.16 | +0.66 | +1.24 | +0.19 | +0.05 | +0.11 | Trump tweets at 06:40 ET |
| 2019-05-10 → China 2019-05-13 | 1 | 0.41 | 1 | -0.19 | +0.32 | +1.16 | +0.66 | +1.24 | +0.03 | +0.05 | +0.11 | Trump tweets at 06:40 ET |
| 2018-06-15 → China 2018-06-18 | 0 | 0.17 | 1 | +0.69 | +0.13 | -0.04 | +0.23 | +0.59 | -0.03 | +0.44 | +1.40 | – |
| 2019-08-13 → China 2019-08-23 | 0 | 0.39 | 8 | +0.70 | -0.16 | +0.67 | +0.31 | -0.08 | -0.04 | +0.05 | +0.04 | Powell at Jackson Hole, 10:00 ET; Trump tweets from 09:01 ET |

*$: broad dollar (%), measured from the last fixing before the U.S. news ("before") or before the foreign news (other columns). rel.: cross-currency slope on τ̃ (% per pp).*

*Mean broad-dollar change around the foreign announcement*

| Foreign announcements | Outcome | before | first fixing | +5 | +10 | +20 |
|---|---|---|---|---|---|---|
| classified as retaliated (3 dates) | adjusted | -0.04 [0.797] | +0.17 [0.245] | +0.59 [0.116] | +0.77 [0.211] | +0.75 [0.493] |
| classified as retaliated (3 dates) | unadjusted | -0.09 [0.839] | +0.13 [0.348] | +0.38 [0.300] | +0.81 [0.136] | +0.35 [0.548] |
| all separable (5 dates) | adjusted | +0.25 [0.329] | +0.10 [0.405] | +0.48 [0.114] | +0.57 [0.274] | +0.55 [0.604] |
| all separable (5 dates) | unadjusted | +0.15 [0.476] | +0.10 [0.382] | +0.36 [0.223] | +0.51 [0.209] | +0.25 [0.551] |

*In brackets: share of 4,000 draws of non-announcement dates with a mean change at least as large in absolute value.*

*δrel by fixing range and its change between ranges*

| Sample | fixing 0 | 1–5 | 6–10 | 11–20 | 1–5 minus 0 | 6–10 minus 0 | 11–20 minus 6–10 | p, constant |
|---|---|---|---|---|---|---|---|---|
| Dated at first fixing | -0.01 (0.06) | -0.02 (0.08) | -0.07 (0.08) | -0.07 (0.10) | -0.01 (0.03) | -0.06 (0.05) | +0.00 (0.04) | 0.56 |
| Dated by announcement day | -0.01 (0.03) | +0.00 (0.07) | -0.06 (0.08) | -0.06 (0.09) | +0.01 (0.07) | -0.06 (0.08) | +0.00 (0.04) | 0.22 |
| Retaliated events: same-fixing responses only | +0.02 (0.08) | +0.00 (0.11) | -0.07 (0.08) | -0.04 (0.12) | -0.02 (0.04) | -0.09 (0.05) | +0.03 (0.06) | 0.39 |
| Retaliated events: new foreign measures only | -0.04 (0.04) | -0.05 (0.07) | -0.08 (0.09) | -0.11 (0.12) | -0.01 (0.04) | -0.03 (0.07) | -0.03 (0.05) | 0.91 |

*Predicted sign and estimate of δrel across sets: λrel(0) − λavg(0) → δrel (✓ signs agree)*

| Set | h = 0 | h 1–5 | h 6–10 | h 11–20 |
|---|---|---|---|---|
| Dated at first fixing | +0.08 → -0.01 (✗) | +0.10 → -0.02 (✗) | +0.17 → -0.07 (✗) | -0.15 → -0.07 (✓) |
| Dated by announcement day | -0.22** → -0.01 (✓) | -0.15 → +0.00 (✗) | -0.03 → -0.06 (✓) | -0.38 → -0.06 (✓) |
| Re-dated only where the time is verified | +0.05 → -0.01 (✗) | +0.08 → -0.02 (✗) | +0.16 → -0.07 (✗) | -0.18 → -0.07 (✓) |
| Retaliated events: same-fixing responses only | +0.08 → +0.02 (✓) | +0.10 → +0.00 (✓) | +0.17 → -0.07 (✗) | -0.15 → -0.04 (✓) |
| Retaliated events: new foreign measures only | +0.08 → -0.04 (✗) | +0.10 → -0.05 (✗) | +0.17 → -0.08 (✗) | -0.15 → -0.11 (✓) |
| Without 23 May 2018 | +0.08 → -0.03 (✗) | +0.38 → -0.04 (✗) | +0.46 → -0.10 (✗) | -0.07 → -0.09 (✓) |
| Without August–September 2019 | +0.12 → -0.01 (✗) | +0.19 → +0.00 (✓) | +0.28 → -0.05 (✗) | -0.01 → -0.03 (✓) |
| Trade weights (announcement day) | -0.11 → -0.01 (✓) | -0.07 → -0.03 (✓) | -0.02 → -0.12 (✓) | -0.18 → -0.15 (✓) |
| Author database (announcement day) | -0.24** → +0.01 (✗) | -0.16 → +0.00 (✗) | -0.03 → -0.09 (✓) | -0.30 → -0.10 (✓) |
| R: targeted rule (announcement day) | -0.21 → +0.01 (✗) | -0.10 → -0.05 (✓) | -0.01 → -0.08 (✓) | -0.36 → -0.06 (✓) |
| R: 7-day window (announcement day) | -0.20 → -0.01 (✓) | -0.14 → +0.02 (✗) | -0.03 → -0.00 (✓) | -0.42 → +0.03 (✗) |
| R: narrative link (announcement day) | -0.20* → -0.01 (✓) | -0.15 → -0.06 (✓) | -0.14 → -0.03 (✓) | -0.23 → -0.02 (✓) |

*Dated by first fixing unless stated. Two-sided stars. Neither agreement nor disagreement is significant at 10% in any cell.*

*Relative response around separable foreign announcements, % per pp of τ̃ (adjusted)*

| Foreign announcement | Σ τ̃² | before | first fixing | +5 | +10 | +5, net of unretaliated path | +10, net |
|---|---|---|---|---|---|---|---|
| EU, 2018-03-07 | 3.6 | +0.20 | +0.26 | +0.56 | +0.85 | +0.49 | +0.77 |
| China, 2018-06-18 (BoE: unretaliated) | 5.3 | -0.03 | -0.06 | +0.44 | +1.07 | +0.37 | +1.00 |
| China, 2018-08-03 | 83.1 | -0.00 | +0.00 | -0.06 | -0.06 | -0.13 | -0.12 |
| China, 2019-05-13 | 31.2 | +0.03 | +0.08 | +0.05 | +0.10 | -0.02 | +0.03 |
| China, 2019-08-23 (BoE: unretaliated) | 27.4 | -0.04 | +0.04 | +0.05 | +0.05 | +0.04 | -0.02 |
| **mean, retaliated (3 dates)** |  |  | +0.11 | +0.19 | +0.30 | +0.11 [0.62] | +0.23 [0.49] |
| **pooled slope, retaliated (3 dates)** |  |  | +0.03 | -0.01 | +0.01 | -0.08 [0.15] | -0.05 [0.48] |
| **mean, all separable (5 dates)** |  |  | +0.06 | +0.21 | +0.40 | +0.15 [0.36] | +0.33 [0.17] |
| **pooled slope, all separable (5 dates)** |  |  | +0.03 | +0.02 | +0.06 | -0.04 [0.38] | -0.01 [0.86] |

*Measured from the last fixing before the foreign news. "Net of unretaliated path": minus the change in λrel(0) over the same fixings. Pooled slope: events weighted by Σ τ̃². In brackets: share of 4,000 draws of non-announcement dates with a change at least as large in absolute value; sampling error in λrel(0) is not included.*

*Leave-one-out influence (dated by first fixing)*

| δavg | all events | three most influential (estimate without) | range over all deletions |
|---|---|---|---|
| impact | +0.11 | 2019-09-12 (-0.10); 2020-08-07 (+0.26); 2019-08-26 (-0.00) | -0.10 to +0.26 |
| 11-20 | -1.38 | 2018-08-02 (-2.03); 2018-03-02 (-1.09); 2018-09-18 (-1.11) | -2.03 to -1.09 |
| 11-20 minus impact | -1.50 | 2018-08-02 (-2.04); 2020-09-16 (-1.29); 2018-08-08 (-1.30) | -2.04 to -1.29 |

*Overlapping announcements*

| Retaliated event | τ̄ | later U.S. announcements within 10 fixings | further ones within 20 | Σ later τ̄ (20) | foreign announcements, 0–20 |
|---|---|---|---|---|---|
| 2018‑03‑01 | +0.52 | 08 Mar 18 | 22 Mar 18;23 Mar 18 | +0.30 | 07 Mar EA |
| 2018‑04‑03 | +0.16 | – | 30 Apr 18 | -0.30 | 04 Apr CN;17 Apr CN |
| 2018‑07‑06 | +0.12 | 10 Jul 18;20 Jul 18 | 01 Aug 18 | +1.30 | 06 Jul CN;03 Aug CN |
| 2018‑08‑01 | +0.68 | 07 Aug 18;10 Aug 18 | 23 Aug 18 | +0.11 | 03 Aug CN;08 Aug CN;23 Aug CN |
| 2018‑08‑07 | +0.05 | 10 Aug 18 | 23 Aug 18 | +0.05 | 08 Aug CN;23 Aug CN |
| 2018‑08‑23 | +0.05 | – | 17 Sep 18 | +0.67 | 23 Aug CN;18 Sep CN |
| 2018‑09‑17 | +0.67 | 24 Sep 18 | – | +0.27 | 18 Sep CN;24 Sep CN |
| 2018‑09‑24 | +0.27 | – | – | +0.00 | 24 Sep CN |
| 2019‑05‑06 | +0.41 | 10 May 19;17 May 19 | 30 May 19 | +0.71 | 13 May CN;17 May CA;03 Jun CN |
| 2019‑05‑10 | +0.41 | 17 May 19 | 30 May 19 | +0.30 | 13 May CN;17 May CA;03 Jun CN |
| 2019‑05‑30 | +0.36 | 07 Jun 19 | – | -0.36 | 03 Jun CN |
| 2019‑08‑23 | +0.76 | – | 11 Sep 19 | -0.18 | 11 Sep CN |
| 2019‑09‑11 | -0.18 | – | – | +0.00 | – |
| 2020‑08‑06 | +0.01 | – | – | +0.00 | – |
| 2020‑09‑15 | -0.01 | – | – | +0.00 | – |

### A6. Announcement times, 2018–20

| Event day | time (ET) | first noon fixing after | confidence | note |
|---|---|---|---|---|
| 2018‑01‑22 | n/a | 2018-01-23 | low | No timestamp verified; reported as a late-afternoon release. Assumed after noon. |
| 2018‑03‑01 | 12:17 | 2018-03-02 | high | [source](https://presidency.ucsb.edu/node/332481). President spoke at 12:17 p.m.: 17 minutes after the fixing. |
| 2018‑03‑08 | 15:39 | 2018-03-09 | high | [source](https://www.govinfo.gov/content/pkg/DCPD-201800146/html/DCPD-201800146.htm). President spoke at 3:39 p.m. |
| 2018‑03‑22 | 12:45 | 2018-03-23 | high | [source](https://www.govinfo.gov/content/pkg/DCPD-201800179/html/DCPD-201800179.htm). President spoke at 12:45 p.m. |
| 2018‑03‑23 | 00:01 | 2018-03-23 | high | Statutory effective time. |
| 2018‑04‑03 | 17:00 | 2018-04-04 | medium | [source](https://www.freightwaves.com/?p=147484). After the equity close. |
| 2018‑04‑05 | n/a | 2018-04-06 | low | Evening statement; not verified. Shock unresolved, so not used. |
| 2018‑04‑30 | n/a | 2018-05-01 | low | Evening release hours before the midnight expiry; not verified. |
| 2018‑05‑23 | n/a | 2018-05-24 | medium | [source](https://www.steptoe.com/en/news-publications/commerce-initiates-section-232-investigation-of-imports-of-automobiles-and-automotive-parts.html). Investigation announced in the evening (Steptoe). A tweet at 09:18 ET promised 'big news' for autoworkers without naming tariffs. |
| 2018‑05‑29 | n/a | 2018-05-29 | medium | [source](https://fortune.com/2018/05/29/trump-china-tariffs-imports/). Fortune story stamped 09:52 ET. |
| 2018‑06‑01 | 10:00 | 2018-05-31 | medium | [source](https://news.bloomberglaw.com/environment-and-energy/ross-announces-us-imposing-steel-tariffs-on-eu-canada-mexico). Announced 31 May 10:00 ET; effective 1 June 00:01. The database dates the effective day. |
| 2018‑06‑15 | 09:00 | 2018-06-15 | medium | [source](https://wjla.com/news/nation-world/tough-us-tariffs-on-china-could-begin-as-early-as-friday-06-15-2018). Leak 06:12 ET; release about 09:00 ET. |
| 2018‑06‑18 | n/a | 2018-06-19 | medium | [source](https://www.washingtontimes.com/news/2018/jun/18/donald-trump-threatens-china-with-additional-tarif/). Monday night statement; China replied early Tuesday. |
| 2018‑07‑06 | 00:01 | 2018-07-06 | high | Statutory effective time. |
| 2018‑07‑10 | n/a | 2018-07-11 | medium | [source](https://www.cov.com/-/media/files/corporate/publications/2018/07/ustr_releases_a_third_proposed_list_of_tariffs_on_200_billion_in_chinese_imports.pdf). Released in the evening ('last night' in an 11 July alert). |
| 2018‑07‑20 | n/a | 2018-07-20 | low | CNBC interview aired before the U.S. open; not verified. |
| 2018‑08‑01 | n/a | 2018-08-02 | low | [source](https://ustr.gov/about-us/policy-offices/press-office/press-releases/2018/august/statement-us-trade-representative). Afternoon statement and press call; clock time not verified. |
| 2018‑08‑07 | 17:21 | 2018-08-08 | medium | [source](https://www.cnbc.com/2018/08/07/us-finalizes-next-china-tariff-list-targeting-16-billion-in-imports.html). CNBC stamp, upper bound. |
| 2018‑08‑10 | 08:47 | 2018-08-10 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-august-10-2018). Tweet 12:47 UTC. Average tariff change over the 14 partners is zero. |
| 2018‑08‑23 | 00:01 | 2018-08-23 | high | Statutory effective time. |
| 2018‑09‑17 | 18:57 | 2018-09-18 | medium | [source](https://www.cnbc.com/2018/09/17/stock-futures-drop-in-after-hours-following-new-us-tariffs-on-china.html). CNBC stamp, upper bound; after the equity close. |
| 2018‑09‑24 | 00:01 | 2018-09-24 | high | Statutory effective time. |
| 2018‑12‑03 | n/a | 2018-12-03 | high | Weekend news (G20 dinner, Sat 1 Dec). |
| 2019‑02‑25 | 17:50 | 2019-02-25 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-february-24-2019). Tweet Sun 24 Feb 22:50 UTC. |
| 2019‑05‑06 | 12:08 | 2019-05-06 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-may-5-2019). Tweet Sun 5 May 16:08 UTC. |
| 2019‑05‑10 | 00:01 | 2019-05-10 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-may-10-2019). Effective 00:01, announced 5 May. |
| 2019‑05‑17 | n/a | 2019-05-20 | low | [source](https://globalnews.ca/news/5288835/trudeau-tariffs-steel-aluminium). Reported from 12:13 ET: near noon, treated as after it. |
| 2019‑05‑30 | 19:30 | 2019-05-31 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-may-30-2019). Tweet 23:30 UTC. |
| 2019‑06‑07 | n/a | 2019-06-10 | medium | [source](https://www.presidency.ucsb.edu/documents/tweets-june-7-2019). Friday evening; at 13:16 ET a tweet still described the deal as pending. |
| 2019‑08‑01 | 13:26 | 2019-08-02 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-august-1-2019). Tweet 17:26 UTC. |
| 2019‑08‑13 | n/a | 2019-08-13 | low | USTR release in the morning; clock time not verified. |
| 2019‑08‑23 | 17:00 | 2019-08-26 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-august-23-2019). Tweet 21:00 UTC. At 10:59 ET a tweet had promised a response that afternoon. |
| 2019‑09‑11 | 19:17 | 2019-09-12 | medium | [source](https://www.cbsnews.com/news/us-china-tariffs-trump-delays-china-tariff-increase-by-2-weeks-as-gesture-of-goodwill/). Tweet time as reported in the press. |
| 2019‑10‑11 | n/a | 2019-10-15 | low | Afternoon Oval Office meeting; clock time not verified. 14 Oct is a U.S. holiday without a fixing. |
| 2019‑12‑13 | 10:25 | 2019-12-13 | high | [source](https://www.presidency.ucsb.edu/documents/tweets-december-13-2019). Tweet 15:25 UTC. Reports of a deal circulated on 12 December. |
| 2020‑01‑24 | n/a | 2020-01-27 | low | Evening proclamation; not verified. Shock unresolved, so not used. |
| 2020‑02‑14 | 00:01 | 2020-02-14 | high | Effective time; announced in January. |
| 2020‑08‑06 | n/a | 2020-08-07 | medium | [source](https://www.cbc.ca/lite/story/1.5677757). Afternoon speech in Clyde, Ohio. |
| 2020‑09‑15 | n/a | 2020-09-16 | low | [source](https://ustr.gov/about-us/policy-offices/press-office/press-releases/2020/september/ustr-statement-canadian-aluminum). Clock time not verified; reported as early afternoon. |

*Confidence: high = official statement, tweet or statutory time; medium = press time stamp or evening report; low = clock time not verified. Keeping the low-confidence events at their announcement day ("verified times" in A1) leaves the conclusions unchanged.*

### A7. 2025: unadjusted results and alternative loadings

*Unadjusted*

| Phase (noon to noon) | Equal-wtd | Trade-wtd | Majors | EM/comm. | CNY | EUR | JPY | MXN | USD up vs |
|---|---|---|---|---|---|---|---|---|---|
| Jan 2 - Apr 2: escalation before Liberation Day | -2.25 | -2.19 | -4.71 | -1.35 | -0.44 | -5.75 | -4.99 | -0.61 | 1 of 14 |
| Apr 2-8: Liberation Day to the eve of China 104% | +0.83 | +0.23 | -0.95 | +1.60 | +0.98 | -0.40 | -1.99 | +1.01 | 9 of 14 |
| Apr 8-10: China 104%, then pause (China 125%) | -1.47 | -1.40 | -2.25 | -1.25 | -0.34 | -2.53 | -1.84 | -1.00 | 1 of 14 |
| Apr 10-21: broad depreciation | -2.35 | -2.29 | -2.81 | -2.36 | -0.31 | -2.78 | -2.48 | -4.18 | 0 of 14 |
| Apr 21-May 13: partial recovery, Geneva | +0.01 | +0.42 | +3.17 | -1.27 | -1.18 | +2.93 | +4.81 | -1.25 | 7 of 14 |
| May 13-Jul 31: letters and deals | -0.77 | -1.32 | -0.85 | -0.81 | -0.08 | -2.26 | +1.91 | -3.25 | 4 of 14 |

*Adjusted with loadings trained on 2022–24*

| Phase (noon to noon) | Equal-wtd | Trade-wtd | Majors | EM/comm. | CNY | EUR | JPY | MXN | USD up vs |
|---|---|---|---|---|---|---|---|---|---|
| Jan 2 - Apr 2: escalation before Liberation Day | -1.73 | -1.62 | -2.83 | -1.47 | +0.37 | -3.83 | -0.69 | -1.27 | 2 of 14 |
| Apr 2-8: Liberation Day to the eve of China 104% | -1.11 | -1.83 | -1.93 | -0.94 | +0.65 | -1.96 | -1.76 | -4.73 | 3 of 14 |
| Apr 8-10: China 104%, then pause (China 125%) | -0.81 | -0.75 | -2.28 | -0.20 | -0.41 | -2.67 | -2.70 | +1.24 | 3 of 14 |
| Apr 10-21: broad depreciation | -2.71 | -2.66 | -3.68 | -2.53 | -0.40 | -3.88 | -2.91 | -3.84 | 0 of 14 |
| Apr 21-May 13: partial recovery, Geneva | +1.57 | +2.14 | +4.31 | +0.63 | -0.98 | +5.11 | +4.04 | +2.34 | 10 of 14 |
| May 13-Jul 31: letters and deals | +0.70 | +0.24 | +1.07 | +0.56 | +0.43 | -0.02 | +3.44 | -1.91 | 8 of 14 |

*Phase changes (%).*

| R² on days in | Loadings trained on | broad dollar | relative |
|---|---|---|---|
| 2022-24 | 2014–21 (baseline) | 0.23 | -0.05 |
| 2022-24 | 2022–24 | 0.28 | 0.11 |
| 2025, all days | 2014–21 (baseline) | -0.03 | -0.01 |
| 2025, all days | 2022–24 | 0.03 | 0.02 |
| 2025, announcement windows excluded | 2014–21 (baseline) | -0.14 | 0.03 |
| 2025, announcement windows excluded | 2022–24 | -0.04 | 0.05 |

*Share of daily variation explained by the financial component; negative = worse than the mean.*

| Group | Broad dollar | mean, first fixing | per pp, first fixing | mean, +1 | per pp, +1 | mean, +5 | per pp, +5 | n; mean τ̄ |
|---|---|---|---|---|---|---|---|---|
| 2018-20 unretaliated | adjusted, equal weights | +0.04 (0.13) | -0.00 (0.11) | -0.09 (0.18) | -0.05 (0.15) | +0.08 (0.21) | +0.21 (0.16) | 12; 0.40 |
|  | adjusted, trade weights | +0.04 (0.12) | -0.01 (0.12) | -0.12 (0.18) | -0.03 (0.22) | +0.07 (0.22) | +0.29 (0.16) | 12; 0.40 |
|  | unadjusted, equal weights | +0.05 (0.10) | -0.06 (0.18) | -0.06 (0.15) | -0.09 (0.11) | +0.04 (0.18) | +0.03 (0.12) | 12; 0.40 |
| 2018-20 retaliated | adjusted, equal weights | +0.13 (0.07) | +0.15 (0.19) | +0.15 (0.07) | +0.19 (0.21) | +0.47 (0.15) | +0.81 (0.35) | 13; 0.34 |
|  | adjusted, trade weights | +0.14 (0.08) | +0.19 (0.21) | +0.20 (0.08) | +0.35 (0.24) | +0.48 (0.17) | +0.93 (0.38) | 13; 0.34 |
|  | unadjusted, equal weights | +0.09 (0.07) | +0.09 (0.17) | +0.06 (0.08) | +0.03 (0.20) | +0.24 (0.18) | +0.28 (0.33) | 13; 0.34 |
| 2025 U.S. escalations | adjusted, equal weights | -0.13 (0.14) | -0.06 (0.05) | -0.26 (0.19) | -0.06 (0.10) | -0.76 (0.32) | -0.13 (0.25) | 11; 3.36 |
|  | adjusted, trade weights | -0.12 (0.15) | -0.06 (0.08) | -0.32 (0.20) | -0.08 (0.09) | -0.82 (0.34) | -0.15 (0.23) | 11; 3.36 |
|  | unadjusted, equal weights | -0.04 (0.13) | -0.05 (0.06) | -0.11 (0.18) | -0.02 (0.13) | -0.62 (0.29) | -0.07 (0.28) | 12; 3.23 |

*USD changes (%) around escalations, windows starting at the last fixing before the news: mean (s.e.) and slope through the origin (jackknife s.e.). No controls.*

| Fixing windows with a U.S. tariff change | n | λrel, adjusted | λrel, unadjusted |
|---|---|---|---|
| all windows with a U.S. tariff change | 27 | +0.017** (0.007) | +0.015** (0.006) |
| without Liberation Day | 26 | +0.012* (0.006) | +0.012** (0.006) |
| without China-only changes | 24 | +0.018 (0.014) | +0.016 (0.012) |

| Daily panel, λrel | h = 0 | h 1–5 | h 6–10 | h 11–20 |
|---|---|---|---|---|
| adjusted | +0.004 (0.003) | +0.018*** (0.003) | +0.016 (0.011) | +0.010 (0.006) |
| unadjusted | +0.005** (0.002) | +0.014 (0.008) | +0.015 (0.012) | +0.017*** (0.005) |
| adjusted, 2022-24 loadings | +0.002 (0.002) | +0.015*** (0.003) | +0.012 (0.008) | +0.007* (0.004) |

| Announcement | affected partners | Δτ̄ | targets − others, noon window, adjusted | targets − others, 3h, unadjusted |
|---|---|---|---|---|
| jan31 confirm | CNY, CAD, MXN | +3.9 | -0.56 | +0.50 |
| feb9 steel | EUR, CAD, MXN, JPY, KRW, INR, GBP, BRL, AUD, THB | +0.4 | -0.17 | -0.02 |
| feb27 mar4 cn10 | CNY | +0.7 | -0.08 | +0.09 |
| mar26 autos | CNY, EUR, CAD, MXN, JPY, KRW, TWD, INR, GBP, BRL, AUD, THB, MYR | +2.3 | +0.30 | +0.08 |
| apr2 liberation | CNY, EUR, JPY, KRW, TWD, INR, GBP, CHF, BRL, AUD, THB, MYR | +20.1 | +1.63 | +0.66 |
| apr8 china 104 | CNY | +3.6 | +0.44 | +0.10 |
| apr9 pause | CNY, EUR, JPY, KRW, TWD, INR, CHF, THB, MYR | -6.9 | +0.82 | +1.84 |
| may12 geneva | CNY | -6.4 | -1.60 | -0.77 |
| jul12 eu mx | EUR, MXN | +0.9 | +0.02 | +0.12 |

*For de-escalations and mixed announcements the sign has no direct interpretation.*

### A8. Retaliation classifications and events, 2018–20

| Alternative | retaliated days | agrees with BoE | BoE = 1, alt. = 0 | BoE = 0, alt. = 1 |
|---|---|---|---|---|
| Targeted, direction-matched 7-day rule (previous reports) | 16 | 34 of 37 | 2019-05-30 | 2018-06-15;2019-05-17 |
| Any CN/EU/CA action within 0-7 days | 18 | 34 of 37 | – | 2018-06-15;2018-06-18;2019-05-17 |
| Narrative link | 20 | 26 of 37 | 2019-05-06;2019-05-30;2019-08-23 | 2018-01-22;2018-03-23;2018-06-01;2018-06-15;2018-07-20;2019-05-17;2019-08-01;2019-08-13 |

| Date | U.S. announcement | τ̄ | impl. | R BoE | source | targ./wind./narr. | $ first fixing | $ +5 |
|---|---|---|---|---|---|---|---|---|
| 2018‑01‑22 | U.S. imposes safeguard tariffs on solar panels and washing machines. | +0.26 | yes | 0 | marker | 0/0/1 | +0.05 | -0.96 |
| 2018‑03‑01 | U.S. announces future tariffs of 25% on steel and 10% on aluminum across board (affecting mostl | +0.52 |  | 1 | marker | 1/1/1 | -0.31 | -0.15 |
| 2018‑03‑08 | U.S. temporarily exempts Canada and Mexico from steel and aluminum tariffs. | -0.06 |  | 0 | marker | 0/0/0 | -0.09 | -0.04 |
| 2018‑03‑22 | Investigation finds China uses unfair trade practices; U.S. indicates forthcoming tariffs on Ch | +0.21 |  | 0 | marker | 0/0/0 | -0.51 | -0.47 |
| 2018‑03‑23 | U.S. steel and aluminum tariffs come into effect. | +0.15 | yes | 0 | marker | 0/0/1 | -0.51 | -0.47 |
| 2018‑04‑03 | U.S. threatens tariffs on China, at 25% on 50bn USD, largely on intermediate inputs and capital | +0.16 |  | 1 | marker | 1/1/1 | +0.27 | +0.08 |
| 2018‑04‑05 | Added U.S. event (corrected database): threat, Additional $100bn of Chinese imports (rate unspe | unres. |  | 0 | marker | 0/0/0 | – | – |
| 2018‑04‑30 | U.S. extends tariff exemptions for EU, Canada and Mexico; Argentina, Australia and Brazil recei | -0.30 |  | 0 | marker | 0/0/0 | +0.33 | +1.41 |
| 2018‑05‑23 | U.S. considers 25% tariffs on autos and parts. | +2.04 |  | 0 | marker | 0/0/0 | -0.04 | +0.39 |
| 2018‑05‑29 | U.S. says it will impose tariffs on 50bn USD of Chinese goods starting June 15. | +0.17 |  | 0 | marker | 0/0/0 | +0.71 | +0.44 |
| 2018‑06‑01 | U.S. ends tariff exemptions for EU, Canada, Mexico. | +0.10 |  | 0 | marker | 0/0/1 | +0.00 | +0.32 |
| 2018‑06‑15 | U.S. amends list of tariffed 50bn goods from China; China also updates its list. Both effective | +0.17 |  | 0 | marker | 1/1/1 | +0.69 | +0.65 |
| 2018‑06‑18 | U.S. looks into another 200bn USD of Chinese imports to tariff at rate of 10%. | +0.27 |  | 0 | marker | 0/1/0 | +0.07 | -0.15 |
| 2018‑07‑06 | First stage of U.S. and Chinese 50bn USD tariffs, totalling 34bn USD, go into effect. | +0.12 | yes | 1 | marker | 1/1/1 | -0.10 | +0.43 |
| 2018‑07‑10 | U.S. publishes list of additional 200bn USD worth of Chinese imports to tariff. | +0.27 |  | 0 | marker | 0/0/0 | +0.32 | +0.80 |
| 2018‑07‑20 | U.S. threatens to tariff all Chinese imports. | +0.36 |  | 0 | marker | 0/0/1 | -0.70 | -1.30 |
| 2018‑08‑01 | U.S. considers 25% tariff on 200bn USD of Chinese imports, up from 10%. | +0.68 |  | 1 | marker | 1/1/1 | +0.34 | +0.67 |
| 2018‑08‑07 | U.S. finalizes second tranche of 50bn USD tariff plan. | +0.05 |  | 1 | marker | 1/1/1 | +0.10 | +1.71 |
| 2018‑08‑10 | U.S. doubles steel tariffs on Turkey to 50%, aluminum to 20%. | +0.00 |  | 0 | marker | 0/0/0 | +0.70 | +1.07 |
| 2018‑08‑23 | Second tranches of U.S. and China 50bn USD tariffs come into effect. | +0.05 | yes | 1 | marker | 1/1/1 | +0.44 | +0.57 |
| 2018‑09‑17 | U.S. finalizes 200bn USD tariff list, with 10% tariff rising to 25% in Jan. | +0.67 |  | 1 | marker | 1/1/1 | -0.16 | -0.22 |
| 2018‑09‑24 | US (200B at 10%) and China (60B at 7%) tariffs come into effect. | +0.27 | yes | 1 | marker | 1/1/1 | +0.04 | +0.22 |
| 2018‑12‑03 | Added U.S. event (corrected database): delay, Planned Jan 1 increase on $200bn halted | -0.40 |  | 0 | window | 0/0/0 | -0.20 | +0.13 |
| 2019‑02‑25 | Added U.S. event (corrected database): delay, Mar 1 increase on $200bn delayed | -0.40 |  | 0 | window | 0/0/0 | -0.02 | +0.35 |
| 2019‑05‑06 | Added U.S. event (corrected database): threat, $200bn list; remaining $325bn | +0.41 |  | 1 | window | 1/1/0 | +0.27 | +0.49 |
| 2019‑05‑10 | U.S. tariffs of 25% on 200bn USD of Chinese goods come into effect. | +0.41 |  | 1 | marker | 1/1/1 | -0.19 | +0.97 |
| 2019‑05‑17 | U.S. lifts steel and aluminum tariffs on Canada and Mexico. | -0.06 |  | 0 | marker | 1/1/1 | -0.23 | -0.57 |
| 2019‑05‑30 | U.S. announces 5% tariffs on all imports from Mexico due to border. | +0.36 |  | 1 | marker | 0/1/0 | +0.12 | +0.28 |
| 2019‑06‑07 | U.S calls off Mexico tariffs. | -0.36 |  | 0 | marker | 0/0/0 | +0.13 | +0.73 |
| 2019‑08‑01 | U.S. announces 10% tariffs on all remaining Chinese exports, starting Sep 1. | +0.43 |  | 0 | marker | 0/0/1 | +0.33 | +0.93 |
| 2019‑08‑13 | U.S. plans two new tariff rollouts, 112bn USD and 160bn USD. | +0.39 |  | 0 | marker | 0/0/1 | +0.03 | +0.78 |
| 2019‑08‑23 | China retaliates with 75bn USD tariffs. U.S. raises tariffs to 30%. | +0.76 |  | 1 | marker | 1/1/0 | +0.33 | +0.95 |
| 2019‑09‑11 | China removes some tariffs; U.S. delays increase. | -0.18 |  | 1 | marker | 1/1/1 | -0.39 | -0.15 |
| 2019‑10‑11 | U.S. cancels October tariffs in anticipation of trade deal. | -0.18 |  | 0 | marker | 0/0/0 | +0.25 | -0.37 |
| 2019‑12‑13 | U.S. cancels December tariffs after trade deal. | -0.50 |  | 0 | marker | 0/0/0 | -0.15 | +0.13 |
| 2020‑01‑24 | Added U.S. event (corrected database): announcement, Nails, staples, wire, cables (derivatives, | unres. |  | 0 | marker | 0/0/0 | – | – |
| 2020‑02‑14 | Added U.S. event (corrected database): rate_cut, List 4A 15->7.5% | -0.14 |  | 0 | window | 0/0/0 | +0.10 | +1.13 |
| 2020‑08‑06 | U.S. reinstates Canadian steel tariffs. Canada retaliates. | +0.01 | yes | 1 | marker | 1/1/1 | +0.52 | +0.07 |
| 2020‑09‑15 | U.S. ends tariffs on Canadian steel. | -0.01 |  | 1 | marker | 1/1/1 | -0.32 | +0.60 |

*source: "marker" = the authors' filled Figure 2 marker; "window" = 7-day rule. $ columns: adjusted broad-dollar change (%) from the last fixing before the news.*

### A9. Relation to previous reports and reproduction

- **Checks.** The unadjusted M1, M2 with the targeted classification, and the adjusted M1 reproduce the retaliation-intensity report exactly (maximum differences 0.0, 0.0 and 0.0).
- **New in this version.** Adjusted outcomes as baseline, with loading uncertainty; announcement times and first-fixing dating; financial responses by retaliation status; the timing analysis; the sign comparison with the theory; adjusted 2025 data.
- **Not repeated.** Continuous retaliation intensity, separate foreign-retaliation responses, quantitative retaliation-restriction tests and cross-episode counterfactuals.
- **Code.** `code/tariff_consolidated/` (`python cs_build.py`). Outputs: `data/tariff_consolidated/`.
