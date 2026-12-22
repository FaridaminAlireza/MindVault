---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_svd_decomposition.py
part_of: "[[Singular value decomposition (SVD)]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Singular values

Part 4 of [[Singular value decomposition (SVD)]] · Map: [[Linear algebra (map)]]


*Singular Values — Explanation*

## 1) Definition

- In Singular Value Decomposition (SVD), any $m \times n$ matrix $A$ can be decomposed as:
  $$A = U \Sigma V^T$$
  where $\Sigma$ is a diagonal matrix containing the singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r \ge 0$, with $r = \operatorname{rank}(A)$.
- Each singular value $\sigma_i$ represents the "stretching factor" along the corresponding singular vector direction: $A$ maps the right singular vector $v_i$ to the left singular vector $u_i$ scaled by $\sigma_i$:
  $$A v_i = \sigma_i u_i$$

## 2) Intuition

- Think of $A$ as a linear transformation of space.
  - $V^T$ rotates the input space into an orthogonal basis ($v_i$ directions).
  - $\Sigma$ scales each direction by $\sigma_i$.
  - $U$ rotates/scales into the output space.
- The singular values tell you how much $A$ stretches or compresses along each principal direction.
  - Large $\sigma_i$ → direction is amplified.
  - Small $\sigma_i$ → direction is nearly collapsed (close to nullspace).

## 3) Why they are called "singular values"

- The term comes from classical matrix theory:
  - For a square matrix, eigenvalues characterize intrinsic scaling along eigenvectors.
  - For non-square matrices, there may not be eigenvalues, but we can still find intrinsic scaling factors.
  - These scaling factors ($\sigma_i$) are "special" or "singular" because they reveal the essential action of $A$ on input space.
- More formally:
  - Singular values are the square roots of the eigenvalues of $A^T A$ (or $AA^T$):
    $$\sigma_i = \sqrt{\lambda_i}, \quad \text{where } A^T A\, v_i = \lambda_i v_i$$
  - Since they arise from a symmetric positive semi-definite matrix ($A^T A$), they are always non-negative.

## 4) Properties

- **Non-negative:** $\sigma_i \ge 0$
- **Ordered:** $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r$
- Number of non-zero $\sigma_i$ = $\operatorname{rank}(A)$
- **Condition number:** $\operatorname{cond}(A) = \sigma_{\max} / \sigma_{\min}$ (measures numerical stability)
- **Frobenius norm:** $\|A\|_F = \sqrt{\sum \sigma_i^2}$

## 5) Applications

- **Low-rank approximation:** keep top $k$ singular values/vectors.
- **PCA:** singular values indicate importance of each principal component.
- **Pseudoinverse:** singular values used to invert $A$ stably.
- **Image compression:** smaller singular values can be dropped to reduce data.

← [[Eigen-decomposition vs SVD]]

## Topics

[[Eigenvalues and eigenvectors]] · [[Principal component analysis]] · [[Singular value decomposition]] · [[Span and rank (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
