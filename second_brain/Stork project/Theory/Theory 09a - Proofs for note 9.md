---
type: theory
subject: Stork project theory
---
# Theory 09a - Proofs for note 9

Project: [[White stork GPS project]] · Main note: [[Theory 09 - Evaluation and uncertainty]]

**9a · Proofs for note 9 (F1, chance levels, confidence intervals, pseudo-replication)**

Uses 1a Section 0 (probability review), 6a Section 6 (permutation p-values). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **Per-class scores.** For class $c$: TP = items of class $c$ labelled $c$; FP = items of other classes labelled $c$; FN = items of class $c$ labelled something else.
  - precision $P_c = \frac{\text{TP}}{\text{TP} + \text{FP}}$ = of the items labelled $c$, the fraction that really are $c$;
  - recall $R_c = \frac{\text{TP}}{\text{TP} + \text{FN}}$ = of the items that really are $c$, the fraction found;
  - $F1_c = \frac{2P_cR_c}{P_c + R_c}$; macro-F1 = the plain average of $F1_c$ over classes.
- **Means of two positive numbers:** harmonic $\frac{2}{1/a + 1/b} = \frac{2ab}{a+b}$ ≤ arithmetic $\frac{a+b}{2}$. *Why:* $\frac{a+b}{2} - \frac{2ab}{a+b} = \frac{(a+b)^2 - 4ab}{2(a+b)} = \frac{(a-b)^2}{2(a+b)} \ge 0$.
- **Variance of a sum:** $\operatorname{Var}\big(\sum_iX_i\big) = \sum_i\sum_j\operatorname{Cov}(X_i, X_j)$ (expand the square of $\sum(X_i - \mu_i)$); $\operatorname{Var}(aX) = a^2\operatorname{Var}(X)$.
- **Correlation:** $\operatorname{Cov}(X, Y) = \rho_{XY}\sqrt{\operatorname{Var}X\operatorname{Var}Y}$ with $\lvert\rho_{XY}\rvert \le 1$ (Cauchy–Schwarz), so $\operatorname{Cov}(X, Y) \le \sqrt{\operatorname{Var}X\operatorname{Var}Y}$.
- **Student t:** for $n$ independent normal values with sample mean $\bar x$ and sample SD $s$, $\frac{\bar x - \mu}{s/\sqrt n}$ has a $t$ distribution with $n - 1$ degrees of freedom; by the central limit theorem this holds approximately for means of non-normal data with moderate $n$.
- **Independence:** $P(A\cap B) = P(A)P(B)$.

---

## 1. F1 is a harmonic mean, so it punishes the weaker of P and R

**Claim.** $F1$ is the harmonic mean of $P$ and $R$, so $F1 \le \frac{P+R}{2}$ and $F1 \le 2\min(P, R)$. **Proof.**

1. Harmonic mean: $\Big(\frac{\frac1P + \frac1R}{2}\Big)^{-1} = \frac{2}{\frac{R + P}{PR}} = \frac{2PR}{P + R} = F1$.
2. Harmonic ≤ arithmetic (Section 0): $F1 \le \frac{P+R}{2}$.
3. Since $P + R \ge \max(P, R)$, making the denominator smaller makes the fraction larger: $\frac{2PR}{P + R} \le \frac{2PR}{\max(P, R)} = 2\min(P, R)$ (because $PR = \max\cdot\min$). ∎

**Check:** $P = 0.9$, $R = 0.1$: arithmetic mean 0.5, but $F1 = \frac{2(0.09)}{1.0} = 0.18 \le 2(0.1) = 0.2$. So if recall → 0, F1 → 0 regardless of precision.

---

## 2. Chance levels: why accuracy misleads

**Random guessing.** The classifier labels each item $c$ with probability $q_c$, ignoring the item; the true class shares are $p_c$.

1. $P(\text{true } c \text{ and labelled } c) = p_cq_c$ (independence).
2. Precision: $P_c = \frac{P(\text{true } c\text{ and labelled } c)}{P(\text{labelled } c)} = \frac{p_cq_c}{q_c} = p_c$.
3. Recall: $R_c = \frac{P(\text{true } c\text{ and labelled } c)}{P(\text{true } c)} = \frac{p_cq_c}{p_c} = q_c$.
4. So $F1_c = \frac{2p_cq_c}{p_c + q_c}$. With balanced classes and uniform guessing ($p_c = q_c = \frac13$): $F1_c = \frac{2/9}{2/3} = \frac13$, macro-F1 $= \frac13$. ∎

**This project's shares** (0.56 / 0.34 / 0.10) with uniform guessing ($q_c = \frac13$): $F1_R = \frac{2(0.56)(0.333)}{0.893} = 0.418$, $F1_F = \frac{2(0.34)(0.333)}{0.673} = 0.337$, $F1_T = \frac{2(0.10)(0.333)}{0.433} = 0.154$; macro-F1 $= \frac{0.418 + 0.337 + 0.154}{3} = 0.303$ ≈ **0.30**.

**Majority-class predictor.** Always predict resting:

1. Accuracy = share of resting = 0.56.
2. Resting: $P_R = 0.56$ (everything is labelled R, 56 % correctly), $R_R = 1$: $F1_R = \frac{2(0.56)(1)}{1.56} = 0.718$.
3. Foraging and travelling: never predicted, so recall 0 and $F1 = 0$.
4. Macro-F1 $= \frac{0.718 + 0 + 0}{3} = 0.239$ ≈ **0.24**: **below** the chance level 0.30, exposing a useless classifier that accuracy (0.56) would hide. ∎

---

## 3. Confidence interval across agents

**Recipe.** One score per agent ($n = 20$ agents, independent seeds), mean $\bar x$, sample SD $s$. The 95 % interval is

$$\bar x \pm t_{0.975,\,19}\cdot\frac{s}{\sqrt{20}},\qquad t_{0.975,\,19} = 2.093.$$

*Why:* $\frac{\bar x - \mu}{s/\sqrt n} \sim t_{19}$ (Section 0), so with probability 0.95 it lies in $[-2.093, 2.093]$; rearranging $-2.093 \le \frac{\bar x - \mu}{s/\sqrt n} \le 2.093$ for $\mu$ gives the interval. **Example:** $\bar x = 0.90$, $s = 0.03$: half-width $2.093\times0.03/\sqrt{20} = 2.093\times0.03/4.472 = 0.014$, so $0.90 \pm 0.014$. Phases are averaged **within** an agent first, because they share the same track (not independent).

**Averaging phases doesn't hurt.** $M$ phase scores $X_1, \dots, X_M$ of one agent, each with variance at most $v$.

1. $\operatorname{Var}\Big(\frac1M\sum_iX_i\Big) = \frac{1}{M^2}\sum_i\sum_j\operatorname{Cov}(X_i, X_j)$ (Section 0).
2. Each $\operatorname{Cov}(X_i, X_j) \le \sqrt{\operatorname{Var}X_i\operatorname{Var}X_j} \le \sqrt{v\cdot v} = v$.
3. There are $M^2$ terms: $\operatorname{Var}(\text{mean}) \le \frac{1}{M^2}\cdot M^2v = v$. ∎

Equality only if the phases are perfectly correlated; otherwise averaging reduces the variance.

---

## 4. Pseudo-replication: autocorrelation inflates the variance of a mean

**Set-up.** A stationary series $x_1, \dots, x_n$ with variance $\sigma^2$ and autocorrelation $\rho_k = \operatorname{Corr}(x_i, x_{i+k})$, so $\operatorname{Cov}(x_i, x_j) = \sigma^2\rho_{\lvert i-j\rvert}$. **Claim.** $\operatorname{Var}(\bar x) = \frac{\sigma^2}{n}\Big[1 + 2\sum_{k=1}^{n-1}\big(1 - \frac kn\big)\rho_k\Big]$. **Proof.**

1. $\operatorname{Var}(\bar x) = \operatorname{Var}\big(\frac1n\sum_ix_i\big) = \frac{1}{n^2}\sum_i\sum_j\operatorname{Cov}(x_i, x_j) = \frac{\sigma^2}{n^2}\sum_i\sum_j\rho_{\lvert i-j\rvert}$.
2. Group the $n^2$ pairs $(i, j)$ by lag $k = \lvert i - j\rvert$:
   - $k = 0$: the $n$ pairs with $i = j$, each $\rho_0 = 1$: contributes $n$.
   - $k \ge 1$: $n - k$ pairs with $j = i + k$ and $n - k$ with $i = j + k$: contributes $2(n - k)\rho_k$.
3. So $\sum_i\sum_j\rho_{\lvert i-j\rvert} = n + 2\sum_{k=1}^{n-1}(n - k)\rho_k$.
4. Multiply by $\frac{\sigma^2}{n^2}$ and take $\frac1n$ inside: $\operatorname{Var}(\bar x) = \frac{\sigma^2}{n}\Big[1 + 2\sum_{k=1}^{n-1}\frac{n - k}{n}\rho_k\Big] = \frac{\sigma^2}{n}\Big[1 + 2\sum_{k=1}^{n-1}\big(1 - \frac kn\big)\rho_k\Big]$. ∎

With $\rho_k = 0$ (independent data) the bracket is 1: the familiar $\sigma^2/n$. **AR(1)-like decay** $\rho_k = \rho^k$, large $n$:

1. For fixed $k$, $1 - \frac kn \to 1$, and the terms with $k$ near $n$ are negligible because $\rho^k \to 0$. So the bracket $\to 1 + 2\sum_{k\ge1}\rho^k$.
2. Geometric series: $\sum_{k\ge1}\rho^k = \frac{\rho}{1 - \rho}$.
3. Bracket $= 1 + \frac{2\rho}{1 - \rho} = \frac{1 - \rho + 2\rho}{1 - \rho} = \frac{1 + \rho}{1 - \rho}$.
4. So $\operatorname{Var}(\bar x) \approx \frac{\sigma^2}{n}\cdot\frac{1+\rho}{1-\rho} = \frac{\sigma^2}{n_{\text{eff}}}$ with the **effective sample size** $n_{\text{eff}} = n\,\frac{1 - \rho}{1 + \rho}$.

**Check:** $\rho = 0.8$: $\frac{1 + 0.8}{1 - 0.8} = 9$, so $n_{\text{eff}} = n/9$. For $n = 1000$ the exact bracket is 8.96, and 4000 simulated AR(1) series give $n\operatorname{Var}(\bar x)/\sigma^2 = 8.65$ (sampling noise). Treating 129,600 autocorrelated steps as independent would make confidence intervals $\sqrt9 = 3\times$ too narrow. Using agents (or days) as units avoids this.

---

## 5. Block bootstrap

**Recipe.** Resample **whole days** with replacement, recompute the statistic, repeat many times; the spread of the recomputed values estimates its standard error. **Why whole days.**

1. The bootstrap principle: the resampled data stand in for new data from the same process, so the spread of the resampled statistic approximates its true sampling variability.
2. That only works if resampling keeps the dependence structure. Within a day, steps are autocorrelated (Section 4); resampling single steps would make them independent, so by Section 4 it would underestimate the variance by a factor of about $\frac{1+\rho}{1-\rho}$.
3. Whole days keep each day's internal autocorrelation. Days are much longer than bouts (the correlation time), so days are nearly independent of each other, which is what the bootstrap needs. ∎

---

## 6. "All four birds agree": a sign test

**Claim.** Under the null "no systematic effect", the chance that all four birds shift in the predicted direction is $\frac{1}{16}$. **Proof.**

1. Under the null, each bird's shift is equally likely up or down: $P(\text{bird matches prediction}) = \frac12$.
2. Birds are independent, so multiply: $P(\text{all 4 match}) = \frac12\cdot\frac12\cdot\frac12\cdot\frac12 = \frac{1}{16} = 0.0625$. ∎

Weak alone (above 0.05), but stronger because it holds for **every** method, with the direction predicted *before* looking (from the simulation). Combining methods isn't a simple product, since all methods use the same four birds (not independent).

---

## Exercises

1. Show $F1 \ge \min(P, R)$ as well, so F1 lies between $\min$ and $2\min$.
2. Simulate an AR(1) series with $\rho = 0.5$ and compare the variance of its mean with $\sigma^2/n$ and with Section 4's formula.
