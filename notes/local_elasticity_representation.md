# Building J and G from local elasticities

*Exploratory note, 2026-09-17. Not in the paper. Nothing in `model_derivations.tex` has been changed.*

Question: can $J$ and $G$ in $J\,d\nu+G\,d\boldsymbol\tau=0$ be built directly from local bilateral demand and supply elasticities, trade shares and consistency restrictions, without choosing a utility aggregator or production function? And what does allowing (i) heterogeneous substitution across origins and (ii) finite, possibly heterogeneous supply elasticities do to the benchmark results?

## Summary

1. **A local representation exists and is small.** The primitives are one Slutsky matrix per market over all origins (home included), one supply elasticity per country, the trade-flow matrix, and $\alpha_T$. At infinite supply elasticity it reproduces the paper's $\widetilde J$, $G$ and responses exactly, including the current Appendix E on heterogeneous baselines.
2. **Supply elasticities enter both $J$ and $G$.**
3. **Two countries.** The adjustment coefficient $D_2$ and the Marshall–Lerner condition are unchanged for $\eta\ge1$. Finite supply only enlarges the disturbance: $\rho_1^*\to\rho_1^*(\epsilon)$.
4. **Symmetric $N$.** The average-protection/relative-treatment decomposition survives. $j_D/j_S=N$ survives for every $\epsilon$; it follows from full exchangeability plus homogeneity, not from nested CES or linear production. **$\lambda_D$ is exactly unchanged; only $\lambda_S$ moves.** The reversal threshold rises as supply becomes less elastic and can disappear altogether.
5. **Heterogeneous $N$.** Under any tariff imposed by $A$ alone, partners' producer prices do not move in equilibrium. Hence partners' supply elasticities never matter, and trade-weighted relative treatment is fully insulated from supply. Demand-side and supply-side heterogeneity do not interact in the relative-treatment channel.
6. **Caution for §4.3.** With finite supply, the split of $\lambda_D/\lambda_S$ into $g_D/g_S$ and $j_D/j_S$ is not invariant: partners' supply elasticities move both ratios in offsetting ways while leaving every equilibrium response unchanged.

Status markers used below: **[proved]** means derived in this note; **[numerical]** means a closed form identified numerically and exact to machine precision on every case tested, but not derived symbolically for general $N$.

---

## 1. Local primitives and restrictions

### 1.1 Prices

Let $\pi_j\equiv d\log P_j$ be country $j$'s producer price in its own currency, and $\nu_j\equiv d\log e_{Aj}$. In $A$'s currency, the consumer price of $j$'s good in market $i$ changes by

$$
d\log\tilde p_{ij}=\hat q_j+dt_{ij},\qquad \hat q_j\equiv\nu_j+\pi_j .
$$

Demand sees only $\hat q$. Supply sees only $\pi$. The benchmark has $\pi\equiv0$, so $\hat q=\nu$.

### 1.2 Demand

Let $b^i_j$ be market $i$'s expenditure share on origin $j$ (tradables only, $j=i$ included, $\sum_j b^i_j=1$). Write Marshallian elasticities $\eta^i_{jk}$ and income elasticities $\mu^i_j$, and define the share-weighted Slutsky matrix

$$
S^i_{jk}\equiv b^i_j\big(\eta^i_{jk}+\mu^i_j b^i_k\big).
$$

Restrictions:

| restriction | on $S^i$ | status |
|---|---|---|
| Slutsky symmetry | $S^i=S^{i\prime}$ | integrability |
| homogeneity + Engel aggregation | $S^i\mathbf 1=0$ | adding up |
| concavity | $S^i$ negative semidefinite | integrability |
| gross substitutes (optional) | $S^i_{jk}\ge0$, $j\ne k$ | needed only for sign results |
| **homothetic demand** | $\mu^i_j=1$ | **modeling choice, §7** |

With $\mu=1$, substitute $\eta^i_{jk}=S^i_{jk}/b^i_j-b^i_k$:

$$
\begin{aligned}
d\log x_{ij}
&=\sum_k\eta^i_{jk}\,(\hat q_k+dt_{ik})+d\log E_i\\
&=\frac{(S^i\hat\pi_i)_j}{b^i_j}+r_i,
\qquad
r_i\equiv d\log E_i-\Pi_i,\quad \Pi_i\equiv\sum_k b^i_k(\hat q_k+dt_{ik}),
\end{aligned}
$$

where $\hat\pi_i\equiv(\hat q_k+dt_{ik})_k$ and $E_i$ is tradable expenditure at consumer prices. Border values $v_{ij}$ change with the border price $\hat q_j$, so

$$
dv_{ij}=v_{ij}(\hat q_j+d\log x_{ij})=v_{ij}(\hat q_j+r_i)+E_i(S^i\hat\pi_i)_j .
$$

Summing over origins and using $\mathbf 1'S^i=0$, $\bar t_i\equiv\sum_k b^i_k\,dt_{ik}$:

$$
\sum_j dv_{ij}=E_i\big(\Pi_i-\bar t_i+r_i\big)=E_i\big(d\log E_i-\bar t_i\big).
$$

### 1.3 Supply

$$
d\log\Upsilon_i=\epsilon_i\,\pi_i ,\qquad \epsilon_i\in[0,\infty].
$$

The benchmark is $\epsilon_i=\infty$.

### 1.4 Income

**Closure (modeling choice, §7).** The wage is pinned in own currency by a linear non-tradable sector, all tradable-sector rents accrue to domestic factors, tariff revenue is rebated, and $E_i=\alpha_T I_i$.

By the envelope theorem $d\,\text{rents}_i=Y_i\pi_i$ in own currency. At a balanced free-trade baseline $Y_i=E_i=\alpha_T I_i$ and $v_{ij}=\alpha_T I_i\,b^i_j$, so in $A$'s currency

$$
d\log E_i=\nu_i+\frac{Y_i\pi_i+\sum_j v_{ij}dt_{ij}}{I_i}=\nu_i+\alpha_T\,\pi_i+\alpha_T\,\bar t_i .
$$

No new free parameter enters.

### 1.5 Goods-market clearing

Setting supply equal to demand in value, $Y_i(\hat q_i+\epsilon_i\pi_i)=\sum_k dv_{ki}$. The $Y_i\hat q_i$ terms cancel:

$$
Y_i\,\epsilon_i\,\pi_i=\sum_k E_k\,(S^k\hat\pi_k)_i+\sum_k v_{ki}\,r_k .
$$

### 1.6 Trade balance

$$
\begin{aligned}
dTB_i
&=dY_i-\sum_j dv_{ij}\\
&=Y_i(\hat q_i+\epsilon_i\pi_i)-E_i\big(d\log E_i-\bar t_i\big)\\
&=E_i\big[\nu_i+\pi_i+\epsilon_i\pi_i-\nu_i-\alpha_T\pi_i-\alpha_T\bar t_i+\bar t_i\big]\\
&=E_i\big[(1+\epsilon_i-\alpha_T)\,\pi_i+(1-\alpha_T)\,\bar t_i\big].
\end{aligned}
$$

$$
\boxed{\,dTB_i=E_i\big[(1+\epsilon_i-\alpha_T)\,\pi_i+(1-\alpha_T)\,\bar t_i\big]\,}
$$

A country's trade balance depends on the rest of the world only through its own producer price and its own average tariff. Everything else is inside $\pi$.

### 1.7 J and G

Write $\mathcal T\equiv\sum_k E_k S^k$ (symmetric, $\mathcal T\mathbf 1=0$), $V=(v_{ij})$, $B=\operatorname{diag}(E)^{-1}V$, and $\Theta\equiv\sum_k E_k\,S^k dt_{k\cdot}$.

**Infinite supply elasticity** ($\pi\equiv0$):

$$
\widetilde J_\infty=\mathcal T+V'(I-B),\qquad
G_\infty\,d\boldsymbol\tau=\Theta-(1-\alpha_T)V'\bar t+(1-\alpha_T)\operatorname{diag}(E)\,\bar t .
$$

For tariffs imposed by $A$ alone, on the partner rows and columns, this is

$$
G_\infty=E_A\big[S^A-(1-\alpha_T)\,b_Ab_A'\big].
$$

**Finite supply elasticities.** Substituting $r=(I-B)\nu+(\alpha_T I-B)\pi-(1-\alpha_T)\bar t$ into market clearing gives $\mathcal A\pi=\widetilde J_\infty\,\nu+\Theta-(1-\alpha_T)V'\bar t$ with

$$
\mathcal A\equiv\operatorname{diag}(Y\epsilon)-\mathcal T-V'(\alpha_T I-B),\qquad
D_\epsilon\equiv\operatorname{diag}\big(E_i(1+\epsilon_i-\alpha_T)\big),
$$

$$
\widetilde J=D_\epsilon\,\mathcal A^{-1}\,\widetilde J_\infty,\qquad
G\,d\boldsymbol\tau=D_\epsilon\,\mathcal A^{-1}\big[\Theta-(1-\alpha_T)V'\bar t\big]+(1-\alpha_T)\operatorname{diag}(E)\,\bar t .
$$

**Supply elasticities enter both $J$ and $G$.** Note that $G$ is not simply $G_\infty$ rescaled: the $(1-\alpha_T)\operatorname{diag}(E)\bar t$ term sits outside $D_\epsilon\mathcal A^{-1}$. Rows and columns of $\widetilde J$ sum to zero.

### 1.8 A general consequence

**Proposition [proved].** Let only $A$ impose tariffs. For any trade shares, any $S^i$ satisfying §1.2 and any $\epsilon$, in equilibrium

$$
\pi_i=0\quad(i\neq A),\qquad
\pi_A=-\frac{(1-\alpha_T)\,\bar t_A}{1+\epsilon_A-\alpha_T}.
$$

*Proof.* For $i\neq A$, $\bar t_i=0$, so $dTB_i=0$ in the boxed formula forces $\pi_i=0$, since $1+\epsilon_i-\alpha_T>0$. Walras' law then gives $dTB_A=0$, which pins $\pi_A$. $\square$

**Corollaries [proved].**
- (a) Partners' supply elasticities never affect the equilibrium response to $A$'s tariffs.
- (b) If $b_A'\,t=0$ (trade-weighted zero sum), then $\pi\equiv0$ and the response equals the $\epsilon=\infty$ response, for any $\epsilon$, shares and $S^i$.
- (c) At fixed exchange rates, for $i\neq A$, $F_i=E_i(1+\epsilon_i-\alpha_T)\,\pi_i|_{\nu=0}$: a partner's trade balance improves exactly when its producer price rises.

---

## 2. Two countries

Take a symmetric baseline, import share of tradable spending $b=1-\alpha_D$, home–foreign substitution $\sigma=\eta$, common $\epsilon$. Symbolic solution [proved]:

$$
-J=mD_2\,K_2,\qquad
F=-m\,\rho_1^*(\epsilon)\,K_2,\qquad
K_2=\frac{1+\epsilon-\alpha_T}{1+\epsilon+\alpha_T(1-2\alpha_D)+4\alpha_D(1-\alpha_D)(\eta-1)},
$$

$$
\rho_1^*(\epsilon)=\rho_1^*+\frac{(1-\alpha_D)(1-\alpha_T)\,\big[2\alpha_D(\eta-1)+\alpha_T\big]}{1+\epsilon-\alpha_T},
\qquad
\frac{d\log e_{AB}}{d\tau}=\frac{F}{-J}=-\frac{\rho_1^*(\epsilon)}{D_2}.
$$

The two limits:
- $\epsilon\to\infty$: $K_2\to1$ and $\rho_1^*(\epsilon)\to\rho_1^*$, recovering $-J=mD_2$ and $F=-m\rho_1^*$.
- $\epsilon=0$: $\rho_1^*(0)=\rho_1^*+(1-\alpha_D)\big[2\alpha_D(\eta-1)+\alpha_T\big]$.

What changes:
- **$K_2$ cancels.** $D_2$ remains the adjustment coefficient; finite supply acts only on the disturbance.
- **Marshall–Lerner is unchanged for $\eta\ge1$.** $\operatorname{sign}(-J)=\operatorname{sign}(D_2)\cdot\operatorname{sign}(K_2\text{ denominator})$, and for $\eta\ge1$ that denominator is at least $1-\alpha_T\ge0$. The condition stays $D_2=\varepsilon_X+\varepsilon_M-1>0$, with $\varepsilon_X=\varepsilon_M=1+\alpha_D(\eta-1)$.
- **Larger appreciation.** For $\eta\ge1$, $\rho_1^*(\epsilon)>\rho_1^*$ and decreases in $\epsilon$. The tariff also lowers $B$'s producer price, a terms-of-trade gain for $A$.
- **Relation to Bickerdike–Robinson–Metzler.** Classically, finite supply elasticities weaken Marshall–Lerner. Here that appears only for $\eta<1$, where $D_2$ and the $K_2$ denominator can both turn negative; the second also flips the sign of the goods-market block. Not analyzed further (§7).

In §1.7 notation: $\mathrm{TB}_{A\nu}=-J$ and $\mathrm{TB}_{A\tau}=-F$, so the generic bilateral objects of Section 2.1 of the paper carry over unchanged.

---

## 3. Symmetric $N$, common $\epsilon$

**3.1 The decomposition survives [proved].** A common $\epsilon$ preserves full exchangeability, so $-J$ and $G$ keep the $aI+b\mathbf{11}'$ form.

**3.2 $j_D/j_S=N$ for every $\epsilon$ [proved].** If all $N$ countries are exchangeable, $\widetilde J=\alpha I+\beta\mathbf{11}'$. Homogeneity, $\widetilde J\mathbf 1=0$, gives $\beta=-\alpha/N$, so $\widetilde J=\alpha(I-\mathbf{11}'/N)$. Deleting row and column $A$:

$$
-J=-\alpha\big(I_{N-1}-\tfrac1N\mathbf{11}'\big),\qquad
j_S=-\alpha\Big(1-\tfrac{N-1}{N}\Big)=-\tfrac{\alpha}{N},\qquad
j_D=-\alpha,\qquad
\frac{j_D}{j_S}=N .
$$

Nothing in this uses nested CES or linear production. It does use exchangeability of $A$ with its partners, not just among partners. With $\epsilon_A=0.2$ and partners at $1.0$ ($N=5$), $\mathbf 1$ is still an eigenvector but $j_D/j_S=7.11$; with $\epsilon_A=\infty$ and partners at $0.5$ it is $2.98$.

**3.3 $\lambda_D$ is exactly unchanged [proved].** Under exchangeable shares a zero-sum $\tilde t$ has $b_A'\tilde t=0$. By Corollary 1.8(b), $\pi\equiv0$ and the response equals the benchmark response:

$$
\lambda_D=-\frac{(N-1)\rho}{N\,D_N}\qquad\text{for every }\epsilon .
$$

**3.4 Only $\lambda_S$ moves [numerical].**

$$
\lambda_S=-\frac{(N-1)\,\rho_1^*(\epsilon,N)}{D_N},
$$

$$
\rho_1^*(\epsilon,N)=\rho_1^*+\frac{(1-\alpha_D)(1-\alpha_T)}{1+\epsilon-\alpha_T}
\Big[\rho+a-(1-\alpha_T)-\frac{\rho-a-1}{N-1}\Big],\qquad a\equiv\alpha_D(\eta-1).
$$

At $N=2$ this matches §2 symbolically. For $N=2,\dots,7$ it matches the computed $\lambda_S$ to $\le 7\times10^{-14}$ on four parameter sets.

**3.5 Common scaling [numerical].** With

$$
X_N^0=(1-\alpha_T)+(1-\alpha_D)\Big[\rho+a+\alpha_T-1+\frac{2a+\alpha_T}{N-1}-\frac{\rho-a-1}{(N-1)^2}\Big],
\qquad
K_N=\frac{1+\epsilon-\alpha_T}{\epsilon+X_N^0},
$$

$$
g_S=-K_N\frac{m\,\rho_1^*(\epsilon,N)}{N-1},\qquad
g_D=-K_N\frac{m\,\rho}{N-1},\qquad
j_S=K_N\frac{m\,D_N}{(N-1)^2},\qquad
j_D=N\,j_S .
$$

**3.6 $g_D/g_S$ now depends on $N$.** $g_D/g_S=\rho/\rho_1^*(\epsilon,N)$. The $N$-dependence enters through the average-protection disturbance, not through dilution of trade diversion. The paper's statement that $g_D/g_S$ is independent of $N$ is a property of the $\epsilon=\infty$ benchmark.

**3.7 MML iff $D_N>0$, for $\eta\ge1$ [proved, given 3.5].** $j_D=Nj_S$, so MML holds iff $j_S>0$, iff $D_N\cdot K_N>0$. For $\eta\ge1$ and $N\ge3$, put $x=1/(N-1)\in(0,\tfrac12]$. Dropping the nonnegative $\rho$ and $a$ terms,

$$
X_N^0\;\ge\;\alpha_D(1-\alpha_T)+(1-\alpha_D)\,\alpha_T\,x+(1-\alpha_D)\,x^2\;>\;0,
$$

since every term is nonnegative and the last is strictly positive for $\alpha_D<1$. So $K_N>0$. A scan of 400 random draws ($\eta\ge1$, common or heterogeneous $\epsilon\in[0,5]$) found no MML failures.

**3.8 NEER still appreciates [proved, given 3.4].** For a unilateral tariff, $d\nu_A^E/d\tau=-\rho_1^*(\epsilon,N)/D_N$. At $\epsilon=0$,

$$
\rho_1^*(0,N)=\alpha_D\eta+(1-\alpha_D)\Big[\rho\tfrac{N-2}{N-1}+a\tfrac{N}{N-1}+\tfrac{1}{N-1}\Big]>0 .
$$

$\rho_1^*(\epsilon,N)$ is affine in $1/(1+\epsilon-\alpha_T)$ between two positive endpoints, so it is positive for all $\epsilon$. For $N\ge3$ it can be above or below $\rho_1^*$: the bracket in 3.4 can be negative when $\rho$ and $\alpha_T$ are small.

**3.9 Bystander reversal [proved, given 3.4].** Reversal iff $\lambda_S>\lambda_D$ iff $\rho>N\rho_1^*(\epsilon,N)$, but $\rho$ now appears on both sides. With $c\equiv\frac{(1-\alpha_D)(1-\alpha_T)}{1+\epsilon-\alpha_T}$:

$$
\rho\Big[1-Nc\,\tfrac{N-2}{N-1}\Big]\;>\;N\rho_1^*+Nc\Big[a+\alpha_T-1+\tfrac{a+1}{N-1}\Big].
$$

If the bracket on the left is $\le0$, **the reversal is impossible for every $\rho$.**

Thresholds at $\alpha_D=0.7$, $\alpha_T=0.6$, $\eta=1.9$. These match numerical root-finding of $\nu_C=0$ to four decimals, including the no-reversal cells (scanned to $\rho=120$).

| $N$ | $\epsilon=\infty$ | $\epsilon=5$ | $\epsilon=1$ | $\epsilon=0.3$ | $\epsilon=0$ |
|---|---|---|---|---|---|
| 3 | 4.35 | 4.57 | 5.30 | 6.58 | 9.62 |
| 4 | 5.80 | 6.24 | 7.86 | 11.66 | 33.64 |
| 5 | 7.25 | 7.99 | 11.09 | 21.83 | none |
| 6 | 8.70 | 9.82 | 15.27 | 52.34 | none |

---

## 4. Heterogeneous $N$

**4.1 General objects.** §1.7 applies as written, with arbitrary $V$, $S^i$ and $\epsilon$.

**4.2 What supply heterogeneity does [proved, §1.8].**
- Only $\epsilon_A$ enters the equilibrium response to $A$'s tariffs, through $\pi_A\propto\bar t_A/(1+\epsilon_A-\alpha_T)$.
- Heterogeneity *among partners* changes $J$ and $G$ off equilibrium but cancels in $(-J)^{-1}G$. Checked on fully heterogeneous baselines: $\nu$ identical to $10^{-16}$ as partners' $\epsilon$ range over $[0,8]$.
- **Trade-weighted relative treatment is fully insulated from supply**, with or without heterogeneous substitution.
- Therefore **demand-side and supply-side heterogeneity do not interact in the relative-treatment channel.** Supply enters only through $\epsilon_A$ and trade-weighted average protection.

**4.3 Signs of trade diversion.**
- Finite $\epsilon$: $F_i\propto\pi_i|_{\nu=0}$ (Corollary 1.8(c)). A partner gains at unchanged exchange rates iff its producer price rises.
- $\epsilon=\infty$: $F_i=E_A\big[(S^At)_i-(1-\alpha_T)\,b_{Ai}\,\bar t_A\big]$. Substitution toward $i$ must outweigh $i$'s share of the absorption loss.

**4.4 MML.**
- $\epsilon=\infty$. For $l\neq i$,
  $$
  \widetilde J_{il}=\underbrace{\sum_k E_k S^k_{il}}_{\ge0\text{ under gross substitutes}}+\underbrace{\Big(v_{li}-\sum_k v_{ki}\,b_{kl}\Big)}_{\text{income term, sign ambiguous}} .
  $$
  Gross substitutability (Assumption 1 of the paper) is therefore a joint restriction: substitution must dominate the income term in every off-diagonal entry.
- **Finite heterogeneous $\epsilon$: no clean sufficient condition found.** $\mathcal A^{-1}$ mixes the channels.

---

## 5. Caution for §4.3 of the paper

§4.3 reads $\lambda_D/\lambda_S=(g_D/g_S)(j_S/j_D)=(\rho/\rho_1^*)(1/N)$ and attributes $N$ to adjustment. With finite supply the split is not invariant. At $N=5$, $\epsilon_A=0.8$, varying only partners' $\epsilon$:

| partners' $\epsilon$ | $\lambda_S$ | $\lambda_D$ | $\lambda_D/\lambda_S$ | $g_D/g_S$ | $j_D/j_S$ |
|---|---|---|---|---|---|
| 0.8 | $-0.59692$ | $-0.16916$ | 0.28339 | 1.417 | 5.00 |
| 0.05 | $-0.59692$ | $-0.16916$ | 0.28339 | 0.942 | 3.32 |
| 6.0 | $-0.59692$ | $-0.16916$ | 0.28339 | 2.031 | 7.17 |
| $\infty$ | $-0.59692$ | $-0.16916$ | 0.28339 | 2.280 | 8.05 |

The robust statement is

$$
\frac{\lambda_D}{\lambda_S}=\frac{\rho}{N\,\rho_1^*(\epsilon_A,N)} .
$$

The attribution to adjustment is still sound *within* the relative-treatment mode, where producer prices are fixed in equilibrium anyway (§3.3). What is fragile is the $j_D/j_S$ comparison across modes: it books the scale mode's off-equilibrium producer-price response, and partners' elasticities, which cancel in equilibrium, change that booking.

---

## 6. Relation to the current Appendix E

**Equivalence [numerical].** At $\epsilon=\infty$ the local representation reproduces Appendix E's $\widetilde J$ and $G$ to $\le7\times10^{-15}$ on random heterogeneous baselines ($N=3$–$6$). The mapping from Appendix E's primitives, with foreign shares $\beta_{ij}$ and foreign-origin matrix $\mathcal S_i$:

$$
S^i_{ik}=\eta\,\alpha_D(1-\alpha_D)\,\beta_{ik},\qquad
S^i_{jk}=(1-\alpha_D)\,(\mathcal S_i)_{jk}-\eta\,\alpha_D(1-\alpha_D)\,\beta_{ij}\beta_{ik}\quad(j,k\neq i),
$$

with diagonals set by zero row sums.

**$\rho_1^*$ is not a primitive here.** Substituting the mapping into $G_\infty$:

$$
E_A\big[S^A-(1-\alpha_T)b_Ab_A'\big]
=m\,y_A\big[\mathcal S_A-\underbrace{\big(\alpha_D\eta+(1-\alpha_D)(1-\alpha_T)\big)}_{\rho_1^*}\beta_A\beta_A'\big],
$$

which is Appendix E's $G$. The home–foreign block of $S^A$ supplies $\alpha_D\eta$, and non-tradable absorption supplies $(1-\alpha_D)(1-\alpha_T)$.

**What replacing Appendix E would buy.**
- One all-origin Slutsky matrix per market instead of an outer $\eta$ nest plus a foreign-origin matrix.
- The Slutsky encoding stays; it is the minimal encoding of admissible bilateral elasticities.
- No graph, Laplacian or spectral language is needed for any economic result above. Gross substitutability is simply "off-diagonal entries of $S$ are nonnegative".
- It extends directly to finite supply.

**What it would cost.** The $\eta$/$\rho$ distinction stops being primitive and becomes a two-level separability restriction on $S^i$. The main text's nest can keep imposing it.

---

## 7. Modeling choices for review

1. **Homothetic demand.** The boxed trade-balance formula uses $\mu^i_j=1$. Non-unit income elasticities leave $\sum_j v_{ij}\mu^i_j r_i$ un-collapsed and break it.
2. **Income closure.** Fixed wage via linear non-tradables, rents to domestic factors, fixed $\alpha_T$. **The partner-$\pi=0$ proposition, and everything built on it, rests on this closure.** Rents paid abroad, or a non-tradable sector with its own upward-sloping supply, would change §1.6.
3. **Reference price for the supply elasticity.** Own-currency producer price at fixed factor cost. An export-supply elasticity net of domestic absorption would change the $1+\epsilon-\alpha_T$ term.
4. **The $\eta<1$ region**, where $D_N$ and the supply-block denominator can change sign together. Goods-market stability there is not analyzed.
5. **Whether to say anything about MML with heterogeneous finite $\epsilon$** (§4.4), where nothing clean emerged.
6. **The §4.3 attribution** (§5): whether to qualify the current prose now, or only if finite supply enters the paper.

---

## 8. Verification record

All checks passed. Parameters, unless stated: $\alpha_D=0.7$, $\alpha_T=0.6$, $\eta=1.9$, $\rho=2.4$.

| check | method | result |
|---|---|---|
| local system at $\epsilon=\infty$ reproduces paper's $\widetilde J$, $F$, $\nu$ ($N=2$–$6$) | numeric vs closed forms | $\le2\times10^{-16}$ |
| $N=2$ at $\epsilon=\infty$: $-J=mD_2$, $F=-m\rho_1^*$ | numeric | exact |
| §2 formulas for $-J$, $F$, slope ($\epsilon\in[0,10^6]$) | sympy + numeric | exact |
| §1.7 finite-$\epsilon$ closed forms for $\widetilde J$ and $G$ ($N=3$–$5$, heterogeneous) | closed form vs numeric | $\le4\times10^{-15}$ |
| $j_D/j_S=N$ for all $\epsilon$ ($N=3$–$6$) | numeric | exact |
| $\lambda_D$ invariant to $\epsilon$ ($N=3$–$6$) | numeric | $\le2\times10^{-16}$ |
| §3.4 $\rho_1^*(\epsilon,N)$ (4 parameter sets, $N=2$–$7$) | numeric | $\le7\times10^{-14}$ |
| §3.5 common scaling $K_N$ (4 parameter sets, $N=3$–$7$) | numeric | $\le2\times10^{-15}$ |
| §3.9 thresholds | closed form vs root-finding | 4 decimals |
| §1.8 zero-sum insulation (heterogeneous shares, $S$, $\epsilon$) | numeric | $\le4\times10^{-16}$ |
| §1.8 partners' $\epsilon$ irrelevant (heterogeneous baselines) | numeric | $\le5\times10^{-16}$ |
| §6 equivalence with Appendix E ($N=3$–$6$, heterogeneous) | numeric | $\le7\times10^{-15}$ |
| $\widetilde J$ row and column sums, finite heterogeneous $\epsilon$ | numeric | $\le4\times10^{-15}$ |
| MML scan, 400 random draws with $\eta\ge1$ | numeric | 0 failures |
| **independent nonlinear check**: nested-CES demand, supply $\Upsilon_i=Z_iP_i^{\epsilon_i}$, rents to domestic factors, solved from scratch and finite-differenced; unilateral, uniform and zero-sum tariffs; common, heterogeneous and zero $\epsilon$ | `scipy.optimize.fsolve`, central differences | $\nu$, $\pi$, partner $\pi=0$ and $\pi_A$ formula all to $\sim10^{-10}$ |

The nonlinear check is the load-bearing one. The boxed trade-balance formula is also used inside the linear numerical code, so only the nonlinear model tests it independently.
