---
type: concept
subject: Linear algebra
---
# Singular value decomposition (SVD)

Index: [[Mathematics/Linear algebra/index|Linear algebra index]]

## Key idea

### Eigen-decomposition vs SVD

*Relation between Eigen Decomposition and Singular Value Decomposition (SVD)*

#### 1) Overview

Both eigen decomposition and SVD express a matrix in terms of simpler building blocks that reveal its geometric structure. They are related but not identical — eigen decomposition applies to square matrices, while SVD applies to any $m \times n$ matrix.

#### 2) Eigen Decomposition

For a square matrix $A \in \mathbb{R}^{n \times n}$ (especially symmetric), if $A$ is diagonalizable, there exist:

- an orthogonal matrix $Q$ whose columns are eigenvectors of $A$,
- a diagonal matrix $\Lambda$ of eigenvalues,

such that

$$A = Q \Lambda Q^T.$$

Each eigenvector $e_i$ defines a direction in which $A$ acts by a scaling factor $\lambda_i$:

$$A e_i = \lambda_i e_i.$$

Geometrically, $A$ rotates vectors into the eigenbasis (via $Q^T$), scales them by eigenvalues ($\Lambda$), and rotates them back ($Q$).

#### 3) Singular Value Decomposition (SVD)

For *any* real matrix $A \in \mathbb{R}^{m \times n}$ (not necessarily square or symmetric), we can write:

$$A = U \Sigma V^T,$$

where:

- $U \in \mathbb{R}^{m \times m}$ has orthonormal columns (left singular vectors),
- $V \in \mathbb{R}^{n \times n}$ has orthonormal columns (right singular vectors),
- $\Sigma \in \mathbb{R}^{m \times n}$ is diagonal (rectangular), with nonnegative entries $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ called singular values.

The number of nonzero singular values equals the rank of $A$.

#### 4) Connection between SVD and Eigen Decomposition

SVD can be derived from the eigen decomposition of $A^TA$ and $AA^T$:

- $A^TA = V \Sigma^2 V^T$ (eigendecomposition of $A^TA$, which is symmetric positive semidefinite)
- $AA^T = U \Sigma^2 U^T$ (eigendecomposition of $AA^T$)

Thus:

- The right singular vectors (columns of $V$) are the eigenvectors of $A^TA$.
- The left singular vectors (columns of $U$) are the eigenvectors of $AA^T$.
- The singular values $\sigma_i$ are the square roots of the nonzero eigenvalues of $A^TA$ (or $AA^T$).

So SVD generalizes eigen decomposition to rectangular or non-symmetric matrices.

#### 5) Geometric Meaning

- **Eigen decomposition:** $A$ acts by stretching vectors along its eigenvector directions by possibly positive or negative $\lambda_i$.
- **SVD:** $A$ acts by rotating ($V^T$), stretching by nonnegative singular values ($\Sigma$), and rotating again ($U$).

If $A$ is symmetric and positive definite:

- $U = V = Q$ (same orthonormal basis)
- $\Sigma = \Lambda$ (eigenvalues are positive)
- Then SVD reduces to the eigen decomposition $A = Q \Lambda Q^T$.

If $A$ is symmetric but not necessarily positive definite, the eigenvalues $\lambda_i$ can be negative. SVD always uses nonnegative singular values $\sigma_i = |\lambda_i|$.

#### 6) In summary

| | Formula | Conditions |
|---|---|---|
| Eigen decomposition (for symmetric $A$) | $A = Q \Lambda Q^T$ | $Q^T Q = I$, $\Lambda$ diagonal (may have ± entries) |
| SVD (for any $A$) | $A = U \Sigma V^T$ | $U^T U = I$, $V^T V = I$, $\Sigma$ diagonal with nonnegative entries |

**Relation:** If $A = A^T$ and $A$ is symmetric positive semidefinite, then SVD = Eigen decomposition.

- **Eigen decomposition:** reveals how a square linear operator scales and rotates along special directions (eigenvectors).
- **SVD:** reveals how *any* linear transformation stretches and rotates space, even if it's rectangular or not symmetric.
- Both describe $A$ as "rotate → scale → rotate back," but eigen decomposition uses possibly signed eigenvalues, while SVD uses always nonnegative singular values.

### Singular values

*Singular Values — Explanation*

#### 1) Definition

- In Singular Value Decomposition (SVD), any $m \times n$ matrix $A$ can be decomposed as:
  $$A = U \Sigma V^T$$
  where $\Sigma$ is a diagonal matrix containing the singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r \ge 0$, with $r = \operatorname{rank}(A)$.
- Each singular value $\sigma_i$ represents the "stretching factor" along the corresponding singular vector direction: $A$ maps the right singular vector $v_i$ to the left singular vector $u_i$ scaled by $\sigma_i$:
  $$A v_i = \sigma_i u_i$$

#### 2) Intuition

- Think of $A$ as a linear transformation of space.
  - $V^T$ rotates the input space into an orthogonal basis ($v_i$ directions).
  - $\Sigma$ scales each direction by $\sigma_i$.
  - $U$ rotates/scales into the output space.
- The singular values tell you how much $A$ stretches or compresses along each principal direction.
  - Large $\sigma_i$ → direction is amplified.
  - Small $\sigma_i$ → direction is nearly collapsed (close to nullspace).

#### 3) Why they are called "singular values"

- The term comes from classical matrix theory:
  - For a square matrix, eigenvalues characterize intrinsic scaling along eigenvectors.
  - For non-square matrices, there may not be eigenvalues, but we can still find intrinsic scaling factors.
  - These scaling factors ($\sigma_i$) are "special" or "singular" because they reveal the essential action of $A$ on input space.
- More formally:
  - Singular values are the square roots of the eigenvalues of $A^T A$ (or $AA^T$):
    $$\sigma_i = \sqrt{\lambda_i}, \quad \text{where } A^T A\, v_i = \lambda_i v_i$$
  - Since they arise from a symmetric positive semi-definite matrix ($A^T A$), they are always non-negative.

#### 4) Properties

- **Non-negative:** $\sigma_i \ge 0$
- **Ordered:** $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r$
- Number of non-zero $\sigma_i$ = $\operatorname{rank}(A)$
- **Condition number:** $\operatorname{cond}(A) = \sigma_{\max} / \sigma_{\min}$ (measures numerical stability)
- **Frobenius norm:** $\|A\|_F = \sqrt{\sum \sigma_i^2}$

#### 5) Applications

- **Low-rank approximation:** keep top $k$ singular values/vectors.
- **PCA:** singular values indicate importance of each principal component.
- **Pseudoinverse:** singular values used to invert $A$ stably.
- **Image compression:** smaller singular values can be dropped to reduce data.

## Example

### SVD - explanation and examples

![[svd_steps.png|560]]
*Figure: The SVD splits any matrix into rotate, stretch, rotate: Vᵀ turns the circle, Σ stretches it by the singular values (2.29, 0.87) along the axes, and U turns the ellipse into place. Red and green show where e₁ and e₂ go.*

> [!warning] ⁂ !
> Section 6 writes $\lVert A - A \rVert_F = 1.3\times10^{-15}$; it presumably means the reconstruction error $\lVert A - U\Sigma V^\top \rVert_F$.

*Singular Value Decomposition (SVD) — Explanation and Examples*

#### 1) What is SVD?

SVD factors any real (or complex) $m \times n$ matrix $A$ into three matrices:

$$A = U \Sigma V^T$$

where:

- $U$ is an $m \times r$ matrix with orthonormal columns (left singular vectors).
- $\Sigma$ (Sigma) is an $r \times r$ diagonal matrix with non-negative singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r$.
- $V$ is an $n \times r$ matrix with orthonormal columns (right singular vectors); $V^T$ is $r \times n$.
- $r = \operatorname{rank}(A)$. If you compute full SVD, $U$ is $m \times m$, $\Sigma$ is $m \times n$, $V^T$ is $n \times n$.

**Intuition:**

- $V^T$ maps input coordinates into an orthonormal basis (right singular vectors).
- $\Sigma$ scales those coordinates by non-negative singular values.
- $U$ maps the scaled coordinates into the output space (left singular vectors).

> So $A$ acts like: rotate ($V^T$) → scale ($\Sigma$) → rotate ($U$).

#### 2) Relationship to QR and spectral decomposition

- **QR factorization** expresses $A = QR$ with $Q$ orthonormal and $R$ upper-triangular; it is primarily useful for solving linear systems and computing eigenvalues.
- **Spectral (eigendecomposition)** is for square symmetric matrices: $A = Q \Lambda Q^T$ where $\Lambda$ is diagonal of eigenvalues.
- For any $A$, $A^T A$ is symmetric positive semi-definite; the eigen-decomposition of $A^T A$ gives $V$ and the squared singular values:
  $$A^T A = V \Lambda V^T \quad \text{where } \Lambda = \Sigma^2 \text{ (diagonal of } \sigma_i^2)$$
  Thus computing eigenvectors/values of $A^T A$ is a standard way to obtain $V$ and $\sigma_i$.
- SVD generalises spectral decomposition to non-square matrices and yields optimal low-rank approximations (Eckart–Young theorem).

#### 3) How to compute SVD step-by-step (conceptually)

1. Form $B = A^T A$ (an $n \times n$ symmetric matrix).
2. Find eigenvalues $\lambda_i$ and orthonormal eigenvectors $v_i$ of $B$. Arrange $\lambda_i$ in descending order.
3. Singular values $\sigma_i = \sqrt{\lambda_i}$ (non-negative).
4. Set columns of $V$ to the eigenvectors $v_i$.
5. For each $\sigma_i > 0$, compute $u_i = \frac{1}{\sigma_i} A v_i$. These form columns of $U$.
6. If you need full $U$ ($m \times m$), fill remaining $u$ vectors to an orthonormal basis of $\mathbb{R}^m$.

#### 4) Applications (short list with brief notes)

- **Principal Component Analysis (PCA):** compute PCA by SVD of mean-centered data matrix.
- **Low-rank approximation / compression:** keep top $k$ singular values/vectors to approximate $A$ (best rank-$k$ approximation).
- **Pseudoinverse (Moore–Penrose):** $A^+ = V \Sigma^+ U^T$, where $\Sigma^+$ inverts non-zero singular values.
- **Solving linear least squares** (including rank-deficient): use SVD to get stable solutions.
- **Image compression:** approximate image matrix by low-rank SVD.
- **Latent Semantic Indexing (text):** low-rank SVD of term-document matrix finds latent concepts.
- **Recommender systems:** matrix factorization uses truncated SVD-like decompositions.
- **Condition number and numerical stability:** $\operatorname{cond}(A) = \sigma_{\max} / \sigma_{\min}$.

#### 5) Numerical example (step-by-step with concrete numbers)

Matrix $A$ ($3 \times 2$):

$$A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{bmatrix}$$

Compute SVD numerically (using `numpy.linalg.svd`):

**Singular values ($\sigma_i$):**

- $\sigma_1 = 9.52551809$
- $\sigma_2 = 0.51430058$

**Sigma ($\Sigma$) (diagonal):**

$$\Sigma = \begin{bmatrix} 9.52551809 & 0 \\ 0 & 0.51430058 \end{bmatrix}$$

**$V^T$** (right singular vectors, rows are $v_i^T$):

$$V^T = \begin{bmatrix} -0.61962948 & -0.78489445 \\ -0.78489445 & 0.61962948 \end{bmatrix}$$

**$V$** (columns are right singular vectors):

$$V = \begin{bmatrix} -0.61962948 & -0.78489445 \\ -0.78489445 & 0.61962948 \end{bmatrix}$$

**$U$** (left singular vectors, columns are $u_i$):

$$U = \begin{bmatrix} -0.2298477 & 0.88346102 \\ -0.52474482 & 0.24078249 \\ -0.81964194 & -0.40189603 \end{bmatrix}$$

**Check reconstruction:** $U \Sigma V^T$ equals $A$ (numerically):

$$\begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{bmatrix}$$

**Numerical check** (max absolute error between $A$ and reconstructed $A$):

- max_abs_error = 8.881784197001e-16

#### 6) Low-rank approximation example (rank-1 truncation)

- Keep only the largest singular value $\sigma_1$ and corresponding $u_1$, $v_1$.
- $A_1 = \sigma_1 u_1 v_1^T$ (outer product)

**$A_1$ (rank-1 approximation):**

$$A_1 = \begin{bmatrix} 1.35662819 & 1.71846235 \\ 3.09719707 & 3.92326845 \\ 4.83776596 & 6.12807454 \end{bmatrix}$$

**Frobenius norm errors:**

- $\|A - A\|_F = 1.275549143318\text{e-}15$
- $\|A - A_1\|_F = 5.143005806586\text{e-}01$

#### 7) Practical tips and notes

- Use robust library implementations (LAPACK-backed numpy/scipy) rather than forming $A^T A$ explicitly when numerical stability matters.
- Small singular values indicate directions where $A$ compresses information (near nullspace).
- Truncating small singular values is a form of regularization (implicit denoising).
- For very large sparse matrices, use iterative methods (e.g., randomized SVD, ARPACK) to compute only a few largest singular values/vectors.

#### 8) References and further reading (keywords to search)

- Eckart–Young theorem, Moore–Penrose pseudoinverse, randomized SVD, latent semantic indexing, PCA via SVD.

## Proof / derivation

### SVD - formula, proof and applications

*Singular Value Decomposition (SVD) — Formula, Proof, and Applications*

#### 1) Overview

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

#### 2) Formula summary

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

#### 3) Proof (derivation of SVD)

##### Step 1 — Start with AᵀA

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

##### Step 2 — Define singular values

$$\sigma_i = \sqrt{\lambda_i}.$$

##### Step 3 — Define left singular vectors

For each nonzero $\sigma_i$, define

$$u_i = \frac{1}{\sigma_i} A v_i.$$

Then:

- $u_i$ are unit vectors, because
  $$\|u_i\|^2 = \frac{1}{\sigma_i^2} v_i^TA^TA v_i = \frac{1}{\sigma_i^2} \lambda_i = 1.$$
- $u_i$ are orthonormal, because
  $$u_i^T u_j = \frac{1}{\sigma_i\sigma_j} v_i^TA^T A v_j = 0 \text{ for } i \ne j.$$

###### Explanation of why u_i are orthonormal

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

##### Step 4 — Form the matrices

Let $V = [v_1\ v_2\ \dots\ v_n]$, $U = [u_1\ u_2\ \dots\ u_m]$, and $\Sigma$ be diagonal with entries $\sigma_i$.

Then:

$$A v_i = \sigma_i u_i \quad \text{for } i = 1..r,$$

and equivalently in matrix form:

$$AV = U\Sigma.$$

Multiplying both sides by $V^T$ gives:

$$A = U \Sigma V^T.$$

This completes the proof.

#### 4) Geometric interpretation

SVD describes $A$ as a composition of three geometric transformations:

$$x \longrightarrow (V^T) \longrightarrow (\Sigma) \longrightarrow (U)$$

1. $V^T$: rotates or changes coordinates to align with the right singular vectors.
2. $\Sigma$: scales each coordinate axis by its singular value $\sigma_i$.
3. $U$: rotates the result into the space spanned by the left singular vectors.

> Thus, $A$ acts as a rotation, followed by anisotropic scaling, followed by another rotation.

---

#### 5) Applications of SVD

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

#### 6) Summary table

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

#### 7) Key takeaways

- Eigen decomposition applies only to square matrices; SVD works for any matrix.
- SVD generalizes eigen decomposition: when $A$ is symmetric and positive semidefinite, $U = V$ and $\Sigma = \Lambda$.
- SVD reveals the geometric and numerical structure of $A$: directions, scaling, rank, and stability.
- In the eigenbasis of $A^TA$, $A$ acts by stretching space along orthogonal directions defined by $V$.

*End of explanation.*

## Related

- [[Theory 07a - Proofs for note 7#10. PCA = eigen-decomposition of the covariance|PCA = eigen-decomposition of the covariance]]
