---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_stochastic_mahalanobis_dist.py
part_of: "[[Mahalanobis distance]]"
tags: [math/linear-algebra, level/3-advanced]
---
# The expression (x−y)ᵀ Σ⁻¹ (x−y)

Part 2 of [[Mahalanobis distance]] · Map: [[Linear algebra (map)]]


*Explanation of the expression $(x - y)^T \Sigma^{-1} (x - y)$*

## 1. What the symbols mean

1. $x, y \in \mathbb{R}^n$ are column vectors. Often $y$ is a mean vector $\mu$, so $\delta = x - y$ is the displacement from the center.
2. $\Sigma \in \mathbb{R}^{n \times n}$ is a covariance matrix (symmetric, usually positive semidefinite; assume positive definite for now).
3. $\Sigma^{-1}$ is the matrix inverse of $\Sigma$ (exists when $\Sigma$ is positive definite).
4. The whole expression is a scalar:
   $$q = (x - y)^T \Sigma^{-1} (x - y).$$
   People call $q$ the *squared Mahalanobis distance* between $x$ and $y$ (or between $x$ and the distribution centered at $y$ with covariance $\Sigma$).

## 2. Dimensional check (why this is scalar)

1. $\delta = x - y$ is $n \times 1$.
2. $\Sigma^{-1}$ is $n \times n$; $\Sigma^{-1}\delta$ is $n \times 1$.
3. $\delta^T (\Sigma^{-1}\delta)$ is $(1 \times n) \cdot (n \times 1) = 1 \times 1$, i.e. a scalar.

So the expression makes algebraic sense.

## 3. Why Σ⁻¹ (and not just Σ)

1. If $\Sigma$ were diagonal with variances $\sigma_i^2$ on the diagonal, then "divide by variance" for each coordinate is natural:
   $$\sum_i \frac{\delta_i^2}{\sigma_i^2}.$$
   Writing that in matrix form gives $\delta^T \Sigma^{-1} \delta$ when $\Sigma = \operatorname{diag}(\sigma_i^2)$.
2. For non-diagonal $\Sigma$ (correlations between features), $\Sigma^{-1}$ generalizes the "divide by variance" idea while also accounting for correlations (cross terms). Intuitively, directions of high variance get downweighted (large $\sigma$ → small $1/\sigma$ → smaller contribution), and correlated coordinates are adjusted so we measure independent effective displacement.

## 4. Geometric interpretation (whitening → Euclidean length)

1. Since $\Sigma$ is symmetric positive definite, there exists an invertible square root or Cholesky factor $L$ with $\Sigma = LL^T$ ($L$ can be lower triangular).
2. Let $z = L^{-1}\delta$. Then
   $$q = \delta^T \Sigma^{-1} \delta = \delta^T (L^{-T} L^{-1}) \delta = (L^{-1}\delta)^T (L^{-1}\delta) = z^T z = \|z\|_2^2.$$
3. So $q$ is the squared Euclidean norm of $\delta$ after applying the linear transform $L^{-1}$. That transform "whitens" the data: it rescales and rotates so the covariance becomes identity. Thus $q$ measures the Euclidean squared length in whitened space.

> This is the core reason $\Sigma^{-1}$ appears.

## 5. Spectral view

*(eigen-decomposition, component contributions)*

1. Eigen-decompose $\Sigma = Q \Lambda Q^T$ with orthogonal $Q$ and diagonal $\Lambda = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$ ($\lambda_i > 0$).
2. Put $\delta$ in that basis: $u = Q^T\delta$ (components along eigenvectors).
3. Then
   $$q = u^T \Lambda^{-1} u = \sum_i \frac{u_i^2}{\lambda_i}.$$
4. **Interpretation:** each component $u_i$ (projection of $\delta$ onto eigenvector $i$) contributes $u_i^2/\lambda_i$. Large $\lambda_i$ (direction of large variance) reduces that component's contribution; small $\lambda_i$ amplifies it.

## 6. Illustrative 2×2 numerical example (detailed arithmetic)

1. Let $x = [2, 1]^T$, $y = [0, 0]^T$ (so $\delta = x - y = [2,1]^T$).
2. Let $\Sigma = \begin{bmatrix} 4 & 1.2 \\ 1.2 & 1 \end{bmatrix}$.
3. Compute $\det(\Sigma) = 4 \cdot 1 - 1.2^2 = 4 - 1.44 = 2.56$ (nonzero → invertible).
4. Inverse formula for 2×2:
   $$\Sigma^{-1} = \frac{1}{\det} \begin{bmatrix} c & -b \\ -b & a \end{bmatrix} \quad \text{where } \Sigma = \begin{bmatrix} a & b \\ b & c \end{bmatrix}.$$
   Here $a=4$, $b=1.2$, $c=1$ →
   $$\Sigma^{-1} = \frac{1}{2.56} \begin{bmatrix} 1 & -1.2 \\ -1.2 & 4 \end{bmatrix}.$$
   Numerically
   $$\Sigma^{-1} = \begin{bmatrix} 0.390625 & -0.46875 \\ -0.46875 & 1.5625 \end{bmatrix}.$$
5. Multiply $\Sigma^{-1}\delta$:
   $$\Sigma^{-1}\delta = [0.390625 \cdot 2 + (-0.46875) \cdot 1,\ -0.46875 \cdot 2 + 1.5625 \cdot 1] = [0.78125 - 0.46875,\ -0.9375 + 1.5625] = [0.3125,\ 0.625].$$
6. Compute $q = \delta^T (\Sigma^{-1}\delta) = 2 \cdot 0.3125 + 1 \cdot 0.625 = 0.625 + 0.625 = 1.25$.
7. So the squared Mahalanobis distance $q = 1.25$; the Mahalanobis distance is $\sqrt{1.25} \approx 1.1180$.
8. Compare Euclidean: $\|\delta\|_2^2 = 2^2 + 1^2 = 5$; $\|\delta\|_2 \approx 2.236$.

> The Mahalanobis distance is smaller because the covariance structure reduces the effective distance along directions of larger variance.

## 7. Practical computation (do NOT invert Σ explicitly)

1. Numerically, directly computing $\Sigma^{-1}$ and then multiplying is less stable and slower. Better methods:
   - **a) Cholesky:** compute $L$ such that $\Sigma = LL^T$ ($L$ lower triangular). Solve $Lz = \delta$ for $z$ (forward substitution), then solve $L^T w = z$ for $w$ (back substitution); $q = \delta^T w = z^T z$. Simpler: solve $Lu = \delta$ and $q = \|u\|_2^2$ where $u = L^{-1}\delta$.
   - **b) Use linear solver:** compute $v$ by solving $\Sigma v = \delta$ (e.g., using a stable solver), then $q = \delta^T v$.
2. In code (NumPy style, without forming inverse):

```python
import numpy as np
delta = x - y

# Option A: using solve
v = np.linalg.solve(Sigma, delta)     # solves Sigma v = delta
q = float(delta.dot(v))

# Option B: using Cholesky
L = np.linalg.cholesky(Sigma)         # Sigma = L @ L.T
u = np.linalg.solve(L, delta)         # u = L^{-1} delta
q = float(u.dot(u))                   # squared Mahalanobis
```

## 8. Effects of covariance structure (intuition)

1. If features are highly correlated, $\Sigma$ has off-diagonal terms; $\Sigma^{-1}$ introduces cross terms that subtract correlated deviations so that moving along a correlated direction doesn't increase distance as much.
2. If one direction has tiny variance ($\lambda$ small), even a small projection $u_i$ produces a big $u_i^2/\lambda_i$ contribution — that direction is "important" and deviations there are rare/meaningful.
3. If $\Sigma$ has very large eigenvalues (directions with huge variance), differences in those directions contribute little to $q$.

## 9. Connections & uses (brief)

1. $q$ appears in the exponent of multivariate Gaussian density: $p(x) \propto \exp(-\tfrac{1}{2} q)$. So $q$ quantifies how unlikely $x$ is under $\mathcal{N}(y, \Sigma)$.
2. In statistics, $q$ is used to detect outliers: large $q$ → point far from the distribution center relative to covariance.
3. In optimization, the gradient wrt $x$ is $\nabla_x q = 2\Sigma^{-1}(x - y)$. That can be used in learning algorithms.

## 10. Handling singular or near-singular Σ

1. If $\Sigma$ is singular (some eigenvalues 0), $\Sigma^{-1}$ does not exist. Then:
   - **a)** Work in the subspace where $\Sigma$ is positive (use pseudo-inverse $\Sigma^+$ and interpret distances only in that subspace).
   - **b) Regularize:** $\Sigma_{\text{reg}} = \Sigma + \varepsilon I$ ($\varepsilon > 0$ small); then use $\Sigma_{\text{reg}}^{-1}$.
2. When sample size < dimension, empirical $\Sigma$ is often singular—use shrinkage estimators (Ledoit–Wolf, etc.) before computing Mahalanobis distances.

## 11. Summary

1. $(x - y)^T \Sigma^{-1} (x - y)$ = squared length of $x - y$ after whitening by $\Sigma^{-1/2}$ (or equivalently $L^{-1}$ where $\Sigma = LL^T$).
2. $\Sigma^{-1}$ rescales and removes correlation, turning covariance geometry into Euclidean geometry.
3. Compute $q$ robustly via solving linear systems (Cholesky or solver) rather than explicit inversion.
4. Interpret component contribution via eigenvalues: contribution = $\sum$ (projection² / eigenvalue).

← [[Mahalanobis distance - introduction and properties]] · [[SPD matrices and vectors]] →

## Topics

[[Covariance]] · [[Eigenvalues and eigenvectors]] · [[LU and Cholesky decomposition]] · [[Mahalanobis distance (topic)]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
