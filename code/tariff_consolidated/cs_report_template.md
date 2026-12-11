# Multilateral tariffs and exchange rates: consolidated empirical application

## 1. Executive summary

The two tariff episodes are used differently and never pooled. U.S. announcements in **2018–20** were relatively discrete and form the estimation sample. **2025** is described only.

All exchange-rate responses in the main text are **financially adjusted**: they are exchange rate movements net of normal comovement with yield differentials, equity prices and the VIX, where "normal" is estimated on non-announcement days. They are not identified structural trade effects. Unadjusted results are in Appendix A2.

**Main findings**

1. **Relative treatment is the robust channel.** A U.S. tariff on one partner appreciates the dollar against that partner relative to others. The response is {{e;base;M1 lam_rel;1-5}}% per pp over days 1–5, {{e;base;M1 lam_rel;11-20}} over days 11–20 and {{e;base;M1 lam_rel;41-60}} over days 41–60.
2. **Broad appreciation from average protection is not established.**
   - Dated by announcement day, the response is positive for several weeks but imprecise ({{e;base;M1 lam_avg;1-5}} over days 1–5, p = {{p;base;M1 lam_avg;1-5}}).
   - The same-day effect for unretaliated announcements ({{e;base;M2 lam_avg(0);impact}}) mostly reflects movement *before* the news: 21 of the 37 announcements came after that day's noon exchange-rate fixing. Dated at the first fixing after the news, the effect is {{e;fix;M2 lam_avg(0);impact}} (p = {{p;fix;M2 lam_avg(0);impact}}).
   - **This withdraws the main average-protection result of the earlier version**, the "robust" same-day contrast between retaliated and unretaliated announcements.
3. **Relative treatment stays positive after retaliation. Attenuation of average protection is only suggestive.**
   - With first-fixing dating, the slope δavg is close to zero over the first ten fixings.
   - At fixings 11–20 the response per pp is lower after retaliated announcements (δavg = {{e;fix;M2 del_avg;11-20}}, one-sided p = {{lo;fix;M2 del_avg;11-20}}).
   - At a typical tariff size the gap is only {{c;tm_gap.csv;est;set=fix,tau=typical,horizon=11-20;2}}% (p = {{c;tm_gap.csv;p;set=fix,tau=typical,horizon=11-20;p}}).
4. **The timing does not point to retaliation news.**
   - Every foreign response came within 5 fixings, and 8 of the 12 in the *same* fixing window as the U.S. announcement. The slope difference opens up one to three weeks later.
   - Around the retaliation dates that can be separated from the U.S. news, the dollar rose rather than fell.
   - Nor is there evidence that retaliation was already priced in at the U.S. announcement, although only four events can speak to this.
5. **The joint behaviour of the two channels is compatible with the theory, but does not confirm it.** In the symmetric benchmark retaliation lowers the average-protection response, and moves relative treatment in the direction of λrel − λavg for unretaliated announcements.
   - δavg has the predicted negative sign at most horizons, but emerges later than retaliation.
   - For relative treatment the predicted sign itself is uncertain. Through day 20 it matches the estimate in three of four ranges when news is dated by announcement day and in one of four when dated by first fixing. No comparison is significant.
   - The theory also implies a change too small to detect here, so a near-zero δrel is what it predicts, not evidence against it.
6. **2018–20 does not strengthen the reading of 2025 as anticipated retaliation.** Over the six fixings after a 2025 U.S. escalation the adjusted dollar moved by {{c;ev_compare.csv;mean;outcome=adjusted,group=2025 U.S. escalations,index=eq,window=d5;2}}% on average. After *retaliated* 2018–20 escalations it moved by {{c;ev_compare.csv;mean;outcome=adjusted,group=2018-20 retaliated,index=eq,window=d5;2}}%. Anticipated retaliation remains possible in 2025, but it rests on the narrative record alone.

**Strength of the evidence**

| | Finding | Basis |
|---|---|---|
| **Robust** | Relative treatment is positive and persistent | One-sided p ≤ {{up;base;M1 lam_rel;1-5}} at every range from day 1 to 60; similar in every set of Appendix A1; visible at the first fixing once news is dated correctly ({{e;fix;M1 lam_rel;impact}}, p = {{p;fix;M1 lam_rel;impact}}) |
| **Robust** | Relative treatment stays positive after retaliated announcements | {{e;base;M2 lam_rel(1);11-20}} at days 11–20 (one-sided p = {{up;base;M2 lam_rel(1);11-20}}); positive in every set, with p below 0.10 |
| Supported | U.S. tariffs lower the 2-year U.S.–partner yield differential | {{c;finresp_r.csv;est;var=dbar2,stat=M1 lam_avg,horizon=0-10;1}} bp per pp over days 0–10 (p = {{c;finresp_r.csv;p;var=dbar2,stat=M1 lam_avg,horizon=0-10;p}}) |
| Suggestive | Average protection is followed by a broadly stronger dollar for some weeks | Positive in every set, but significant (one-sided) mainly with trade weights; close to zero with first-fixing dating |
| Suggestive | The 10-year differential falls more per pp after retaliated announcements | Difference {{c;finresp_r.csv;est;var=dbar10,stat=M2 del_avg,horizon=0-10;1}} bp (p = {{c;finresp_r.csv;p;var=dbar10,stat=M2 del_avg,horizon=0-10;p}}) |
| Suggestive | Lower average-protection slope after retaliation at days 11–20 | Negative in every set. The change from fixings 6–10 is {{c;tm_change.csv;est;set=fix,coef=del_avg,test=11-20 minus 6-10;2}} (p = {{c;tm_change.csv;p;set=fix,coef=del_avg,test=11-20 minus 6-10;p}}), but there is no significant gap at a typical tariff size |
| Not determined | Sign of the retaliation effect on relative treatment | The predicted sign, λrel(0) − λavg(0), changes with dating, and δrel is never significant (Section 4.3) |
| Not supported | Broad appreciation on impact after unretaliated announcements | Disappears with first-fixing dating |
| Not supported | Dollar depreciation when retaliation is announced | Mean change over five fixings {{c;tm_realigned_tests.csv;mean;outcome=adjusted,group=classified as retaliated (3 dates),segment=post5;2}}% (3 dates) |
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

{{TABLE:classification}}

*Table 1. U.S. event days by BoE classification, 2018–20 (resolved days). Σ τ̄² and Σ τ̃² measure identifying variation.*

**Two ways of dating the news.** Exchange rates are noon New York fixings.

- *By announcement day* (the baseline, as in the BoE paper and the earlier version). The window starts at the previous day's fixing.
- *At the first fixing after the news.* Announcement times were collected for every event (Appendix A6), and the window starts at the last fixing before the news.

The two differ for 22 of the 37 events. For the 21 announcements made after noon, the first window of the baseline closes *before* the news. First-fixing dating is therefore the one to rely on at short horizons, and all of Section 4.2 uses it. Beyond a few days the choice matters less.

**Inference.** Standard errors come from deleting one event at a time (49 events; 45 with first-fixing dating). The sampling variance of the financial loadings, from a block bootstrap, is added. Averages over horizons and differences between horizons are computed on every replicate, so they account for covariance across horizons. p-values are two-sided unless stated. Month-block and Driscoll–Kraay checks are in Appendix A3.

## 3. 2018–20: average protection and relative treatment

{{FIG:1|Average protection and relative treatment, 2018–20 (financially adjusted).}}

*Dated by announcement day*

{{TABLE:main}}

*Dated at the first fixing after the news*

{{TABLE:mainfix}}

*Table 2. Financially adjusted responses, % per pp of tariff, averages over horizon ranges. Standard errors in parentheses; two-sided stars (\* 10%, \*\* 5%, \*\*\* 1%).*

**Relative treatment** is positive at every range after the announcement day and grows with the horizon. First-fixing dating makes it visible immediately ({{e;fix;M1 lam_rel;impact}}). It was zero on impact in the earlier version because most windows closed before the news.

**Average protection** is positive at short and medium horizons but imprecise.

- *By announcement day:* the estimates are {{e;base;M1 lam_avg;1-5}} at days 1–5 and {{e;base;M1 lam_avg;6-10}} at days 6–10 (one-sided p = {{up;base;M1 lam_avg;1-5}} and {{up;base;M1 lam_avg;6-10}}). With trade weights the estimate at days 1–5 is {{e;trade;M1 lam_avg;1-5}} (one-sided p = {{up;trade;M1 lam_avg;1-5}}).
- *By first fixing:* they fall to {{e;fix;M1 lam_avg;1-5}} and {{e;fix;M1 lam_avg;6-10}}.
- *One event matters most.* Without the 23 May 2018 autos investigation, the largest τ̄ in the sample, the announcement-day estimate at days 1–5 is {{c;influence.csv;without;stat=M1 lam_avg,horizon=1-5,rank=1;2}} (Appendix A4).
- *Beyond day 20* the path is uninformative.

**What the same-day effect was.**

- For unretaliated announcements made *after* noon, the day-0 coefficient is {{c;tm_prenews.csv;est;outcome=adjusted,group=R=0,h=0,regressor=news after the fixing;2}}. That window ends before the news.
- For those made *before* noon, whose window does contain the news, it is {{c;tm_prenews.csv;est;outcome=adjusted,group=R=0,h=0,regressor=news before the fixing;2}}, with a large standard error ({{c;tm_prenews.csv;se;outcome=adjusted,group=R=0,h=0,regressor=news before the fixing;u2}}).
- So the dollar rose in the day *before* larger unretaliated announcements. Leaks or anticipation could explain this. So could unrelated news: the window before the 1 August 2019 announcement contains the Federal Reserve decision of 31 July. Either way, it is not a response to the announcement.

**Does the adjustment strengthen a persistent average-protection channel?** Only partly (details in Appendix A2).

- It raises λavg by {{c;finadj.csv;est;dating=calendar,stat=M1 lam_avg,horizon=1-5,outcome=adjusted - unadjusted;2}} at days 1–5 (p = {{c;finadj.csv;p;dating=calendar,stat=M1 lam_avg,horizon=1-5,outcome=adjusted - unadjusted;p}}) and {{c;finadj.csv;est;dating=calendar,stat=M1 lam_avg,horizon=6-10,outcome=adjusted - unadjusted;2}} at days 6–10. This is the expected direction if falling U.S. yields erode the appreciation. The adjusted level is still not significant.
- The gain does not come from *unretaliated* announcements, where the adjustment adds only {{c;finadj.csv;est;dating=calendar,stat=M2 lam_avg(0),horizon=1-5,outcome=adjusted - unadjusted;2}} at days 1–5. For *retaliated* ones it adds {{c;finadj.csv;est;dating=calendar,stat=M2 lam_avg(1),horizon=6-10,outcome=adjusted - unadjusted;2}} at days 6–10 (p = {{c;finadj.csv;p;dating=calendar,stat=M2 lam_avg(1),horizon=6-10,outcome=adjusted - unadjusted;p}}), because yield differentials fell more after those.
- Unretaliated announcements do show {{e;base;M2 lam_avg(0);11-20}} at days 11–20 (p = {{p;base;M2 lam_avg(0);11-20}}). With first-fixing dating this falls to {{e;fix;M2 lam_avg(0);11-20}} (p = {{p;fix;M2 lam_avg(0);11-20}}). It is suggestive, not robust.

**Implied bilateral and effective responses.** Consider a 10pp tariff on one partner with weight 1/14.

{{TABLE:implied}}

*Table 3. Implied USD responses (%) to a 10pp tariff on a single partner, dated by announcement day.*

The dollar appreciates against the target by {{c;implied.csv;est;spec=M1,response=target,horizon=11-20;2}}% at days 11–20, mostly through relative treatment. The response against bystanders is small and insignificant at that horizon. Equality of the two channels, λavg = λrel, is not rejected up to day 20 (joint p = {{c;tests.csv;p;jk=event,stat=lam_avg = lam_rel ranges up to 20 (M1);p}}).

## 4. 2018–20: the role of retaliation

### 4.1 The binary contrast

{{FIG:2|Retaliated and unretaliated announcements, 2018–20 (financially adjusted, dated by announcement day).}}

**Average protection.**

- *By announcement day*, δavg is {{e;base;M2 del_avg;impact}} on the day (one-sided p = {{lo;base;M2 del_avg;impact}}), small and imprecise for two weeks, and {{e;base;M2 del_avg;11-20}} at days 11–20 (one-sided p = {{lo;base;M2 del_avg;11-20}}).
- *By first fixing*, the initial contrast is {{e;fix;M2 del_avg;impact}}, so it too came from before the news. Only the later difference remains.
- A joint test across all ranges does not reject δavg = 0 (p = {{c;tests.csv;p;jk=event,stat=del_avg all ranges;p}}).

**Relative treatment.** λrel(1) is positive at every range after the announcement day: {{e;base;M2 lam_rel(1);1-5}}, {{e;base;M2 lam_rel(1);11-20}} and {{e;base;M2 lam_rel(1);41-60}} at days 1–5, 11–20 and 41–60. From day 6 the point estimates are somewhat below the unretaliated ones, but δrel is imprecise (90% interval {{ci;base;M2 del_rel;11-20}} at days 11–20). Relative treatment survives retaliation; the data cannot say whether it is weaker.

**Financial variables respond differently too** (Appendix A2).

- Over days 0–10 the 10-year U.S.–partner differential changes by {{c;finresp_r.csv;est;var=dbar10,stat=M2 lam_avg(1),horizon=0-10;1}} bp per pp after retaliated announcements and by {{c;finresp_r.csv;est;var=dbar10,stat=M2 lam_avg(0),horizon=0-10;1}} bp after unretaliated ones (difference p = {{c;finresp_r.csv;p;var=dbar10,stat=M2 del_avg,horizon=0-10;p}}).
- The 2-year differential changes by {{c;finresp_r.csv;est;var=dbar2,stat=M2 lam_avg(1),horizon=0-10;1}} and {{c;finresp_r.csv;est;var=dbar2,stat=M2 lam_avg(0),horizon=0-10;1}} bp (difference p = {{c;finresp_r.csv;p;var=dbar2,stat=M2 del_avg,horizon=0-10;p}}).
- On the day itself, equities fell and the VIX rose after retaliated announcements but not after unretaliated ones.
- Part of the early attenuation in unadjusted exchange rates is therefore a yield effect, which the adjusted estimates remove.

### 4.2 Does the timing of retaliation explain the dynamics?

**When did retaliation arrive?**

{{TABLE:lags}}

*Table 4. Foreign announcements matched to the 15 retaliated U.S. events. Lag: number of noon fixings between the first fixing after the U.S. news and the first fixing after the foreign news. New York time; n/a = not verified. Sources: `inputs/cs_retaliation_times_2018.csv`.*

- **Most retaliation shares a window with the U.S. news.** Eight of the 12 responses have a lag of zero. With daily data their effect cannot be separated from that of the U.S. announcement.
- **Three events marked as retaliated were not followed by a response.** On 30 May 2019 (the Mexico threat), the nearest foreign action was China implementing measures announced on 13 May. On 23 August and 11 September 2019 the Chinese announcement came *before* the U.S. one.
- **Three responses only implemented measures already announced** (July, August and September 2018).
- **Four events have new retaliation in a later window:** 1 March 2018, 1 August 2018, and 6 and 10 May 2019, which share one retaliation date. All evidence that separates the two announcements rests on these.

**When does the attenuation appear?**

{{FIG:3|Average-protection responses over the first 20 fixings and the arrival of retaliation (financially adjusted).}}

{{TABLE:change}}

*Table 5. δavg by fixing range and its change between ranges. Standard errors of the changes use the covariance across horizons.*

- **No significant difference while retaliation arrives.** δavg is {{c;tm_change.csv;est;set=fix,coef=del_avg,test=impact;2}} at the first fixing, {{c;tm_change.csv;est;set=fix,coef=del_avg,test=1-5;2}} over fixings 1–5 and {{c;tm_change.csv;est;set=fix,coef=del_avg,test=6-10;2}} over fixings 6–10. It does not become significantly more negative once retaliation is known: the change from the first fixing to 6–10 is {{c;tm_change.csv;est;set=fix,coef=del_avg,test=6-10 minus impact;2}} (p = {{c;tm_change.csv;p;set=fix,coef=del_avg,test=6-10 minus impact;p}}).
- **The slope difference grows later.** From fixings 6–10 to 11–20 it changes by {{c;tm_change.csv;est;set=fix,coef=del_avg,test=11-20 minus 6-10;2}} (p = {{c;tm_change.csv;p;set=fix,coef=del_avg,test=11-20 minus 6-10;p}}).
  - It survives controls for later U.S. tariffs and dropping implementation dates or the largest event.
  - It is insignificant without August–September 2019 (p = {{c;tm_change.csv;p;set=t_no1908,coef=del_avg,test=11-20 minus 6-10;p}}) and in unadjusted data (p = {{c;tm_change.csv;p;set=fix_unadj,coef=del_avg,test=11-20 minus 6-10;p}}).
  - The horizons were compared after seeing the path, so the p-value overstates the evidence.
- **It is a difference in slopes, not in levels.** It compares large with small retaliated announcements. At a typical tariff size the gap between the groups is insignificant and changes sign: it is positive at fixings 6–10 (significantly so for small tariffs) and negative at 11–20 (Table 6). After retaliated escalations the dollar was on average *higher* at fixings 11–20 than before the news.

{{TABLE:gap}}

*Table 6. Mean event-level changes after escalations above 0.1 pp, and the gap between retaliated and unretaliated announcements implied by M2 (d_R + τ̄·δavg). Standard errors in parentheses.*

**Was the attenuation there before retaliation was announced?** In the four events with distinct windows, the dollar moved by {{c;tm_phases.csv;eq_pre;outcome=adjusted,us=2018-03-01;2}}%, {{c;tm_phases.csv;eq_pre;outcome=adjusted,us=2018-08-01;2}}%, {{c;tm_phases.csv;eq_pre;outcome=adjusted,us=2019-05-06;2}}% and {{c;tm_phases.csv;eq_pre;outcome=adjusted,us=2019-05-10;2}}% between the U.S. and the foreign announcement. Two rises and two falls show no systematic pattern. The test is also weak: with first-fixing dating, unretaliated announcements show no appreciation over the same fixings, so there is nothing for anticipated retaliation to attenuate. A slope estimated on these four events alone is uninformative.

**What happened around the foreign announcement?**

{{FIG:4|Broad dollar and relative responses realigned around the foreign announcement (financially adjusted).}}

- **No additional broad depreciation.** After the three retaliation dates the dollar moved by {{c;tm_realigned_tests.csv;mean;outcome=adjusted,group=classified as retaliated (3 dates),segment=post5;2}}% over five fixings and {{c;tm_realigned_tests.csv;mean;outcome=adjusted,group=classified as retaliated (3 dates),segment=post10;2}}% over ten. Before them, after the U.S. news, it had moved by {{c;tm_realigned_tests.csv;mean;outcome=adjusted,group=classified as retaliated (3 dates),segment=pre;2}}%. The rise is not unusual: {{c;tm_realigned_tests.csv;p;outcome=adjusted,group=classified as retaliated (3 dates),segment=post5;pct}} of random sets of non-announcement dates show a five-fixing move at least as large.
- **Two more dates give the same picture.** China also answered the U.S. announcements of 15 June 2018 and 13 August 2019, which the BoE marks as unretaliated. With them the five-fixing change is {{c;tm_realigned_tests.csv;mean;outcome=adjusted,group=all separable (5 dates),segment=post5;2}}%.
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

{{FIG:9|The retaliation interaction for relative treatment: predicted sign and estimate, 2018–20 (financially adjusted).}}

{{TABLE:thsigns}}

*Table 7. Predicted sign of δrel (from the coefficients for unretaliated announcements) and estimate. p (same): evidence that the two signs agree; p (opposite): evidence that they differ. Each is the larger of the two one-sided p-values, so a small value needs both signs to be clear.*

- **The prediction depends on how the news is dated.** By announcement day, λavg(0) exceeds λrel(0) up to day 40, so retaliation should *reduce* relative treatment. δrel is indeed negative at days 6–40, and about zero before. By first fixing, the ordering reverses over the first ten fixings, so retaliation should *increase* it, while the estimate is slightly negative. The signs agree again from fixings 11–20.
- **The only significant gap is not usable.** It is the same-day gap by announcement day ({{c;th_signs.csv;gap;set=base,horizon=impact;2}}, p = {{c;th_signs.csv;gap_p;set=base,horizon=impact;p}}), which comes from movement before the news (Section 3).
- **Agreement is never significant, and neither is disagreement.** At days 11–20, where both datings agree on a negative sign, p (same) is {{c;th_signs.csv;p_same;set=base,horizon=11-20;u2}} by announcement day and {{c;th_signs.csv;p_same;set=fix,horizon=11-20;u2}} by first fixing. Sampling error in λrel(0) enters the gap and δrel with opposite signs, which tilts the comparison towards disagreement.
- **The predicted effect is too small to detect.** With 14 partners, even full matching would change relative treatment by at most about 0.03 through day 20, and by 0.1 with only four effective partners. The standard error of δrel is {{c;th_signs.csv;dr_se;set=base,horizon=impact;u2}} on the day and {{c;th_signs.csv;dr_se;set=base,horizon=11-20;u2}} at days 11–20. This is a statement about power, not a restriction used in estimation.

**Does relative treatment change when retaliation arrives?** No change can be detected.

- *Across horizons.* δrel is {{c;th_timing.csv;est;set=fix,test=impact;2}} at the first fixing, {{c;th_timing.csv;est;set=fix,test=1-5;2}} at fixings 1–5 and {{c;th_timing.csv;est;set=fix,test=6-10;2}} at fixings 6–10, after all retaliation has arrived. The change from the first fixing to 6–10 is {{c;th_timing.csv;est;set=fix,test=6-10 minus impact;2}} (p = {{c;th_timing.csv;p;set=fix,test=6-10 minus impact;p}}), and there is none afterwards. A constant δrel is not rejected (p = {{c;th_timing.csv;p;set=fix,test=constant;p}}).
- *Timing compared with average protection.* This small drift comes right after retaliation, whereas the drop in δavg comes at fixings 11–20. The theory attributes both to the same news, so they should move together. The point estimates do not.
- *Same-window events.* Where retaliation falls in the same fixing window as the U.S. news, its effect should be there from the first fixing. δrel is then {{c;th_timing.csv;est;set=t_same,test=impact;2}} (standard error {{c;th_timing.csv;se;set=t_same,test=impact;u2}}).
- *Around separate foreign announcements.* Net of the path after unretaliated announcements, the relative response over five fixings changes by {{c;th_events_mean.csv;excess;group=retaliated (3 dates),weighting=equal,segment=post5;2}} on average (p = {{c;th_events_mean.csv;p;group=retaliated (3 dates),weighting=equal,segment=post5;p}}), or {{c;th_events_mean.csv;excess;group=retaliated (3 dates),weighting=pooled,segment=post5;2}} when events are weighted by the size of their relative tariffs (p = {{c;th_events_mean.csv;p;group=retaliated (3 dates),weighting=pooled,segment=post5;p}}). The sign depends on the weighting.

**Is the joint pattern consistent with the theory?**

{{TABLE:thjoint}}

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
| 1. Retaliation is anticipated at the U.S. announcement | Attenuation at the first fixing | Not found: δavg = {{e;fix;M2 del_avg;impact}} (90% interval {{ci;fix;M2 del_avg;impact}}). The interval is wide and there is no initial appreciation to attenuate, so this is only weak evidence against |
| 2. The retaliation announcement is itself news | Further attenuation or reversal at fixings 0–5 and around the foreign date | Not found: no significant change by fixings 6–10, and the dollar rose after retaliation; relative treatment shows no detectable change either |
| 3. Other developments or sampling uncertainty | Differences not tied to either announcement | Fits best: the slope difference appears one to three weeks later, when most windows contain further tariff news, and is insignificant at a typical tariff size |

A slow reaction to retaliation, or to the escalation that followed it, cannot be excluded. Nothing in the timing points to it specifically.

## 5. 2025: broad-based tariffs, expected retaliation and exchange rates

The 2018–20 coefficients are not applied to 2025. Tariff changes were up to ten times larger, hit most partners at once and were often reversed.

**Adjustment in 2025.** The 2018–20 loadings are applied to daily 2025 rates, with yields, VIX and equity data extended to 31 July 2025. Two limits matter.

- *Intraday moves cannot be adjusted*, because the database has no intraday partner yields or VIX. The 3-hour moves are labelled unadjusted.
- *Normal comovement broke down.* The loadings explain 23% of daily changes in the broad dollar in 2022–24 but none in 2025, with or without announcement windows. Re-estimating them on 2022–24 changes little (Appendix A7). The adjusted series therefore shows how far the dollar departed from its usual relation to yields and risk, not a clean trade component.

### 5.1 Broad exchange-rate movements

{{FIG:5|Exchange-rate movements during the 2025 tariff episode.}}

{{TABLE:phases}}

*Table 9. Financially adjusted USD changes (%) by phase; + = USD appreciation. Unadjusted changes are in Appendix A7.*

- **The adjusted dollar fell in every phase up to 21 April.** The cumulative decline is about 6% against the equal-weighted basket and 9.5% against the major currencies.
- **Liberation Day to 8 April:** {{c;y25_phases.csv;eq;outcome=adjusted,start=2025-04-02;2}}%. In a sell-off of this kind the dollar would normally have gained. It did not gain what normal comovement implies.
- **The largest decline followed the pause**: {{c;y25_phases.csv;eq;outcome=adjusted,start=2025-04-10;2}}% from 10 to 21 April, against all 14 currencies.
- **A little under half was recovered by the end of July.**

### 5.2 Major announcements

{{TABLE:y25}}

*Table 10. Major 2025 announcements. Adjusted moves run from the last noon fixing before to the first after the announcement, and several announcements share a window. Δτ̄: equal-weighted change in U.S. tariffs. Codes, as documented at the time: A retaliation announced; T threatened; E expected; X exemptions or de-escalation expected or delivered. Evidence: `tariff_followup/inputs/narrative_evidence.csv`.*

### 5.3 Comparison with 2018–20

{{FIG:6|Broad dollar responses to U.S. tariff escalations: 2018–20 by retaliation status and 2025 (financially adjusted).}}

In both episodes windows start at the last fixing before the news (other weights and unadjusted versions in Appendix A7).

- **First fixing.** No group shows a clear broad move: {{c;ev_compare.csv;mean;outcome=adjusted,group=2018-20 unretaliated,index=eq,window=d0;2}}% (unretaliated), {{c;ev_compare.csv;mean;outcome=adjusted,group=2018-20 retaliated,index=eq,window=d0;2}}% (retaliated) and {{c;ev_compare.csv;mean;outcome=adjusted,group=2025 U.S. escalations,index=eq,window=d0;2}}% (2025).
- **Five fixings later** the groups separate, but not as a retaliation story would predict. The dollar moved by {{c;ev_compare.csv;mean;outcome=adjusted,group=2018-20 retaliated,index=eq,window=d5;2}}% after retaliated 2018–20 escalations and {{c;ev_compare.csv;mean;outcome=adjusted,group=2025 U.S. escalations,index=eq,window=d5;2}}% after 2025 escalations.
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

{{TABLE:y25rel}}

*Table 11. Financially adjusted daily panels (M1), dated by announcement day: 2 January – 11 April 2025 and 2018–20.*

- **Positive, but roughly one-fifth of the 2018–20 size per pp at days 1–5 and less later.** Across noon windows with a U.S. tariff change the estimate is {{c;y25_windows_rel.csv;est;outcome=adjusted,sample=all windows with a U.S. tariff change;3}} (p = {{c;y25_windows_rel.csv;p;outcome=adjusted,sample=all windows with a U.S. tariff change;p}}). It is insignificant without China-only changes (p = {{c;y25_windows_rel.csv;p;outcome=adjusted,sample=without China-only changes;p}}).
- **Interpretation.** A smaller coefficient need not mean weaker transmission. Announced rates in 2025 were a poor guide to expected treatment, because negotiations, pauses and exemptions were expected for many partners.

## 6. Implications for the paper

**Answers to the five questions**

1. *How strong and persistent are the two channels after financial adjustment?* Relative treatment is about {{e;base;M1 lam_rel;11-20}}% per pp after two to four weeks and persists to day 60. Average protection has positive point estimates of 0.2–0.3 for about 20 days. They are not statistically distinguishable from zero and are smaller when the news is dated at the first fixing.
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

{{TABLE:robust}}

*Financially adjusted throughout. Stars: one-sided for λ > 0 and δavg < 0, two-sided for λavg(1) and δrel. "=": does not depend on the classification. Verified times: re-dates only events with a documented time. Author database: the authors' own events and markers. New information only: implementation dates carry no shock. The alternative R rules are described in Appendix A8. The last three sets estimate the financial loadings on 2014–17, without February–June 2020, and without lagged factors.*

With trade weights, the slope difference at days 11–20 is about a third of the baseline.

### A2. Unadjusted results and the financial adjustment

*Unadjusted counterpart of Table 2, dated by announcement day*

{{TABLE:mainun}}

{{FIG:8|Adjusted and unadjusted responses.}}

{{TABLE:finadj}}

*Unadjusted and adjusted estimates and their difference on paired replicates.*

*Responses of financial variables by retaliation status*

{{TABLE:finresp}}

*Per 1pp of τ̄; market closes, dated by announcement day; event jackknife. Relative yields across partners do not respond to relative treatment.*

### A3. Hypothesis tests and dependence-robust inference

{{TABLE:tests}}

*p-values: event jackknife / month-block jackknife. ">" and "<" are one-sided. Dated by announcement day.*

{{TABLE:inference}}

*Driscoll–Kraay standard errors use lag h + 4, do not include the loading variance and are available only at single horizons.*

### A4. Influential events and paths

{{TABLE:influence}}

{{FIG:7|Differences δavg,h and δrel,h.}}

{{TABLE:paths}}

### A5. Timing of retaliation: details

*Movement before the news, % per pp of τ̄*

{{TABLE:prenews}}

*Day-0 response: change from the fixing of t−1 to that of t, split by whether the news came after or before the fixing of t.*

*Separable foreign announcements, event by event (adjusted)*

{{TABLE:phases_ev}}

*$: broad dollar (%), measured from the last fixing before the U.S. news ("before") or before the foreign news (other columns). rel.: cross-currency slope on τ̃ (% per pp).*

*Mean broad-dollar change around the foreign announcement*

{{TABLE:realigned}}

*In brackets: share of 4,000 draws of non-announcement dates with a mean change at least as large in absolute value.*

*δrel by fixing range and its change between ranges*

{{TABLE:thtiming}}

*Predicted sign and estimate of δrel across sets: λrel(0) − λavg(0) → δrel (✓ signs agree)*

{{TABLE:thsets}}

*Dated by first fixing unless stated. Two-sided stars. Neither agreement nor disagreement is significant at 10% in any cell.*

*Relative response around separable foreign announcements, % per pp of τ̃ (adjusted)*

{{TABLE:thevents}}

*Measured from the last fixing before the foreign news. "Net of unretaliated path": minus the change in λrel(0) over the same fixings. Pooled slope: events weighted by Σ τ̃². In brackets: share of 4,000 draws of non-announcement dates with a change at least as large in absolute value; sampling error in λrel(0) is not included.*

*Leave-one-out influence (dated by first fixing)*

{{TABLE:tminfl}}

*Overlapping announcements*

{{TABLE:overlap}}

### A6. Announcement times, 2018–20

{{TABLE:ustimes}}

*Confidence: high = official statement, tweet or statutory time; medium = press time stamp or evening report; low = clock time not verified. Keeping the low-confidence events at their announcement day ("verified times" in A1) leaves the conclusions unchanged.*

### A7. 2025: unadjusted results and alternative loadings

{{TABLE:phasesun}}

*Phase changes (%).*

{{TABLE:fit25}}

*Share of daily variation explained by the financial component; negative = worse than the mean.*

{{TABLE:compare}}

*USD changes (%) around escalations, windows starting at the last fixing before the news: mean (s.e.) and slope through the origin (jackknife s.e.). No controls.*

{{TABLE:y25win}}

{{TABLE:y25tgt}}

*For de-escalations and mixed announcements the sign has no direct interpretation.*

### A8. Retaliation classifications and events, 2018–20

{{TABLE:agreement}}

{{TABLE:events}}

*source: "marker" = the authors' filled Figure 2 marker; "window" = 7-day rule. $ columns: adjusted broad-dollar change (%) from the last fixing before the news.*

### A9. Relation to previous reports and reproduction

- **Checks.** The unadjusted M1, M2 with the targeted classification, and the adjusted M1 reproduce the retaliation-intensity report exactly (maximum differences {{c;checks.csv;max_abs_diff;check=M1 unadjusted vs retint main;u1}}, {{c;checks.csv;max_abs_diff;check=M2 R=targeted vs retint main;u1}} and {{c;checks.csv;max_abs_diff;check=M1 adjusted vs retint adj;u1}}).
- **New in this version.** Adjusted outcomes as baseline, with loading uncertainty; announcement times and first-fixing dating; financial responses by retaliation status; the timing analysis; the sign comparison with the theory; adjusted 2025 data.
- **Not repeated.** Continuous retaliation intensity, separate foreign-retaliation responses, quantitative retaliation-restriction tests and cross-episode counterfactuals.
- **Code.** `code/tariff_consolidated/` (`python cs_build.py`). Outputs: `data/tariff_consolidated/`.
