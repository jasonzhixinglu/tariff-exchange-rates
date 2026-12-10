# Multilateral tariff transmission and expected retaliation

*This follow-up to `tariff_shock_REPORT.pdf` stands on its own. The two episodes are analysed separately and never pooled. 2018–20 is used to estimate the transmission channels and the effect of retaliation. 2025 is used to ask whether announcements carried information about broader multilateral tariff expectations, in particular expected retaliation by countries other than the one being targeted. Code, data and a reproduction guide are in `code/tariff_followup/README.md`. Results are in `data/tariff_followup/`.*

**Notation.** e is the log price of the dollar in foreign currency (×100), so an increase is a USD appreciation. τ_j is the U.S. tariff change on partner j, in pp of U.S. imports from j. s_j is j's retaliation, in pp of j's imports from the U.S. Bars denote cross-partner averages and tildes deviations from them. The panel has 14 partner currencies with equal weights. The model is Δē = λavg τ̄ + κavg s̄ and Δẽ = λrel τ̃ + κrel s̃.

## 1. Executive summary

> **What 2018–20 establishes.** One result is robust: *relative treatment*. A tariff on one partner moves the dollar against that partner relative to the others. The effect builds over several days: λrel ≈ 0.08–0.11 per pp from h = 2, with jackknife p ≤ 0.05 in the baseline. The mean over h = 0–10 is significant at 10% in every variant, including the author database, trade weights and news dating. A 10pp tariff on one partner raises the dollar about 1% against it. 2018–20 does **not** establish multilateral spillovers. The own-bilateral-exposure restriction λavg = λrel is never rejected (p ≥ 0.2), and the bystander response is zero, give or take 0.3%. It also does not establish bystander depreciation. The theory's symmetric retaliation restrictions are **rejected** (p ≤ 0.03 at every horizon tested). Quantitatively, retaliation was followed by a *stronger* dollar against the retaliator, the opposite of the theory. The one result that favours attenuation by retaliation is binary: U.S. tariff events that were met with retaliation produced no impact appreciation, while unretaliated ones did (δavg = −0.40, p = 0.04, at h = 0 only).

> **Were 2025 retaliation announcements associated with disproportionate common dollar moves?** No. Over 11 foreign retaliation announcements, the mean equal-weighted dollar move was +0.07% in 3-hour windows and -0.03% in daily windows. This is not distinguishable from 2018–20 (+0.16%), even though the 2025 tariffs were several times larger. Per pp of tariff, the 2025 moves were *smaller*. China's 34% (4 April) came with a dollar *appreciation* against everything except the majors. China's 84% (9 April) moved the dollar by less than 0.1%. China's 125% (11 April) came with a −0.44% move in 3 hours, the one sizeable common depreciation. It landed in the middle of the post-pause "sell America" phase, after China had said it would stop matching U.S. increases.

> **Is there independent evidence that retaliation changed expectations elsewhere?** Weak, and it mostly points the other way. Contemporaneous reporting supports a channel from U.S. announcements to broad retaliation expectations (February–early April), and one from pauses to lower expectations (the EU suspended its countermeasures the day after the 9 April pause). After China's retaliation, however, partners rushed to negotiate bilaterally: Vietnam, Taiwan, India, Korea and Japan all did, and Japan and Korea publicly disowned a joint front. China's retaliation isolated China more than it spread retaliation.

> **Can anticipated broad retaliation quantitatively account for the 2025 discrepancy?** No. With the coefficients estimated in 2018–20, retaliation is followed by dollar *appreciation* (κavg > 0), so adding anticipated retaliation (γ, θ > 0) moves the predictions *further* from what was observed. No non-negative γ or θ fits the April episode. Only when κ is *imposed* from theory, a restriction the 2018–20 data reject, can anticipated retaliation lower the predicted dollar. Even then the announced retaliation alone overshoots at h ≥ 1. At h = 0 theory gives κavg ≈ 0, so no amount of expected retaliation helps. Matching Liberation Day's own window requires partners to expect retaliation of about one-fifth of the U.S. tariff (γ\* ≈ 0.19). That number is plausible, but the same coefficients then predict 2–3% dollar falls on each Chinese retaliation day, and those did not happen.

> **What can go into the paper.** (i) The relative-treatment result for 2018–20, stated as gradual. (ii) The binary attenuation result at impact, labelled as a reduced-form association. (iii) A clear statement that 2018–20 does not identify multilateral spillovers, bystander depreciation or the symmetric retaliation mapping. (iv) A descriptive account of 2025 that does not attribute the dollar's weakness to expected retaliation. The expectations extension of §4 can be stated as theory with illustrative magnitudes, but it is not supported as an explanation of 2025.

## 2. 2018–20: evidence on multilateral tariff transmission

**Estimation.** Local projections at horizons h = 0–10 business days, on the corrected database with equal weights, from 2018 to 2020. Two estimators are used:

- the *aggregate* regression: the cross-currency average (NEER) on τ̄ and s̄;
- the *cross-sectional* regression: date fixed effects, with each currency on τ̃ and s̃.

The joint panel gives the same numbers (supporting files). Foreign retaliation is quantitative and dated on its own announcement day. Foreign-only dates are included, so the jackknife has G = 49 clusters (U.S. event days and foreign announcement days). Inference uses the delete-one-event jackknife with t(48); joint tests use the jackknife Wald F(q, 48).

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_followup/figures/fig1_2018_paths.png"><figcaption><b>Figure 1.</b> Average protection (left, NEER regression) and relative treatment (right, date fixed effects), per 1pp of tariff, with 90% event-jackknife bands. Dashed: the binary-retaliation model for unretaliated events.</figcaption></figure>

**Table 1. Coefficients by horizon (separate regressions; jackknife s.e. in parentheses; \* p<0.10, \*\* p<0.05, \*\*\* p<0.01).**

| h | λavg | λrel | λavg − λrel | κavg | κrel |
|---|---|---|---|---|---|
| 0 | 0.141 (0.109) | -0.001 (0.013) | 0.142 (0.117) | 0.184 (0.337) | 0.033\*\* (0.015) |
| 1 | 0.166\*\* (0.076) | 0.063\* (0.034) | 0.103 (0.084) | 0.286 (0.372) | -0.000 (0.023) |
| 2 | 0.062 (0.146) | 0.087\*\* (0.040) | -0.026 (0.163) | 0.335 (0.471) | 0.020 (0.023) |
| 3 | -0.016 (0.238) | 0.078\*\* (0.035) | -0.094 (0.256) | 0.510 (0.439) | 0.031 (0.023) |
| 5 | -0.004 (0.245) | 0.101\*\* (0.050) | -0.105 (0.277) | 0.872 (0.579) | 0.009 (0.046) |
| 10 | 0.150 (0.245) | 0.109\*\*\* (0.038) | 0.042 (0.242) | 0.731 (0.608) | 0.063 (0.095) |
| mean h0–10 | 0.076 (0.174) | 0.084\*\* (0.035) | -0.008 (0.191) | 0.753 (0.467) | 0.029 (0.041) |
| mean h5–10 | 0.064 (0.195) | 0.103\*\* (0.041) | – | 1.044\* (0.618) | 0.040 (0.067) |

### 2.1 Average protection and relative treatment

- **λavg is front-loaded and imprecise.** It is 0.14 at h = 0 (p = 0.20) and 0.17 at h = 1 (p = 0.035), then indistinguishable from zero. Over h = 0–10 it averages 0.08 (p = 0.67).
- **λrel builds gradually and is precise.** It is zero on impact, 0.06–0.09 from h = 1–2, and 0.10–0.11 by h = 5–10 (p ≤ 0.05; p = 0.006 at h = 10). The mean over h = 0–10 is 0.084 (p = 0.02).
- **The own-bilateral-exposure restriction λavg = λrel is not rejected at any horizon.** λrel does not dominate λavg: the mean difference is 0.01 (one-sided p = 0.48). The two coefficients are estimated with very different precision, so "not rejected" here is mostly a statement about the imprecision of λavg.
- **The different dynamics are only partly supported.** The relative build-up λrel(5–10) − λrel(0) = 0.10 is significant (p = 0.006). The average front-loading λavg(0) − λavg(5–10) = 0.08 is not (p = 0.61). The difference between them (DiD) is 0.18 (p = 0.27). Dropping the most influential events (1 Aug 2018, 30 May 2019, 10 May 2019) gives p ≈ 0.11–0.12. With trade weights the DiD is zero. So "relative effects are gradual" is supported. The contrast "average immediate vs relative gradual" is not statistically established.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_followup/figures/fig2_2018_implied.png"><figcaption><b>Figure 2.</b> Implied responses with 90% jackknife intervals. (a) A 10pp U.S. tariff on one partner: against that partner (red), against each untargeted bystander (green), and the equal-weighted NEER (blue). (b) 10pp of retaliation by one partner: estimated (solid) vs the symmetric theory mapping κ(λ) (dotted).</figcaption></figure>

**Table 2. Implied responses to a single-partner shock (%; 90% jackknife interval in brackets).**

| response, % | h=0 | h=1 | h=3 | h=5 | h=10 |
|---|---|---|---|---|---|
| 10pp U.S. tariff on one partner: vs that partner | 0.09 [-0.08, 0.26] | 0.70\*\* [0.17, 1.23] | 0.72\*\* [0.23, 1.20] | 0.93\*\* [0.28, 1.58] | 1.12\*\*\* [0.42, 1.82] |
|   … vs each bystander | 0.10 [-0.04, 0.24] | 0.07 [-0.03, 0.17] | -0.07 [-0.37, 0.24] | -0.07 [-0.41, 0.26] | 0.03 [-0.26, 0.32] |
|   … NEER (equal weights) | 0.10 [-0.03, 0.23] | 0.12\*\* [0.03, 0.21] | -0.01 [-0.30, 0.27] | -0.00 [-0.30, 0.29] | 0.11 [-0.19, 0.40] |
| 10pp retaliation by one partner: vs the retaliator (estimated κ) | 0.44\*\* [0.11, 0.76] | 0.20 [-0.20, 0.60] | 0.65\*\* [0.12, 1.18] | 0.70 [-0.34, 1.74] | 1.11 [-0.75, 2.97] |
|   … vs the retaliator (theory κ from λ) | -0.09 [-0.26, 0.08] | -0.70\*\* [-1.23, -0.17] | -0.72\*\* [-1.20, -0.23] | -0.93\*\* [-1.58, -0.28] | -1.12\*\*\* [-1.82, -0.42] |
|   … NEER (estimated κ) | 0.13 [-0.27, 0.54] | 0.20 [-0.24, 0.65] | 0.36 [-0.16, 0.89] | 0.62 [-0.07, 1.32] | 0.52 [-0.21, 1.25] |
|   … NEER (theory κ from λ) | 0.00 [-0.21, 0.22] | -0.63\* [-1.19, -0.07] | -0.78\*\* [-1.36, -0.20] | -1.00\*\* [-1.82, -0.18] | -1.09\*\*\* [-1.73, -0.45] |

A 10pp tariff on one partner moves the dollar against that partner by about 0.7% from h = 1 and 1.1% by h = 10, both significant. Against bystanders the response is zero at every horizon: −0.03 over h = 5–10, with an interval of about ±0.3. The NEER rises 0.12% at h = 1 (p = 0.035) and is otherwise zero.

### 2.2 Retaliation

The quantitative baseline dates foreign retaliation on its own announcement day and includes foreign-only dates. The symmetric theory pins down κ given λ:

- κrel = (λrel − λavg)/(N − 1)
- κavg = −(N − 1)λrel + (λrel − λavg)/(N − 1)

This mapping reproduces eqs. (retal-bilateral) and (retal-neer) of the paper to machine precision.

- **Estimated κ has the wrong sign.** 10pp of retaliation by one partner is followed by a dollar *appreciation* against that partner: +0.44% at h = 0 (p = 0.03), and positive but imprecise later. The theory implies −0.09 at h = 0 and −0.7 to −1.1 from h = 1, the mirror image of the tariff response. κavg is positive at every horizon. It averages +1.04 over h = 5–10 (p = 0.10).
- **The two restrictions are jointly rejected:** F(2,48) = 7.7 (p = 0.001) at h = 0, and p ≤ 0.03 at h = 1, 5 and 10. The rejection survives the author database, trade weights, news dating and retaliation attributed to the U.S. event it answers (s_att). Only s_att at h = 1 fails to reject (p = 0.12; Appendix Table A1).
- **Binary R.** Unretaliated U.S. events show impact appreciation (λavg(R=0) = 0.20, p = 0.007). Retaliated ones do not (λavg(R=1) = −0.21; difference δavg = −0.40, p = 0.04). The difference is gone from h = 1. This fits the idea that expected retaliation attenuates the impact of protection on the effective dollar. However, it is identified only by which U.S. events were *later* met with retaliation, and those events differ in size and in target, mostly China.

**General mechanism vs exact restrictions.** The data support the binary attenuation association at impact. They reject the exact symmetric restrictions, and they do not show that measured foreign tariffs, *per pp*, depreciate the dollar. Retaliation days in 2018–20 are mostly Chinese, and they coincide with escalation phases in which the dollar strengthened. This is a plausible reason the quantitative κ picks up escalation-phase risk-off rather than the retaliation channel.

**Table 3. Tests (baseline; separate regressions).**

| test | estimate | inference |
|---|---|---|
| λavg = λrel (own-bilateral exposure), h=0 | 0.142 | t(48), p = 0.231 |
| λavg = λrel (own-bilateral exposure), h=1 | 0.103 | t(48), p = 0.222 |
| λavg = λrel (own-bilateral exposure), h=5 | -0.105 | t(48), p = 0.707 |
| λavg = λrel (own-bilateral exposure), h=10 | 0.042 | t(48), p = 0.865 |
| λrel > λavg (one-sided), mean h0–10 | 0.008 | p = 0.483 |
| Symmetric retaliation restrictions (κavg, κrel = theory), h=0 | F = 7.66 | F(2,48), p = 0.001 |
| Symmetric retaliation restrictions (κavg, κrel = theory), h=1 | F = 5.34 | F(2,48), p = 0.008 |
| Symmetric retaliation restrictions (κavg, κrel = theory), h=5 | F = 3.73 | F(2,48), p = 0.031 |
| Symmetric retaliation restrictions (κavg, κrel = theory), h=10 | F = 3.85 | F(2,48), p = 0.028 |
| Relative build-up λrel(5–10) − λrel(0) | 0.104 | p = 0.006 |
| Average front-loading λavg(0) − λavg(5–10) | 0.077 | p = 0.608 |
| Difference in dynamics (DiD) | 0.181 | p = 0.265 |
|   DiD dropping 1 most influential event(s) (2018-08-01) | 0.280 | p = 0.121 |
|   DiD dropping 2 most influential event(s) (2018-08-01;2019-05-30) | 0.220 | p = 0.112 |
|   DiD dropping 3 most influential event(s) (2018-08-01;2019-05-30;2019-05-10) | 0.266 | p = 0.118 |
| Binary R: λavg, unretaliated U.S. events, h=0 | 0.196 | p = 0.007 |
| Binary R: δavg (retaliated − unretaliated), h=0 | -0.403 | p = 0.040 |
| Binary R: λavg, retaliated U.S. events, h=0 | -0.207 | p = 0.251 |

### 2.3 Strength of the evidence

| Proposition | Verdict | Basis |
|---|---|---|
| Multilateral spillovers (rejection of own-bilateral exposure, λavg ≠ λrel) | **Not supported** | λavg − λrel insignificant at all h (p ≥ 0.2); mean difference −0.01 |
| Positive relative treatment (λrel > 0) | **Supported** (gradual) | λrel > 0 from h = 2, p ≤ 0.05; mean 0.084 (p = 0.02); robust to the author database, trade weights and news dating |
| Bystander depreciation | **Not supported** | Bystander response ≈ 0 (−0.03 over h5–10, interval ±0.3) |
| Retaliation attenuates/reverses effective appreciation | **Partial, reduced form only** | Binary δavg(0) = −0.40 (p = 0.04), impact only. Quantitative κ has the wrong sign; theory restrictions rejected |

## 3. 2025: anatomy of the tariff episode

**Units.** Each major U.S. tariff action and foreign retaliation announcement from 31 January to 11 August 2025 is one *announcement unit*, 49 in all. Release times come from contemporaneous sources (`inputs/announcement_times.csv`): Truth Social archive timestamps, White House pool reports, wire flashes and official releases. Where only an upper bound is known (mostly Chinese, EU and Canadian releases), the pre-announcement quote is taken before the earliest plausible release and the window is measured to the upper bound plus the window length. Implementations (tariffs taking effect) are not news, unless the market doubted them; the 3 March reinstatement after the February pause is treated as news. The database codes Liberation Day at full Annex I rates; a 0.7 coverage scaling is reported as robustness.

**Windows.** The baseline is 3 hours after the first quote following the release, from hourly data, with CNH standing in for the CNY. Every window is cut off before the next unit starts, and windows that were cut short are flagged. Alternatives are 1, 8 and 24 hours, and the Fed H.10 noon-to-noon window that *first reflects* the announcement. 27 of the 49 units occurred after noon ET or on a weekend. A daily panel keyed to calendar dates, as in the previous report, credits such news to a noon fixing taken *before* it happened. The 9 April pause (13:18 ET) is one of them; it is now in the 9–10 April H.10 window.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_followup/figures/fig4_2025_chronology.png"><figcaption><b>Figure 4.</b> Each 2025 unit, chronologically: the equal-weighted dollar (diamond), the dollar against the four majors (blue: EUR, JPY, CHF, GBP) and against nine EM/commodity currencies (orange). The 3-hour window is the baseline. Labels give the average U.S. (τ̄) and foreign (s̄) tariff change.</figcaption></figure>

**Table 4. 2025 announcement units, January – 11 April (3-hour windows unless stated; %).** τ̄ and s̄ are average tariff changes (pp). "Targets" and "others" are the dollar against currencies whose tariff changed and against the rest. "Majors" are EUR, JPY, CHF and GBP; "EM/comm." are the other nine non-China currencies. (≤): release time is an upper bound.

| time (ET) | announcement | class | τ̄ | s̄ | ē (3h) | targets | others | diff | majors | EM/comm. | S&P fut. % | ē (H.10) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 31 Jan 13:04 | White House (Leavitt) confirms 25% Canada/Mexico (10% energy) and 10% China from Feb 1, denying the 12:12 Reuters 'March 1' report | us escalation | 3.9 |  | 0.43 | 0.82 | 0.32 | 0.50 | 0.35 | 0.46 | -1.2 | 0.53 |
| Sat 01 Feb 17:40 | Weekend: orders signed (Sat 17:40); Trudeau announces 25% on C\$30bn + C\$125bn (21:00); Mexico 'Plan B', China countermeasure pledge | foreign retaliation |  | 0.66 | 1.06 | 1.76 | 1.00 | 0.76 | 0.80 | 1.26 | -1.9 | 0.53 |
| Mon 03 Feb 10:28 (≤) | 30-day pause of Mexico tariffs after Sheinbaum-Trump call (Sheinbaum post by 10:28; Trump 10:41) | us deescalation | -1.8 |  | -0.38 | -2.58 | -0.21 | -2.36 | -0.10 | -0.54 | 0.8 | 0.53 |
| Mon 03 Feb 16:41 (≤) | 30-day pause of Canada tariffs (Trudeau post by 16:41; Trump 16:57); Canada suspends its retaliation | us deescalation | -1.4 | -0.66 | -0.23 | -1.07 | -0.16 | -0.91 | -0.15 | -0.26 | 0.2 | -0.81 |
| Tue 04 Feb 00:05 | China: 15% coal/LNG, 10% crude, farm machinery, cars; export controls, Google probe (minutes after the U.S. 10% took effect) | foreign retaliation |  | 0.08 | -0.06 | -0.09 | -0.05 | -0.04 | -0.02 | -0.07 | -0.2 | -0.81 |
| Sun 09 Feb 15:25 | Trump (Air Force One, Sunday): 25% on all steel and aluminum (proclamations Feb 10 17:24) | us escalation | 0.4 |  | 0.30 | 0.29 | 0.31 | -0.02 | 0.33 | 0.30 | 0.2 | 0.11 |
| Thu 13 Feb 13:52 | Trump signs the 'Fair and Reciprocal Plan' memorandum (reciprocal tariffs by partner, no rates) | threat |  |  | -0.27 | – | -0.27 | – | -0.26 | -0.27 | 0.6 | -0.55 |
| Thu 27 Feb 08:46 | Trump: Canada/Mexico tariffs go ahead Mar 4; China additional 10% (to 20%) | us escalation | 0.7 |  | 0.36 | 0.44 | 0.35 | 0.09 | 0.33 | 0.37 | -0.8 | 0.57 |
| Mon 03 Mar 14:38 | Trump: 'no room left' - Canada/Mexico 25% start tomorrow | us escalation | 3.2 |  | 0.06 | 0.48 | -0.02 | 0.50 | -0.12 | 0.15 | -0.7 | -0.00 |
| Mon 03 Mar 22:49 (≤) | Canada: 25% on C\$30bn from 00:01 Mar 4, C\$125bn in 21 days (PMO statement by 22:49) | foreign retaliation |  | 0.66 | 0.07 | 0.15 | 0.06 | 0.09 | -0.05 | 0.18 | -0.1 | -0.00 |
| Tue 04 Mar 00:02 | China: 10-15% on U.S. farm goods from Mar 10; entity listings | foreign retaliation |  | 0.11 | -0.02 | 0.06 | -0.02 | 0.08 | -0.04 | -0.02 | -0.1 | -0.00 |
| Tue 04 Mar 12:40 | Trump: if Canada retaliates, the U.S. reciprocal tariff will increase by a like amount (counter-retaliation threat) | threat |  |  | -0.25 | – | -0.25 | – | -0.23 | -0.28 | 1.2 | -0.90 |
| Thu 06 Mar 11:29 | USMCA-compliant goods exempted (Trump post on Mexico 11:29; orders for both at 14:47) | us deescalation | -1.3 |  | 0.03 | 0.09 | 0.02 | 0.06 | -0.05 | 0.07 | -1.2 | -0.23 |
| Thu 06 Mar 16:30 (approx.) | Canada delays its second wave (C\$125bn) | foreign deescalation |  | -0.53 | -0.01 | -0.13 | -0.00 | -0.12 | 0.04 | -0.03 | 0.3 | -0.08 |
| Tue 11 Mar 10:06 | Trump: extra 25% (to 50%) on Canadian steel/aluminum from Mar 12 over Ontario's electricity surcharge | threat | 0.1 |  | 0.04 | 0.35 | 0.01 | 0.34 | -0.09 | 0.10 | -0.5 | -0.08 |
| Tue 11 Mar 15:01 (≤) | Ontario suspends its surcharge; White House drops the 50% (25% stays) | us deescalation | -0.1 |  | -0.11 | -0.37 | -0.09 | -0.28 | 0.14 | -0.22 | 0.4 | -0.02 |
| Wed 12 Mar 02:02 (≤) | EU: restores 2018/2020 rebalancing measures and a new list (up to EUR26bn) | foreign retaliation |  | 0.14 | -0.09 | -0.20 | -0.08 | -0.12 | -0.09 | -0.10 | 0.4 | -0.02 |
| Wed 12 Mar 08:36 | Canada: 25% on C\$29.8bn of U.S. steel, aluminum and other goods | foreign retaliation |  | 0.13 | -0.06 | -0.05 | -0.06 | 0.01 | -0.10 | -0.04 | -0.9 | -0.02 |
| Thu 13 Mar 07:58 | Trump: 200% on EU wine and champagne unless the EU drops its whiskey tariff (counter-retaliation threat) | threat | 0.1 |  | 0.09 | 0.17 | 0.08 | 0.10 | 0.10 | 0.08 | -0.7 | 0.04 |
| Wed 26 Mar 17:16 | 25% Section 232 tariffs on autos and parts (Leavitt preview 13:12; Trump 17:16) | us escalation | 2.3 |  | 0.14 | 0.15 | 0.06 | 0.08 | 0.14 | 0.16 | -0.3 | -0.03 |
| Wed 02 Apr 16:05 | Liberation Day: 10% baseline + country-specific reciprocal rates (CN 34%, EU 20%, JP 24%...) | us escalation | 20.1 |  | 0.03 | 0.12 | -0.54 | 0.66 | -0.37 | 0.12 | -3.2 | -1.13 |
| Thu 03 Apr 14:37 (≤) | Canada: 25% countermeasure on non-CUSMA U.S. vehicles (magnitude unresolved) | foreign retaliation |  |  | 0.09 | – | 0.09 | – | 0.02 | 0.14 | -1.4 | 0.98 |
| Fri 04 Apr 06:22 (≤) | China: 34% on all U.S. goods from Apr 10; rare-earth export controls; entity listings | foreign retaliation |  | 2.43 | 0.41 | 0.46 | 0.41 | 0.05 | -0.28 | 0.71 | -1.6 | 0.98 |
| Mon 07 Apr 11:14 | Trump: additional 50% on China from Apr 9 unless China withdraws its 34% by Apr 8 | threat |  |  | 0.15 | – | 0.15 | – | 0.17 | 0.12 | 2.7 | 0.95 |
| Tue 08 Apr 13:09 | White House confirms an additional 50% on China (total 104%) from Apr 9 | us escalation | 3.6 |  | 0.07 | 0.17 | 0.07 | 0.10 | -0.25 | 0.21 | -2.1 | -0.27 |
| Wed 09 Apr 07:14 (≤) | China raises its tariff on U.S. goods from 34% to 84% | foreign retaliation |  | 3.57 | -0.07 | -0.09 | -0.07 | -0.02 | -0.42 | 0.11 | -1.3 | -0.27 |
| Wed 09 Apr 09:13 | EU member states approve countermeasures on EUR22bn of U.S. goods (steel retaliation) | foreign retaliation |  | 0.12 | 0.06 | 0.32 | 0.04 | 0.28 | 0.42 | -0.09 | 0.9 | -0.27 |
| Wed 09 Apr 13:18 | 90-day pause of reciprocal rates above 10% for all but China; China raised to 125% | mixed | -6.9 |  | -0.48 | 0.17 | -1.66 | 1.84 | 1.07 | -1.20 | 8.1 | -1.25 |
| Thu 10 Apr 07:05 (≤) | EU suspends its countermeasures for 90 days | foreign deescalation |  | -0.12 | -0.38 | -0.81 | -0.34 | -0.47 | -0.84 | -0.13 | -0.5 | -1.25 |
| Fri 11 Apr 04:12 (≤) | China raises its tariff on U.S. goods to 125% and says it will ignore further U.S. increases | foreign retaliation |  | 2.93 | -0.44 | -0.51 | -0.43 | -0.08 | -0.45 | -0.43 | -0.2 | -1.01 |

**What the windows show.**

- **January–March.** Escalation and the dollar moved together, *mostly through EM and commodity currencies*. 31 January: +0.43. The 1–2 February weekend: +1.06. The 27 February confirmation: +0.36. Pauses reversed these moves: Mexico −0.38 (−2.6% against the MXN), Canada −0.23. Targets moved more than others, which is the relative channel. Retaliation units were small and mixed: −0.09 to +0.07, apart from the weekend that also contained the U.S. signing.
- **The April escalation (2–8 April).** Liberation Day (16:05 ET) gave an equal-weighted move of only +0.03 in 3 hours. That near-zero average hides a split: the dollar fell 0.4% against the majors and rose about 0.1% against EM/commodity currencies, while S&P futures fell 3.2%. China's 34% (by 06:22 ET on 4 April) came with +0.41: the dollar fell against the majors and rose 0.7% against EM. The 7 April threat and the 8 April 104% each moved the average by less than +0.2. Over 2–8 April the equal-weighted dollar rose 1.0%: +2.0% against EM/commodity currencies and −1.5% against the majors (the CHF and JPY appreciated).
- **The pause and after (9–11 April).** China's 84% (≤07:14) gave −0.07 and the EU vote +0.06. The 90-day pause and China's 125% were announced in one post (13:18), which cannot be separated. The average fell 0.48. The dollar rose 1.07% against the majors and fell 1.2% against EM/commodity currencies (S&P +8.1%). The EU's suspension (10 April) gave −0.38. China's 125% (11 April) gave −0.44. From the 8 April close to 11 April the dollar fell 2.9% (2.4% from the pause onward) against *every* group, majors and EM alike, during the Treasury sell-off. The 2–11 April total was −1.9%.
- **De-escalation and deals.** Geneva (12 May) came with a dollar *rise* of +0.65, the largest of any 2025 unit apart from the February weekend. Deals and delays mostly coincided with small dollar rises or with nothing.

**Same-day actions that cannot be separated.** These are the 1–2 February weekend (U.S. signing, Canada's retaliation, Mexico's and China's pledges), the 3 February Canada pause and Canada's suspension, the 9 April pause and China's 125% in one post, the 11–13 April electronics exemption and its Sunday walk-back, and the U.S. and Chinese cuts at Geneva. The full list is in Appendix Table A3.

### 3.2 Retaliation announcements, 2018–20 vs 2025

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_followup/figures/fig3_retaliation_episodes.png"><figcaption><b>Figure 3.</b> Foreign retaliation announcements. Common window: the H.10 noon-to-noon change that first reflects the announcement. Filled: no U.S. tariff news or other major news in the window. Hollow: coincides with U.S. tariff news or other major news.</figcaption></figure>

**Table 5. Summary across retaliation announcements (no per-event ratios).**

| episode | window | sample | n | mean s (pp) | mean ē | median ē | share ē < 0 | mean differential | median differential | slope ē on s̄ (s.e.) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2018-20 | H.10 daily | all | 9 | 3.9 | 0.16 | 0.15 | 0.33 | 0.10 | 0.14 | 0.51 (0.36) |
| 2018-20 | H.10 daily | isolated only | 3 | 4.3 | 0.05 | 0.12 | 0.33 | 0.10 | 0.15 | 0.19 (0.11) |
| 2025 | 24h | all | 11 | 14.4 | -0.02 | -0.07 | 0.73 | 0.08 | 0.08 | 0.01 (0.12) |
| 2025 | 24h | isolated only | 9 | 12.8 | -0.20 | -0.07 | 0.89 | 0.10 | 0.08 | -0.11 (0.08) |
| 2025 | H.10 daily | all | 11 | 14.4 | -0.03 | -0.02 | 0.73 | -0.03 | 0.04 | -0.04 (0.14) |
| 2025 | H.10 daily | isolated only | 1 | 41.0 | -1.01 | -1.01 | 1.00 | 0.70 | 0.70 | – (–) |
| 2025 | 3h | all | 11 | 14.4 | 0.07 | -0.06 | 0.64 | 0.10 | 0.05 | 0.01 (0.07) |
| 2025 | 3h | isolated only | 9 | 12.8 | -0.07 | -0.06 | 0.78 | 0.03 | 0.01 | -0.07 (0.05) |

- **No disproportionate common depreciation.** In the common daily window the mean ē was +0.16 in 2018–20 and -0.03 in 2025. In 3-hour windows the 2025 mean was +0.07 (median -0.06). The average 2025 tariff was nearly four times larger, yet the slope of ē on s̄ is about zero in 2025: +0.005 (s.e. 0.067) per pp in 3-hour windows. In 2018–20 it was positive but imprecise.
- **China.** On 4 April (34%) the dollar *rose* (+0.41 in 3h, +0.98 in the daily window). On 9 April (84%) it moved by −0.07 in 3h. On 11 April (125%) it fell 0.44 in 3h and 1.0 in the daily window, the only large common depreciation on a retaliation announcement. That announcement also said China would stop matching U.S. increases, and it fell in the 9–11 April phase when the dollar fell against everything. Compared with 2018–20 Chinese announcements, which moved ē by −0.23 to +0.78, the 2025 moves are not out of range, despite tariffs 5–10 times larger.
- **The retaliator's differential.** In 2025 the dollar barely moved against China relative to others (CNH is tightly managed). Mean differentials are close to zero in both episodes.
- **Isolated vs coincident.** Most 2025 retaliation announcements were isolated *in the 3-hour window*: 9 of 11, with a mean of −0.08. In the daily window, almost none were: 10 of 11 share the noon-to-noon window with U.S. tariff news or other major news. This is why the daily panel cannot separate the two.

## 4. Expected multilateral retaliation

**Extension.** Announcements revise expected tariffs:

- ΔE[τ] = τ_t
- ΔE[s] = s_t + γ τ_t + θ s̄_t · 1

γ is matching retaliation expected from the partners a U.S. tariff targets. θ is a uniform increase in expected retaliation by every partner, triggered by an actual retaliation announcement. Substituting into Δē = λavg τ̄ + κavg s̄ and Δẽ = λrel τ̃ + κrel s̃:

- **average:** Δē = (λavg + γκavg) τ̄ + (1 + θ) κavg s̄
- **relative:** Δẽ = (λrel + γκrel) τ̃ + κrel s̃

θ s̄ 1 has no cross-sectional deviation, so it drops out of the relative equation.

**Alternative (C′).** The extra retaliation falls only on partners that have not yet retaliated (indicator D_k, with share d̄):

- Δē = (λavg + γκavg) τ̄ + (1 + θ d̄) κavg s̄
- Δẽ = (λrel + γκrel) τ̃ + κrel [s̃ + θ s̄ (D − d̄)]

C′ does affect relative exchange rates.

**Consistency with the paper.** All closed forms were verified numerically against the matrix model to 1e-15 (Validation §4). Under the symmetric mapping, κavg = −(N − 1)λrel + (λrel − λavg)/(N − 1). If λrel > 0, κavg is negative and large (about −13 λrel). Expected retaliation then lowers the predicted dollar: (i) through γ, because U.S. announcements carry expected retaliation, and (ii) through θ, because a retaliation announcement signals more to come. If κavg ≥ 0, as estimated, neither channel can lower it.

**No double counting.** Expected-but-unannounced retaliation is tracked as a stock for each partner. γτ_k is added at U.S. announcements and θs̄ at foreign ones. When k later announces s_k, only s_k − min(s_k, stock_k) is news. Pauses remove expected retaliation still in the stock. γ and θ are illustrative mappings from announcements to expectations. They are not estimated or identified, and a better fit does not mean a parameter is the true one.

## 5. Interpreting 2025 using the 2018–20 evidence

Three coefficient sets are kept separate throughout:

- **unrestricted:** λavg and κavg from the NEER regression, λrel and κrel from the date-FE regression;
- **theory-restricted:** the two-parameter restricted model, with κ implied;
- **λ estimated, κ imposed by theory:** the unrestricted λ's combined with κ(λ) from the mapping.

They are applied to the 2025 units under Model A (announced tariffs only), Model B (γ) and Models C/C′ (θ), at h = 0, 1, 5. Uncertainty is propagated by recomputing every prediction with each jackknife replicate's coefficients. **Using 2018–20 coefficients for 2025 assumes that transmission per pp of tariff is stable across episodes.** Nothing below tests that assumption. The discrepancies are as consistent with instability, such as the dollar trading as a risk asset in 2025 or tariffs far outside the 2018–20 range, as with omitted expectations. The 2025 tariffs on China (34–125pp) are far beyond the 2018–20 range (at most about 25pp), so every linear prediction for China is an extrapolation.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_followup/figures/fig5_models_april.png"><figcaption><b>Figure 5.</b> April escalation (2 April 16:04 to 11 April 17:00 ET): cumulative predicted equal-weighted dollar under Models A/B/C/C′, with h = 0 and h = 5 coefficients and 90% jackknife intervals, against the observed total (solid red) and the sum of the announcement windows (dashed). Panels have different scales.</figcaption></figure>

**Table 6. Cumulative April predictions (%, 90% jackknife interval).**

| coefficients | h | A | B, γ = 0.5 | B, γ = 1 | C, θ = 1 | C, θ = 2 | C, θ = 5 | C′, θ = 2 |
|---|---|---|---|---|---|---|---|---|
| unrestricted | 0 | 4.0 [-1.6, 9.6] | 4.5 [-2.4, 11.5] | 5.3 [-3.8, 14.3] | 5.5 [-4.2, 15.3] | 7.0 [-7.1, 21.1] | 11.4 [-16.0, 38.8] | 6.6 [-6.4, 19.6] |
| unrestricted | 1 | 5.3 [-0.3, 11.0] | 6.1 [-1.2, 13.5] | 7.3 [-2.5, 17.1] | 7.7 [-2.9, 18.2] | 10.0 [-5.5, 25.5] | 16.8 [-13.5, 47.0] | 9.4 [-4.9, 23.6] |
| unrestricted | 5 | 7.7 [-1.9, 17.3] | 10.2 [-1.6, 21.9] | 13.7 [-1.5, 28.8] | 14.8 [-1.5, 31.1] | 21.8 [-1.8, 45.4] | 42.5 [-3.7, 88.7] | 20.0 [-1.7, 41.8] |
| theory-restricted | 0 | 3.6 [-1.2, 8.4] | 4.0 [-1.9, 10.0] | 4.7 [-3.0, 12.3] | 4.9 [-3.4, 13.1] | 6.1 [-5.8, 18.0] | 9.7 [-13.2, 32.5] | 5.8 [-5.2, 16.7] |
| theory-restricted | 1 | 3.4 [-2.2, 9.0] | 3.6 [-3.5, 10.8] | 3.9 [-5.5, 13.4] | 4.0 [-6.1, 14.2] | 4.7 [-10.2, 19.6] | 6.5 [-22.5, 35.6] | 4.5 [-9.2, 18.2] |
| theory-restricted | 5 | 4.1 [-4.0, 12.1] | 5.4 [-4.1, 15.0] | 7.3 [-4.6, 19.3] | 8.0 [-4.8, 20.8] | 11.8 [-6.3, 30.0] | 23.2 [-11.7, 58.1] | 10.9 [-5.9, 27.6] |
| λ estimated, κ from theory | 0 | 2.4 [-2.7, 7.5] | 2.4 [-3.4, 8.2] | 2.4 [-4.5, 9.4] | 2.4 [-4.9, 9.7] | 2.5 [-7.2, 12.1] | 2.6 [-14.2, 19.3] | 2.5 [-6.6, 11.5] |
| λ estimated, κ from theory | 1 | -5.1 [-12.4, 2.2] | -7.6 [-17.1, 1.9] | -11.1 [-23.7, 1.4] | -12.3 [-25.9, 1.3] | -19.4 [-39.2, 0.4] | -40.4 [-78.8, -2.0] | -17.6 [-35.8, 0.6] |
| λ estimated, κ from theory | 5 | -12.6 [-27.8, 2.6] | -16.6 [-34.9, 1.7] | -22.2 [-44.9, 0.5] | -24.0 [-48.2, 0.1] | -35.3 [-68.5, -2.1] | -68.7 [-128.9, -8.4] | -32.5 [-63.3, -1.6] |

Observed: -1.89% from 2 Apr 16:04 to 11 Apr 17:00 ET; -0.56% summed over the 3-hour announcement windows; -2.57% over 24-hour windows.

**Table 7. Escalation phase vs pause phase (Model A, %).**

| phase | pred. unrestricted h=0 | pred. unrestricted h=1 | pred. κ from theory h=0 | pred. κ from theory h=1 | obs. 3h windows | obs. whole period |
|---|---|---|---|---|---|---|
| 2 Apr 16:04 – 8 Apr 17:00 (escalation) | 3.8 | 4.6 | 3.4 | 1.8 | 0.75 | 0.99 |
| 9 Apr – 11 Apr 17:00 (China 84–125%, pause) | 0.2 | 0.7 | -0.9 | -6.9 | -1.31 | -2.88 |

**Findings.**

1. **Model A over-predicts the April dollar, but the overshoot is in the pause phase.** With the unrestricted or theory-restricted coefficients at h = 0–1, Model A predicts a cumulative April *appreciation* of about +3.4 to +5.3%. Observed: −1.9% over the whole period and −0.6% over the announcement windows. The jackknife intervals are wide: at h = 0 they include the observed windows (for example, −1.6 to +9.6), at h = 1 the lower bound is about −0.4 to −2.2. During the *escalation phase* (2–8 April) the dollar did rise, by 1.0%, against roughly 3.8% predicted, so the sign is right and the size about a quarter. The large miss is 9–11 April. With estimated coefficients the model predicts roughly zero there (+0.2 at h = 0; the pause and China's increases offset), but the dollar fell 2.9% against every currency. This phase is better explained by the Treasury sell-off and the "sell America" narrative than by tariff news.
2. **Models B and C make things worse with estimated coefficients.** Estimated κavg is positive (0.15–0.29 at h = 0–1; 0.5–0.9 at h = 5). Every unit of anticipated retaliation therefore *raises* the predicted dollar. γ = 1 adds about 1.3pp at h = 0, and θ = 5 adds about 7pp. **No γ ≥ 0 or θ ≥ 0 reconciles the predicted and observed April moves with the unrestricted or restricted coefficients** (Table 8). At the level of single units, the θ that would fit each Chinese retaliation is negative, around −1 to −2. That would mean China's retaliation *reduced* expected retaliation elsewhere, which is what the narrative record suggests, not the hypothesis.
3. **With κ imposed by theory, anticipated retaliation can lower the dollar, but needs implausible magnitudes or mis-fits elsewhere.** At h = 0 the imposed κavg is about zero, since λrel(0) ≈ 0, so expectations cannot help at all. At h = 1, κavg ≈ −0.9 and Liberation Day's own window is matched by γ\* ≈ 0.19 (replicates 0.16–0.23). This means partners expected to match about a fifth of the U.S. tariff: roughly 6pp by China and 4pp by the EU, in pp of their imports from the U.S. That is a plausible magnitude. But the same coefficients predict dollar falls of −2.2%, −3.2% and −2.6% on China's 34%, 84% and 125%, against observed +0.41, −0.07 and −0.44. Cumulatively, Model A already predicts −5.1% at h = 1 and −12.6% at h = 5, against −1.9% observed. Phase by phase, the theory-κ version at h = 1 does get the *direction* right: +1.8 in the escalation phase vs +1.0 observed, and −6.9 in the pause phase vs −2.9 observed (Table 7). It does so through the *announced* Chinese retaliation, which theory maps into a common depreciation, not through anticipated retaliation. It overshoots the pause phase by a factor of more than two. Adding γ or θ only makes the overshoot larger: at h = 1, γ = 1 gives −11.1 and θ = 2 gives −19.4. The theory-κ version therefore needs anticipated retaliation at U.S. announcements and, at the same time, *no* information in the actual retaliation that followed. The θ that fits each Chinese announcement is about −1, so retaliation would carry no news. Fully anticipating China's 34% would have required γ ≈ 1 at Liberation Day, inconsistent with the γ ≈ 0.19 the Liberation Day window implies.
4. **Bilateral responses.** Relative treatment in 2018–20 is zero on impact, so Model A predicts no differential against targets on Liberation Day. In the 3-hour window the dollar in fact rose 0.12% against targeted currencies and fell 0.54% against the exempted CAD and MXN, a differential of +0.66. That has the sign of relative treatment, but it arrives faster than in 2018–20, and it comes mainly from relief for the exempted partners. The predicted differential against China on its retaliation days is +1.0 to +1.5 (unrestricted, κrel > 0). Observed: about 0, because CNH was managed.
5. **Sensitivity.** Appendix Table A4 reports coverage 0.7, trade weights and author-database coefficients, and the full (γ, θ) grid including 0 is in `results/cf_cumulative_april.csv`. Coverage 0.7 scales Model A down by about 20% (+3.3 at h = 0). With trade weights, λavg is much smaller (0.04) and Model A predicts +1.9 against observed −2.3, so the discrepancy narrows but keeps its sign. The author database gives the same picture. At h = 5 the unrestricted λavg ≈ 0, so Model A predicts almost nothing for Liberation Day, but κavg ≈ 0.9 makes the China retaliations predict *appreciation*.

**Table 8. Expected retaliation required to match the cumulative April move.** The table gives the γ (Model B, θ = 0) or θ (Model C, γ = 0) in [0, 20] at which the predicted cumulative April move equals the observed one, with the share and range of jackknife replicates for which a solution exists.

| coefficients | h | parameter | target | observed | pred. at 0 | value that fits | replicates solvable | replicates 5–95% |
|---|---|---|---|---|---|---|---|---|
| unrestricted | 0 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 4.0 | none in [0, 20] | 2% | 3.59 – 3.59 |
| unrestricted | 0 | gamma | sum of short windows | -0.56 | 4.0 | none in [0, 20] | 2% | 2.47 – 2.47 |
| unrestricted | 0 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 4.0 | none in [0, 20] | 2% | 5.97 – 5.97 |
| unrestricted | 0 | theta | sum of short windows | -0.56 | 4.0 | none in [0, 20] | 2% | 3.74 – 3.74 |
| theory-restricted | 0 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 3.6 | none in [0, 20] | 2% | 3.83 – 3.83 |
| theory-restricted | 0 | gamma | sum of short windows | -0.56 | 3.6 | none in [0, 20] | 2% | 2.60 – 2.60 |
| theory-restricted | 0 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 3.6 | none in [0, 20] | 2% | 6.44 – 6.44 |
| theory-restricted | 0 | theta | sum of short windows | -0.56 | 3.6 | none in [0, 20] | 2% | 4.00 – 4.00 |
| λ est., κ theory | 0 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 2.4 | none in [0, 20] | 12% | 2.49 – 14.75 |
| λ est., κ theory | 0 | gamma | sum of short windows | -0.56 | 2.4 | none in [0, 20] | 12% | 1.48 – 10.32 |
| λ est., κ theory | 0 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 2.4 | none in [0, 20] | 6% | 2.94 – 14.68 |
| λ est., κ theory | 0 | theta | sum of short windows | -0.56 | 2.4 | none in [0, 20] | 10% | 1.57 – 15.39 |
| unrestricted | 1 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 5.3 | none in [0, 20] | 0% | – |
| unrestricted | 1 | gamma | sum of short windows | -0.56 | 5.3 | none in [0, 20] | 0% | – |
| unrestricted | 1 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 5.3 | none in [0, 20] | 0% | – |
| unrestricted | 1 | theta | sum of short windows | -0.56 | 5.3 | none in [0, 20] | 0% | – |
| theory-restricted | 1 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 3.4 | none in [0, 20] | 2% | 1.32 – 1.32 |
| theory-restricted | 1 | gamma | sum of short windows | -0.56 | 3.4 | none in [0, 20] | 2% | 0.93 – 0.93 |
| theory-restricted | 1 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 3.4 | none in [0, 20] | 2% | 1.45 – 1.45 |
| theory-restricted | 1 | theta | sum of short windows | -0.56 | 3.4 | none in [0, 20] | 2% | 0.71 – 0.71 |
| λ est., κ theory | 1 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | -5.1 | none in [0, 20] | 0% | – |
| λ est., κ theory | 1 | gamma | sum of short windows | -0.56 | -5.1 | none in [0, 20] | 0% | – |
| λ est., κ theory | 1 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | -5.1 | none in [0, 20] | 0% | – |
| λ est., κ theory | 1 | theta | sum of short windows | -0.56 | -5.1 | none in [0, 20] | 0% | – |
| unrestricted | 5 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 7.7 | none in [0, 20] | 0% | – |
| unrestricted | 5 | gamma | sum of short windows | -0.56 | 7.7 | none in [0, 20] | 0% | – |
| unrestricted | 5 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 7.7 | none in [0, 20] | 0% | – |
| unrestricted | 5 | theta | sum of short windows | -0.56 | 7.7 | none in [0, 20] | 0% | – |
| theory-restricted | 5 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 4.1 | none in [0, 20] | 0% | – |
| theory-restricted | 5 | gamma | sum of short windows | -0.56 | 4.1 | none in [0, 20] | 0% | – |
| theory-restricted | 5 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | 4.1 | none in [0, 20] | 0% | – |
| theory-restricted | 5 | theta | sum of short windows | -0.56 | 4.1 | none in [0, 20] | 0% | – |
| λ est., κ theory | 5 | gamma | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | -12.6 | none in [0, 20] | 0% | – |
| λ est., κ theory | 5 | gamma | sum of short windows | -0.56 | -12.6 | none in [0, 20] | 0% | – |
| λ est., κ theory | 5 | theta | total Apr 2 16:04 -> Apr 11 17:00 | -1.89 | -12.6 | none in [0, 20] | 0% | – |
| λ est., κ theory | 5 | theta | sum of short windows | -0.56 | -12.6 | none in [0, 20] | 0% | – |

**Reading Table 8.** For the full-sample coefficients, no γ or θ in [0, 20] makes the predicted April move equal the observed one, under any coefficient set or horizon, whether the target is the whole-period move (−1.9%) or the sum of the announcement windows (−0.6%). The reasons differ by coefficient set:

- **Estimated coefficients (unrestricted and theory-restricted):** κavg > 0, so expected retaliation only raises the predicted dollar.
- **κ from theory, h = 0:** κavg ≈ 0, so expected retaliation has no effect.
- **κ from theory, h ≥ 1:** κavg < 0, but the prediction with *no* expected retaliation already lies below the observed move, and expectations push it further down.

A solution exists for at most 12% of jackknife replicates, the theory-κ set at h = 0, and only with γ or θ between about 1.5 and 15. γ = 1.5 means each target is expected to retaliate by 1.5 times the U.S. tariff; θ = 15 means every partner is expected to add 15 times the average announced retaliation. Both are implausibly large. **Anticipated broad retaliation does not reconcile the 2018–20 transmission estimates with the April 2025 dollar.**

**Table 9. Single-unit fits: γ\* at U.S. announcements and θ\* at Chinese retaliation (3-hour windows).** γ\* and θ\* match one unit's own window. "Implied China / EU" is γ\*·τ_j, the matching retaliation the partner would have had to be expected to announce, in pp of its imports from the U.S.

| unit | coefficients | h | τ̄ | observed ē | Model A ē | κavg | γ\* | replicates 5–95% | implied China / EU (pp) |
|---|---|---|---|---|---|---|---|---|---|
| jan31_confirm | unrestricted | 0 | 3.9 | 0.43 | 0.55 | 0.18 | none ≥ 0 | mostly unsolvable | – |
| mar3_reinstate | unrestricted | 0 | 3.2 | 0.06 | 0.45 | 0.18 | none ≥ 0 | mostly unsolvable | – |
| mar26_autos | unrestricted | 0 | 2.3 | 0.14 | 0.32 | 0.18 | none ≥ 0 | mostly unsolvable | – |
| apr2_liberation | unrestricted | 0 | 20.1 | 0.03 | 2.84 | 0.18 | none ≥ 0 | mostly unsolvable | – |
| apr8_china_104 | unrestricted | 0 | 3.6 | 0.07 | 0.50 | 0.18 | none ≥ 0 | mostly unsolvable | – |
| apr9_pause | unrestricted | 0 | -6.9 | -0.48 | -0.98 | 0.18 | none ≥ 0 | mostly unsolvable | – |
| jan31_confirm | theory kappa from lambda | 1 | 3.9 | 0.43 | 0.65 | -0.88 | 0.06 | 0.05 – 0.09 | 0.6 / 0.0 |
| mar3_reinstate | theory kappa from lambda | 1 | 3.2 | 0.06 | 0.54 | -0.88 | 0.17 | 0.14 – 0.21 | 0.0 / 0.0 |
| mar26_autos | theory kappa from lambda | 1 | 2.3 | 0.14 | 0.38 | -0.88 | 0.12 | 0.10 – 0.15 | 0.2 / 0.3 |
| apr2_liberation | theory kappa from lambda | 1 | 20.1 | 0.03 | 3.34 | -0.88 | 0.19 | 0.16 – 0.23 | 6.3 / 3.7 |
| apr8_china_104 | theory kappa from lambda | 1 | 3.6 | 0.07 | 0.59 | -0.88 | 0.16 | 0.14 – 0.20 | 8.2 / 0.0 |
| apr9_pause | theory kappa from lambda | 1 | -6.9 | -0.48 | -1.15 | -0.88 | 0.11 | 0.09 – 0.14 | 4.5 / -1.1 |

| unit | coefficients | h | s̄ | observed ē | Model A ē | κavg | θ\* | extra pp per partner | θ ≥ 0 fits? |
|---|---|---|---|---|---|---|---|---|---|
| feb1_weekend | unrestricted | 0 | 0.66 | 1.06 | 0.12 | 0.18 | 7.62 | 5.1 | yes |
| mar12_eu_retal | unrestricted | 0 | 0.14 | -0.09 | 0.03 | 0.18 | -20.65 | -2.8 | no |
| apr4_china_34 | unrestricted | 0 | 2.43 | 0.41 | 0.45 | 0.18 | -0.09 | -0.2 | no |
| apr9_china_84 | unrestricted | 0 | 3.57 | -0.07 | 0.66 | 0.18 | -1.17 | -4.2 | no |
| apr11_china_125 | unrestricted | 0 | 2.93 | -0.44 | 0.54 | 0.18 | -1.99 | -5.8 | no |
| feb1_weekend | restricted | 0 | 0.66 | 1.06 | 0.10 | 0.15 | 9.43 | 6.3 | yes |
| mar12_eu_retal | restricted | 0 | 0.14 | -0.09 | 0.02 | 0.15 | -24.00 | -3.3 | no |
| apr4_china_34 | restricted | 0 | 2.43 | 0.41 | 0.37 | 0.15 | 0.11 | 0.3 | yes |
| apr9_china_84 | restricted | 0 | 3.57 | -0.07 | 0.54 | 0.15 | -1.19 | -4.2 | no |
| apr11_china_125 | restricted | 0 | 2.93 | -0.44 | 0.45 | 0.15 | -2.18 | -6.4 | no |
| feb1_weekend | theory kappa from lambda | 1 | 0.66 | 1.06 | -0.59 | -0.88 | -2.80 | -1.9 | no |
| mar12_eu_retal | theory kappa from lambda | 1 | 0.14 | -0.09 | -0.12 | -0.88 | -1.40 | -0.2 | no |
| apr4_china_34 | theory kappa from lambda | 1 | 2.43 | 0.41 | -2.15 | -0.88 | -1.20 | -2.9 | no |
| apr9_china_84 | theory kappa from lambda | 1 | 3.57 | -0.07 | -3.16 | -0.88 | -1.03 | -3.7 | no |
| apr11_china_125 | theory kappa from lambda | 1 | 2.93 | -0.44 | -2.59 | -0.88 | -0.91 | -2.7 | no |

### 5.1 Narrative evidence

The 75 dated entries in `inputs/narrative_evidence.csv` were classified using contemporaneous information only, never FX responses (`inputs/narrative_classification.md`).

**For broader retaliation expectations:**

- Several U.S. announcements (1 Feb, 4 Mar, 12 Mar, 26 Mar, 2 Apr) were followed within hours by retaliation or concrete countermeasures from several partners. The EU warned before it was targeted.
- Officials treated retaliation as contagious. Bessent told partners "do not retaliate" (2 Apr). Trump threatened "far larger" tariffs if the EU and Canada coordinated (26 Mar). The pause rewarded partners that had "not retaliated" (9 Apr).
- Some commentary after 4 April linked China's move to uncertainty about other partners' retaliation.

**Against:**

- Within 48–96 hours of China's 34%, Vietnam, Taiwan, India, Korea and Japan chose to negotiate, and 50–75 countries sought talks.
- Japan and Korea disowned a joint China–Japan–Korea front, and Korea refused to "join hands" (8–9 Apr). Australia and India rebuffed Beijing. Von der Leyen urged China not to escalate.
- Beijing's 21 April warning against deals "at China's expense" presupposes that partners were settling.
- Goldman's forecast already assumed forceful retaliation, so retaliation was not marginal news.

**Did China's retaliation encourage retaliation elsewhere or separate deals?** The record points to separate deals.

**Competing explanations, dated independently of retaliation:**

- growth and recession fears (from 9–10 March; JPMorgan's recession probability to 60% on 3 April);
- Fed-cut repricing (four cuts priced by 4 April);
- risk sentiment and haven erosion ("sell America", 11–22 April);
- Treasury-market stress and a basis-trade unwind (7–9 April);
- the German fiscal shock for the euro (4–5 March).

The 2025 windows fit these readings. The majors-vs-EM split flips with risk sentiment (Liberation Day vs the pause). The 9–11 April dollar fall is common to every currency and coincides with the Treasury sell-off rather than any tariff announcement.

## 6. Conclusions and implications for the paper

1. **2018–20 supports relative treatment and little else.** The paper can state that a tariff on a partner depreciates that partner's currency against the dollar relative to others, gradually: about 1% per 10pp after a week. It should not claim that 2018–20 shows multilateral spillovers or bystander depreciation. The data are consistent with own-bilateral exposure, and the bystander response is zero, give or take 0.3%.
2. **The symmetric retaliation restrictions are rejected.** The binary evidence that retaliated U.S. events lack impact appreciation can be presented as a reduced-form association consistent with attenuation. It holds only at h = 0, and selection by target and size is a caveat. The quantitative evidence does not support the mechanism per pp of foreign tariff.
3. **2025 retaliation announcements were not associated with disproportionate common dollar depreciation.** This holds relative to the size of the tariffs, the retaliator's differential and the 2018–20 responses. The only large common move on a retaliation day (China's 125%, 11 April) came in a window dominated by a broad U.S.-asset sell-off.
4. **There is little independent evidence that retaliation raised expected retaliation elsewhere.** The narrative supports the opposite: China's retaliation coincided with a rush to bilateral deals.
5. **Anticipated broad retaliation cannot account for the 2025 discrepancy.** With estimated coefficients it worsens the fit. With theory-imposed coefficients, matching U.S. announcement days requires that the much larger actual retaliation carried no news. It is also at odds with the 2018–20 rejection of those coefficients. The discrepancy is concentrated in 9–11 April and is better described as a common dollar sell-off: a change in how the dollar trades, which the cross-episode stability assumption rules out by construction.
6. **What to put in the paper.** Present the expectations extension (§4) as theory, with the algebra above and an explicit statement that γ and θ are illustrative. Present 2025 as descriptive event evidence, with the timing corrections and the majors/EM decomposition, not as a test or calibration of the retaliation channel. Do not present calibrated γ or θ as estimates.

<div class="pb"></div>

## Appendix

### A1. Robustness of the 2018–20 results (separate regressions; p in parentheses)

| statistic | baseline | author db | trade weights | news dating |
|---|---|---|---|---|
| λavg, h=0 | 0.141 (p=0.20) | 0.121 (p=0.46) | 0.044 (p=0.26) | 0.139 (p=0.23) |
| λavg, h=1 | 0.166 (p=0.03) | 0.129 (p=0.15) | 0.102 (p=0.02) | 0.165 (p=0.04) |
| λrel, mean h0–10 | 0.084 (p=0.02) | 0.077 (p=0.08) | 0.093 (p=0.01) | 0.086 (p=0.02) |
| λavg − λrel, mean h0–10 | -0.008 (p=0.97) | -0.006 (p=0.98) | 0.023 (p=0.77) | 0.016 (p=0.93) |
| bystander response to 10pp, mean h5–10 | -0.028 (p=0.85) | -0.016 (p=0.93) | 0.020 (p=0.79) | -0.011 (p=0.94) |
| USD vs a 10pp retaliator, h=0 | 0.438 (p=0.03) | 0.453 (p=0.02) | 0.428 (p=0.00) | 0.437 (p=0.07) |
| difference in dynamics | 0.181 (p=0.27) | 0.158 (p=0.38) | 0.007 (p=0.93) | 0.154 (p=0.34) |
| restrictions F-test p, h=0 / h=1 | 0.001 / 0.008 | 0.009 / 0.005 | 0.000 / 0.004 | 0.011 / 0.000 |
| restrictions F-test p, h=0 / h=1, retaliation attributed to the U.S. event (s_att) | 0.004 / 0.118 |  |  |  |

### A2. Retaliation announcements, event by event

| episode | window | date | retaliator | s (pp) | ē | vs retaliator | vs others | differential | isolated | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 2018-20 | H.10 | 2018-03-07 | EU | 0.4 | 0.27 | 0.15 | 0.28 | -0.13 | no | 2018-03-07, time unknown; assumed before noon ET |
| 2018-20 | H.10 | 2018-04-04 | CN | 7.9 | 0.12 | 0.26 | 0.11 | 0.15 | yes | 2018-04-04 03:50 ET |
| 2018-20 | H.10 | 2018-06-15 | CN | 7.7 | 0.78 | 0.62 | 0.79 | -0.17 | no | 2018-06-15 by 14:28 ET |
| 2018-20 | H.10 | 2018-08-03 | CN | 5.4 | -0.23 | -0.10 | -0.24 | 0.14 | no | 2018-08-03 by 08:30 ET |
| 2018-20 | H.10 | 2018-08-08 | CN | 2.4 | 0.15 | 0.09 | 0.16 | -0.06 | yes | 2018-08-08 by 08:39 ET |
| 2018-20 | H.10 | 2018-09-18 | CN | 2.5 | -0.12 | 0.07 | -0.13 | 0.20 | yes | 2018-09-18 by 09:08 ET |
| 2018-20 | H.10 | 2019-05-13 | CN | 4.3 | 0.37 | 0.80 | 0.33 | 0.47 | no | 2019-05-13 by 08:07 ET |
| 2018-20 | H.10 | 2019-08-23 | CN | 4.4 | -0.05 | 0.14 | -0.06 | 0.20 | no | 2019-08-23 by 07:52 ET |
| 2018-20 | H.10 | 2020-08-06 | CA | 0.1 | 0.17 | 0.23 | 0.16 | 0.07 | no | database date; assumed before noon ET |
| 2025 | 3h | 2025-02-01 17:40 | CAD | 9.3 | 1.06 | 1.76 | 1.00 | 0.76 | no |  |
| 2025 | 3h | 2025-02-04 00:05 | CNY | 1.1 | -0.06 | -0.09 | -0.05 | -0.04 | yes |  |
| 2025 | 3h | 2025-03-03 22:49 | CAD | 9.3 | 0.07 | 0.15 | 0.06 | 0.09 | yes |  |
| 2025 | 3h | 2025-03-04 00:02 | CNY | 1.6 | -0.02 | 0.06 | -0.02 | 0.08 | yes |  |
| 2025 | 3h | 2025-03-12 02:02 | EUR | 1.9 | -0.09 | -0.20 | -0.08 | -0.12 | yes |  |
| 2025 | 3h | 2025-03-12 08:36 | CAD | 1.8 | -0.06 | -0.05 | -0.06 | 0.01 | yes |  |
| 2025 | 3h | 2025-04-04 06:22 | CNY | 34.0 | 0.41 | 0.46 | 0.41 | 0.05 | no |  |
| 2025 | 3h | 2025-04-09 07:14 | CNY | 50.0 | -0.07 | -0.09 | -0.07 | -0.02 | yes |  |
| 2025 | 3h | 2025-04-09 09:13 | EUR | 1.7 | 0.06 | 0.32 | 0.04 | 0.28 | yes |  |
| 2025 | 3h | 2025-04-11 04:12 | CNY | 41.0 | -0.44 | -0.51 | -0.43 | -0.08 | yes |  |
| 2025 | 3h | 2025-05-08 06:00 | EUR | 7.0 | -0.08 | 0.00 | -0.09 | 0.09 | yes |  |
| 2025 | H.10 | 2025-02-01 17:40 | CAD | 9.3 | 0.53 | 0.98 | 0.50 | 0.48 | no |  |
| 2025 | H.10 | 2025-02-04 00:05 | CNY | 1.1 | -0.81 | -0.66 | -0.82 | 0.16 | no |  |
| 2025 | H.10 | 2025-03-03 22:49 | CAD | 9.3 | -0.00 | 0.80 | -0.06 | 0.87 | no |  |
| 2025 | H.10 | 2025-03-04 00:02 | CNY | 1.6 | -0.00 | -0.32 | 0.02 | -0.34 | no |  |
| 2025 | H.10 | 2025-03-12 02:02 | EUR | 1.9 | -0.02 | 0.02 | -0.03 | 0.04 | no |  |
| 2025 | H.10 | 2025-03-12 08:36 | CAD | 1.8 | -0.02 | -0.45 | 0.01 | -0.46 | no |  |
| 2025 | H.10 | 2025-04-04 06:22 | CNY | 34.0 | 0.98 | -0.08 | 1.06 | -1.14 | no |  |
| 2025 | H.10 | 2025-04-09 07:14 | CNY | 50.0 | -0.27 | -0.26 | -0.27 | 0.02 | no |  |
| 2025 | H.10 | 2025-04-09 09:13 | EUR | 1.7 | -0.27 | -1.17 | -0.20 | -0.96 | no |  |
| 2025 | H.10 | 2025-04-11 04:12 | CNY | 41.0 | -1.01 | -0.36 | -1.06 | 0.70 | yes |  |
| 2025 | H.10 | 2025-05-08 06:00 | EUR | 7.0 | 0.57 | 0.88 | 0.54 | 0.33 | no |  |

### A3. Same-day actions and timing notes for 2025 units

| unit | what cannot be separated / timing note |
|---|---|
| 31 Jan 13:04 jan31_confirm | Window includes Trump's 15:47 Oval Office confirmation; the 12:12 leak is before the pre-quote |
| 01 Feb 17:40 feb1_weekend | Fri close -> Sun reopen: the U.S. signing (no new rates vs Jan 31), Canada's retaliation and Mexico/China statements cannot be separated |
| 03 Feb 10:28 feb3_mexico_pause | Release time is an upper bound; pre-quote taken at 09:30 (after Trump's 09:09 post on the Trudeau call) |
| 03 Feb 16:41 feb3_canada_pause | U.S. pause and Canada's suspension announced together; time is an upper bound (call scheduled 15:00) |
| 04 Feb 00:05 feb4_china_retal | The U.S. 10% taking effect at 00:01 is an implementation, not news |
| 09 Feb 15:25 feb9_steel | Sunday announcement: measured Fri close -> Sunday reopen; derivative products not coded |
| 13 Feb 13:52 feb13_reciprocal_memo | No rates: tariff content not coded |
| 27 Feb 08:46 feb27_mar4_cn10 | China +10 dated here (first announcement); Canada/Mexico 25% dated Mar 3, when the 'may be lower' hedges were withdrawn |
| 03 Mar 14:38 mar3_reinstate | Reinstatement after the Feb 3 pause treated as news (database codes it as implementation) |
| 03 Mar 22:49 mar3_canada_retal | Time is an upper bound; window capped at China's 00:02 announcement |
| 04 Mar 00:02 mar4_china_retal | U.S. and Canadian tariffs taking effect at 00:01 are implementations, not news |
| 04 Mar 12:40 mar4_trump_threat | No magnitude: not coded |
| 06 Mar 11:29 mar6_usmca | Canada's exemption confirmed at the 14:47 signing, inside the 3h window |
| 06 Mar 16:30 mar6_canada_delay | Time not sourced |
| 11 Mar 10:06 mar11_steel50_threat | Counter-retaliation to a provincial measure; coded as +25pp on Canada's steel/aluminum share |
| 11 Mar 15:01 mar11_ontario_reversal | Time is an upper bound |
| 12 Mar 02:02 mar12_eu_retal | Same night as U.S. steel/aluminum taking effect (implementation, no news); time is an upper bound |
| 12 Mar 08:36 mar12_canada_retal | Database codes CA250312 as an implementation; treated as news (the C\$29.8bn list was first announced that morning) |
| 13 Mar 07:58 mar13_wine_threat | Coded as +200pp on ~1% of U.S. imports from the EU |
| 26 Mar 17:16 mar26_autos | Pre-quote before the 13:12 preview |
| 02 Apr 16:05 apr2_liberation | Coded at full Annex I rates (exclusions not netted) |
| 03 Apr 14:37 apr3_canada_autos | Magnitude unresolved (coded 0); time is an upper bound |
| 04 Apr 06:22 apr4_china_34 | Window includes the March payrolls report (08:30); Powell (11:25) is outside the 3h window; time is an upper bound |
| 07 Apr 11:14 apr7_china50_threat | Content dated at the Apr 8 confirmation (database); pre-quote follows the false 10:11 'pause' headline and its 10:33 denial |
| 08 Apr 13:09 apr8_china_104 | Threatened Apr 7 |
| 09 Apr 07:14 apr9_china_84 | U.S. 104% took effect at 00:01 (implementation); time is an upper bound |
| 09 Apr 09:13 apr9_eu_vote | Between China's 84% and the U.S. pause; window capped at 13:18; time is an upper bound |
| 09 Apr 13:18 apr9_pause | Pause and China escalation in one post; cannot be separated |
| 10 Apr 07:05 apr10_eu_pause | Time is an upper bound |
| 11 Apr 04:12 apr11_china_125 | Time is an upper bound |
| 11 Apr 23:00 apr11_electronics | Weekend: exemption and Sunday walk-back cannot be separated; approximate coding (electronics share x reciprocal rate) |
| 08 May 06:00 may8_eu_list | Approximate time (Commission midday release); conditional list; coded pro rata to the Mar 12 list |
| 08 May 10:48 may8_uk_deal | Approximate coding (auto quota share) |
| 12 May 03:02 may12_geneva | Joint statement: U.S. and Chinese cuts cannot be separated; approximate coding (electronics already exempt) |
| 23 May 07:19 may23_eu50_threat | iPhone and EU threats 24 minutes apart; EU coded vs the Apr 2 headline rate (20%) |
| 30 May 19:16 may30_steel50 | Weekend window; coded with the February steel/aluminum shares |
| 07 Jul 12:18 jul7_letters | Coded vs Apr 2 headline rates |
| 10 Jul 20:15 jul10_canada35 | Non-USMCA share from the database (42%) |
| 12 Jul 08:31 jul12_eu_mx | Weekend window; coded vs Apr 2 headline (EU) and the 25% in force (Mexico) |
| 22 Jul 19:12 jul22_japan_deal | Coded vs the 25% letter |
| 27 Jul 13:49 jul27_eu_deal | Weekend window; coded vs the 30% letter |
| 30 Jul 08:09 jul30_india25 | Coded vs Apr 2 headline (26%); the penalty is not coded |
| 30 Jul 18:16 jul30_korea_deal | Coded vs the 25% letter |
| 31 Jul 19:00 jul31_eo_rates | Approximate time; coded vs Apr 2 headline rates |
| 06 Aug 10:35 aug6_india_russia | Time is an upper bound |
| 11 Aug 20:00 aug11_china_truce | Rates unchanged (scheduled snap-back averted): not coded |

### A4. Cumulative April predictions: sensitivity

**Liberation Day at 0.7 coverage.**

| coefficients | h | A | B, γ = 0.5 | B, γ = 1 | C, θ = 1 | C, θ = 2 | C, θ = 5 | C′, θ = 2 |
|---|---|---|---|---|---|---|---|---|
| unrestricted | 0 | 3.3 [-1.9, 8.5] | 3.8 [-2.9, 10.6] | 4.6 [-4.3, 13.5] | 4.8 [-4.8, 14.4] | 6.3 [-7.8, 20.4] | 10.7 [-16.8, 38.1] | 5.9 [-7.0, 18.9] |
| unrestricted | 1 | 4.5 [-1.1, 10.1] | 5.3 [-2.0, 12.6] | 6.5 [-3.3, 16.2] | 6.8 [-3.7, 17.4] | 9.1 [-6.4, 24.6] | 15.9 [-14.4, 46.2] | 8.5 [-5.7, 22.8] |
| unrestricted | 5 | 7.7 [-1.1, 16.5] | 10.2 [-1.0, 21.4] | 13.7 [-1.2, 28.5] | 14.8 [-1.2, 30.9] | 21.8 [-1.8, 45.4] | 42.5 [-3.9, 89.0] | 20.1 [-1.6, 41.8] |
| theory-restricted | 0 | 2.9 [-1.5, 7.4] | 3.4 [-2.3, 9.1] | 4.0 [-3.5, 11.5] | 4.2 [-3.9, 12.3] | 5.4 [-6.4, 17.2] | 9.0 [-13.8, 31.8] | 5.1 [-5.8, 15.9] |
| theory-restricted | 1 | 2.6 [-2.8, 8.0] | 2.8 [-4.2, 9.8] | 3.1 [-6.2, 12.5] | 3.2 [-6.9, 13.4] | 3.9 [-11.0, 18.8] | 5.7 [-23.4, 34.8] | 3.7 [-10.0, 17.4] |
| theory-restricted | 5 | 4.1 [-3.0, 11.2] | 5.5 [-3.3, 14.3] | 7.4 [-4.1, 18.9] | 8.0 [-4.3, 20.4] | 11.9 [-6.1, 29.9] | 23.3 [-11.7, 58.3] | 10.9 [-5.6, 27.5] |
| λ estimated, κ from theory | 0 | 1.7 [-2.6, 6.0] | 1.7 [-3.4, 6.8] | 1.7 [-4.5, 7.9] | 1.7 [-4.9, 8.3] | 1.8 [-7.2, 10.7] | 1.9 [-14.3, 18.0] | 1.8 [-6.6, 10.1] |
| λ estimated, κ from theory | 1 | -5.9 [-13.1, 1.2] | -8.4 [-17.8, 0.9] | -12.0 [-24.4, 0.5] | -13.1 [-26.6, 0.3] | -20.2 [-40.0, -0.5] | -41.2 [-79.6, -2.8] | -18.4 [-36.6, -0.3] |
| λ estimated, κ from theory | 5 | -12.6 [-26.2, 1.0] | -16.5 [-33.2, 0.2] | -22.2 [-43.3, -1.0] | -24.0 [-46.6, -1.3] | -35.3 [-67.0, -3.5] | -68.6 [-127.5, -9.7] | -32.4 [-61.9, -3.0] |

Observed: -1.89% from 2 Apr 16:04 to 11 Apr 17:00 ET; -0.56% summed over the 3-hour announcement windows; -2.57% over 24-hour windows.

**Trade weights (coefficients, predictions and observed move all trade-weighted).**

| coefficients | h | A | B, γ = 0.5 | B, γ = 1 | C, θ = 1 | C, θ = 2 | C, θ = 5 | C′, θ = 2 |
|---|---|---|---|---|---|---|---|---|
| unrestricted | 0 | 1.9 [-0.7, 4.6] | 1.9 [-0.7, 4.5] | 2.0 [-0.8, 4.8] | 2.5 [-1.7, 6.7] | 3.1 [-2.7, 8.8] | 4.8 [-5.9, 15.4] | 2.7 [-1.9, 7.3] |
| unrestricted | 1 | 3.5 [0.8, 6.3] | 3.5 [0.8, 6.2] | 3.6 [0.7, 6.5] | 4.2 [-0.1, 8.6] | 4.9 [-1.1, 11.0] | 6.9 [-4.3, 18.2] | 4.4 [-0.4, 9.2] |
| unrestricted | 5 | 5.1 [-1.1, 11.3] | 5.1 [-1.0, 11.2] | 5.4 [-1.4, 12.2] | 7.3 [-3.4, 18.0] | 9.4 [-5.7, 24.4] | 15.6 [-12.9, 44.0] | 7.9 [-4.0, 19.7] |
| theory-restricted | 0 | 1.6 [-1.0, 4.3] | 1.6 [-1.0, 4.2] | 1.7 [-1.1, 4.5] | 2.1 [-2.1, 6.2] | 2.5 [-3.2, 8.2] | 3.7 [-6.8, 14.3] | 2.2 [-2.4, 6.8] |
| theory-restricted | 1 | 2.5 [-0.6, 5.6] | 2.5 [-0.5, 5.6] | 2.5 [-0.8, 5.9] | 2.5 [-2.6, 7.6] | 2.5 [-4.6, 9.6] | 2.4 [-10.9, 15.8] | 2.5 [-3.2, 8.2] |
| theory-restricted | 5 | 3.5 [-2.1, 9.0] | 3.5 [-2.0, 8.9] | 3.6 [-2.4, 9.6] | 4.6 [-4.7, 14.0] | 5.7 [-7.4, 18.8] | 9.0 [-15.7, 33.7] | 4.9 [-5.4, 15.3] |
| λ estimated, κ from theory | 0 | -1.6 [-7.5, 4.2] | -1.6 [-7.3, 4.2] | -1.9 [-8.2, 4.5] | -3.6 [-13.4, 6.2] | -5.5 [-18.9, 8.0] | -11.1 [-35.8, 13.7] | -4.1 [-14.9, 6.7] |
| λ estimated, κ from theory | 1 | -17.9 [-31.2, -4.6] | -17.5 [-30.5, -4.5] | -19.8 [-34.4, -5.3] | -32.7 [-55.7, -9.6] | -46.6 [-78.9, -14.3] | -88.6 [-148.7, -28.4] | -36.4 [-62.0, -10.9] |
| λ estimated, κ from theory | 5 | -27.9 [-48.8, -7.1] | -27.4 [-47.9, -6.9] | -30.8 [-53.6, -8.0] | -49.7 [-85.4, -13.9] | -70.2 [-120.0, -20.4] | -131.8 [-224.0, -39.6] | -55.2 [-94.7, -15.7] |

Observed: -2.32% from 2 Apr 16:04 to 11 Apr 17:00 ET; -0.83% summed over the 3-hour announcement windows; -3.12% over 24-hour windows.

**Author-database coefficients.**

| coefficients | h | A | B, γ = 0.5 | B, γ = 1 | C, θ = 1 | C, θ = 2 | C, θ = 5 | C′, θ = 2 |
|---|---|---|---|---|---|---|---|---|
| unrestricted | 0 | 3.8 [-2.1, 9.6] | 4.3 [-2.6, 11.3] | 5.1 [-3.6, 13.8] | 5.3 [-4.0, 14.6] | 6.9 [-6.3, 20.1] | 11.5 [-14.0, 37.0] | 6.5 [-5.7, 18.7] |
| unrestricted | 1 | 5.6 [0.8, 10.4] | 6.7 [0.5, 12.9] | 8.3 [0.1, 16.4] | 8.8 [-0.1, 17.6] | 11.9 [-1.1, 24.8] | 21.1 [-4.3, 46.5] | 11.1 [-0.8, 23.0] |
| unrestricted | 5 | 8.9 [-0.4, 18.1] | 11.6 [0.8, 22.5] | 15.6 [1.9, 29.2] | 16.8 [2.2, 31.4] | 24.7 [3.6, 45.8] | 48.0 [6.4, 89.6] | 22.7 [3.3, 42.1] |
| theory-restricted | 0 | 3.6 [-1.8, 9.0] | 4.1 [-2.2, 10.5] | 4.9 [-2.9, 12.8] | 5.2 [-3.2, 13.5] | 6.8 [-5.0, 18.5] | 11.4 [-11.0, 33.8] | 6.4 [-4.5, 17.2] |
| theory-restricted | 1 | 4.0 [-0.7, 8.8] | 4.6 [-1.5, 10.8] | 5.5 [-2.6, 13.6] | 5.8 [-3.0, 14.6] | 7.6 [-5.3, 20.5] | 12.8 [-12.4, 38.1] | 7.1 [-4.7, 19.0] |
| theory-restricted | 5 | 6.1 [-1.7, 13.9] | 8.0 [-0.9, 17.0] | 10.8 [-0.2, 21.7] | 11.7 [-0.0, 23.3] | 17.2 [0.7, 33.7] | 33.5 [1.4, 65.6] | 15.8 [0.5, 31.0] |
| λ estimated, κ from theory | 0 | 3.7 [-3.1, 10.4] | 4.2 [-3.3, 11.7] | 5.0 [-3.7, 13.6] | 5.2 [-3.8, 14.2] | 6.7 [-4.7, 18.1] | 11.1 [-7.5, 29.7] | 6.3 [-4.5, 17.1] |
| λ estimated, κ from theory | 1 | -5.9 [-15.9, 4.1] | -8.4 [-21.1, 4.3] | -12.0 [-28.6, 4.6] | -13.2 [-31.0, 4.7] | -20.4 [-46.1, 5.2] | -41.8 [-90.7, 7.1] | -18.6 [-42.3, 5.1] |
| λ estimated, κ from theory | 5 | -11.8 [-31.0, 7.5] | -15.5 [-38.7, 7.7] | -20.8 [-49.6, 8.0] | -22.6 [-53.2, 8.1] | -33.2 [-75.3, 8.8] | -64.8 [-141.0, 11.4] | -30.6 [-69.7, 8.6] |

Observed: -1.89% from 2 Apr 16:04 to 11 Apr 17:00 ET; -0.56% summed over the 3-hour announcement windows; -2.57% over 24-hour windows.

### A5. 2025 units after 11 April (approximately coded)

These are coded as rate change × coverage, relative to the 2 April headline rate or the most recent letter. Times are sourced except where marked (approx.).

| time (ET) | announcement | class | τ̄ | s̄ | ē (3h) | targets | others | diff | majors | EM/comm. | S&P fut. % | ē (H.10) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 11 Apr 23:00 | CBP: smartphones, computers, chips excluded from reciprocal tariffs (late Friday); Trump Sunday 15:36: 'not exempt', moved to another bucket | us deescalation | -3.0 |  | 0.03 | 0.30 | -0.16 | 0.45 | -0.20 | 0.12 | 0.6 | -0.30 |
| Thu 08 May 06:00 (approx.) | EU consults on countermeasures on EUR95bn of U.S. goods (+ export restrictions, WTO case) | foreign retaliation |  | 0.50 | -0.08 | 0.00 | -0.09 | 0.09 | -0.09 | -0.09 | 0.0 | 0.57 |
| Thu 08 May 10:48 | US-UK deal: 10% baseline kept; 100k autos at 10% (was 27.5%); steel relief | deal | -0.2 |  | 0.37 | 0.54 | 0.35 | 0.19 | 0.68 | 0.25 | 1.1 | 0.57 |
| Mon 12 May 03:02 | Geneva: U.S. cuts the China reciprocal 125 -> 10 and China cuts 125 -> 10 for 90 days | mixed | -6.4 | -8.21 | 0.65 | -0.06 | 0.71 | -0.77 | 1.00 | 0.55 | 1.2 | 0.85 |
| Fri 23 May 07:19 | Trump: 25% on iPhones not made in the U.S. (07:19) and 'straight 50%' on the EU from Jun 1 (07:43) | threat | 2.1 |  | 0.07 | 0.28 | 0.06 | 0.23 | -0.09 | 0.17 | -1.1 | -0.64 |
| Sun 25 May 18:15 | Trump: EU 50% delayed to Jul 9 after von der Leyen call (Sunday) | us deescalation | -2.1 |  | -0.27 | -0.42 | -0.26 | -0.17 | -0.24 | -0.31 | 1.0 | 0.01 |
| Fri 30 May 19:16 | Trump: steel and aluminum tariffs to 50% (Friday evening) | us escalation | 0.4 |  | -0.13 | -0.19 | 0.04 | -0.24 | -0.24 | -0.10 | -0.3 | -0.45 |
| Mon 07 Jul 12:18 | Letters: Japan 25%, Korea 25% (and others) from Aug 1; pause extended to Aug 1 | threat | 0.1 |  | 0.14 | 0.11 | 0.15 | -0.05 | 0.17 | 0.14 | -0.3 | 0.14 |
| Wed 09 Jul 16:17 | Letter: 50% on Brazil from Aug 1 (Bolsonaro) | us escalation | 2.9 |  | 0.08 | 1.40 | -0.02 | 1.42 | -0.05 | 0.16 | 0.0 | 0.09 |
| Thu 10 Jul 20:15 | Letter: 35% on non-USMCA Canadian goods from Aug 1 | us escalation | 0.3 |  | 0.18 | 0.34 | 0.17 | 0.18 | 0.28 | 0.17 | -0.4 | 0.07 |
| Sat 12 Jul 08:31 | Letters (Saturday): EU 30%, Mexico 30% (non-USMCA) from Aug 1 | us escalation | 0.9 |  | 0.03 | 0.14 | 0.02 | 0.12 | -0.03 | 0.07 | – | 0.25 |
| Tue 22 Jul 19:12 | US-Japan deal: 15% including autos; \$550bn investment | deal | -0.7 |  | -0.03 | -0.07 | -0.02 | -0.04 | 0.05 | -0.06 | 0.3 | -0.11 |
| Sun 27 Jul 13:49 | US-EU Turnberry framework: 15% all-in ceiling (Sunday) | deal | -1.1 |  | 0.01 | -0.11 | 0.02 | -0.13 | 0.04 | -0.01 | 0.3 | 0.42 |
| Wed 30 Jul 08:09 | Trump: India 25% plus an unspecified penalty from Aug 1 | threat | -0.1 |  | 0.37 | 0.29 | 0.38 | -0.08 | 0.49 | 0.33 | 0.0 | 0.44 |
| Wed 30 Jul 18:16 | US-Korea deal: 15% including autos; \$350bn investment | deal | -0.7 |  | 0.00 | -0.29 | 0.03 | -0.32 | -0.16 | 0.09 | 0.3 | 0.29 |
| Thu 31 Jul 11:03 | Trump: Mexico 90-day extension (30% delayed; 25% stays) | us deescalation | -0.2 |  | 0.09 | -0.03 | 0.09 | -0.12 | 0.16 | 0.06 | -0.5 | 0.29 |
| Thu 31 Jul 19:00 (approx.) | Executive order on country rates (evening): Switzerland 39%, Taiwan 20%, Thailand/Malaysia 19%, India 25%, Canada 35% | mixed | -1.9 |  | 0.18 | 0.35 | 0.11 | 0.25 | 0.14 | 0.19 | 0.1 | -0.48 |
| Wed 06 Aug 10:35 (≤) | Executive order: additional 25% on India (Russian oil), total 50% | us escalation | 1.8 |  | -0.14 | 0.02 | -0.15 | 0.17 | -0.15 | -0.15 | 0.5 | -0.23 |
| Mon 11 Aug 20:00 | U.S.-China truce extended 90 days to Nov 10 (China reciprocates Aug 12) | us deescalation |  |  | -0.04 | – | -0.04 | – | -0.03 | -0.05 | 0.1 | -0.33 |

### A6. Narrative evidence

75 dated entries in `inputs/narrative_evidence.csv` (columns: date, event_key, evidence_type, actor, summary, bears_on, direction, source_name, source_url, published, within_window). The classification table and assessment are in `inputs/narrative_classification.md`. Gaps: no verified FT, WSJ or Bloomberg text (paywalls); no bank FX notes tying China's retaliation to other partners' retaliation risk; no direct market measure of expected retaliation.

### A7. Validation


#### 1. Event counts (reconciling the previous report)

| database | sample | us_event_days | unresolved | us_resolved | foreign_action_days | foreign_only_days | jk_clusters_s_con | jk_clusters_s_att |
|---|---|---|---|---|---|---|---|---|
| corrected | 2018-2020 | 39 | 2 | 37 | 21 | 12 | 49 | 43 |
| corrected | 2025 | 14 | 2 | 12 | 11 | 3 | 15 | 12 |
| author | 2018-2020 | 35 | 2 | 33 | 18 | 10 | 43 | 36 |
| author | 2025 | 13 | 2 | 11 | 11 | 3 | 14 | 11 |

The previous report's '53 U.S. event days' counts both samples including the four unresolved days; '37 / 12 U.S. events' in its leverage table are the resolved days by episode (37 + 12 + 4 = 53). Its jackknife used G = 43 / 12 clusters per episode = resolved U.S. days plus days whose *attributed* foreign retaliation (s_att) is non-zero. With retaliation on its own date (s_con, the baseline here) every foreign announcement day is a cluster: G = 49 for 2018-20 (37 U.S. days + 12 foreign-only days).

#### 2. Bilateral shock construction

Max |sum of per-action tau - panel tau| over resolved U.S. days: 1.42e-14; same for s_con: 8.88e-16.

2025 implementation components that repeat an earlier announcement (excluded from the news-only convention used for the 2025 event analysis): U250204 (2025-02-04), CA250303a (2025-03-03), U250303a (2025-03-03), U250303b (2025-03-03), U250303c (2025-03-03), CN250310 (2025-03-10), CA250312 (2025-03-12), U250312a (2025-03-12), U250403a (2025-04-03), U250403b (2025-04-03), U250405 (2025-04-07), CA250409 (2025-04-09), U250409c (2025-04-09), U250409d (2025-04-09), U250409e (2025-04-09), CN250410 (2025-04-10), U250410a (2025-04-10), U250410b (2025-04-10).

Liberation Day (U250402) is coded at the full Annex I rate on all imports from each partner (Annex II and Section 232 exclusions are not netted), e.g. tau_EUR = 20pp, tau_JPY = 24pp, tau_CNY = 34pp. This overstates the effective shock; the counterfactuals in section 5 report a 0.7 coverage scaling as a sensitivity.

#### 3. Sign conventions and hourly vs H.10 alignment

| currency | median_level_gap | corr_daily_changes | n |
|---|---|---|---|
| CNY | -0.007 | 0.972 | 193 |
| EUR | -0.024 | 0.970 | 193 |
| CAD | 0.007 | 0.972 | 193 |
| MXN | -0.003 | 0.989 | 193 |
| JPY | 0.001 | 0.984 | 193 |
| KRW | -0.002 | 0.963 | 193 |
| TWD | -0.017 | 0.800 | 193 |
| INR | -0.029 | 0.795 | 193 |
| GBP | 0.011 | 0.971 | 193 |
| CHF | 0.001 | 0.986 | 193 |
| BRL | -0.000 | 0.996 | 193 |
| AUD | -0.005 | 0.977 | 193 |
| THB | -0.061 | 0.959 | 193 |
| MYR | -0.000 | 0.982 | 193 |

Both sources use e = 100 log(foreign currency per USD); a level gap near 0 and a correlation of daily changes near 1 confirm the sign and units. Increase = USD appreciation throughout; the paper's nu has the opposite sign (lambda_e = -lambda_paper).

#### 4. Theory: retaliation mapping and the expectations extension

Linear symmetric retaliation map (e_k = lam_avg tau_bar + lam_rel tau_tilde_k + kap_avg s_bar + kap_rel s_tilde_k, with kap_rel = (lam_rel - lam_avg)/(N-1), kap_avg = -(N-1) lam_rel + (lam_rel - lam_avg)/(N-1)) vs the paper's target, bystander and NEER formulas (sec. 4.1, converted to e-units): max abs error over 200 random (N, lambdas, gamma) draws = 8.9e-16. The map is the unique symmetric linear extension: symmetry leaves four coefficients (own/other tariff, own/other retaliation) and the paper's single-target formulas pin all four.

Expectations extension, Delta E[s] = s + gamma tau + theta s_bar 1: closed forms Delta e_bar = (lam_avg + gamma kap_avg) tau_bar + (1 + theta) kap_avg s_bar and Delta e_tilde = (lam_rel + gamma kap_rel) tau_tilde + kap_rel s_tilde, max abs error 1.8e-15. Model C' (additional retaliation theta s_bar only by the partners that have not retaliated, D_k = 1): Delta e_bar = (lam_avg + gamma kap_avg) tau_bar + (1 + theta d_bar) kap_avg s_bar and Delta e_tilde = (lam_rel + gamma kap_rel) tau_tilde + kap_rel [s_tilde + theta s_bar (D - d_bar)], max abs error 1.8e-15.

Consistency with the paper: the extension only changes which tariff vector enters the paper's comparative statics (expected rather than announced); with the restricted kappas, kap_avg = -(N-1) lam_rel + (lam_rel - lam_avg)/(N-1), so expected broad retaliation depreciates the dollar iff lam_rel > -(lam_rel - lam_avg)/(N-1)^2, i.e. essentially iff lam_rel > 0 (paper: lam_rel < 0 in nu units under MML). The uniform theta term has no relative component, so it cannot move bilateral rates relative to the dollar's average (exact).

#### 5. Announcement times vs the H.10 noon fixing

For each 2025 announcement the H.10 observation that first reflects it is the noon ET fixing on or after the announcement time. The previous analysis assigned each action to its calendar date, so announcements after noon ET (or on weekends) were credited to a fixing taken before they occurred:

| unit_id | time_et | pre_time_et | time_basis | calendar_date | h10_from | h10_to | calendar_date_fixing_precedes_news | sourced_time |
|---|---|---|---|---|---|---|---|---|
| U01_jan31_confirm | 2025-01-31 13:04 |  | 2025-01-31_US_leavitt_feb1_confirm | 2025-01-31 | 2025-01-31 | 2025-02-03 | True | True |
| U02_feb1_weekend | 2025-02-01 17:40 |  | 2025-02-01_US_EO_signing_factsheet | 2025-02-01 | 2025-01-31 | 2025-02-03 | True | True |
| U03_feb3_mexico_pause | 2025-02-03 10:28 | 2025-02-03 09:30 | 2025-02-03_MX_pause_sheinbaum | 2025-02-03 | 2025-01-31 | 2025-02-03 | False | True |
| U04_feb3_canada_pause | 2025-02-03 16:41 | 2025-02-03 15:00 | 2025-02-03_CA_pause_trudeau | 2025-02-03 | 2025-02-03 | 2025-02-04 | True | True |
| U05_feb4_china_retal | 2025-02-04 00:05 |  | 2025-02-04_CN_SCTC_retaliation | 2025-02-04 | 2025-02-03 | 2025-02-04 | False | True |
| U06_feb9_steel | 2025-02-09 15:25 |  | 2025-02-09_US_AF1_steel_alu | 2025-02-09 | 2025-02-07 | 2025-02-10 | True | True |
| U07_feb13_reciprocal_memo | 2025-02-13 13:52 | 2025-02-13 13:30 | 2025-02-13_US_reciprocal_memo | 2025-02-13 | 2025-02-13 | 2025-02-14 | True | True |
| U08_feb27_mar4_cn10 | 2025-02-27 08:46 |  | 2025-02-27_US_mar4_confirm_cn10 | 2025-02-27 | 2025-02-26 | 2025-02-27 | False | True |
| U09_mar3_reinstate | 2025-03-03 14:38 |  | 2025-03-03_US_trump_no_room_left | 2025-03-03 | 2025-03-03 | 2025-03-04 | True | True |
| U10_mar3_canada_retal | 2025-03-03 22:49 | 2025-03-03 18:00 | 2025-03-03_CA_trudeau_statement | 2025-03-03 | 2025-03-03 | 2025-03-04 | True | True |
| U11_mar4_china_retal | 2025-03-04 00:02 |  | 2025-03-04_CN_SCTC_farm | 2025-03-04 | 2025-03-03 | 2025-03-04 | False | True |
| U12_mar4_trump_threat | 2025-03-04 12:40 |  | 2025-03-04_US_trump_retaliation_threat | 2025-03-04 | 2025-03-04 | 2025-03-05 | True | True |
| U13_mar6_usmca | 2025-03-06 11:29 |  | 2025-03-06_US_MX_USMCA_post | 2025-03-06 | 2025-03-05 | 2025-03-06 | False | True |
| U14_mar6_canada_delay | 2025-03-06 16:30 |  | provisional | 2025-03-06 | 2025-03-06 | 2025-03-07 | True | False |
| U15_mar11_steel50_threat | 2025-03-11 10:06 |  | 2025-03-11_US_50pct_steel_threat | 2025-03-11 | 2025-03-10 | 2025-03-11 | False | True |
| U16_mar11_ontario_reversal | 2025-03-11 15:01 | 2025-03-11 13:00 | 2025-03-11_CA_ontario_suspends | 2025-03-11 | 2025-03-11 | 2025-03-12 | True | True |
| U17_mar12_eu_retal | 2025-03-12 02:02 | 2025-03-12 00:05 | 2025-03-12_EU_countermeasures | 2025-03-12 | 2025-03-11 | 2025-03-12 | False | True |
| U18_mar12_canada_retal | 2025-03-12 08:36 |  | 2025-03-12_CA_counter_29p8bn_leak | 2025-03-12 | 2025-03-11 | 2025-03-12 | False | True |
| U19_mar13_wine_threat | 2025-03-13 07:58 |  | 2025-03-13_US_EU_wine_200pct_threat | 2025-03-13 | 2025-03-12 | 2025-03-13 | False | True |
| U20_mar26_autos | 2025-03-26 17:16 | 2025-03-26 13:00 | 2025-03-26_US_autos_232 | 2025-03-26 | 2025-03-26 | 2025-03-27 | True | True |
| U21_apr2_liberation | 2025-04-02 16:05 |  | 2025-04-02_US_liberation_day | 2025-04-02 | 2025-04-02 | 2025-04-03 | True | True |
| U22_apr3_canada_autos | 2025-04-03 14:37 | 2025-04-03 12:00 | 2025-04-03_CA_auto_countermeasures | 2025-04-03 | 2025-04-03 | 2025-04-04 | True | True |
| U23_apr4_china_34 | 2025-04-04 06:22 | 2025-04-04 05:00 | 2025-04-04_CN_34pct_all_US | 2025-04-04 | 2025-04-03 | 2025-04-04 | False | True |
| U24_apr7_china50_threat | 2025-04-07 11:14 | 2025-04-07 10:45 | 2025-04-07_US_CN_50pct_threat | 2025-04-07 | 2025-04-04 | 2025-04-07 | False | True |
| U25_apr8_china_104 | 2025-04-08 13:09 |  | 2025-04-08_US_CN_104_confirm | 2025-04-08 | 2025-04-08 | 2025-04-09 | True | True |
| U26_apr9_china_84 | 2025-04-09 07:14 | 2025-04-09 05:00 | 2025-04-09_CN_84pct | 2025-04-09 | 2025-04-08 | 2025-04-09 | False | True |
| U27_apr9_eu_vote | 2025-04-09 09:13 |  | 2025-04-09_EU_countermeasures_vote | 2025-04-09 | 2025-04-08 | 2025-04-09 | False | True |
| U28_apr9_pause | 2025-04-09 13:18 |  | 2025-04-09_US_pause_CN125 | 2025-04-09 | 2025-04-09 | 2025-04-10 | True | True |
| U29_apr10_eu_pause | 2025-04-10 07:05 | 2025-04-10 05:00 | 2025-04-10_EU_pause | 2025-04-10 | 2025-04-09 | 2025-04-10 | False | True |
| U30_apr11_china_125 | 2025-04-11 04:12 | 2025-04-11 03:00 | 2025-04-11_CN_125pct | 2025-04-11 | 2025-04-10 | 2025-04-11 | False | True |
| U31_apr11_electronics | 2025-04-11 23:00 |  | 2025-04-11_US_electronics_exemption | 2025-04-11 | 2025-04-11 | 2025-04-14 | True | True |
| U32_may8_eu_list | 2025-05-08 06:00 | 2025-05-08 04:00 | approx | 2025-05-08 | 2025-05-07 | 2025-05-08 | False | False |
| U33_may8_uk_deal | 2025-05-08 10:48 |  | 2025-05-08_US_GB_EPD | 2025-05-08 | 2025-05-07 | 2025-05-08 | False | True |
| U34_may12_geneva | 2025-05-12 03:02 |  | 2025-05-12_US_CN_geneva | 2025-05-12 | 2025-05-09 | 2025-05-12 | False | True |
| U35_may23_eu50_threat | 2025-05-23 07:19 |  | 2025-05-23_US_EU_50threat | 2025-05-23 | 2025-05-22 | 2025-05-23 | False | True |
| U36_may25_eu_delay | 2025-05-25 18:15 |  | 2025-05-25_US_EU_delay | 2025-05-25 | 2025-05-23 | 2025-05-26 | True | True |
| U37_may30_steel50 | 2025-05-30 19:16 |  | 2025-05-30_US_ALL_steel50_announce | 2025-05-30 | 2025-05-30 | 2025-06-02 | True | True |
| U38_jul7_letters | 2025-07-07 12:18 |  | 2025-07-07_US_JP_letter | 2025-07-07 | 2025-07-07 | 2025-07-08 | True | True |
| U39_jul9_brazil | 2025-07-09 16:17 |  | 2025-07-09_US_BR_letter | 2025-07-09 | 2025-07-09 | 2025-07-10 | True | True |
| U40_jul10_canada35 | 2025-07-10 20:15 |  | 2025-07-10_US_CA_letter35 | 2025-07-10 | 2025-07-10 | 2025-07-11 | True | True |
| U41_jul12_eu_mx | 2025-07-12 08:31 |  | 2025-07-12_US_EU_letter30 | 2025-07-12 | 2025-07-11 | 2025-07-14 | True | True |
| U42_jul22_japan_deal | 2025-07-22 19:12 |  | 2025-07-22_US_JP_deal15 | 2025-07-22 | 2025-07-22 | 2025-07-23 | True | True |
| U43_jul27_eu_deal | 2025-07-27 13:49 |  | 2025-07-27_US_EU_turnberry | 2025-07-27 | 2025-07-25 | 2025-07-28 | True | True |
| U44_jul30_india25 | 2025-07-30 08:09 |  | 2025-07-30_US_IN_25post | 2025-07-30 | 2025-07-29 | 2025-07-30 | False | True |
| U45_jul30_korea_deal | 2025-07-30 18:16 |  | 2025-07-30_US_KR_deal15 | 2025-07-30 | 2025-07-30 | 2025-07-31 | True | True |
| U46_jul31_mexico | 2025-07-31 11:03 |  | 2025-07-31_US_MX_90day | 2025-07-31 | 2025-07-30 | 2025-07-31 | False | True |
| U47_jul31_eo_rates | 2025-07-31 19:00 |  | approx | 2025-07-31 | 2025-07-31 | 2025-08-01 | True | False |
| U48_aug6_india_russia | 2025-08-06 10:35 | 2025-08-06 08:00 | 2025-08-06_US_IN_russia25 | 2025-08-06 | 2025-08-05 | 2025-08-06 | False | True |
| U49_aug11_china_truce | 2025-08-11 20:00 |  | 2025-08-11_US_CN_truce_ext | 2025-08-11 | 2025-08-11 | 2025-08-12 | True | True |


27 of 49 units: the calendar-date fixing precedes the news (after noon ET or on a weekend). 46 units have a sourced time, 3 an approximate or unsourced time; 15 use a separate pre-quote time (release time known only as an upper bound, or staged news).

Hourly windows truncated at the next unit's start: 1h 0, 24h 23, 8h 10, short 3.

#### 6. Foreign-only announcement dates in the quantitative retaliation regressions

2018-20, corrected, s_con: the estimation sample is every business day (782 days; shocks are zero on non-event days). Foreign-only announcement days in the sample: 12 (all are jackknife clusters); U.S. event days that also carry a foreign announcement: 8. Under s_att, 16 foreign actions are moved to the U.S. event they answer, so the foreign-only days drop to 6.

