## 1. 2018–20: average protection, relative treatment and retaliation

For currency $j=1,\dots,14$, $e_{j,t}=100\log(\text{foreign currency per USD})$, so **positive values are USD appreciation**. $\tau_{j,t}$ is the announced change in the U.S. tariff on partner $j$ (pp). It splits into average protection $\bar\tau_t=\frac{1}{14}\sum_j\tau_{j,t}$ and relative treatment $\tilde\tau_{j,t}=\tau_{j,t}-\bar\tau_t$. $R_t$ is the BoE binary retaliation indicator.

$$\Delta_h\bar e_t^{\mathrm{adj}}=\alpha_h+(\lambda_{\mathrm{avg},h}+\delta_{\mathrm{avg},h}R_t)\,\bar\tau_t+d_hR_t+\boldsymbol\beta_h^{\prime}X_{t-1}+u_{t,h}$$

$$\Delta_h e_{j,t}^{\mathrm{adj}}=\alpha_{j,h}+\mu_{t,h}+(\lambda_{\mathrm{rel},h}+\delta_{\mathrm{rel},h}R_t)\,\tilde\tau_{j,t}+\boldsymbol\theta_h^{\prime}X_{j,t-1}+\varepsilon_{j,t,h}$$

$$\lambda_{i,h}(0)=\lambda_{i,h},\qquad \lambda_{i,h}(1)=\lambda_{i,h}+\delta_{i,h},\qquad i\in\{\mathrm{avg},\mathrm{rel}\}$$

$\Delta_h$ is the change from $t-1$ to $t+h$. The superscript *adj* denotes exchange rate movements net of normal financial comovement: currency-specific loadings on yield differentials, the VIX and the S&P 500, estimated on 2014–21 non-announcement days. $X$ contains four own lags and, for the broad dollar, the lagged VIX and U.S.–euro area 10-year spread. The sample has 37 U.S. announcement days, 15 of them with retaliation.

**Bloc level.** The same equations are estimated with three partners $g\in\{M,C,E\}$: majors (euro area, Japan, UK, Switzerland), China, and EM/commodity (the other nine).

$$\tau_{g,t}=\sum_{j\in g}\omega_j\,\tau_{j,t},\qquad e_{g,t}=\sum_{j\in g}\omega_j\,e_{j,t},\qquad \sum_{j\in g}\omega_j=1,\qquad \bar\tau_t=\tfrac13\sum_g\tau_{g,t},\qquad \bar e_t=\tfrac13\sum_g e_{g,t}$$

$\omega_j$ are fixed shares in 2017 U.S. goods imports (no comparable export data for all partners). Sample, controls, financial adjustment, announcement dating, horizons and inference are those of the country level.

{{FIG:fig1_transmission.png|100|<b>Figure 1. Tariff transmission at country and bloc level, 2018–20.</b> Financially adjusted; bands and bars: 90% intervals; common scales across levels. Slopes only; the intercept <i>d<sub>h</sub></i> is not included.}}

{{TABLE1}}

::: {.cap custom-style="cap"}
**Table 1. Estimated transmission coefficients, 2018–20** (% USD appreciation per pp, averages over horizon ranges). Standard errors in parentheses (delete-one-event jackknife plus the variance of the financial loadings); \* 10%, \*\* 5%, \*\*\* 1%. News is dated by announcement day; 21 of the 37 announcements came after that day's noon fixing, so $h=0$ is not a verified post-announcement response.
:::

## 2. Three 2025 tariff announcements

Announced U.S. tariff changes $\tau_g$ and observed exchange rates are aggregated with the same blocs and weights. Bloc $g$'s tariff on the United States changes by $s_g=\gamma_g\tau_g$. The manuscript's symmetric first-order response with $N=4$, adding the responses to all four regions' tariffs, is

$$\Delta\hat e_g(1)=\lambda_{\mathrm{avg}}\,\bar\tau+\lambda_{\mathrm{rel}}\,(\tau_g-\bar\tau)-\lambda_{\mathrm{rel}}\sum_{k}s_k+\frac{\lambda_{\mathrm{rel}}-\lambda_{\mathrm{avg}}}{N-1}\,s_g$$

$$(\gamma_M,\gamma_C,\gamma_E)=(0,0,0)\ \text{no retaliation};\qquad (1,1,1)\ \text{broad};\qquad (1,1,0)\ \text{selective}$$

with the unretaliated bloc-level coefficients at the horizon of the event window: {{C15}} over days 1–5 for **April 2**, and {{C1}} on day 1 for **April 9 and May 12** (s.e. in parentheses). With equal weights within blocs: {{E15}}, and {{E1}}. If only a share $q$ of the announcement is news, $\Delta\hat e_g(q)=q\,\Delta\hat e_g(1)$. For each event, scenario and weighting, $\hat q$ is fitted to the three bilateral bloc responses

$$\hat q=\min\left\{1,\ \max\left\{0,\ \frac{\sum_{g}\Delta e_g^{\mathrm{obs}}\,\Delta\hat e_g(1)}{\sum_{g}\Delta\hat e_g(1)^2}\right\}\right\}$$

The responses are reported as four measures: the effective dollar $\tfrac13\sum_g\Delta e_g$ and the differentials $\Delta e_M-\Delta e_E$, $\Delta e_M-\Delta e_C$ and $\Delta e_C-\Delta e_E$.

{{FIG:fig2_tariffs.png|97|<b>Figure 2. Announced tariff changes by bloc</b> (pp, own scales). Dark: trade-weighted within blocs; light: equal-weighted. Hatched: China's simultaneous cut. The 50 pp added on China after the April 8 fixing is excluded.}}

{{FIG:fig3_observed.png|97|<b>Figure 3. Observed exchange rate movements.</b> Noon fixings: April 2 to April 8, April 9 to April 10, May 9 to May 12.}}

{{FIG:fig4_full_news.png|89|<b>Figure 4. Observed and predicted movements, announcements fully unexpected</b> (<i>q</i> = 1). Bars: 90% intervals for the historical coefficients. Scales are common within columns.}}

{{FIG:fig5_fitted.png|89|<b>Figure 5. Observed and predicted movements at the fitted news share.</b> <i>q̂</i> is refitted in every jackknife replicate. With full matching the cross-bloc pattern does not depend on the coefficients, so an interval appears only if <i>q̂</i> reaches a bound in some replicate; these intervals understate the uncertainty.}}

::: {.keep}
{{TABLE2}}

::: {.cap custom-style="cap"}
**Table 2. Fitted news shares and fit.** All: $1-\mathrm{SSR}(\hat q)/\sum_g(\Delta e_g^{\mathrm{obs}})^2$. Cross: the same ratio for deviations from the three-bloc mean, so only for the differentials; negative values are worse than predicting no differentials. $\hat q$ is model-implied, not an identified market expectation; intervals are truncated to $[0,1]$.
**Effective dollar:** only the retaliation scenarios give the observed direction, in all three events (on April 2 this requires the financial adjustment). **China differentials:** every scenario gives the observed sign of both at $q=1$, so they do not separate the scenarios. **Majors − EM:** the weakest dimension; the prediction is zero on May 12, and only selective retaliation with equal weights has the observed sign in both April events. **Full pattern:** at $\hat q$, retaliation explains part of the differentials on April 2 and most of them on May 12, but none on April 9. Selective retaliation fits better than broad in both April events; they coincide on May 12.
:::
:::

{{TABLE3}}

::: {.cap custom-style="cap"}
**Table 3. Responses with announcements fully unexpected, $q=1$** (%, + = USD appreciation). 90% intervals in brackets: each measure is computed on every joint jackknife replicate, plus the variance of the financial loadings. Observed movements are financially adjusted unless stated.
:::

{{TABLE4}}

::: {.cap custom-style="cap"}
**Table 4. Responses at the fitted news share $\hat q$** (as Table 3; on intervals of zero width see Figure 5).
:::
