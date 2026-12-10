# Multilateral tariff transmission and expected retaliation

*This follow-up to `tariff_shock_REPORT.pdf` stands on its own. The two episodes are analysed separately and never pooled. 2018–20 is used to estimate the transmission channels and the effect of retaliation. 2025 is used to ask whether announcements carried information about broader multilateral tariff expectations, in particular expected retaliation by countries other than the one being targeted. Code, data and a reproduction guide are in `code/tariff_followup/README.md`. Results are in `data/tariff_followup/`.*

**Notation.** e is the log price of the dollar in foreign currency (×100), so an increase is a USD appreciation. τ_j is the U.S. tariff change on partner j, in pp of U.S. imports from j. s_j is j's retaliation, in pp of j's imports from the U.S. Bars denote cross-partner averages and tildes deviations from them. The panel has 14 partner currencies with equal weights. The model is Δē = λavg τ̄ + κavg s̄ and Δẽ = λrel τ̃ + κrel s̃.

## 1. Executive summary

> **What 2018–20 establishes.** One result is robust: *relative treatment*. A tariff on one partner moves the dollar against that partner relative to the others. The effect builds over several days: λrel ≈ 0.08–0.11 per pp from h = 2, with jackknife p ≤ 0.05 in the baseline. The mean over h = 0–10 is significant at 10% in every variant, including the author database, trade weights and news dating. A 10pp tariff on one partner raises the dollar about 1% against it. 2018–20 does **not** establish multilateral spillovers. The own-bilateral-exposure restriction λavg = λrel is never rejected (p ≥ 0.2), and the bystander response is zero, give or take 0.3%. It also does not establish bystander depreciation. The theory's symmetric retaliation restrictions are **rejected** (p ≤ 0.03 at every horizon tested). Quantitatively, retaliation was followed by a *stronger* dollar against the retaliator, the opposite of the theory. The one result that favours attenuation by retaliation is binary: U.S. tariff events that were met with retaliation produced no impact appreciation, while unretaliated ones did (δavg = −0.40, p = 0.04, at h = 0 only).

> **Were 2025 retaliation announcements associated with disproportionate common dollar moves?** No. Over 11 foreign retaliation announcements, the mean equal-weighted dollar move was {{RET_MEAN_SHORT}}% in 3-hour windows and {{RET_MEAN_H10}}% in daily windows. This is not distinguishable from 2018–20 ({{RET_MEAN_1820}}%), even though the 2025 tariffs were several times larger. Per pp of tariff, the 2025 moves were *smaller*. China's 34% (4 April) came with a dollar *appreciation* against everything except the majors. China's 84% (9 April) moved the dollar by less than 0.1%. China's 125% (11 April) came with a −0.44% move in 3 hours, the one sizeable common depreciation. It landed in the middle of the post-pause "sell America" phase, after China had said it would stop matching U.S. increases.

> **Is there independent evidence that retaliation changed expectations elsewhere?** Weak, and it mostly points the other way. Contemporaneous reporting supports a channel from U.S. announcements to broad retaliation expectations (February–early April), and one from pauses to lower expectations (the EU suspended its countermeasures the day after the 9 April pause). After China's retaliation, however, partners rushed to negotiate bilaterally: Vietnam, Taiwan, India, Korea and Japan all did, and Japan and Korea publicly disowned a joint front. China's retaliation isolated China more than it spread retaliation.

> **Can anticipated broad retaliation quantitatively account for the 2025 discrepancy?** No. With the coefficients estimated in 2018–20, retaliation is followed by dollar *appreciation* (κavg > 0), so adding anticipated retaliation (γ, θ > 0) moves the predictions *further* from what was observed. No non-negative γ or θ fits the April episode. Only when κ is *imposed* from theory, a restriction the 2018–20 data reject, can anticipated retaliation lower the predicted dollar. Even then the announced retaliation alone overshoots at h ≥ 1. At h = 0 theory gives κavg ≈ 0, so no amount of expected retaliation helps. Matching Liberation Day's own window requires partners to expect retaliation of about one-fifth of the U.S. tariff (γ\* ≈ 0.19). That number is plausible, but the same coefficients then predict 2–3% dollar falls on each Chinese retaliation day, and those did not happen.

> **What can go into the paper.** (i) The relative-treatment result for 2018–20, stated as gradual. (ii) The binary attenuation result at impact, labelled as a reduced-form association. (iii) A clear statement that 2018–20 does not identify multilateral spillovers, bystander depreciation or the symmetric retaliation mapping. (iv) A descriptive account of 2025 that does not attribute the dollar's weakness to expected retaliation. The expectations extension of §4 can be stated as theory with illustrative magnitudes, but it is not supported as an explanation of 2025.

## 2. 2018–20: evidence on multilateral tariff transmission

**Estimation.** Local projections at horizons h = 0–10 business days, on the corrected database with equal weights, from 2018 to 2020. Two estimators are used:

- the *aggregate* regression: the cross-currency average (NEER) on τ̄ and s̄;
- the *cross-sectional* regression: date fixed effects, with each currency on τ̃ and s̃.

The joint panel gives the same numbers (supporting files). Foreign retaliation is quantitative and dated on its own announcement day. Foreign-only dates are included, so the jackknife has G = 49 clusters (U.S. event days and foreign announcement days). Inference uses the delete-one-event jackknife with t(48); joint tests use the jackknife Wald F(q, 48).

{{FIG:1|Average protection (left, NEER regression) and relative treatment (right, date fixed effects), per 1pp of tariff, with 90% event-jackknife bands. Dashed: the binary-retaliation model for unretaliated events.}}

**Table 1. Coefficients by horizon (separate regressions; jackknife s.e. in parentheses; \* p<0.10, \*\* p<0.05, \*\*\* p<0.01).**

{{TABLE:coefs}}

### 2.1 Average protection and relative treatment

- **λavg is front-loaded and imprecise.** It is 0.14 at h = 0 (p = 0.20) and 0.17 at h = 1 (p = 0.035), then indistinguishable from zero. Over h = 0–10 it averages 0.08 (p = 0.67).
- **λrel builds gradually and is precise.** It is zero on impact, 0.06–0.09 from h = 1–2, and 0.10–0.11 by h = 5–10 (p ≤ 0.05; p = 0.006 at h = 10). The mean over h = 0–10 is 0.084 (p = 0.02).
- **The own-bilateral-exposure restriction λavg = λrel is not rejected at any horizon.** λrel does not dominate λavg: the mean difference is 0.01 (one-sided p = 0.48). The two coefficients are estimated with very different precision, so "not rejected" here is mostly a statement about the imprecision of λavg.
- **The different dynamics are only partly supported.** The relative build-up λrel(5–10) − λrel(0) = 0.10 is significant (p = 0.006). The average front-loading λavg(0) − λavg(5–10) = 0.08 is not (p = 0.61). The difference between them (DiD) is 0.18 (p = 0.27). Dropping the most influential events (1 Aug 2018, 30 May 2019, 10 May 2019) gives p ≈ 0.11–0.12. With trade weights the DiD is zero. So "relative effects are gradual" is supported. The contrast "average immediate vs relative gradual" is not statistically established.

{{FIG:2|Implied responses with 90% jackknife intervals. (a) A 10pp U.S. tariff on one partner: against that partner (red), against each untargeted bystander (green), and the equal-weighted NEER (blue). (b) 10pp of retaliation by one partner: estimated (solid) vs the symmetric theory mapping κ(λ) (dotted).}}

**Table 2. Implied responses to a single-partner shock (%; 90% jackknife interval in brackets).**

{{TABLE:implied}}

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

{{TABLE:tests}}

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

{{FIG:4|Each 2025 unit, chronologically: the equal-weighted dollar (diamond), the dollar against the four majors (blue: EUR, JPY, CHF, GBP) and against nine EM/commodity currencies (orange). The 3-hour window is the baseline. Labels give the average U.S. (τ̄) and foreign (s̄) tariff change.}}

**Table 4. 2025 announcement units, January – 11 April (3-hour windows unless stated; %).** τ̄ and s̄ are average tariff changes (pp). "Targets" and "others" are the dollar against currencies whose tariff changed and against the rest. "Majors" are EUR, JPY, CHF and GBP; "EM/comm." are the other nine non-China currencies. (≤): release time is an upper bound.

{{TABLE:chronology}}

**What the windows show.**

- **January–March.** Escalation and the dollar moved together, *mostly through EM and commodity currencies*. 31 January: +0.43. The 1–2 February weekend: +1.06. The 27 February confirmation: +0.36. Pauses reversed these moves: Mexico −0.38 (−2.6% against the MXN), Canada −0.23. Targets moved more than others, which is the relative channel. Retaliation units were small and mixed: −0.09 to +0.07, apart from the weekend that also contained the U.S. signing.
- **The April escalation (2–8 April).** Liberation Day (16:05 ET) gave an equal-weighted move of only +0.03 in 3 hours. That near-zero average hides a split: the dollar fell 0.4% against the majors and rose about 0.1% against EM/commodity currencies, while S&P futures fell 3.2%. China's 34% (by 06:22 ET on 4 April) came with +0.41: the dollar fell against the majors and rose 0.7% against EM. The 7 April threat and the 8 April 104% each moved the average by less than +0.2. Over 2–8 April the equal-weighted dollar rose 1.0%: +2.0% against EM/commodity currencies and −1.5% against the majors (the CHF and JPY appreciated).
- **The pause and after (9–11 April).** China's 84% (≤07:14) gave −0.07 and the EU vote +0.06. The 90-day pause and China's 125% were announced in one post (13:18), which cannot be separated. The average fell 0.48. The dollar rose 1.07% against the majors and fell 1.2% against EM/commodity currencies (S&P +8.1%). The EU's suspension (10 April) gave −0.38. China's 125% (11 April) gave −0.44. From the 8 April close to 11 April the dollar fell 2.9% (2.4% from the pause onward) against *every* group, majors and EM alike, during the Treasury sell-off. The 2–11 April total was −1.9%.
- **De-escalation and deals.** Geneva (12 May) came with a dollar *rise* of +0.65, the largest of any 2025 unit apart from the February weekend. Deals and delays mostly coincided with small dollar rises or with nothing.

**Same-day actions that cannot be separated.** These are the 1–2 February weekend (U.S. signing, Canada's retaliation, Mexico's and China's pledges), the 3 February Canada pause and Canada's suspension, the 9 April pause and China's 125% in one post, the 11–13 April electronics exemption and its Sunday walk-back, and the U.S. and Chinese cuts at Geneva. The full list is in Appendix Table A3.

### 3.2 Retaliation announcements, 2018–20 vs 2025

{{FIG:3|Foreign retaliation announcements. Common window: the H.10 noon-to-noon change that first reflects the announcement. Filled: no U.S. tariff news or other major news in the window. Hollow: coincides with U.S. tariff news or other major news.}}

**Table 5. Summary across retaliation announcements (no per-event ratios).**

{{TABLE:retal_summary}}

- **No disproportionate common depreciation.** In the common daily window the mean ē was +0.16 in 2018–20 and {{RET_MEAN_H10}} in 2025. In 3-hour windows the 2025 mean was {{RET_MEAN_SHORT}} (median {{RET_MED_SHORT}}). The average 2025 tariff was nearly four times larger, yet the slope of ē on s̄ is about zero in 2025: {{RET_SLOPE_SHORT}} per pp in 3-hour windows. In 2018–20 it was positive but imprecise.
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

{{FIG:5|April escalation (2 April 16:04 to 11 April 17:00 ET): cumulative predicted equal-weighted dollar under Models A/B/C/C′, with h = 0 and h = 5 coefficients and 90% jackknife intervals, against the observed total (solid red) and the sum of the announcement windows (dashed). Panels have different scales.}}

**Table 6. Cumulative April predictions (%, 90% jackknife interval).**

{{TABLE:cumulative}}

**Table 7. Escalation phase vs pause phase (Model A, %).**

{{TABLE:split}}

**Findings.**

1. **Model A over-predicts the April dollar, but the overshoot is in the pause phase.** With the unrestricted or theory-restricted coefficients at h = 0–1, Model A predicts a cumulative April *appreciation* of about +3.4 to +5.3%. Observed: −1.9% over the whole period and −0.6% over the announcement windows. The jackknife intervals are wide: at h = 0 they include the observed windows (for example, −1.6 to +9.6), at h = 1 the lower bound is about −0.4 to −2.2. During the *escalation phase* (2–8 April) the dollar did rise, by 1.0%, against roughly 3.8% predicted, so the sign is right and the size about a quarter. The large miss is 9–11 April. With estimated coefficients the model predicts roughly zero there (+0.2 at h = 0; the pause and China's increases offset), but the dollar fell 2.9% against every currency. This phase is better explained by the Treasury sell-off and the "sell America" narrative than by tariff news.
2. **Models B and C make things worse with estimated coefficients.** Estimated κavg is positive (0.15–0.29 at h = 0–1; 0.5–0.9 at h = 5). Every unit of anticipated retaliation therefore *raises* the predicted dollar. γ = 1 adds about 1.3pp at h = 0, and θ = 5 adds about 7pp. **No γ ≥ 0 or θ ≥ 0 reconciles the predicted and observed April moves with the unrestricted or restricted coefficients** (Table 8). At the level of single units, the θ that would fit each Chinese retaliation is negative, around −1 to −2. That would mean China's retaliation *reduced* expected retaliation elsewhere, which is what the narrative record suggests, not the hypothesis.
3. **With κ imposed by theory, anticipated retaliation can lower the dollar, but needs implausible magnitudes or mis-fits elsewhere.** At h = 0 the imposed κavg is about zero, since λrel(0) ≈ 0, so expectations cannot help at all. At h = 1, κavg ≈ −0.9 and Liberation Day's own window is matched by γ\* ≈ 0.19 (replicates 0.16–0.23). This means partners expected to match about a fifth of the U.S. tariff: roughly 6pp by China and 4pp by the EU, in pp of their imports from the U.S. That is a plausible magnitude. But the same coefficients predict dollar falls of −2.2%, −3.2% and −2.6% on China's 34%, 84% and 125%, against observed +0.41, −0.07 and −0.44. Cumulatively, Model A already predicts −5.1% at h = 1 and −12.6% at h = 5, against −1.9% observed. Phase by phase, the theory-κ version at h = 1 does get the *direction* right: +1.8 in the escalation phase vs +1.0 observed, and −6.9 in the pause phase vs −2.9 observed (Table 7). It does so through the *announced* Chinese retaliation, which theory maps into a common depreciation, not through anticipated retaliation. It overshoots the pause phase by a factor of more than two. Adding γ or θ only makes the overshoot larger: at h = 1, γ = 1 gives −11.1 and θ = 2 gives −19.4. The theory-κ version therefore needs anticipated retaliation at U.S. announcements and, at the same time, *no* information in the actual retaliation that followed. The θ that fits each Chinese announcement is about −1, so retaliation would carry no news. Fully anticipating China's 34% would have required γ ≈ 1 at Liberation Day, inconsistent with the γ ≈ 0.19 the Liberation Day window implies.
4. **Bilateral responses.** Relative treatment in 2018–20 is zero on impact, so Model A predicts no differential against targets on Liberation Day. In the 3-hour window the dollar in fact rose 0.12% against targeted currencies and fell 0.54% against the exempted CAD and MXN, a differential of +0.66. That has the sign of relative treatment, but it arrives faster than in 2018–20, and it comes mainly from relief for the exempted partners. The predicted differential against China on its retaliation days is +1.0 to +1.5 (unrestricted, κrel > 0). Observed: about 0, because CNH was managed.
5. **Sensitivity.** Appendix Table A4 reports coverage 0.7, trade weights and author-database coefficients, and the full (γ, θ) grid including 0 is in `results/cf_cumulative_april.csv`. Coverage 0.7 scales Model A down by about 20% (+3.3 at h = 0). With trade weights, λavg is much smaller (0.04) and Model A predicts +1.9 against observed −2.3, so the discrepancy narrows but keeps its sign. The author database gives the same picture. At h = 5 the unrestricted λavg ≈ 0, so Model A predicts almost nothing for Liberation Day, but κavg ≈ 0.9 makes the China retaliations predict *appreciation*.

**Table 8. Expected retaliation required to match the cumulative April move.** The table gives the γ (Model B, θ = 0) or θ (Model C, γ = 0) in [0, 20] at which the predicted cumulative April move equals the observed one, with the share and range of jackknife replicates for which a solution exists.

{{TABLE:stars}}

{{STARS_TEXT}}

**Table 9. Single-unit fits: γ\* at U.S. announcements and θ\* at Chinese retaliation (3-hour windows).** γ\* and θ\* match one unit's own window. "Implied China / EU" is γ\*·τ_j, the matching retaliation the partner would have had to be expected to announce, in pp of its imports from the U.S.

{{TABLE:gamma_units}}

{{TABLE:theta_units}}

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

{{TABLE:robust}}

### A2. Retaliation announcements, event by event

{{TABLE:retaliation}}

### A3. Same-day actions and timing notes for 2025 units

{{TABLE:separability}}

### A4. Cumulative April predictions: sensitivity

**Liberation Day at 0.7 coverage.**

{{TABLE:cumulative_cov}}

**Trade weights (coefficients, predictions and observed move all trade-weighted).**

{{TABLE:cumulative_trade}}

**Author-database coefficients.**

{{TABLE:cumulative_author}}

### A5. 2025 units after 11 April (approximately coded)

These are coded as rate change × coverage, relative to the 2 April headline rate or the most recent letter. Times are sourced except where marked (approx.).

{{TABLE:chronology_post}}

### A6. Narrative evidence

{{TABLE:narrative}} The classification table and assessment are in `inputs/narrative_classification.md`. Gaps: no verified FT, WSJ or Bloomberg text (paywalls); no bank FX notes tying China's retaliation to other partners' retaliation risk; no direct market measure of expected retaliation.

### A7. Validation

{{TABLE:validation}}
