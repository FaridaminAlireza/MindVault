---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_svd_decomposition.py
part_of: "[[Singular value decomposition (SVD)]]"
tags: [math/linear-algebra, level/3-advanced]
---
# SVD: explanation and examples

Part 1 of [[Singular value decomposition (SVD)]] · Map: [[Linear algebra (map)]]

![[svd_steps.png|560]]
*Figure: The SVD splits any matrix into rotate, stretch, rotate: Vᵀ turns the circle, Σ stretches it by the singular values (2.29, 0.87) along the axes, and U turns the ellipse into place. Red and green show where e₁ and e₂ go.*

> [!warning] Check *(added)*
> Section 6 writes $\lVert A - A \rVert_F = 1.3\times10^{-15}$; it presumably means the reconstruction error $\lVert A - U\Sigma V^\top \rVert_F$.

*Singular Value Decomposition (SVD) — Explanation and Examples*

## 1) What is SVD?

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

## 2) Relationship to QR and spectral decomposition

- **QR factorization** expresses $A = QR$ with $Q$ orthonormal and $R$ upper-triangular; it is primarily useful for solving linear systems and computing eigenvalues.
- **Spectral (eigendecomposition)** is for square symmetric matrices: $A = Q \Lambda Q^T$ where $\Lambda$ is diagonal of eigenvalues.
- For any $A$, $A^T A$ is symmetric positive semi-definite; the eigen-decomposition of $A^T A$ gives $V$ and the squared singular values:
  $$A^T A = V \Lambda V^T \quad \text{where } \Lambda = \Sigma^2 \text{ (diagonal of } \sigma_i^2)$$
  Thus computing eigenvectors/values of $A^T A$ is a standard way to obtain $V$ and $\sigma_i$.
- SVD generalises spectral decomposition to non-square matrices and yields optimal low-rank approximations (Eckart–Young theorem).

## 3) How to compute SVD step-by-step (conceptually)

1. Form $B = A^T A$ (an $n \times n$ symmetric matrix).
2. Find eigenvalues $\lambda_i$ and orthonormal eigenvectors $v_i$ of $B$. Arrange $\lambda_i$ in descending order.
3. Singular values $\sigma_i = \sqrt{\lambda_i}$ (non-negative).
4. Set columns of $V$ to the eigenvectors $v_i$.
5. For each $\sigma_i > 0$, compute $u_i = \frac{1}{\sigma_i} A v_i$. These form columns of $U$.
6. If you need full $U$ ($m \times m$), fill remaining $u$ vectors to an orthonormal basis of $\mathbb{R}^m$.

## 4) Applications (short list with brief notes)

- **Principal Component Analysis (PCA):** compute PCA by SVD of mean-centered data matrix.
- **Low-rank approximation / compression:** keep top $k$ singular values/vectors to approximate $A$ (best rank-$k$ approximation).
- **Pseudoinverse (Moore–Penrose):** $A^+ = V \Sigma^+ U^T$, where $\Sigma^+$ inverts non-zero singular values.
- **Solving linear least squares** (including rank-deficient): use SVD to get stable solutions.
- **Image compression:** approximate image matrix by low-rank SVD.
- **Latent Semantic Indexing (text):** low-rank SVD of term-document matrix finds latent concepts.
- **Recommender systems:** matrix factorization uses truncated SVD-like decompositions.
- **Condition number and numerical stability:** $\operatorname{cond}(A) = \sigma_{\max} / \sigma_{\min}$.

## 5) Numerical example (step-by-step with concrete numbers)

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

## 6) Low-rank approximation example (rank-1 truncation)

- Keep only the largest singular value $\sigma_1$ and corresponding $u_1$, $v_1$.
- $A_1 = \sigma_1 u_1 v_1^T$ (outer product)

**$A_1$ (rank-1 approximation):**

$$A_1 = \begin{bmatrix} 1.35662819 & 1.71846235 \\ 3.09719707 & 3.92326845 \\ 4.83776596 & 6.12807454 \end{bmatrix}$$

**Frobenius norm errors:**

- $\|A - A\|_F = 1.275549143318\text{e-}15$
- $\|A - A_1\|_F = 5.143005806586\text{e-}01$

## 7) Practical tips and notes

- Use robust library implementations (LAPACK-backed numpy/scipy) rather than forming $A^T A$ explicitly when numerical stability matters.
- Small singular values indicate directions where $A$ compresses information (near nullspace).
- Truncating small singular values is a form of regularization (implicit denoising).
- For very large sparse matrices, use iterative methods (e.g., randomized SVD, ARPACK) to compute only a few largest singular values/vectors.

## 8) References and further reading (keywords to search)

- Eckart–Young theorem, Moore–Penrose pseudoinverse, randomized SVD, latent semantic indexing, PCA via SVD.

[[SVD - formula, proof and applications]] →

## Topics

[[Eigenvalues and eigenvectors]] · [[Orthogonality]] · [[Periodogram and spectrum]] · [[Principal component analysis]] · [[QR and Gram–Schmidt]] · [[Singular value decomposition]] · [[Span and rank (topic)]]
