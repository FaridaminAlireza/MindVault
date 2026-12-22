---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_stochastic_mahalanobis_dist.py
part_of: "[[Mahalanobis distance]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Mahalanobis distance: introduction and properties

Part 1 of [[Mahalanobis distance]] · Map: [[Linear algebra (map)]]

![[mahalanobis.png|560]]
*Figure: Two points at the same Euclidean distance 2 (dashed circle) from the mean: along the data's main direction the Mahalanobis distance is small, across it large. Its level sets are the ellipses of the covariance.*


## Introduction

The Mahalanobis distance between two vectors $x$ and $y$ (with respect to a covariance matrix $\Sigma$) is defined by

$$d_M(x,y) = \sqrt{(x - y)^T \Sigma^{-1} (x - y)}.$$

When the context uses a mean vector $\mu$ (for distance from a distribution center), we write

$$d_M(x; \mu, \Sigma) = \sqrt{(x - \mu)^T \Sigma^{-1} (x - \mu)}.$$

> **Intuition:** it measures distance after accounting for the scale and correlation of the data: directions of high variance count less, directions of low variance count more.

Level sets $\{x : d_M(x; \mu, \Sigma) = c\}$ are ellipsoids aligned with covariance eigenvectors.

## Requisites (what you need / assumptions)

1. A mean vector $\mu \in \mathbb{R}^n$ (if measuring from a distribution center) or two points $x, y \in \mathbb{R}^n$ (if measuring pairwise).
2. A covariance matrix $\Sigma \in \mathbb{R}^{n \times n}$ that is symmetric and positive semidefinite.
3. For the standard formula to produce a bona fide distance with all metric properties, $\Sigma$ must be positive definite (invertible).
   - ('bona fida' term is used to emphasize that a proposed function or measure rigorously satisfies all the formal axioms required to be a mathematical metric (or a distance metric).)
   - If $\Sigma$ is singular, use a Moore–Penrose pseudo-inverse $\Sigma^+$ (then some metric properties can fail; interpret distances carefully) or regularize $\Sigma$ (e.g., $\Sigma_{\text{reg}} = \Sigma + \varepsilon I$).
4. Data should be numeric and on a continuous scale; Mahalanobis is meaningful only when $\Sigma$ captures variability structure.

## Applications

1. **Outlier detection:** compute $d_M(x; \mu, \Sigma)$; large values indicate multivariate outliers.
2. Multivariate hypothesis testing and confidence regions (ellipsoids).
3. **Classification** (e.g., discriminant analysis uses Mahalanobis distances).
4. **Clustering and anomaly detection** (distance that accounts for feature correlations).
5. **Data whitening/preprocessing:** equivalently used to transform data to unit covariance.
6. Multivariate regression diagnostics and robust statistics.
7. Feature matching and similarity when features have different scales and correlation.

---

## Derivations, examples, and proofs (step-by-step)

**Notation:** $x, y \in \mathbb{R}^n$; $\mu \in \mathbb{R}^n$; $\Sigma$ is symmetric positive definite (SPD) unless otherwise noted. For simplicity denote $\delta = x - y$ or $\delta = x - \mu$.

### 1. Formula (definition / motivation)

Start from intuition: standardize each component and sum squares.

If $\Sigma$ were diagonal with entries $\sigma_i^2$, then a sensible distance is

$$\sum_i \frac{(x_i - \mu_i)^2}{\sigma_i^2}.$$

This is exactly the quadratic form $(x - \mu)^T \Sigma^{-1} (x - \mu)$ when $\Sigma = \operatorname{diag}(\sigma_1^2,\dots,\sigma_n^2)$.

For the correlated case, the natural generalization is the same quadratic form with $\Sigma$ the full covariance matrix:

$$d_M(x; \mu, \Sigma) = \sqrt{(x - \mu)^T \Sigma^{-1} (x - \mu)}.$$

### 2. Relation to whitening

*(equivalence to Euclidean distance after linear transform)*

**Step 1:** Since $\Sigma$ is SPD, there exists an invertible matrix $L$ (for instance from Cholesky) such that $\Sigma = LL^T$.

**Step 2:** Let $z = L^{-1}(x - \mu)$. Then

$$\|z\|_2^2 = z^Tz = (x - \mu)^T (L^{-T} L^{-1}) (x - \mu) = (x - \mu)^T \Sigma^{-1} (x - \mu).$$

So

$$d_M(x; \mu, \Sigma) = \|L^{-1}(x - \mu)\|_2.$$

> Thus Mahalanobis distance is Euclidean distance after applying the linear transform $L^{-1}$ that whitens (decorrelates and rescales) $\Sigma$. This explains scale/correlation invariance.

### 3. Property proofs

**3A) Nonnegativity and definiteness.** For SPD $\Sigma$, the quadratic form $q(\delta) = \delta^T \Sigma^{-1} \delta \ge 0$ and equals 0 iff $\delta = 0$. Hence $d_M \ge 0$ and $d_M = 0 \Leftrightarrow x = y$ (or $x = \mu$). (If $\Sigma$ is only positive semidefinite, $q(\delta) \ge 0$ but $q(\delta) = 0$ can occur for $\delta \ne 0$ lying in the nullspace.)

**3B) Symmetry.**

$$d_M(x,y) = \sqrt{(x-y)^T \Sigma^{-1} (x-y)} = d_M(y,x)$$

because expression depends only on $x-y$ squared.

**3C) Triangle inequality.** Using whitening: define $T(z) = L^{-1}z$. Then $d_M(x,y) = \|T(x) - T(y)\|_2$. Euclidean norm satisfies triangle inequality, so

$$\|T(x)-T(z)\|_2 \le \|T(x)-T(y)\|_2 + \|T(y)-T(z)\|_2,$$

i.e. $d_M(x,z) \le d_M(x,y) + d_M(y,z)$. Thus triangle inequality holds when $\Sigma$ is SPD (so $L$ invertible). Therefore $d_M$ is a metric in that case.

**3D) Invariance to linear re-scalings matched by Σ.** If you apply an invertible linear transform $B$ to the raw variables and adjust $\Sigma$ accordingly ($\Sigma' = B\Sigma B^T$), Mahalanobis distances are preserved:

$$
\begin{aligned}
d_{M,\Sigma'}(Bx, By) &= \sqrt{(Bx-By)^T (B\Sigma B^T)^{-1} (Bx-By)} \\
&= \sqrt{(x-y)^T B^T (B\Sigma B^T)^{-1} B (x-y)} \\
&= \sqrt{(x-y)^T \Sigma^{-1} (x-y)}
\end{aligned}
$$

(the algebra uses $(B\Sigma B^T)^{-1} = B^{-T}\Sigma^{-1}B^{-1}$). So Mahalanobis distance is consistent with the covariance-adjusted geometry.

### 4. Relation to multivariate normal PDF

If $X \sim \mathcal{N}(\mu, \Sigma)$, its density is

$$f_X(x) = (2\pi)^{-n/2} |\Sigma|^{-1/2} \exp\left(-\tfrac{1}{2}(x-\mu)^T \Sigma^{-1} (x-\mu)\right).$$

> So the squared Mahalanobis distance appears exactly in the exponent: high Mahalanobis distance → low density.

### 5. Example 1 — Diagonal covariance

*(standardized Euclidean)*

Let $\Sigma = \operatorname{diag}(\sigma_1^2, \sigma_2^2, \dots, \sigma_n^2)$. Then

$$d_M(x; \mu, \Sigma)^2 = \sum_{i=1}^n \frac{(x_i - \mu_i)^2}{\sigma_i^2}.$$

**Example:** $n=2$, $\mu=[0,0]$, $\sigma_1=2$, $\sigma_2=1$, $x=[2,1]$:

$$d_M^2 = \frac{2^2}{2^2} + \frac{1^2}{1^2} = 4/4 + 1 = 2, \qquad d_M = \sqrt{2} \approx 1.41421356.$$

### 6. Example 2 — Full 2×2 covariance (numerical)

Given $\mu = [0,0]$, $x = [2,1]$,

$$\Sigma = \begin{bmatrix} 4 & 1.2 \\ 1.2 & 1 \end{bmatrix}$$

**Step A: compute $\Sigma^{-1}$.** For a 2×2 matrix $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$, inverse is

$$\frac{1}{ac-b^2} \begin{bmatrix} c & -b \\ -b & a \end{bmatrix}.$$

Here $a=4$, $b=1.2$, $c=1$ so $\det = 4 \cdot 1 - 1.2^2 = 4 - 1.44 = 2.56$.

$$\Sigma^{-1} = \frac{1}{2.56} \begin{bmatrix} 1 & -1.2 \\ -1.2 & 4 \end{bmatrix} = \begin{bmatrix} 0.390625 & -0.46875 \\ -0.46875 & 1.5625 \end{bmatrix}.$$

**Step B:** compute $\delta = x - \mu = [2,1]$.

**Step C: compute squared Mahalanobis:**

$$d_M^2 = \delta^T \Sigma^{-1} \delta = [2,1] \begin{bmatrix} 0.390625 & -0.46875 \\ -0.46875 & 1.5625 \end{bmatrix} [2,1]^T.$$

First compute

$$\Sigma^{-1}\delta = [0.390625 \cdot 2 + (-0.46875) \cdot 1,\ -0.46875 \cdot 2 + 1.5625 \cdot 1] = [0.78125 - 0.46875,\ -0.9375 + 1.5625] = [0.3125,\ 0.625].$$

Then

$$\delta^T(\Sigma^{-1}\delta) = 2 \cdot 0.3125 + 1 \cdot 0.625 = 0.625 + 0.625 = 1.25.$$

So $d_M^2 = 1.25$ and $d_M = \sqrt{1.25} \approx 1.118033988749895$.

> **Interpretation:** although Euclidean norm of $x$ is $\sqrt{2^2+1^2} = \sqrt{5} \approx 2.236$, after accounting for covariance $\Sigma$ the Mahalanobis distance is $\approx 1.118$ — the covariance structure downweights the effective distance in some directions.

### 7. Level sets are ellipsoids (geometric proof)

Consider set $\{x : (x-\mu)^T \Sigma^{-1} (x-\mu) = c^2\}$. Use eigen-decomposition $\Sigma = Q\Lambda Q^T$ ($\Lambda$ diagonal of positive eigenvalues $\lambda_i$, $Q$ orthogonal).

Let $y = Q^T(x-\mu)$. Then condition becomes

$$y^T \Lambda^{-1} y = c^2 \;\Rightarrow\; \sum_i \frac{y_i^2}{\lambda_i} = c^2.$$

This is an ellipsoid in $y$-space; mapping back by $Q$ gives ellipsoid in $x$-space with principal axes $Q$ and squared axis lengths proportional to $\lambda_i$.

### 8. Handling singular or ill-conditioned covariances

- If $\Sigma$ is singular (rank $< n$), $\Sigma^{-1}$ does not exist. Option: use Moore–Penrose pseudo-inverse $\Sigma^+$ and compute $\delta^T \Sigma^+ \delta$. Interpretation: distance is defined only in the subspace spanned by $\Sigma$.
- **Regularization:** $\Sigma_{\text{reg}} = \Sigma + \varepsilon I$ with small $\varepsilon > 0$ makes $\Sigma_{\text{reg}}$ SPD and invertible; compute Mahalanobis with $\Sigma_{\text{reg}}$.
- For small sample sizes relative to dimension, prefer shrinkage estimators of covariance before using Mahalanobis distance.

### 9. Numerical/implementation notes

- Compute Mahalanobis robustly by using a Cholesky solve or an $LDL^T$ decomposition instead of explicitly forming $\Sigma^{-1}$. For example compute `z = solve(L, x-μ)` where $L$ is Cholesky factor, then $d_M = \|z\|_2$.
- For many queries against same $\Sigma$, precompute factorization (Cholesky or eigen) to speed repeated distance computations.
- When $\Sigma$ is ill-conditioned, use regularization or pseudo-inverse; avoid direct inversion.

---

## Concluding remarks

> Mahalanobis distance generalizes standardized Euclidean distance to the correlated multivariate case by measuring distance in units of the covariance geometry. It is central to multivariate statistics, detection of outliers, and algorithms that need a scale- and correlation-aware similarity measure.

[[The expression (x−y)ᵀ Σ⁻¹ (x−y)]] →

## Topics

[[Covariance]] · [[Eigenvalues and eigenvectors]] · [[LU and Cholesky decomposition]] · [[Mahalanobis distance (topic)]] · [[Quadratic form]] · [[Thresholds and outliers]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
