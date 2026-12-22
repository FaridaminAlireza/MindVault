---
type: concept
subject: Probability and statistics
---
# Mahalanobis distance

Index: [[Mathematics/Probability and statistics/index|Probability and statistics]]

## Key idea

### Mahalanobis distance - introduction and properties

![[mahalanobis.png|560]]
*Figure: Two points at the same Euclidean distance 2 (dashed circle) from the mean: along the data's main direction the Mahalanobis distance is small, across it large. Its level sets are the ellipses of the covariance.*


#### Introduction

The Mahalanobis distance between two vectors $x$ and $y$ (with respect to a covariance matrix $\Sigma$) is defined by

$$d_M(x,y) = \sqrt{(x - y)^T \Sigma^{-1} (x - y)}.$$

When the context uses a mean vector $\mu$ (for distance from a distribution center), we write

$$d_M(x; \mu, \Sigma) = \sqrt{(x - \mu)^T \Sigma^{-1} (x - \mu)}.$$

> **Intuition:** it measures distance after accounting for the scale and correlation of the data: directions of high variance count less, directions of low variance count more.

Level sets $\{x : d_M(x; \mu, \Sigma) = c\}$ are ellipsoids aligned with covariance eigenvectors.

#### Requisites (what you need / assumptions)

1. A mean vector $\mu \in \mathbb{R}^n$ (if measuring from a distribution center) or two points $x, y \in \mathbb{R}^n$ (if measuring pairwise).
2. A covariance matrix $\Sigma \in \mathbb{R}^{n \times n}$ that is symmetric and positive semidefinite.
3. For the standard formula to produce a bona fide distance with all metric properties, $\Sigma$ must be positive definite (invertible).
   - ('bona fida' term is used to emphasize that a proposed function or measure rigorously satisfies all the formal axioms required to be a mathematical metric (or a distance metric).)
   - If $\Sigma$ is singular, use a Moore–Penrose pseudo-inverse $\Sigma^+$ (then some metric properties can fail; interpret distances carefully) or regularize $\Sigma$ (e.g., $\Sigma_{\text{reg}} = \Sigma + \varepsilon I$).
4. Data should be numeric and on a continuous scale; Mahalanobis is meaningful only when $\Sigma$ captures variability structure.

#### Applications

1. **Outlier detection:** compute $d_M(x; \mu, \Sigma)$; large values indicate multivariate outliers.
2. Multivariate hypothesis testing and confidence regions (ellipsoids).
3. **Classification** (e.g., discriminant analysis uses Mahalanobis distances).
4. **Clustering and anomaly detection** (distance that accounts for feature correlations).
5. **Data whitening/preprocessing:** equivalently used to transform data to unit covariance.
6. Multivariate regression diagnostics and robust statistics.
7. Feature matching and similarity when features have different scales and correlation.

---

#### Derivations, examples, and proofs (step-by-step)

**Notation:** $x, y \in \mathbb{R}^n$; $\mu \in \mathbb{R}^n$; $\Sigma$ is symmetric positive definite (SPD) unless otherwise noted. For simplicity denote $\delta = x - y$ or $\delta = x - \mu$.

##### 1. Formula (definition / motivation)

Start from intuition: standardize each component and sum squares.

If $\Sigma$ were diagonal with entries $\sigma_i^2$, then a sensible distance is

$$\sum_i \frac{(x_i - \mu_i)^2}{\sigma_i^2}.$$

This is exactly the quadratic form $(x - \mu)^T \Sigma^{-1} (x - \mu)$ when $\Sigma = \operatorname{diag}(\sigma_1^2,\dots,\sigma_n^2)$.

For the correlated case, the natural generalization is the same quadratic form with $\Sigma$ the full covariance matrix:

$$d_M(x; \mu, \Sigma) = \sqrt{(x - \mu)^T \Sigma^{-1} (x - \mu)}.$$

##### 2. Relation to whitening

*(equivalence to Euclidean distance after linear transform)*

**Step 1:** Since $\Sigma$ is SPD, there exists an invertible matrix $L$ (for instance from Cholesky) such that $\Sigma = LL^T$.

**Step 2:** Let $z = L^{-1}(x - \mu)$. Then

$$\|z\|_2^2 = z^Tz = (x - \mu)^T (L^{-T} L^{-1}) (x - \mu) = (x - \mu)^T \Sigma^{-1} (x - \mu).$$

So

$$d_M(x; \mu, \Sigma) = \|L^{-1}(x - \mu)\|_2.$$

> Thus Mahalanobis distance is Euclidean distance after applying the linear transform $L^{-1}$ that whitens (decorrelates and rescales) $\Sigma$. This explains scale/correlation invariance.

##### 3. Property proofs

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

##### 4. Relation to multivariate normal PDF

If $X \sim \mathcal{N}(\mu, \Sigma)$, its density is

$$f_X(x) = (2\pi)^{-n/2} |\Sigma|^{-1/2} \exp\left(-\tfrac{1}{2}(x-\mu)^T \Sigma^{-1} (x-\mu)\right).$$

> So the squared Mahalanobis distance appears exactly in the exponent: high Mahalanobis distance → low density.

##### 5. Example 1 — Diagonal covariance

*(standardized Euclidean)*

Let $\Sigma = \operatorname{diag}(\sigma_1^2, \sigma_2^2, \dots, \sigma_n^2)$. Then

$$d_M(x; \mu, \Sigma)^2 = \sum_{i=1}^n \frac{(x_i - \mu_i)^2}{\sigma_i^2}.$$

**Example:** $n=2$, $\mu=[0,0]$, $\sigma_1=2$, $\sigma_2=1$, $x=[2,1]$:

$$d_M^2 = \frac{2^2}{2^2} + \frac{1^2}{1^2} = 4/4 + 1 = 2, \qquad d_M = \sqrt{2} \approx 1.41421356.$$

##### 6. Example 2 — Full 2×2 covariance (numerical)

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

##### 7. Level sets are ellipsoids (geometric proof)

Consider set $\{x : (x-\mu)^T \Sigma^{-1} (x-\mu) = c^2\}$. Use eigen-decomposition $\Sigma = Q\Lambda Q^T$ ($\Lambda$ diagonal of positive eigenvalues $\lambda_i$, $Q$ orthogonal).

Let $y = Q^T(x-\mu)$. Then condition becomes

$$y^T \Lambda^{-1} y = c^2 \;\Rightarrow\; \sum_i \frac{y_i^2}{\lambda_i} = c^2.$$

This is an ellipsoid in $y$-space; mapping back by $Q$ gives ellipsoid in $x$-space with principal axes $Q$ and squared axis lengths proportional to $\lambda_i$.

##### 8. Handling singular or ill-conditioned covariances

- If $\Sigma$ is singular (rank $< n$), $\Sigma^{-1}$ does not exist. Option: use Moore–Penrose pseudo-inverse $\Sigma^+$ and compute $\delta^T \Sigma^+ \delta$. Interpretation: distance is defined only in the subspace spanned by $\Sigma$.
- **Regularization:** $\Sigma_{\text{reg}} = \Sigma + \varepsilon I$ with small $\varepsilon > 0$ makes $\Sigma_{\text{reg}}$ SPD and invertible; compute Mahalanobis with $\Sigma_{\text{reg}}$.
- For small sample sizes relative to dimension, prefer shrinkage estimators of covariance before using Mahalanobis distance.

##### 9. Numerical/implementation notes

- Compute Mahalanobis robustly by using a Cholesky solve or an $LDL^T$ decomposition instead of explicitly forming $\Sigma^{-1}$. For example compute `z = solve(L, x-μ)` where $L$ is Cholesky factor, then $d_M = \|z\|_2$.
- For many queries against same $\Sigma$, precompute factorization (Cholesky or eigen) to speed repeated distance computations.
- When $\Sigma$ is ill-conditioned, use regularization or pseudo-inverse; avoid direct inversion.

---

#### Concluding remarks

> Mahalanobis distance generalizes standardized Euclidean distance to the correlated multivariate case by measuring distance in units of the covariance geometry. It is central to multivariate statistics, detection of outliers, and algorithms that need a scale- and correlation-aware similarity measure.

### The expression (x−y)ᵀ Σ⁻¹ (x−y)

*Explanation of the expression $(x - y)^T \Sigma^{-1} (x - y)$*

#### 1. What the symbols mean

1. $x, y \in \mathbb{R}^n$ are column vectors. Often $y$ is a mean vector $\mu$, so $\delta = x - y$ is the displacement from the center.
2. $\Sigma \in \mathbb{R}^{n \times n}$ is a covariance matrix (symmetric, usually positive semidefinite; assume positive definite for now).
3. $\Sigma^{-1}$ is the matrix inverse of $\Sigma$ (exists when $\Sigma$ is positive definite).
4. The whole expression is a scalar:
   $$q = (x - y)^T \Sigma^{-1} (x - y).$$
   People call $q$ the *squared Mahalanobis distance* between $x$ and $y$ (or between $x$ and the distribution centered at $y$ with covariance $\Sigma$).

#### 2. Dimensional check (why this is scalar)

1. $\delta = x - y$ is $n \times 1$.
2. $\Sigma^{-1}$ is $n \times n$; $\Sigma^{-1}\delta$ is $n \times 1$.
3. $\delta^T (\Sigma^{-1}\delta)$ is $(1 \times n) \cdot (n \times 1) = 1 \times 1$, i.e. a scalar.

So the expression makes algebraic sense.

#### 3. Why Σ⁻¹ (and not just Σ)

1. If $\Sigma$ were diagonal with variances $\sigma_i^2$ on the diagonal, then "divide by variance" for each coordinate is natural:
   $$\sum_i \frac{\delta_i^2}{\sigma_i^2}.$$
   Writing that in matrix form gives $\delta^T \Sigma^{-1} \delta$ when $\Sigma = \operatorname{diag}(\sigma_i^2)$.
2. For non-diagonal $\Sigma$ (correlations between features), $\Sigma^{-1}$ generalizes the "divide by variance" idea while also accounting for correlations (cross terms). Intuitively, directions of high variance get downweighted (large $\sigma$ → small $1/\sigma$ → smaller contribution), and correlated coordinates are adjusted so we measure independent effective displacement.

#### 4. Geometric interpretation (whitening → Euclidean length)

1. Since $\Sigma$ is symmetric positive definite, there exists an invertible square root or Cholesky factor $L$ with $\Sigma = LL^T$ ($L$ can be lower triangular).
2. Let $z = L^{-1}\delta$. Then
   $$q = \delta^T \Sigma^{-1} \delta = \delta^T (L^{-T} L^{-1}) \delta = (L^{-1}\delta)^T (L^{-1}\delta) = z^T z = \|z\|_2^2.$$
3. So $q$ is the squared Euclidean norm of $\delta$ after applying the linear transform $L^{-1}$. That transform "whitens" the data: it rescales and rotates so the covariance becomes identity. Thus $q$ measures the Euclidean squared length in whitened space.

> This is the core reason $\Sigma^{-1}$ appears.

#### 5. Spectral view

*(eigen-decomposition, component contributions)*

1. Eigen-decompose $\Sigma = Q \Lambda Q^T$ with orthogonal $Q$ and diagonal $\Lambda = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$ ($\lambda_i > 0$).
2. Put $\delta$ in that basis: $u = Q^T\delta$ (components along eigenvectors).
3. Then
   $$q = u^T \Lambda^{-1} u = \sum_i \frac{u_i^2}{\lambda_i}.$$
4. **Interpretation:** each component $u_i$ (projection of $\delta$ onto eigenvector $i$) contributes $u_i^2/\lambda_i$. Large $\lambda_i$ (direction of large variance) reduces that component's contribution; small $\lambda_i$ amplifies it.

#### 6. Illustrative 2×2 numerical example (detailed arithmetic)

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

#### 7. Practical computation (do NOT invert Σ explicitly)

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

#### 8. Effects of covariance structure (intuition)

1. If features are highly correlated, $\Sigma$ has off-diagonal terms; $\Sigma^{-1}$ introduces cross terms that subtract correlated deviations so that moving along a correlated direction doesn't increase distance as much.
2. If one direction has tiny variance ($\lambda$ small), even a small projection $u_i$ produces a big $u_i^2/\lambda_i$ contribution — that direction is "important" and deviations there are rare/meaningful.
3. If $\Sigma$ has very large eigenvalues (directions with huge variance), differences in those directions contribute little to $q$.

#### 9. Connections & uses (brief)

1. $q$ appears in the exponent of multivariate Gaussian density: $p(x) \propto \exp(-\tfrac{1}{2} q)$. So $q$ quantifies how unlikely $x$ is under $\mathcal{N}(y, \Sigma)$.
2. In statistics, $q$ is used to detect outliers: large $q$ → point far from the distribution center relative to covariance.
3. In optimization, the gradient wrt $x$ is $\nabla_x q = 2\Sigma^{-1}(x - y)$. That can be used in learning algorithms.

#### 10. Handling singular or near-singular Σ

1. If $\Sigma$ is singular (some eigenvalues 0), $\Sigma^{-1}$ does not exist. Then:
   - **a)** Work in the subspace where $\Sigma$ is positive (use pseudo-inverse $\Sigma^+$ and interpret distances only in that subspace).
   - **b) Regularize:** $\Sigma_{\text{reg}} = \Sigma + \varepsilon I$ ($\varepsilon > 0$ small); then use $\Sigma_{\text{reg}}^{-1}$.
2. When sample size < dimension, empirical $\Sigma$ is often singular—use shrinkage estimators (Ledoit–Wolf, etc.) before computing Mahalanobis distances.

#### 11. Summary

1. $(x - y)^T \Sigma^{-1} (x - y)$ = squared length of $x - y$ after whitening by $\Sigma^{-1/2}$ (or equivalently $L^{-1}$ where $\Sigma = LL^T$).
2. $\Sigma^{-1}$ rescales and removes correlation, turning covariance geometry into Euclidean geometry.
3. Compute $q$ robustly via solving linear systems (Cholesky or solver) rather than explicit inversion.
4. Interpret component contribution via eigenvalues: contribution = $\sum$ (projection² / eigenvalue).

### SPD matrices and vectors

> [!abstract] ⁂
> A symmetric positive definite (SPD) matrix — such as a covariance matrix — acts on any vector in a simple way: split the vector along the matrix's orthogonal eigenvectors, stretch each part by its (positive) eigenvalue, and add the parts back. No other directions are involved. This note states that fact, explains why, and checks it on a small numerical example. Related: [[Mahalanobis distance#What eigen-decomposition means|What eigen-decomposition means]], [[Eigenvalues and the spectral theorem]].

#### ✔ FACT: An SPD matrix transforms *any* vector only through its eigenvector directions

For any SPD matrix $\Sigma$ and any vector $v$:

$$\Sigma v = \sum_i \lambda_i \langle v, e_i \rangle\, e_i$$

This states:

- $\langle v, e_i \rangle$ = projection of $v$ onto eigenvector $e_i$
- $\lambda_i$ = eigenvalue
- each component is scaled and recombined along the same eigenvector directions

This means:

- $v$ is decomposed using only the eigenvectors $e_1, \dots, e_n$
- Each part is scaled by the corresponding eigenvalue $\lambda_i$
- The output $\Sigma v$ is a mixture of those same eigenvectors and no others
- No new directions appear

> So an SPD matrix cannot create components outside its eigenvector directions.

This is true not because SPD matrices are special, but because all real symmetric matrices admit a basis of orthogonal eigenvectors. SPD matrices are a *subset* of symmetric matrices with the additional property $\lambda_i > 0$.

---

#### ✔ WHY no other directions appear?

Because symmetric matrices have orthogonal diagonalization:

$$\Sigma = Q \Lambda Q^T$$

Where:

- $Q$ is an orthonormal basis (eigenvectors)
- $\Lambda$ is diagonal (eigenvalues)

So:

$$\Sigma v = Q \Lambda Q^T v$$

Meaning:

1. $Q^T v$ → expresses $v$ entirely in the eigenvector basis
2. $\Lambda (Q^T v)$ → scales each eigen-basis component
3. $Q(\dots)$ → recombines those eigenvectors, still only using eigenvectors

At no point does the matrix introduce a direction outside the span of the eigenvectors — because the eigenvectors *already* form the entire basis of $\mathbb{R}^n$.

---

#### ✔ Very simple analogy

Think of eigenvectors as "the native axes" of the matrix. Any vector you feed the matrix gets translated into that coordinate system, stretched along those axes, and then translated back.

So the transformation always stays inside that eigenvector system.

---

#### ✔ Important subtlety (but essential)

The output does not necessarily point purely in one eigenvector direction, unless:

- $v$ is itself an eigenvector, OR
- it has nonzero component only along one eigenvector

Usually $v$ has parts along multiple eigenvectors, so the result is a *combination* of eigen-directions:

$$\Sigma v = \lambda_1 c_1 e_1 + \lambda_2 c_2 e_2 + \dots$$

But the space of directions is limited to those eigenvectors — the matrix cannot "invent" new ones.

---

#### ✔ Tiny numeric illustration

Given:

$$e_1 = [1, 1] / \sqrt{2}, \qquad e_2 = [1, -1] / \sqrt{2}$$

Any vector $v = [a, b]$ can be written uniquely as:

$$v = c_1 e_1 + c_2 e_2$$

Then:

$$\Sigma v = \lambda_1 c_1 e_1 + \lambda_2 c_2 e_2$$

No third direction. No arbitrary mixing. Only scaled eigenvectors.

---

#### ✔ Final statement

> Any general vector multiplied by an SPD matrix is transformed ONLY by scaling its components along the eigenvectors of the SPD matrix.
> No other directions are introduced.
> This is a fundamental consequence of the fact that SPD (and all symmetric) matrices possess an orthonormal eigenbasis.

### Symmetric matrices acting on vectors

*What happens when a symmetric matrix $\Sigma$ acts on a general vector $v$ by decomposing $v$ into eigenvector components, scaling each component, and recombining.*

#### Chosen matrices and vector

$$\Sigma = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad v = \begin{bmatrix} 3 \\ 1 \end{bmatrix}$$

$\Sigma$ is symmetric. We will:

1. find eigenvectors and eigenvalues of $\Sigma$
2. express $v$ in the eigenvector basis (find coefficients)
3. scale each coefficient by its eigenvalue
4. recombine to get $\Sigma v$
5. verify by direct multiplication

#### 1. Eigen-decomposition (analytical)

Solve $\det(\Sigma - \lambda I) = 0$:

$$\begin{vmatrix} 2-\lambda & 1 \\ 1 & 2-\lambda \end{vmatrix} = (2-\lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0$$

Roots: $\lambda = 3, 1$

- Eigenvalue $\lambda_1 = 3$ → eigenvector $e_1$ proportional to $[1, 1]$
- Eigenvalue $\lambda_2 = 1$ → eigenvector $e_2$ proportional to $[1, -1]$

Normalize to unit length:

$$e_1 = \tfrac{1}{\sqrt{2}} [1, 1]^T, \qquad e_2 = \tfrac{1}{\sqrt{2}} [1, -1]^T$$

So $Q = [\, e_1 \mid e_2 \,] = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $\ \Lambda = \operatorname{diag}(3, 1)$

#### 2. Project $v$ onto eigenvectors (compute coefficients)

$$c = Q^T v \quad \text{(coordinates of } v \text{ in eigenbasis)}$$

- Compute $c_1 = e_1^T v = \frac{1}{\sqrt{2}} (3 + 1) = 4 / \sqrt{2} = 2\sqrt{2}$
- Compute $c_2 = e_2^T v = \frac{1}{\sqrt{2}} (3 - 1) = 2 / \sqrt{2} = \sqrt{2}$

So

$$v = c_1 e_1 + c_2 e_2 = (2\sqrt{2})\, e_1 + (\sqrt{2})\, e_2$$

(You can verify by recombining: $(2\sqrt{2})\cdot\frac{1}{\sqrt{2}}[1,1] + (\sqrt{2})\cdot\frac{1}{\sqrt{2}}[1,-1] = 2[1,1] + 1[1,-1] = [3,1] = v$.)

#### 3. Apply $\Sigma$ to $v$ via eigencomponents (scale each component)

$$\Sigma v = c_1 \lambda_1 e_1 + c_2 \lambda_2 e_2$$

Compute scalar multiples:

- $c_1 \lambda_1 = (2\sqrt{2}) \cdot 3 = 6\sqrt{2}$
- $c_2 \lambda_2 = (\sqrt{2}) \cdot 1 = \sqrt{2}$

Now multiply by $e_1, e_2$:

- $c_1\lambda_1 e_1 = 6\sqrt{2} \cdot \frac{1}{\sqrt{2}} [1, 1] = 6 [1, 1]$
- $c_2\lambda_2 e_2 = \sqrt{2} \cdot \frac{1}{\sqrt{2}} [1, -1] = 1 [1, -1]$

Sum:

$$\Sigma v = [6, 6] + [1, -1] = [7, 5]$$

#### 4. Direct matrix multiplication (verification)

$$\Sigma v = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 2\cdot3 + 1\cdot1 \\ 1\cdot3 + 2\cdot1 \end{bmatrix} = \begin{bmatrix} 7 \\ 5 \end{bmatrix}$$

Matches the result from eigen-decomposition: $[7, 5]$.

#### 5. Interpretation / takeaways

- **Decomposition view:** $\Sigma$ acts by (i) projecting $v$ onto principal directions (eigenvectors), (ii) scaling each projection by the corresponding eigenvalue (amount of stretch), (iii) recombining.
- **Numerically:** $v$ had large component along $e_1$ ($c_1 = 2\sqrt{2}$) and smaller along $e_2$ ($c_2 = \sqrt{2}$). Since $\lambda_1 = 3$ (larger), the $e_1$-component got amplified more ($6\sqrt{2}$ before re-normalizing), producing the final $\Sigma v = [7,5]$.
- **Geometric intuition:** $\Sigma$ stretches the space most along $e_1$ (direction $[1,1]$), so a vector with large projection on $[1,1]$ gets stretched a lot in that direction.
- This example shows explicitly "what happens when $\Sigma$ acts on a general vector": it doesn't simply scale the vector uniformly — it scales different directional components differently.

### What eigen-decomposition means

> [!abstract] ⁂
> For a symmetric matrix such as a covariance matrix, $\Sigma = Q\Lambda Q^\top$: the columns of $Q$ are orthogonal directions (eigenvectors) and $\Lambda$ holds how much $\Sigma$ stretches along each (eigenvalues). This note reads that formula geometrically — what $\Sigma$ does to a unit vector, to a general vector, and to a whole cloud of data — which is the basis of [[Principal component analysis (PCA)]] and the [[Mahalanobis distance]].

#### 1. What eigen-decomposition *means*

For a symmetric matrix like a covariance matrix $\Sigma$, eigen-decomposition says:

$$\Sigma = Q \Lambda Q^T$$

Where:

- $Q$ = matrix whose columns are eigenvectors
- $\Lambda$ = diagonal matrix of eigenvalues
- $Q^T$ = inverse of $Q$ (because $Q$ is orthogonal)

This decomposition says:

> The matrix $\Sigma$ acts on space by stretching along special directions (eigenvectors), with stretch amounts (eigenvalues).

---

#### 2. What happens when $\Sigma$ acts on a *unit vector*?

Take a unit vector $u$. Applying $\Sigma$ gives: $\Sigma u$

If $u$ happens to be an eigenvector, then:

$$\Sigma u = \lambda u$$

Meaning:

- $\Sigma$ does not rotate $u$
- It only stretches it by $\lambda$
- That direction is special because it remains on the same line

That's what eigenvectors *are*:

> Directions that $\Sigma$ scales but does not rotate.

---

#### 3. What happens when $\Sigma$ acts on a *general vector*?

A general vector $v$ is *not* an eigenvector. But $v$ can be expressed as a combination of eigenvectors:

$$v = c_1 e_1 + c_2 e_2 + \dots + c_n e_n$$

Then:

$$\Sigma v = c_1 \lambda_1 e_1 + c_2 \lambda_2 e_2 + \dots$$

Meaning:

- $\Sigma$ decomposes $v$ into its eigenvector components
- Then scales each component separately
- And adds them back

So $\Sigma$ acting on a vector = stretch along eigen-directions + recombination.

---

#### 4. What does eigen-decomposition mean when applied to a *matrix*?

When we say: $\Sigma = Q \Lambda Q^T$, we are saying:

> $\Sigma$ can be viewed as:
> 1. Rotate space so axes line up with eigenvectors (apply $Q^T$)
> 2. Scale each axis independently (apply diagonal $\Lambda$)
> 3. Rotate back to original coordinate system (apply $Q$)

This is the geometric meaning when applied to the whole matrix.

**In steps:**

1. $Q^T$ rotates your coordinate system to eigenvector coordinates
2. $\Lambda$ stretches space along each axis by $\lambda_1, \lambda_2, \dots$
3. $Q$ rotates back to original space

So $\Sigma$ is a combination of **rotation → scaling → rotation back**.

---

#### 5. Why this matters (especially for Mahalanobis distance)

Mahalanobis distance uses $\Sigma^{-1}$:

$$\Sigma^{-1} = Q \Lambda^{-1} Q^T$$

This means:

1. Rotate $\delta$ $(x-\mu)$ into eigenvector space
2. Scale each component by 1 / eigenvalue (inverse variance)
3. Rotate back
4. Compute Euclidean length

So eigen-decomposition explains:

- Why Mahalanobis distance weights directions differently
- Why correlated directions contribute less
- Why low-variance directions contribute more

Because it's computing distance after whitening the space.

---

#### 6. Shorter intuition

- **Eigenvectors** ≈ directions where $\Sigma$ acts "cleanly" (just scaling, no rotation)
- **Eigenvalues** ≈ amount of stretching
- **Eigen-decomposition** of $\Sigma$ = a recipe for understanding its entire geometric effect

The decomposition isn't only about unit vectors — it describes how $\Sigma$ transforms all vectors by breaking the transformation into simpler parts.

### Inverse covariance and its eigenvectors

$\Sigma^{-1}$ is directly related to the eigenvalues and eigenvectors of $\Sigma$, and this connection is very important to understand how Mahalanobis distance measures distance in multivariate space. Let me break it down step by step in a simple, intuitive way.

#### 1) Eigen-decomposition of $\Sigma$

Any symmetric positive definite covariance matrix $\Sigma$ can be decomposed as:

$$\Sigma = Q \Lambda Q^T$$

where:

- $Q$ is an orthogonal matrix whose columns are the eigenvectors of $\Sigma$
- $\Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n)$ is a diagonal matrix of eigenvalues ($\lambda_i > 0$)
- Geometrically: eigenvectors show the principal directions of variance, eigenvalues show the amount of variance along each direction

#### 2) Expressing $\Sigma^{-1}$ using eigenvectors and eigenvalues

Since $\Sigma$ is SPD, its inverse can be written as:

$$\Sigma^{-1} = Q \Lambda^{-1} Q^T$$

where $\Lambda^{-1} = \operatorname{diag}(1/\lambda_1, 1/\lambda_2, \dots, 1/\lambda_n)$.

**Implications:**

- The eigenvectors of $\Sigma^{-1}$ are the same as $\Sigma$
- The eigenvalues of $\Sigma^{-1}$ are the reciprocals of the eigenvalues of $\Sigma$

#### 3) Why this matters for Mahalanobis distance

Mahalanobis distance:

$$d^2 = (x - \mu)^T \Sigma^{-1} (x - \mu)$$

Using eigen-decomposition:

1. Let $\delta = x - \mu$
2. Transform into eigenvector coordinates: $y = Q^T \delta$
3. Then
   $$d^2 = \delta^T Q \Lambda^{-1} Q^T \delta = y^T \Lambda^{-1} y = \sum_{i=1}^n \frac{y_i^2}{\lambda_i}$$

**Interpretation:**

- Project $\delta$ along principal axes (eigenvectors)
- Scale by $1/\lambda_i$ (inverse variance along that axis)
- Directions with high variance (large $\lambda_i$) → contribute less
- Directions with low variance (small $\lambda_i$) → contribute more

This is exactly why Mahalanobis distance is scale- and correlation-aware.

#### 4) Geometric intuition

1. $\Sigma$ defines a multivariate ellipse (or ellipsoid in higher dimensions) of constant density around $\mu$
2. Eigenvectors: directions of the ellipsoid's axes
3. Eigenvalues: lengths of the axes ($\sqrt{\lambda_i}$)
4. $\Sigma^{-1}$ "inverts" the ellipse: long axes contribute less, short axes contribute more
5. Mahalanobis distance measures distance in this transformed space, effectively "whitening" the data

#### 5) Quick numeric example

Let $\Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix}$

- Eigenvectors: standard axes
- Eigenvalues: $\lambda_1=4$, $\lambda_2=1$
- $\Sigma^{-1} = \begin{bmatrix} 1/4 & 0 \\ 0 & 1/1 \end{bmatrix} = \begin{bmatrix} 0.25 & 0 \\ 0 & 1 \end{bmatrix}$

Point $\delta = [2,1]$:

$$d^2 = \delta^T \Sigma^{-1} \delta = 2^2 \cdot 0.25 + 1^2 \cdot 1 = 1 + 1 = 2$$

- Along axis 1 (variance=4), deviation 2 contributes only 1 (downweighted)
- Along axis 2 (variance=1), deviation 1 contributes 1 (full)

#### Summary

1. $\Sigma^{-1}$ shares eigenvectors with $\Sigma$; eigenvalues are reciprocals
2. Mahalanobis distance projects $\delta$ along principal axes and scales by 1/variance along each axis
3. This is why the distance accounts for variance and correlation naturally
4. Intuitively: $\Sigma^{-1}$ "reshapes" space so that Euclidean distance in whitened coordinates = Mahalanobis distance

### Mahalanobis distance in 2D with correlation

> [!abstract] ⁂
> A worked 2D case of the [[Mahalanobis distance]]: with standard deviations $\sigma_1, \sigma_2$ and correlation $\rho$, it writes out $d^2 = \mathbf{x}^\top \Sigma^{-1} \mathbf{x}$ term by term, to show exactly where $\rho$ enters — a cross term that discounts distance along the direction in which the two variables tend to move together. Background: [[Mahalanobis distance#Mahalanobis distance - introduction and properties|Mahalanobis distance - introduction and properties]].

#### 1. Covariance (2D), parameters

$$\Sigma = \begin{bmatrix} \sigma_1^2 & \rho\,\sigma_1\sigma_2 \\ \rho\,\sigma_1\sigma_2 & \sigma_2^2 \end{bmatrix}, \quad \text{with } -1 < \rho < 1$$

$$\det(\Sigma) = \sigma_1^2 \sigma_2^2 (1 - \rho^2)$$

$$\Sigma^{-1} = \frac{1}{\sigma_1^2 \sigma_2^2 (1 - \rho^2)} \begin{bmatrix} \sigma_2^2 & -\rho\,\sigma_1\sigma_2 \\ -\rho\,\sigma_1\sigma_2 & \sigma_1^2 \end{bmatrix}$$

#### 2. Mahalanobis squared for $x = (x_1, x_2)$ and mean 0

$$d_M^2(x) = x^T \Sigma^{-1} x$$

Compute numerator $N = x^T (\text{unscaled matrix})\, x$:

$$
\begin{aligned}
N &= x_1(\sigma_2^2 x_1 - \rho\,\sigma_1\sigma_2 x_2) + x_2(-\rho\,\sigma_1\sigma_2 x_1 + \sigma_1^2 x_2) \\
  &= \sigma_2^2 x_1^2 - 2 \rho\, \sigma_1 \sigma_2 x_1 x_2 + \sigma_1^2 x_2^2
\end{aligned}
$$

Therefore

$$d_M^2(x) = \frac{N}{\sigma_1^2 \sigma_2^2 (1 - \rho^2)}$$

Divide numerator and denominator by $\sigma_1^2 \sigma_2^2$ to expose scaled terms:

$$d_M^2(x) = \frac{1}{1 - \rho^2} \left( \frac{x_1^2}{\sigma_1^2} - \frac{2 \rho\, x_1 x_2}{\sigma_1 \sigma_2} + \frac{x_2^2}{\sigma_2^2} \right)$$

#### 3. The correlation term (exact place $\rho$ appears)

The only $\rho$-dependent pieces are:

- a) the global scale factor $1 / (1 - \rho^2)$
- b) the cross term $-2 \rho\, x_1 x_2 / (\sigma_1 \sigma_2)$

Isolated middle term (inside parentheses):

$$-\frac{2 \rho\, x_1 x_2}{\sigma_1 \sigma_2}$$

**Interpretation:**

- If $\rho > 0$ and $x_1, x_2$ have same sign, the middle term is negative and reduces $d_M^2$.
- If $\rho > 0$ and $x_1, x_2$ have opposite signs, the middle term is positive and increases $d_M^2$.
- The factor $1/(1-\rho^2)$ slightly amplifies the whole expression (important for large $|\rho|$).

#### 4. Numeric check (matches earlier example)

Let $\sigma_1 = \sigma_2 = 2$ (so variances = 4), $\rho = 3/4 = 0.75$, $x_1 = x_2 = 3$.

**Compute inside parentheses:**

- $x_1^2 / \sigma_1^2 = 9 / 4$
- $x_2^2 / \sigma_2^2 = 9 / 4$
- $-2 \rho\, x_1 x_2 / (\sigma_1 \sigma_2) = -2 \cdot 0.75 \cdot 9 / 4 = -13.5 / 4$

$$\text{Sum} = 9/4 + 9/4 - 13.5/4 = 18/4 - 13.5/4 = 4.5/4 = 18/16 = 9/8$$

(keep fractional steps below)

**Now**

$$\frac{1}{1 - \rho^2} = \frac{1}{1 - 0.75^2} = \frac{1}{1 - 0.5625} = \frac{1}{0.4375} = 16/7$$

**Thus**

$$d_M^2 = (16/7) \cdot (18/16) = 18/7$$

So $d_M = \sqrt{18/7} \approx 1.603$ (Which equals the manual result 18/7 under the square root.)

> **Final scalar formula:**
> $$d_M^2 = \frac{1}{1-\rho^2} \left(\frac{x_1^2}{\sigma_1^2} - \frac{2\rho\, x_1 x_2}{\sigma_1\sigma_2} + \frac{x_2^2}{\sigma_2^2}\right)$$

## Related

- [[Theory 07a - Proofs for note 7#10. PCA = eigen-decomposition of the covariance|PCA = eigen-decomposition of the covariance]]
- [[Theory 07 - Statistical classification#6. PCA (principal component analysis)|PCA (principal component analysis)]]
