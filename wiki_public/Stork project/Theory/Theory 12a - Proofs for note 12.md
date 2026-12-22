---
type: theory
subject: Stork project theory
---
# Theory 12a - Proofs for note 12

Project: [[White stork GPS project]] · Main note: [[Theory 12 - Social interaction and proximity]]

**12a · Proofs for note 12 (interaction measures, leadership lag, synchrony)**

Uses 1a Section 5 (GPS noise, Rayleigh distribution), 3a Section 9 (cross-correlation), 5a Section 5.2 (direction autocorrelation of a CRW), 6a Section 6 (permutation p-values). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **The measures (note 12 Section 3)**, for birds a and b with simultaneous positions $\mathbf p_a(t)$, $\mathbf p_b(t)$ and distance $D_{ab}(t) = \lVert\mathbf p_a(t) - \mathbf p_b(t)\rVert$:
  - Proximity: $\text{Prox}_{ab}(\delta) = \frac1n\sum_t\mathbb 1\big(D_{ab}(t) < \delta\big)$ ($\mathbb 1(\cdot)$ = 1 if true, else 0).
  - Coefficient of sociality: $C_s = \frac{D_E - D_O}{D_E + D_O}$, with $D_O$ = mean observed distance, $D_E$ = mean distance over all pairs of times $(t, t')$.
  - Dynamic interaction: $\text{DI}_\theta(t) = \cos(\beta_a(t) - \beta_b(t))$, $\text{DI}_d(t) = 1 - \frac{\lvert d_a(t) - d_b(t)\rvert}{d_a(t) + d_b(t)}$, $\text{DI} = \frac1n\sum_t\text{DI}_\theta(t)\,\text{DI}_d(t)$ ($\beta$ = bearings, $d$ = step lengths).
  - Synchrony: $S_{ab} = \frac{P(z_a = T,\ z_b = T)}{P(z_a = T)\,P(z_b = T)}$ (T = travelling).
- **Cauchy–Schwarz:** $\lvert\mathbf a\cdot\mathbf b\rvert \le \lVert\mathbf a\rVert\,\lVert\mathbf b\rVert$, with equality iff $\mathbf a$ and $\mathbf b$ are parallel. For unit vectors: $\mathbf a\cdot\mathbf b = \cos(\text{angle}) \le 1$, equal to 1 iff they point the same way.
- **Independence:** $P(A\cap B) = P(A)\,P(B)$; and $\mathbb E[XY] = \mathbb E[X]\,\mathbb E[Y]$ for independent $X, Y$.
- **Rayleigh distribution** (1a Section 5.3): $P(d > a) = e^{-a^2/(2s^2)}$.

---

## 1. Ranges of the measures

**Prox ∈ [0, 1].** Each indicator is 0 or 1, so their sum is between 0 and $n$; dividing by $n$ gives a value in $[0, 1]$. ∎

**$C_s$ ∈ [−1, 1].**

1. Distances are non-negative: $D_E \ge 0$, $D_O \ge 0$ (and $D_E + D_O > 0$).
2. Numerator bounds: $D_E - D_O \le D_E + D_O$ (since $D_O \ge 0$) and $D_E - D_O \ge -(D_E + D_O)$ (since $D_E \ge 0$).
3. Divide by $D_E + D_O > 0$: $-1 \le C_s \le 1$. ∎

$C_s = 0$ iff $D_O = D_E$ (as close as random pairs of times); $C_s \to 1$ as $D_O \to 0$ (always together); negative means avoidance. *Example:* $D_O = 50$ m, $D_E = 2000$ m: $C_s = \frac{1950}{2050} = 0.951$.

**DI ∈ [−1, 1].**

1. $\text{DI}_\theta$ is a cosine, so $-1 \le \text{DI}_\theta \le 1$.
2. For non-negative $d_a, d_b$: $\lvert d_a - d_b\rvert \le \max(d_a, d_b) \le d_a + d_b$, so $0 \le \frac{\lvert d_a - d_b\rvert}{d_a + d_b} \le 1$, and therefore $0 \le \text{DI}_d \le 1$ ($= 1$ iff $d_a = d_b$).
3. A number in $[-1, 1]$ times a number in $[0, 1]$ is in $[-1, 1]$; so is a mean of such numbers. ∎

*Example:* bearings 30° apart, steps 100 m and 80 m: $\text{DI}_\theta = \cos30° = 0.866$, $\text{DI}_d = 1 - \frac{20}{180} = 0.889$, product 0.770.

---

## 2. Why the contact distance must exceed ~20 m

**Claim.** Two birds at the **same** true spot appear up to about $3.03\,\sigma_{\text{fix}}\sqrt2$ apart in 99 % of fixes. **Proof.**

1. Each fix has error $\boldsymbol\varepsilon \sim \mathcal N(\mathbf 0, \sigma_{\text{fix}}^2I_2)$ (1a Section 0). The measured distance is $D = \lVert\boldsymbol\varepsilon_a - \boldsymbol\varepsilon_b\rVert$, the length of a difference of two independent errors.
2. Exactly as in 1a Section 5.4 (Steps 1–6), $D$ is Rayleigh with scale $\sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2$, so $P(D > a) = e^{-a^2/(2\sigma_{\text{step}}^2)}$.
3. The 99th percentile $q$ solves $P(D > q) = 0.01$: $e^{-q^2/(2\sigma_{\text{step}}^2)} = 0.01$ ⇒ $-\frac{q^2}{2\sigma_{\text{step}}^2} = \ln0.01 = -\ln100$ ⇒ $q^2 = 2\sigma_{\text{step}}^2\ln100$ ⇒ $q = \sigma_{\text{step}}\sqrt{2\ln100} = 3.035\,\sigma_{\text{step}}$. ∎

**Numbers:**

| $\sigma_{\text{fix}}$ (per axis) | $\sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2$ | 95th percentile ($2.448\,\sigma_{\text{step}}$) | 99th percentile ($3.035\,\sigma_{\text{step}}$) |
|---|---|---|---|
| 2 m | 2.83 m | 6.9 m | 8.6 m |
| 5 m | 7.07 m | 17.3 m | 21.5 m |

So with $\sigma_{\text{fix}}$ up to 5 m, distances below ~20 m can't separate "together" from "a few metres apart".

---

## 3. Cross-correlation finds the leader's lag

**Set-up.** $\hat{\mathbf v}_a(t)$ = unit heading vector of bird a at step $t$. Bird b copies a with lag $\tau_0$ steps: $\hat{\mathbf v}_b(t) = \hat{\mathbf v}_a(t - \tau_0)$. The directional cross-correlation (3a Section 9) is the time average

$$C_{ab}(\tau) = \big\langle\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_b(t + \tau)\big\rangle_t = \big\langle\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_a(t + \tau - \tau_0)\big\rangle_t$$

(substituting $\hat{\mathbf v}_b(t + \tau) = \hat{\mathbf v}_a(t + \tau - \tau_0)$).

**Noise-free case.**

1. Each dot product of unit vectors is $\le 1$ (Cauchy–Schwarz), so the average $C_{ab}(\tau) \le 1$ for every $\tau$.
2. At $\tau = \tau_0$: $\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_a(t) = 1$ for every $t$, so $C_{ab}(\tau_0) = 1$, the maximum. ∎

**Unique peak for a CRW leader.**

1. If a's headings follow a CRW (8a Section 5), then for lag $k$: $\mathbb E[\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_a(t + k)] = \mathbb E[\cos(\beta_a(t + k) - \beta_a(t))] = c^{\lvert k\rvert}$ with $0 \le c < 1$ (5a Section 5.2, Steps 1–4).
2. With $k = \tau - \tau_0$: $\mathbb E\,C_{ab}(\tau) = c^{\lvert\tau - \tau_0\rvert}$, which is 1 at $\tau = \tau_0$ and strictly decreasing in $\lvert\tau - \tau_0\rvert$ (each extra step multiplies by $c < 1$).
3. If b copies a's heading with independent, zero-mean, symmetric errors $\eta$, each dot product gains a factor $\cos\eta$; by independence the expectation becomes $c_\eta\,c^{\lvert\tau - \tau_0\rvert}$ with $c_\eta = \mathbb E[\cos\eta]$: every value is scaled by the same factor, so the peak stays at $\tau_0$. ∎

**Check** (simulation, 200,000 steps): leader CRW with κ = 1.07 ($c = 0.47$), follower lag 3 steps with von Mises(κ = 2) copying noise ($c_\eta = 0.698$). Measured $C_{ab}(\tau)$ for $\tau = 0..6$: 0.071, 0.153, 0.329, **0.698**, 0.329, 0.155, 0.073. Peak at $\tau = 3$ with value $c_\eta$, and each step away multiplies by ≈ 0.47 ($0.329/0.698 = 0.47$) ✓. **Sign:** a peak at $\tau_0 > 0$ means b points where a pointed $\tau_0$ steps earlier ⇒ **a leads**. **Resolution:** $\tau$ is a whole number of sampling intervals, so 5-min data can't resolve leads of seconds.

---

## 4. Synchrony ratio is 1 under independence

**Claim.** If the two birds' states are independent, $S_{ab} = 1$. **Proof.** Independence: $P(z_a = T, z_b = T) = P(z_a = T)\,P(z_b = T)$. So numerator = denominator and $S_{ab} = 1$. ∎ *Example:* each bird travels 10 % of the time; if they travel together 3 % of the time, $S = \frac{0.03}{0.1\times0.1} = 3$: three times more joint travel than chance. $S > 1$ indicates more joint travel than chance, but two birds can both travel more at midday without interacting: shared drivers (daily cycle, weather) also give $S > 1$. Hence the null in Section 5.

---

## 5. Time-shift null keeps each bird and breaks the timing

**Claim.** Comparing the observed statistic with values from b's track shifted by whole days gives a valid permutation test of "no interaction". **Argument.**

1. Shifting b by $k$ whole days leaves each bird's own sequence unchanged: same places, same daily rhythm (whole days keep the time of day), same bout structure.
2. It changes only which moments of a are paired with which moments of b: it destroys the **simultaneity**.
3. If the birds don't interact, simultaneity carries no information, so the observed statistic is (approximately) exchangeable with the shifted ones.
4. Then the permutation p-value of 6a Section 6 applies: $p = \frac{1 + \#\{\text{shifts with statistic} \ge \text{observed}\}}{n_{\text{shifts}} + 1}$. ∎

**Caveat:** during migration, locations change from day to day, so shifted pairs are far apart for reasons unrelated to interaction (the null is then too easy to beat). Use short shifts or analyse migration separately.

---

## Exercises

1. Compute the 90th percentile of the pair-distance noise for $\sigma_{\text{fix}} = 3$ m.
2. Simulate a CRW leader and a lagged noisy follower; check the peak of $C_{ab}(\tau)$ (note 12's Try-it) and its decay $\approx c^{\lvert\tau-\tau_0\rvert}$.
