---
type: concept
level: 2-core
subject: Probability and statistics
source: mathematical_concepts/stochastic_corelation.py
part_of: "[[Correlation]]"
tags: [math/probability-statistics, level/2-core]
---
# Correlation coefficient

Part 2 of [[Correlation]] · Map: [[Probability and statistics (map)]]

![[correlation.png|560]]
*Figure: Samples with correlation coefficient −0.8, 0 and +0.8: r measures how closely the points follow a straight line and in which direction.*

> [!warning] Check *(added)*
> Spearman example: for $X = [-2,-1,0,1,2]$ and $Y = X^2$, the Spearman rank correlation is also 0 ($Y$ is not monotone in $X$). Rank correlation only captures **monotone** relationships; for $Y = X^2$ you need a measure such as mutual information or distance correlation.

Correlation shows **how strongly and in what direction two variables move together** in a *linear* sense.

## 1. Definition

Correlation between $X$ and $Y$ is:

$$\operatorname{Corr}(X,Y) = \frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)}\sqrt{\operatorname{Var}(Y)}}.$$

It is always in the range:

$$-1 \le \operatorname{Corr}(X,Y) \le 1.$$

## 2. What correlation tells you

**A) Direction of relationship**

- **Positive correlation (> 0):** When $X$ increases relative to its mean, $Y$ tends to increase relative to its mean.
- **Negative correlation (< 0):** When $X$ increases, $Y$ tends to decrease.
- **Zero correlation (= 0):** No linear relationship — knowing $X$ tells you nothing about the linear behavior of $Y$.

**B) Strength of relationship**

- $|\text{Corr}|$ close to 1 → strong linear relationship.
- $|\text{Corr}|$ close to 0 → weak linear relationship.
- Exactly ±1 → perfect linear relationship.

> **Note:** correlation ONLY measures *linear* relationships — variables may be strongly related nonlinearly even if correlation = 0.

---

## 3. Examples

**Example 1: perfect positive correlation** — $X = [1, 2, 3]$, $Y = [2, 4, 6]$. Here $Y = 2X$ exactly, so $\operatorname{Corr}(X,Y) = +1$.

**Example 2: negative correlation** — $X = [1, 2, 3]$, $Y = [6, 4, 2]$. Here $Y$ decreases exactly when $X$ increases. $\operatorname{Corr}(X,Y) = -1$.

**Example 3: zero correlation but dependent** — $X$ uniformly distributed on $[-1,1]$, $Y = X^2$. $Y$ clearly depends on $X$, but the relationship is nonlinear and symmetric. $\operatorname{Corr}(X,Y) = 0$.

---

## 4. Intuition

Correlation answers: *"If $X$ is above its average, is $Y$ likely to be above its average too?"*

- If yes → positive correlation.
- If no → negative correlation.
- If there is no consistent pattern → correlation near zero.

---

## 5. Important facts

- Correlation does *not* imply causation.
- Correlation is unaffected by scale: $\operatorname{Corr}(X, aY + b) = \operatorname{Corr}(X,Y)$ if $a > 0$.
- Correlation only depends on covariance shape, not magnitude.

---

# Measuring correlation in nonlinear cases

When the relationship between variables is **nonlinear**, the standard Pearson correlation ($\operatorname{Corr}(X,Y) = \operatorname{Cov}(X,Y)/\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}$) may **fail to detect dependence**. For example, with $Y = X^2$ and $X$ symmetric around 0, Pearson correlation is zero even though $Y$ clearly depends on $X$.

Here's a step-by-step guide for measuring correlation in nonlinear cases:

## 1) Spearman rank correlation

- **Idea:** instead of raw values, use **ranks** of the data.
- **Definition:**
  1. Replace each $X_i$ and $Y_i$ by their ranks $R(X_i)$ and $R(Y_i)$ (smallest value → rank 1, etc.)
  2. Compute Pearson correlation of the ranks: $\rho_s = \operatorname{Corr}(R(X), R(Y))$
- **Properties:**
  - Detects **monotonic relationships** (increasing or decreasing) even if nonlinear.
  - Value between −1 and 1, like Pearson correlation.

**Example:**

- $X = [-2, -1, 0, 1, 2]$
- $Y = X^2 = [4, 1, 0, 1, 4]$
- Pearson correlation: $\operatorname{Corr}(X,Y) = 0$
- Spearman rank correlation: non-zero (≈0.9 negative monotonicity if you consider the decreasing part).

## 2) Kendall tau correlation

- Another **rank-based measure**:
  - Measures the number of concordant and discordant pairs.
  - Useful for monotonic relationships.
- Like Spearman, it detects monotonicity but is sometimes more robust with small samples or ties.

## 3) Mutual Information

- Captures **any dependency**, linear or nonlinear.
- **Definition:**
  $$MI(X,Y) = \sum_x\sum_y p(x,y)\log\frac{p(x,y)}{p(x)p(y)}$$
- **Properties:**
  - $MI = 0 \Leftrightarrow X$ and $Y$ are independent.
  - $MI > 0$ detects **any type of dependence**, not just linear.
  - Non-negative, but not bounded like correlation. Often normalized to $[0,1]$ for interpretability.

## 4) Distance correlation

- A newer method:
  - Measures dependence based on distances between points.
  - Zero **iff $X$ and $Y$ are independent**, unlike Pearson.
  - Works for multidimensional data too.

## 5) Summary table

| Method | Detects | Range | Notes |
|---|---|---|---|
| Pearson correlation | Linear | [−1,1] | Only linear relationships |
| Spearman rank correlation | Monotone | [−1,1] | Ranks → good for nonlinear monotone |
| Kendall tau | Monotone | [−1,1] | Robust for ties and small samples |
| Mutual Information | Any | [0,∞] | Needs density estimation; not bounded |
| Distance correlation | Any | [0,1] | Zero only if independent |

---

# Correlation in Brownian motion

## 1. Brownian motion properties

Let $B_t$ be standard Brownian motion:

- $B_0 = 0$
- Independent increments: $B_t - B_s \sim \text{Normal}(0, t-s)$ for $t > s$
- $E[B_t] = 0$, $\operatorname{Var}(B_t) = t$
- Covariance function: $\operatorname{Cov}(B_s, B_t) = \min(s, t)$

## 2. Correlation formula

$$\operatorname{Corr}(B_s, B_t) = \frac{\operatorname{Cov}(B_s, B_t)}{\sqrt{\operatorname{Var}(B_s)\operatorname{Var}(B_t)}}$$

Step by step:

- Assume $t \ge s$
- $\operatorname{Cov}(B_s, B_t) = \min(s, t) = s$
- $\operatorname{Var}(B_s) = s$, $\operatorname{Var}(B_t) = t$

$$\operatorname{Corr}(B_s, B_t) = \frac{s}{\sqrt{s\,t}} = \sqrt{s/t}$$

## 3. Interpretation

- Correlation depends on ratio $s/t$
- Perfect correlation at same time: $s = t$ → Corr = 1
- Correlation decreases as $t$ increases relative to $s$

**Example:** $s = 2$, $t = 5$: $\operatorname{Corr}(B_2, B_5) = \sqrt{2/5} \approx 0.632$

> **Intuition:** earlier value $B_s$ partially explains later value $B_t$, but independent increments reduce correlation.

## 4. Why correlation is linear in BM

- BM has Gaussian increments, and covariance fully determines dependence
- Correlation is determined by covariance: linear scaling with $\min(s,t)$
- Nonlinear measures (Spearman, mutual information) give similar qualitative dependence here because bivariate Gaussian joint distribution

## 5. Summary

- $\operatorname{Cov}(B_s, B_t) = \min(s, t)$
- $\operatorname{Corr}(B_s, B_t) = \sqrt{\min(s,t)/\max(s,t)}$
- Perfect correlation at same time, decreasing as gap increases
- Linear correlation arises naturally from Gaussian property of Brownian motion

← [[Variance, covariance and covariance functions]]

## Topics

[[Correlation coefficient (topic)]] · [[Covariance]] · [[Normal distribution (topic)]] · [[Span and rank (topic)]] · [[Variance and standard deviation (topic)]]
