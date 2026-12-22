---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_svd_decomposition.py
part_of: "[[Singular value decomposition (SVD)]]"
tags: [math/linear-algebra, level/3-advanced]
---
# SVD: formula, proof and applications

Part 2 of [[Singular value decomposition (SVD)]] · Map: [[Linear algebra (map)]]


*Singular Value Decomposition (SVD) — Formula, Proof, and Applications*

## 1) Overview

The Singular Value Decomposition (SVD) is one of the most powerful and general matrix factorizations in linear algebra. It works for any real (or complex) matrix $A \in \mathbb{R}^{m \times n}$, regardless of whether $A$ is square, rectangular, invertible, or singular.

It expresses $A$ as the product of three matrices:

$$A = U \Sigma V^T$$

where:

- $U \in \mathbb{R}^{m \times m}$ is orthogonal ($U^TU = I_m$),
- $V \in \mathbb{R}^{n \times n}$ is orthogonal ($V^TV = I_n$),
- $\Sigma \in \mathbb{R}^{m \times n}$ is diagonal (rectangular) with nonnegative diagonal entries:
  $$\Sigma = \operatorname{diag}(\sigma_1, \sigma_2, \dots, \sigma_r), \quad \text{where } \sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0.$$
  These $\sigma_i$ are called *singular values* of $A$.

If $m \ne n$, $\Sigma$ contains extra rows or columns of zeros to match $A$'s shape.

---

## 2) Formula summary

$A = U \Sigma V^T$, or equivalently:

- Columns of $U$ are *left singular vectors* (orthonormal basis of $\mathbb{R}^m$).
- Columns of $V$ are *right singular vectors* (orthonormal basis of $\mathbb{R}^n$).
- Singular values $\sigma_i$ describe how much $A$ stretches the direction of each right singular vector $v_i$.

Equivalently:

$$A v_i = \sigma_i u_i, \qquad A^T u_i = \sigma_i v_i$$

Hence:

- $u_i$ is an eigenvector of $AA^T$ with eigenvalue $\sigma_i^2$
- $v_i$ is an eigenvector of $A^TA$ with eigenvalue $\sigma_i^2$

Thus:

$$A^TA = V \Sigma^2 V^T, \qquad AA^T = U \Sigma^2 U^T$$

## 3) Proof (derivation of SVD)

### Step 1 — Start with AᵀA

$A^TA$ is always symmetric and positive semidefinite.

**Symmetry.** A matrix $B$ is symmetric if it is equal to its own transpose, i.e., $B^T = B$. We can prove that $A^TA$ is symmetric using the property that $(XY)^T = Y^TX^T$ and $(X^T)^T = X$:

$$(A^TA)^T = A^T (A^T)^T = A^TA$$

Since $(A^TA)^T = A^TA$, the matrix $A^TA$ is always symmetric.

**Positive Semidefinite.** A symmetric matrix $B$ is positive semidefinite if for any non-zero vector $x$, the quadratic form $x^TBx \ge 0$. We can prove this for $A^TA$:

$$x^T (A^TA) x = (x^TA^T) Ax = (Ax)^T (Ax)$$

The expression $(Ax)^T(Ax)$ represents the dot product (or squared L2 norm) of the vector $Ax$ with itself, which is always greater than or equal to zero for any real vector $x$:

$$x^T A^TA x = \|Ax\|^2 \ge 0$$

Thus, $A^TA$ is always positive semidefinite.

By the spectral theorem, there exists an orthonormal basis $\{v_1, \dots, v_n\}$ such that:

$$A^TA v_i = \lambda_i v_i, \quad \text{with } \lambda_i \ge 0.$$

Let the eigenvalues be ordered $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n \ge 0$.

### Step 2 — Define singular values

$$\sigma_i = \sqrt{\lambda_i}.$$

### Step 3 — Define left singular vectors

For each nonzero $\sigma_i$, define

$$u_i = \frac{1}{\sigma_i} A v_i.$$

Then:

- $u_i$ are unit vectors, because
  $$\|u_i\|^2 = \frac{1}{\sigma_i^2} v_i^TA^TA v_i = \frac{1}{\sigma_i^2} \lambda_i = 1.$$
- $u_i$ are orthonormal, because
  $$u_i^T u_j = \frac{1}{\sigma_i\sigma_j} v_i^TA^T A v_j = 0 \text{ for } i \ne j.$$

#### Explanation of why u_i are orthonormal

$u_i = (1/\sigma_i) A v_i$, where $v_i$ are right singular vectors and $\sigma_i > 0$. We want to show that the $u_i$ are orthonormal, i.e., $u_i^T u_j = \delta_{ij}$ (1 if $i=j$, 0 otherwise).

**Step 1: Write the inner product of $u_i$ and $u_j$**

$$
\begin{aligned}
u_i^T u_j &= \left(\tfrac{1}{\sigma_i} A v_i\right)^T \left(\tfrac{1}{\sigma_j} A v_j\right) \\
&= \frac{1}{\sigma_i \sigma_j} (v_i^T A^T)(A v_j) \\
&= \frac{1}{\sigma_i \sigma_j} v_i^T (A^T A) v_j
\end{aligned}
$$

**Step 2: Use the eigen-decomposition property of $A^TA$**

- By definition, $v_i$ are eigenvectors of $A^TA$: $A^TA v_i = \sigma_i^2 v_i$
- Similarly, $A^TA v_j = \sigma_j^2 v_j$

**Step 3: Substitute into the inner product**

$$u_i^T u_j = \frac{1}{\sigma_i \sigma_j} v_i^T (\sigma_j^2 v_j) = \frac{\sigma_j}{\sigma_i} v_i^T v_j$$

**Step 4: Use orthonormality of $v_i$**

- The $v_i$ vectors are orthonormal: $v_i^T v_j = \delta_{ij}$ (1 if $i=j$, 0 if $i \ne j$)
- Therefore:
  $$u_i^T u_j = \frac{\sigma_j}{\sigma_i} \delta_{ij}$$

**Step 5:**

- For $i = j$, $u_i^T u_i = (\sigma_i / \sigma_i) \cdot 1 = 1$
- For $i \ne j$, $u_i^T u_j = (\sigma_j / \sigma_i) \cdot 0 = 0$

> **Conclusion:** The $u_i$ are orthonormal as claimed.

### Step 4 — Form the matrices

Let $V = [v_1\ v_2\ \dots\ v_n]$, $U = [u_1\ u_2\ \dots\ u_m]$, and $\Sigma$ be diagonal with entries $\sigma_i$.

Then:

$$A v_i = \sigma_i u_i \quad \text{for } i = 1..r,$$

and equivalently in matrix form:

$$AV = U\Sigma.$$

Multiplying both sides by $V^T$ gives:

$$A = U \Sigma V^T.$$

This completes the proof.

## 4) Geometric interpretation

SVD describes $A$ as a composition of three geometric transformations:

$$x \longrightarrow (V^T) \longrightarrow (\Sigma) \longrightarrow (U)$$

1. $V^T$: rotates or changes coordinates to align with the right singular vectors.
2. $\Sigma$: scales each coordinate axis by its singular value $\sigma_i$.
3. $U$: rotates the result into the space spanned by the left singular vectors.

> Thus, $A$ acts as a rotation, followed by anisotropic scaling, followed by another rotation.

---

## 5) Applications of SVD

**a) Dimensionality reduction / PCA**

- The top singular vectors capture the directions of maximum variance in data.
- In PCA, we use the SVD of the centered data matrix $X$: $X = U \Sigma V^T$, and project onto the top $k$ singular vectors.

**b) Low-rank approximation**

- Best rank-$k$ approximation (in Frobenius or 2-norm) of $A$ is:
  $$A_k = \sum_{i=1}^k \sigma_i u_i v_i^T.$$
- Eckart–Young theorem: $A_k$ minimizes $\|A - B\|_F$ over all rank-$k$ matrices $B$.

**c) Solving least squares problems**

- For $Ax \approx b$, the minimum-norm least squares solution is:
  $$x = \sum_{i=1}^r \frac{u_i^T b}{\sigma_i} v_i.$$

**d) Computing pseudo-inverses**

- The Moore–Penrose pseudoinverse is:
  $$A^+ = V \Sigma^+ U^T,$$
  where $\Sigma^+$ has reciprocals of nonzero $\sigma_i$ on the diagonal.

**e) Data compression**

- In image or signal compression, small singular values can be truncated to approximate data with fewer components.

**f) Noise reduction**

- In signal processing or statistics, small singular values are often dominated by noise; truncating them denoises data.

---

## 6) Summary table

| Concept | Symbolic form | Meaning / Description |
|---|---|---|
| SVD formula | $A = U \Sigma V^T$ | Orthogonal–Diagonal–Orthogonal factorization |
| Singular values | $\sigma_i = \sqrt{\lambda_i(A^TA)}$ | Scaling factors of $A$ |
| Left singular vectors | $u_i$ | Eigenvectors of $AA^T$ |
| Right singular vectors | $v_i$ | Eigenvectors of $A^TA$ |
| Pseudoinverse | $A^+ = V \Sigma^+ U^T$ | Solves least squares / underdetermined systems |
| Rank of A | $r$ = number of nonzero $\sigma_i$ | Dimension of column space |
| Best rank-k approximation | $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ | Optimal compression of $A$ |

---

## 7) Key takeaways

- Eigen decomposition applies only to square matrices; SVD works for any matrix.
- SVD generalizes eigen decomposition: when $A$ is symmetric and positive semidefinite, $U = V$ and $\Sigma = \Lambda$.
- SVD reveals the geometric and numerical structure of $A$: directions, scaling, rank, and stability.
- In the eigenbasis of $A^TA$, $A$ acts by stretching space along orthogonal directions defined by $V$.

*End of explanation.*

← [[SVD - explanation and examples]] · [[Eigen-decomposition vs SVD]] →

## Topics

[[Dot product]] · [[Eigenvalues and eigenvectors]] · [[Least squares]] · [[Orthogonality]] · [[Principal component analysis]] · [[Rotation]] · [[Singular value decomposition]] · [[Span and rank (topic)]]
