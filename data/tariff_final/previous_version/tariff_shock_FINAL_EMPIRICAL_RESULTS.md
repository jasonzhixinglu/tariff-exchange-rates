## 1. 2018–20: average protection, relative treatment and retaliation

For currency $j=1,\dots,14$, $e_{j,t}=100\log(\text{foreign currency per USD})$, so **positive values are USD appreciation**. $\tau_{j,t}$ is the announced change in the U.S. tariff on partner $j$ (pp). It splits into average protection $\bar\tau_t=\frac{1}{14}\sum_j\tau_{j,t}$ and relative treatment $\tilde\tau_{j,t}=\tau_{j,t}-\bar\tau_t$. $R_t$ is the BoE binary retaliation indicator.

$$\Delta_h\bar e_t^{\mathrm{adj}}=\alpha_h+(\lambda_{\mathrm{avg},h}+\delta_{\mathrm{avg},h}R_t)\,\bar\tau_t+d_hR_t+\boldsymbol\beta_h^{\prime}X_{t-1}+u_{t,h}$$

$$\Delta_h e_{j,t}^{\mathrm{adj}}=\alpha_{j,h}+\mu_{t,h}+(\lambda_{\mathrm{rel},h}+\delta_{\mathrm{rel},h}R_t)\,\tilde\tau_{j,t}+\boldsymbol\theta_h^{\prime}X_{j,t-1}+\varepsilon_{j,t,h}$$

$$\lambda_{i,h}(0)=\lambda_{i,h},\qquad \lambda_{i,h}(1)=\lambda_{i,h}+\delta_{i,h},\qquad i\in\{\mathrm{avg},\mathrm{rel}\}$$

$\Delta_h$ is the change from $t-1$ to $t+h$. The superscript *adj* denotes exchange rate movements net of normal financial comovement: currency-specific loadings on yield differentials, the VIX and the S&P 500, estimated on 2014–21 non-announcement days. $X$ contains four own lags and, for the broad dollar, the lagged VIX and U.S.–euro area 10-year spread. The sample has 37 U.S. announcement days, 15 of them with retaliation.

**Bloc level.** The same equations are estimated with three partners $g\in\{M,C,E\}$: majors (euro area, Japan, UK, Switzerland), China, and EM/commodity (the other nine).

$$\tau_{g,t}=\sum_{j\in g}\omega_j\,\tau_{j,t},\qquad e_{g,t}=\sum_{j\in g}\omega_j\,e_{j,t},\qquad \sum_{j\in g}\omega_j=1,\qquad \bar\tau_t=\tfrac13\sum_g\tau_{g,t},\qquad \bar e_t=\tfrac13\sum_g e_{g,t}$$

$\omega_j$ are fixed shares in 2017 U.S. goods imports (no comparable export data for all partners). Sample, controls, financial adjustment, announcement dating, horizons and inference are those of the country level.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig1_transmission.png" style="width:100%"><figcaption><b>Figure 1. Tariff transmission at country and bloc level, 2018–20.</b> Financially adjusted; bands and bars: 90% intervals; common scales across levels. Slopes only; the intercept <i>d<sub>h</sub></i> is not included.</figcaption></figure>

| Horizon | $\lambda_{avg}(0)$ | $\lambda_{avg}(1)$ | $\delta_{avg}$ | $p$: $\delta_{avg}=0$ | $\lambda_{rel}(0)$ | $\lambda_{rel}(1)$ | $\delta_{rel}$ | $p$: $\delta_{rel}=0$ | $p$: $\lambda_{avg}(0)=\lambda_{rel}(0)$ |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **A. Country level: 14 trading partners** |  |  |  |  |  |  |  |  |  |
| Impact (h = 0) | +0.227\*\*<br>(0.086) | −0.124<br>(0.213) | −0.351<br>(0.229) | 0.132 | +0.005<br>(0.025) | −0.002<br>(0.015) | −0.007<br>(0.029) | 0.806 | 0.037 |
| Days 1–5 | +0.232<br>(0.280) | +0.031<br>(0.542) | −0.201<br>(0.608) | 0.743 | +0.081<br>(0.055) | +0.082\*\*<br>(0.040) | +0.001<br>(0.068) | 0.987 | 0.637 |
| Days 6–10 | +0.175<br>(0.340) | −0.187<br>(0.795) | −0.362<br>(0.865) | 0.677 | +0.142\*\*<br>(0.062) | +0.079\*<br>(0.046) | −0.063<br>(0.078) | 0.420 | 0.931 |
| Days 11–20 | +0.551\*\*<br>(0.247) | −0.948<br>(0.867) | −1.499<br>(0.901) | 0.103 | +0.171\*\*\*<br>(0.063) | +0.112\*<br>(0.062) | −0.059<br>(0.088) | 0.509 | 0.156 |
| Days 21–40 | +0.494<br>(0.656) | −0.621<br>(1.175) | −1.115<br>(1.345) | 0.412 | +0.218<br>(0.134) | +0.165\*\*<br>(0.076) | −0.053<br>(0.154) | 0.734 | 0.718 |
| Days 41–60 | −0.165<br>(1.879) | −0.830<br>(1.080) | −0.665<br>(2.159) | 0.760 | +0.260<br>(0.179) | +0.219\*\*\*<br>(0.066) | −0.042<br>(0.190) | 0.827 | 0.835 |
| **B. Bloc level: majors, China, EM/commodity** |  |  |  |  |  |  |  |  |  |
| Impact (h = 0) | +0.105\*<br>(0.059) | −0.027<br>(0.040) | −0.132\*<br>(0.071) | 0.070 | +0.025<br>(0.031) | +0.016<br>(0.010) | −0.009<br>(0.033) | 0.789 | 0.281 |
| Days 1–5 | +0.151<br>(0.110) | +0.085<br>(0.108) | −0.067<br>(0.154) | 0.667 | +0.097\*<br>(0.054) | +0.059\*\*<br>(0.024) | −0.039<br>(0.059) | 0.517 | 0.653 |
| Days 6–10 | +0.200<br>(0.134) | +0.113<br>(0.155) | −0.087<br>(0.204) | 0.672 | +0.190\*\*<br>(0.077) | +0.054<br>(0.050) | −0.135<br>(0.092) | 0.146 | 0.947 |
| Days 11–20 | +0.376\*\*<br>(0.178) | −0.015<br>(0.154) | −0.391<br>(0.235) | 0.102 | +0.247\*\*<br>(0.107) | +0.077<br>(0.051) | −0.170<br>(0.119) | 0.158 | 0.574 |
| Days 21–40 | +0.305<br>(0.252) | +0.147<br>(0.155) | −0.158<br>(0.293) | 0.593 | +0.374\*\*<br>(0.149) | +0.082\*\*<br>(0.038) | −0.292\*<br>(0.154) | 0.064 | 0.832 |
| Days 41–60 | +0.052<br>(0.330) | −0.082<br>(0.148) | −0.134<br>(0.359) | 0.710 | +0.450\*\*<br>(0.181) | +0.099\*<br>(0.057) | −0.350\*<br>(0.189) | 0.070 | 0.349 |
| **C. Bloc level, equal weights within blocs (robustness)** |  |  |  |  |  |  |  |  |  |
| Impact (h = 0) | +0.102\*<br>(0.061) | −0.032<br>(0.043) | −0.134\*<br>(0.074) | 0.077 | +0.021<br>(0.034) | +0.013<br>(0.009) | −0.007<br>(0.035) | 0.831 | 0.306 |
| Days 1–5 | +0.148<br>(0.116) | +0.096<br>(0.106) | −0.052<br>(0.157) | 0.742 | +0.088\*<br>(0.050) | +0.055\*\*<br>(0.021) | −0.033<br>(0.054) | 0.545 | 0.611 |
| Days 6–10 | +0.210<br>(0.140) | +0.115<br>(0.138) | −0.094<br>(0.196) | 0.633 | +0.170\*\*\*<br>(0.062) | +0.059<br>(0.037) | −0.111<br>(0.072) | 0.131 | 0.772 |
| Days 11–20 | +0.398\*\*<br>(0.161) | −0.026<br>(0.147) | −0.424\*<br>(0.217) | 0.057 | +0.218\*\*\*<br>(0.081) | +0.083\*<br>(0.049) | −0.135<br>(0.094) | 0.160 | 0.284 |
| Days 21–40 | +0.394<br>(0.252) | +0.061<br>(0.176) | −0.332<br>(0.307) | 0.284 | +0.356\*\*\*<br>(0.112) | +0.120\*\*<br>(0.051) | −0.236\*<br>(0.123) | 0.061 | 0.892 |
| Days 41–60 | +0.145<br>(0.358) | −0.192<br>(0.179) | −0.337<br>(0.399) | 0.402 | +0.448\*\*\*<br>(0.138) | +0.150\*\*\*<br>(0.052) | −0.298\*\*<br>(0.146) | 0.047 | 0.447 |

::: {.cap custom-style="cap"}
**Table 1. Estimated transmission coefficients, 2018–20** (% USD appreciation per pp, averages over horizon ranges). Standard errors in parentheses (delete-one-event jackknife plus the variance of the financial loadings); \* 10%, \*\* 5%, \*\*\* 1%. News is dated by announcement day; 21 of the 37 announcements came after that day's noon fixing, so $h=0$ is not a verified post-announcement response.
:::

## 2. Three 2025 tariff announcements

Announced U.S. tariff changes $\tau_g$ and observed exchange rates are aggregated with the same blocs and weights. Bloc $g$'s tariff on the United States changes by $s_g=\gamma_g\tau_g$. The manuscript's symmetric first-order response with $N=4$, adding the responses to all four regions' tariffs, is

$$\Delta\hat e_g(1)=\lambda_{\mathrm{avg}}\,\bar\tau+\lambda_{\mathrm{rel}}\,(\tau_g-\bar\tau)-\lambda_{\mathrm{rel}}\sum_{k}s_k+\frac{\lambda_{\mathrm{rel}}-\lambda_{\mathrm{avg}}}{N-1}\,s_g$$

$$(\gamma_M,\gamma_C,\gamma_E)=(0,0,0)\ \text{no retaliation};\qquad (1,1,1)\ \text{broad};\qquad (1,1,0)\ \text{selective}$$

with the unretaliated bloc-level coefficients at the horizon of the event window: $\lambda_{\mathrm{avg}}=0.151$ (0.110), $\lambda_{\mathrm{rel}}=0.097$ (0.054) over days 1–5 for **April 2**, and $\lambda_{\mathrm{avg}}=0.121$ (0.075), $\lambda_{\mathrm{rel}}=0.070$ (0.050) on day 1 for **April 9 and May 12** (s.e. in parentheses). With equal weights within blocs: $\lambda_{\mathrm{avg}}=0.148$ (0.116), $\lambda_{\mathrm{rel}}=0.088$ (0.050), and $\lambda_{\mathrm{avg}}=0.125$ (0.082), $\lambda_{\mathrm{rel}}=0.055$ (0.048). If only a share $q$ of the announcement is news, $\Delta\hat e_g(q)=q\,\Delta\hat e_g(1)$. For each event, scenario and weighting, $\hat q$ is fitted to the three bilateral bloc responses

$$\hat q=\min\left\{1,\ \max\left\{0,\ \frac{\sum_{g}\Delta e_g^{\mathrm{obs}}\,\Delta\hat e_g(1)}{\sum_{g}\Delta\hat e_g(1)^2}\right\}\right\}$$

The responses are reported as four measures: the effective dollar $\tfrac13\sum_g\Delta e_g$ and the differentials $\Delta e_M-\Delta e_E$, $\Delta e_M-\Delta e_C$ and $\Delta e_C-\Delta e_E$.

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig2_tariffs.png" style="width:97%"><figcaption><b>Figure 2. Announced tariff changes by bloc</b> (pp, own scales). Dark: trade-weighted within blocs; light: equal-weighted. Hatched: China's simultaneous cut. The 50 pp added on China after the April 8 fixing is excluded.</figcaption></figure>

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig3_observed.png" style="width:97%"><figcaption><b>Figure 3. Observed exchange rate movements.</b> Noon fixings: April 2 to April 8, April 9 to April 10, May 9 to May 12.</figcaption></figure>

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig4_full_news.png" style="width:89%"><figcaption><b>Figure 4. Observed and predicted movements, announcements fully unexpected</b> (<i>q</i> = 1). Bars: 90% intervals for the historical coefficients. Scales are common within columns.</figcaption></figure>

<figure><img src="C:/Users/Lu family/Projects/tariff-exchange-rates/data/tariff_final/figures/fig5_fitted.png" style="width:89%"><figcaption><b>Figure 5. Observed and predicted movements at the fitted news share.</b> <i>q̂</i> is refitted in every jackknife replicate. With full matching the cross-bloc pattern does not depend on the coefficients, so an interval appears only if <i>q̂</i> reaches a bound in some replicate; these intervals understate the uncertainty.</figcaption></figure>

::: {.keep}
|  |  | $\hat q$ | 90% interval | all | cross | $\hat q$ | 90% interval | all | cross | $\hat q$ | all | cross | $\hat q$ | all | cross |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| April 2 | None | 0.00 | [0.00, 0.00] | 0% | 0% | 0.00 | [0.00, 0.00] | 0% | 0% | 0.09 | 15% | 5% | 0.15 | 21% | 1% |
|  | Broad | 0.37 | [0.00, 1.00] | 75% | 52% | 0.24 | [0.00, 1.00] | 67% | 26% | 0.00 | 0% | 0% | 0.00 | 0% | 0% |
|  | Selective | 0.50 | [0.00, 1.00] | 80% | 62% | 0.52 | [0.00, 1.00] | 77% | 50% | 0.00 | 0% | 0% | 0.00 | 0% | 0% |
| April 9 | None | 0.00 | [0.00, 0.00] | 0% | 0% | 0.00 | [0.00, 0.00] | 0% | 0% | 0.00 | 0% | 0% | 0.00 | 0% | 0% |
|  | Broad | 0.52 | [0.00, 1.00] | 63% | −34% | 0.67 | [0.00, 1.00] | 47% | −58% | 0.62 | 68% | 6% | 0.90 | 55% | 13% |
|  | Selective | 0.49 | [0.00, 1.00] | 78% | −15% | 0.59 | [0.00, 1.00] | 85% | −18% | 0.58 | 82% | 24% | 0.75 | 90% | 49% |
| May 12 | None | 0.00 | [0.00, 0.07] | 0% | 0% | 0.00 | [0.00, 0.02] | 0% | 0% | 0.00 | 0% | 3% | 0.00 | 0% | 0% |
|  | Broad | 0.23 | [0.00, 1.00] | 92% | 87% | 0.36 | [0.00, 1.00] | 93% | 89% | 0.18 | 80% | 73% | 0.31 | 82% | 77% |
|  | Selective | 0.23 | [0.00, 1.00] | 92% | 87% | 0.36 | [0.00, 1.00] | 93% | 89% | 0.18 | 80% | 73% | 0.31 | 82% | 77% |

::: {.cap custom-style="cap"}
**Table 2. Fitted news shares and fit.** All: $1-\mathrm{SSR}(\hat q)/\sum_g(\Delta e_g^{\mathrm{obs}})^2$. Cross: the same ratio for deviations from the three-bloc mean, so only for the differentials; negative values are worse than predicting no differentials. $\hat q$ is model-implied, not an identified market expectation; intervals are truncated to $[0,1]$.
**Effective dollar:** only the retaliation scenarios give the observed direction, in all three events (on April 2 this requires the financial adjustment). **China differentials:** every scenario gives the observed sign of both at $q=1$, so they do not separate the scenarios. **Majors − EM:** the weakest dimension; the prediction is zero on May 12, and only selective retaliation with equal weights has the observed sign in both April events. **Full pattern:** at $\hat q$, retaliation explains part of the differentials on April 2 and most of them on May 12, but none on April 9. Selective retaliation fits better than broad in both April events; they coincide on May 12.
:::
:::

|  | Effective | Majors − EM | Majors − China | China − EM | Effective | Majors − EM | Majors − China | China − EM |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| **April 2: Liberation Day** (fixings of April 2 to April 8) |  |  |  |  |  |  |  |  |
| Observed | −1.05 | +1.46 | −1.03 | +2.49 | −0.73 | −0.58 | −1.56 | +0.98 |
| *Unadjusted* | +0.26 | −1.28 | −1.72 | +0.43 | +0.54 | −2.54 | −1.92 | −0.62 |
| None | +3.15<br>[−0.69, +6.98] | +1.26<br>[+0.08, +2.44] | −1.30<br>[−2.51, −0.09] | +2.56<br>[+0.17, +4.94] | +3.63<br>[−1.12, +8.37] | +0.28<br>[+0.01, +0.54] | −1.12<br>[−2.18, −0.06] | +1.40<br>[+0.07, +2.72] |
| Broad | −3.30<br>[−8.80, +2.19] | +1.03<br>[−0.68, +2.74] | −1.06<br>[−2.82, +0.70] | +2.09<br>[−1.39, +5.56] | −3.31<br>[−9.12, +2.51] | +0.21<br>[−0.16, +0.59] | −0.86<br>[−2.38, +0.65] | +1.08<br>[−0.81, +2.96] |
| Selective | −2.50<br>[−7.53, +2.52] | +0.89<br>[−1.25, +3.02] | −1.06<br>[−2.82, +0.70] | +1.95<br>[−1.94, +5.83] | −1.60<br>[−6.55, +3.36] | −0.15<br>[−1.65, +1.34] | −0.86<br>[−2.38, +0.65] | +0.71<br>[−2.18, +3.60] |
| **April 9: pause, China increase** (fixings of April 9 to April 10) |  |  |  |  |  |  |  |  |
| Observed | −0.92 | +0.28 | −0.49 | +0.77 | −0.82 | +0.18 | −0.40 | +0.57 |
| *Unadjusted* | −1.05 | +0.29 | −0.69 | +0.99 | −1.00 | +0.13 | −0.70 | +0.83 |
| None | +1.03<br>[−0.04, +2.11] | −0.42<br>[−0.92, +0.09] | −3.60<br>[−7.94, +0.74] | +3.18<br>[−0.66, +7.01] | +0.81<br>[−0.08, +1.70] | −0.05<br>[−0.12, +0.02] | −2.87<br>[−7.09, +1.35] | +2.82<br>[−1.33, +6.96] |
| Broad | −0.90<br>[−2.87, +1.07] | −0.32<br>[−1.01, +0.38] | −2.71<br>[−8.66, +3.24] | +2.40<br>[−2.86, +7.66] | −0.41<br>[−1.83, +1.02] | −0.03<br>[−0.13, +0.07] | −1.64<br>[−7.39, +4.10] | +1.61<br>[−4.03, +7.26] |
| Selective | −1.25<br>[−3.54, +1.04] | −0.24<br>[−1.11, +0.64] | −2.71<br>[−8.66, +3.24] | +2.48<br>[−2.61, +7.57] | −1.05<br>[−3.16, +1.05] | +0.21<br>[−0.37, +0.80] | −1.64<br>[−7.39, +4.10] | +1.86<br>[−3.42, +7.14] |
| **May 12: US-China reduction** (fixings of May 9 to May 12) |  |  |  |  |  |  |  |  |
| Observed | +0.78 | +0.60 | +2.05 | −1.45 | +0.75 | +0.51 | +1.95 | −1.45 |
| *Unadjusted* | +0.57 | +0.89 | +2.02 | −1.14 | +0.58 | +0.77 | +1.97 | −1.20 |
| None | −4.64<br>[−9.44, +0.16] | 0 | +8.01<br>[−1.65, +17.67] | −8.01<br>[−17.67, +1.65] | −4.80<br>[−10.07, +0.47] | 0 | +6.31<br>[−2.97, +15.60] | −6.31<br>[−15.60, +2.97] |
| Broad | +4.03<br>[−4.80, +12.85] | 0 | +6.04<br>[−7.21, +19.28] | −6.04<br>[−19.28, +7.21] | +2.41<br>[−6.02, +10.84] | 0 | +3.61<br>[−9.03, +16.26] | −3.61<br>[−16.26, +9.03] |
| Selective | +4.03<br>[−4.80, +12.85] | 0 | +6.04<br>[−7.21, +19.28] | −6.04<br>[−19.28, +7.21] | +2.41<br>[−6.02, +10.84] | 0 | +3.61<br>[−9.03, +16.26] | −3.61<br>[−16.26, +9.03] |

::: {.cap custom-style="cap"}
**Table 3. Responses with announcements fully unexpected, $q=1$** (%, + = USD appreciation). 90% intervals in brackets: each measure is computed on every joint jackknife replicate, plus the variance of the financial loadings. Observed movements are financially adjusted unless stated.
:::

|  | Effective | Majors − EM | Majors − China | China − EM | Effective | Majors − EM | Majors − China | China − EM |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| **April 2: Liberation Day** (fixings of April 2 to April 8) |  |  |  |  |  |  |  |  |
| Observed | −1.05 | +1.46 | −1.03 | +2.49 | −0.73 | −0.58 | −1.56 | +0.98 |
| None | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Broad | −1.23<br>[−1.23, −1.23] | +0.38<br>[+0.38, +0.38] | −0.39<br>[−0.39, −0.39] | +0.78<br>[+0.78, +0.78] | −0.79<br>[−0.79, −0.79] | +0.05<br>[+0.05, +0.05] | −0.21<br>[−0.21, −0.21] | +0.26<br>[+0.26, +0.26] |
| Selective | −1.25<br>[−1.96, −0.54] | +0.44<br>[−0.05, +0.94] | −0.53<br>[−0.69, −0.37] | +0.97<br>[+0.43, +1.51] | −0.83<br>[−2.20, +0.54] | −0.08<br>[−0.68, +0.52] | −0.45<br>[−1.29, +0.39] | +0.37<br>[−0.27, +1.01] |
| **April 9: pause, China increase** (fixings of April 9 to April 10) |  |  |  |  |  |  |  |  |
| Observed | −0.92 | +0.28 | −0.49 | +0.77 | −0.82 | +0.18 | −0.40 | +0.57 |
| None | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Broad | −0.46<br>[−0.68, −0.25] | −0.16<br>[−0.24, −0.09] | −1.40<br>[−2.06, −0.74] | +1.24<br>[+0.66, +1.82] | −0.27<br>[−0.83, +0.28] | −0.02<br>[−0.06, +0.02] | −1.11<br>[−3.34, +1.12] | +1.09<br>[−1.10, +3.28] |
| Selective | −0.61<br>[−0.74, −0.49] | −0.12<br>[−0.42, +0.19] | −1.33<br>[−1.90, −0.77] | +1.22<br>[+0.93, +1.50] | −0.62<br>[−1.15, −0.09] | +0.13<br>[−0.55, +0.81] | −0.97<br>[−3.55, +1.61] | +1.10<br>[−0.88, +3.08] |
| **May 12: US-China reduction** (fixings of May 9 to May 12) |  |  |  |  |  |  |  |  |
| Observed | +0.78 | +0.60 | +2.05 | −1.45 | +0.75 | +0.51 | +1.95 | −1.45 |
| None | 0.00<br>[−0.22, +0.22] | 0 | 0.00<br>[−0.66, +0.66] | 0.00<br>[−0.66, +0.66] | 0.00<br>[−0.08, +0.08] | 0 | 0.00<br>[−0.18, +0.18] | 0.00<br>[−0.18, +0.18] |
| Broad | +0.91<br>[+0.91, +0.91] | 0 | +1.37<br>[+1.37, +1.37] | −1.37<br>[−1.37, −1.37] | +0.88<br>[−0.71, +2.47] | 0 | +1.32<br>[−1.07, +3.70] | −1.32<br>[−3.70, +1.07] |
| Selective | +0.91<br>[+0.91, +0.91] | 0 | +1.37<br>[+1.37, +1.37] | −1.37<br>[−1.37, −1.37] | +0.88<br>[−0.71, +2.47] | 0 | +1.32<br>[−1.07, +3.70] | −1.32<br>[−3.70, +1.07] |

::: {.cap custom-style="cap"}
**Table 4. Responses at the fitted news share $\hat q$** (as Table 3; on intervals of zero width see Figure 5).
:::
