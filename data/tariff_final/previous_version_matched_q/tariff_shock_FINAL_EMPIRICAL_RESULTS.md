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

**News share.** If a share $q$ of the announcement is news, $\Delta\hat e_g(q)=q\,\Delta\hat e_g(1)$ for every bloc. For each event and scenario $r$, one $q$ is set to match the effective dollar only:

$$\hat q_t^{(r)}=\min\left\{1,\ \max\left\{0,\ \frac{\Delta\bar e_t^{\,\mathrm{obs}}}{\Delta\hat{\bar e}_t^{(r)}(1)}\right\}\right\}$$

No admissible share exists if the predicted response has the opposite sign (the formula then returns $q=0$), if it is smaller than the observed one even at $q=1$, or if it is zero. The last case does not occur here.

## 3. Observed versus model-implied exchange rate movements

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig3_fit.png" style="width:100%"><figcaption><b>Figure 3. Observed and predicted movements at the calibrated news share.</b> Labels: observed (black) and selective retaliation (red). Bars: 90% intervals for the historical coefficients, recalculating <i>q̂</i> in each replicate. Crosses: no admissible news share, because the predicted effective response has the opposite sign; drawn at <i>q</i> = 0. *: prediction too small even at <i>q</i> = 1 (−0.90 against −0.92 observed).<br><i>Note.</i> Only the effective dollar (Panel A) is targeted; the differentials (Panels B–D) are untargeted predictions at the same <i>q̂</i>. With retaliation, the China differentials have the observed sign in all three events but are too small on April 2 and too large on April 9; Majors − EM has the observed sign only on April 2. On May 12 only China's tariffs change, so the two retaliation scenarios coincide. The April 2 match depends on the financial adjustment: without it the effective dollar rises (+0.26%), which neither retaliation scenario can match. News shares are model-implied scale factors, not identified market expectations, and are imprecise: each 90% interval under retaliation spans at least 87% of the admissible range. Missing bars do not indicate precision: there the coefficients affect only the scale, which the calibration absorbs.</figcaption></figure>
