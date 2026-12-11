## 1. Historical evidence, 2018–20

The world economy has four regions: the United States and three foreign blocs $g\in\{M,C,E\}$, majors (euro area, Japan, UK, Switzerland), China, and EM/commodity economies (Canada, Mexico, Korea, Taiwan, India, Brazil, Australia, Thailand, Malaysia). With fixed 2017 U.S. import shares $\omega_j$ within blocs and equal weights across blocs,

$$\tau_{g,t}=\sum_{j\in g}\omega_j\,\tau_{j,t},\qquad e_{g,t}=\sum_{j\in g}\omega_j\,e_{j,t},\qquad \bar\tau_t=\tfrac13\sum_g\tau_{g,t},\qquad \tilde\tau_{g,t}=\tau_{g,t}-\bar\tau_t,\qquad \bar e_t=\tfrac13\sum_g e_{g,t}$$

$\tau_{j,t}$ is the announced change in the U.S. tariff on partner $j$ (pp) and $e_{j,t}=100\log(\text{foreign currency per USD})$, so **positive values are USD appreciation**. $R_t$ is the BoE binary retaliation indicator. Average protection $\bar\tau_t$ and relative treatment $\tilde\tau_{g,t}$ enter

$$\Delta_h\bar e_t^{\mathrm{adj}}=\alpha_h+(\lambda_{\mathrm{avg},h}+\delta_{\mathrm{avg},h}R_t)\,\bar\tau_t+d_hR_t+\boldsymbol\beta_h^{\prime}X_{t-1}+u_{t,h}$$

$$\Delta_h e_{g,t}^{\mathrm{adj}}=\alpha_{g,h}+\mu_{t,h}+(\lambda_{\mathrm{rel},h}+\delta_{\mathrm{rel},h}R_t)\,\tilde\tau_{g,t}+\boldsymbol\theta_h^{\prime}X_{g,t-1}+\varepsilon_{g,t,h}$$

$$\lambda_{i,h}(0)=\lambda_{i,h},\qquad \lambda_{i,h}(1)=\lambda_{i,h}+\delta_{i,h},\qquad i\in\{\mathrm{avg},\mathrm{rel}\}$$

$\Delta_h$ is the change from $t-1$ to $t+h$. The superscript *adj* denotes movements net of normal financial comovement (currency-specific loadings on yield differentials, the VIX and the S&P 500, estimated on 2014–21 non-announcement days). $X$ contains four own lags and, for the effective dollar, the lagged VIX and U.S.–euro area 10-year spread. The sample has 37 U.S. announcement days, 15 of them with retaliation.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig1_transmission.png" style="width:100%"><figcaption><b>Figure 1. Tariff transmission with and without retaliation, 2018–20.</b> Bloc-level estimates, financially adjusted. Bands and bars: 90% intervals (delete-one-event jackknife plus the variance of the financial loadings). Horizons 15–60 are sparse and have their own scale. Panel A shows slopes; the intercept <i>d<sub>h</sub></i> is not included. News is dated by announcement day; 21 of the 37 announcements came after that day's noon fixing, so <i>h</i> = 0 is not a verified post-announcement response.</figcaption></figure>

## 2. Three 2025 tariff announcements

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig2_tariffs.png" style="width:100%"><figcaption><b>Figure 2. Announced changes in U.S. tariffs by bloc</b> (pp, own scales). Dashed: mean of the three blocs. Hatched: China's simultaneous cut in its tariffs on the United States. The 50 pp added on China after the April 8 fixing is excluded.</figcaption></figure>

**Exchange rate response.** Bloc $g$'s tariff on the United States changes by $s_g=\gamma_g\tau_g$, so tariff reductions come with reductions in retaliation. In the manuscript's symmetric benchmark with $N=4$, the first-order responses to all four regions' tariffs add up to

$$\Delta\hat e_g(1)=\lambda_{\mathrm{avg}}\,\bar\tau+\lambda_{\mathrm{rel}}\,(\tau_g-\bar\tau)-\lambda_{\mathrm{rel}}\sum_{k}s_k+\frac{\lambda_{\mathrm{rel}}-\lambda_{\mathrm{avg}}}{N-1}\,s_g$$

**Retaliation scenarios,** $(\gamma_M,\gamma_C,\gamma_E)$:

$$(0,0,0)\ \text{no retaliation};\qquad (1,1,1)\ \text{broad matching};\qquad (1,1,0)\ \text{selective matching by majors and China}$$

**Historical coefficients** (unretaliated, Figure 1; standard errors in parentheses). The horizon follows the event window, measured between noon fixings.

- **April 2** (April 2 to April 8), days 1–5: $\lambda_{\mathrm{avg}}=0.151$ (0.110), $\lambda_{\mathrm{rel}}=0.097$ (0.054).
- **April 9** (April 9 to April 10), day 1: $\lambda_{\mathrm{avg}}=0.121$ (0.075), $\lambda_{\mathrm{rel}}=0.070$ (0.050).
- **May 12** (May 9 to May 12), day 1: the same coefficients as April 9.

**News share.** Only the unexpected part of an announcement should move the exchange rate. The news share is the unexpected change divided by the announced change, and it scales all responses: $\Delta\hat e_g=q_t\,\Delta\hat e_g(1)$, with the same $q_t$ for every bloc and scenario. The values below are externally motivated illustrative calibrations, not precisely identified tariff surprises. No exchange rate movement enters them.

- **April 2: 50%.** J.P. Morgan [1] reports an initial effective tariff rate of 5.4%, pre-announcement estimates of 12.6–22.5% and an announced rate of about 25%. The midpoint gives $(25-17.55)/(25-5.4)=$ 38%, the range 13–63%. We round up to 50%: in a Goldman Sachs survey cited there, only 65% of investors expected reciprocal tariffs, and only 10–15% expected them to add 15 pp or more.
- **April 9: 75%.** Polymarket [2] reported on April 8 a 25% probability of a tariff pause that day. A binary pause/no-pause model gives $1-0.25=$ 75%. The contract's deadline precedes the actual announcement, and it does not capture the simultaneous China escalation.
- **May 12: 25%.** ING [3] reports that markets expected U.S. tariffs on China to fall from 145% to about 50–60%; the announced rate was 30%. This gives $(50-30)/115$ to $(60-30)/115$, or 17–26%.

::: {.cap custom-style="cap"}
[1] J.P. Morgan, [Lessons From "Liberation Day": A Guide to Tariffs](https://www.jpmorgan.com/insights/markets-and-economy/top-market-takeaways/tmt-lessons-from-liberation-day-a-guide-to-tariffs), April 4, 2025. [2] Polymarket, [Tariff Deals, Recession Anyway](https://news.polymarket.com/p/tariff-deals-recession-anyway), April 8, 2025. [3] ING, [China-US trade ceasefire offers a welcome boost to the outlook](https://www.ingwb.com/en/insights/articles/china-us-trade-ceasefire-offers-a-welcome-boost-to-the-outlook), May 12, 2025.
:::

## 3. Observed versus model-implied exchange rate movements

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig3_fit.png" style="width:100%"><figcaption><b>Figure 3. Observed and predicted exchange rate movements at fixed news shares.</b> All three scenarios are scaled by the same <i>q</i> (below each event). Labels: observed (black) and selective retaliation (red). Bars: 90% intervals for the historical transmission coefficients, conditional on the fixed news shares <i>q</i>.<br><i>Note.</i> None of the four measures is targeted. The effective dollar has the observed sign in all three events with retaliation and in none without it. The China differentials (Panels C, D) have the observed sign in every event and scenario, so they do not separate the scenarios; the predictions are too small on April 2 and too large on April 9. Majors − EM has the observed sign only on April 2; on May 12 only China's tariffs change, so its prediction is zero and the two retaliation scenarios coincide. Intervals are wide: under retaliation all of them include zero. <i>Financial adjustment:</i> without it, the observed April 2 effective dollar (+0.26%) and Majors − EM (−1.28%) change sign, so the April 2 support for retaliation depends on the adjustment; no observed sign changes on April 9 or May 12.</figcaption></figure>
