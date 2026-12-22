---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_svd_decomposition.py
part_of: "[[Singular value decomposition (SVD)]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Eigen-decomposition vs SVD

Part 3 of [[Singular value decomposition (SVD)]] · Map: [[Linear algebra (map)]]


*Relation between Eigen Decomposition and Singular Value Decomposition (SVD)*

## 1) Overview

Both eigen decomposition and SVD express a matrix in terms of simpler building blocks that reveal its geometric structure. They are related but not identical — eigen decomposition applies to square matrices, while SVD applies to any $m \times n$ matrix.

## 2) Eigen Decomposition

For a square matrix $A \in \mathbb{R}^{n \times n}$ (especially symmetric), if $A$ is diagonalizable, there exist:

- an orthogonal matrix $Q$ whose columns are eigenvectors of $A$,
- a diagonal matrix $\Lambda$ of eigenvalues,

such that

$$A = Q \Lambda Q^T.$$

Each eigenvector $e_i$ defines a direction in which $A$ acts by a scaling factor $\lambda_i$:

$$A e_i = \lambda_i e_i.$$

Geometrically, $A$ rotates vectors into the eigenbasis (via $Q^T$), scales them by eigenvalues ($\Lambda$), and rotates them back ($Q$).

## 3) Singular Value Decomposition (SVD)

For *any* real matrix $A \in \mathbb{R}^{m \times n}$ (not necessarily square or symmetric), we can write:

$$A = U \Sigma V^T,$$

where:

- $U \in \mathbb{R}^{m \times m}$ has orthonormal columns (left singular vectors),
- $V \in \mathbb{R}^{n \times n}$ has orthonormal columns (right singular vectors),
- $\Sigma \in \mathbb{R}^{m \times n}$ is diagonal (rectangular), with nonnegative entries $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ called singular values.

The number of nonzero singular values equals the rank of $A$.

## 4) Connection between SVD and Eigen Decomposition

SVD can be derived from the eigen decomposition of $A^TA$ and $AA^T$:

- $A^TA = V \Sigma^2 V^T$ (eigendecomposition of $A^TA$, which is symmetric positive semidefinite)
- $AA^T = U \Sigma^2 U^T$ (eigendecomposition of $AA^T$)

Thus:

- The right singular vectors (columns of $V$) are the eigenvectors of $A^TA$.
- The left singular vectors (columns of $U$) are the eigenvectors of $AA^T$.
- The singular values $\sigma_i$ are the square roots of the nonzero eigenvalues of $A^TA$ (or $AA^T$).

So SVD generalizes eigen decomposition to rectangular or non-symmetric matrices.

## 5) Geometric Meaning

- **Eigen decomposition:** $A$ acts by stretching vectors along its eigenvector directions by possibly positive or negative $\lambda_i$.
- **SVD:** $A$ acts by rotating ($V^T$), stretching by nonnegative singular values ($\Sigma$), and rotating again ($U$).

If $A$ is symmetric and positive definite:

- $U = V = Q$ (same orthonormal basis)
- $\Sigma = \Lambda$ (eigenvalues are positive)
- Then SVD reduces to the eigen decomposition $A = Q \Lambda Q^T$.

If $A$ is symmetric but not necessarily positive definite, the eigenvalues $\lambda_i$ can be negative. SVD always uses nonnegative singular values $\sigma_i = |\lambda_i|$.

## 6) In summary

| | Formula | Conditions |
|---|---|---|
| Eigen decomposition (for symmetric $A$) | $A = Q \Lambda Q^T$ | $Q^T Q = I$, $\Lambda$ diagonal (may have ± entries) |
| SVD (for any $A$) | $A = U \Sigma V^T$ | $U^T U = I$, $V^T V = I$, $\Sigma$ diagonal with nonnegative entries |

**Relation:** If $A = A^T$ and $A$ is symmetric positive semidefinite, then SVD = Eigen decomposition.

- **Eigen decomposition:** reveals how a square linear operator scales and rotates along special directions (eigenvectors).
- **SVD:** reveals how *any* linear transformation stretches and rotates space, even if it's rectangular or not symmetric.
- Both describe $A$ as "rotate → scale → rotate back," but eigen decomposition uses possibly signed eigenvalues, while SVD uses always nonnegative singular values.

← [[SVD - formula, proof and applications]] · [[Singular values]] →

## Topics

[[Eigenvalues and eigenvectors]] · [[Orthogonality]] · [[Singular value decomposition]]
