---
type: concept
level: 2-core
subject: Probability and statistics
source: mathematical_concepts/stochastic_covariance.py
part_of: "[[Covariance and covariance matrices]]"
tags: [math/probability-statistics, level/2-core]
---
# Covariance: definition and matrices

Part 1 of [[Covariance and covariance matrices]] · Map: [[Probability and statistics (map)]]


*Covariance and covariance matrices*

## Covariance — what and why

Covariance measures how two random variables move together.

Let $X$ and $Y$ be random variables. The **population covariance** is:

$$\operatorname{Cov}(X, Y) = E\left[(X - \mu_X)(Y - \mu_Y)\right]$$

Where:

- $\mu_X = E[X]$ (mean of $X$)
- $\mu_Y = E[Y]$ (mean of $Y$)

**Interpretation:**

| | |
|---|---|
| Cov > 0 | When $X$ is above average, $Y$ tends to be above average → positive relationship |
| Cov < 0 | When $X$ is above average, $Y$ tends to be below average → negative relationship |
| Cov ≈ 0 | No linear relationship |

**Unit:** The units of covariance are the product of units of $X$ and $Y$ (e.g. meters × seconds), so raw covariance can be difficult to interpret directly.

---

## Derivation of sample covariance formula

Given $n$ paired samples $(x_i, y_i)$ for $i = 1..n$, we estimate covariance using:

$$\operatorname{Cov}(X, Y) \approx \frac{1}{n - 1}\sum (x_i - \bar{x})(y_i - \bar{y})$$

**Why $(n - 1)$ instead of $n$?**

- Using $n$ → biased estimator for finite samples
- $(n - 1)$ corrects this via Bessel's correction to keep expected covariance unbiased

**Mean subtraction is crucial because:**

- It centers the data
- Measures co-variability from the "average behavior" rather than absolute values

---

## Self-covariance = variance

$$\operatorname{Cov}(X, X) = \operatorname{Var}(X)$$

Thus covariance generalizes variance.

---

## Covariance matrix

For a vector random variable

$$X = [X_1, X_2, \dots, X_d]^T$$

the covariance matrix $\Sigma$ is:

$$\Sigma = E\left[(X - \mu)(X - \mu)^T\right]$$

Expanding produces a $d \times d$ matrix:

$$\Sigma = \begin{bmatrix}
\operatorname{Cov}(X_1,X_1) & \operatorname{Cov}(X_1,X_2) & \cdots & \operatorname{Cov}(X_1,X_d) \\
\operatorname{Cov}(X_2,X_1) & \operatorname{Cov}(X_2,X_2) & \cdots & \operatorname{Cov}(X_2,X_d) \\
\vdots & \vdots & \ddots & \vdots \\
\operatorname{Cov}(X_d,X_1) & \operatorname{Cov}(X_d,X_2) & \cdots & \operatorname{Cov}(X_d,X_d)
\end{bmatrix}$$

**Properties:**

- $\Sigma$ is symmetric → $\operatorname{Cov}(X_i, X_j) = \operatorname{Cov}(X_j, X_i)$
- $\Sigma$ is positive semidefinite
- Diagonal entries = variances
- Off-diagonal entries = cross-covariances

---

## Insightful numerical example

Suppose we measure height (cm) and weight (kg) for 3 people:

- $X$ = height = [170, 180, 160]
- $Y$ = weight = [65, 80, 60]

**Step 1: Means**

$$\bar{x} = \frac{170 + 180 + 160}{3} = 170, \qquad \bar{y} = \frac{65 + 80 + 60}{3} = 68.\overline{33}$$

**Step 2: Deviations**

| i | $x_i$ | $x_i - \bar{x}$ | $y_i$ | $y_i - \bar{y}$ | $(x_i-\bar{x})(y_i-\bar{y})$ |
|---|---|---|---|---|---|
| 1 | 170 | 0 | 65 | −3.33 | 0 |
| 2 | 180 | 10 | 80 | 11.67 | 116.7 |
| 3 | 160 | −10 | 60 | −8.33 | 83.3 |

Sum of cross-products = 200

**Step 3: Sample covariance**

$$\operatorname{Cov}(X, Y) = \frac{200}{3 - 1} = 100$$

→ Positive covariance → Taller people weigh more in this sample

**Step 4: We also need variances for the matrix**

$$\operatorname{Var}(X) = \frac{\sum(x_i - \bar{x})^2}{n-1} = \frac{0^2 + 10^2 + (-10)^2}{2} = \frac{200}{2} = 100$$

$$\operatorname{Var}(Y) = \frac{\sum(y_i - \bar{y})^2}{n-1} = \frac{(-3.33)^2 + (11.67)^2 + (-8.33)^2}{2} \approx \frac{216.67}{2} = 108.33$$

**Step 5: Covariance matrix**

$$\Sigma = \begin{bmatrix} 100 & 100 \\ 100 & 108.33 \end{bmatrix}$$

**Interpretation:**

- Diagonal: height variance = 100, weight variance = 108.33
- Off-diagonals: covariance = 100 → linear positive relationship

---

## Key intuitions at a glance

| Term | Why it exists |
|---|---|
| $(x_i - \bar{x})(y_i - \bar{y})$ | Measures co-movement from average |
| Sum of those terms | Aggregates relationships from each point |
| Divide by $(n - 1)$ | Makes unbiased estimator |
| Matrix form | Stores all pairwise covariance relations |
| Diagonal = variances | Each variable with itself |
| Symmetry of matrix | Cov(X,Y) must equal Cov(Y,X) |

---

## Short takeaway

> Covariance quantifies how variables move together. Covariance matrices extend that idea to many variables, forming the foundation of:
>
> - Principal Component Analysis (PCA)
> - Multivariate Gaussian distributions
> - Portfolio optimization
> - State estimation (Kalman Filters)
> - Machine learning representations

[[Expanding the covariance matrix formula]] →

## Topics

[[Covariance]] · [[Principal component analysis]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
