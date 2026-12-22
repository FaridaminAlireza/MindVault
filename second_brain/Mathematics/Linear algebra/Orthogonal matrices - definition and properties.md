---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_orthogonal_matrices.py
part_of: "[[Orthogonal matrices]]"
tags: [math/linear-algebra, level/2-core]
---
# Orthogonal matrices: definition and properties

Part 1 of [[Orthogonal matrices]] · Map: [[Linear algebra (map)]]


*Orthogonal Matrices — Definition, Derivation, and Properties*

## 1. Definition

**Orthogonal vectors:** Two vectors are orthogonal if their dot product is zero. In mathematical terms, for vectors $u$ and $v$,

$$u \cdot v = 0 \iff u \text{ and } v \text{ are orthogonal.}$$

**Orthonormal vectors:** Two vectors are orthonormal if they are both orthogonal and each has a magnitude (length) of 1. That is, for vectors $u$ and $v$,

$$u \cdot v = 0 \text{ and } \|u\| = \|v\| = 1 \iff u \text{ and } v \text{ are orthonormal.}$$

A square matrix $Q \in \mathbb{R}^{n \times n}$ is **orthogonal** if:

$$Q^T Q = Q Q^T = I$$

Equivalently, $Q^{-1} = Q^T$.

## 2. Geometric meaning

Orthogonal matrices preserve the Euclidean inner product, lengths, and angles. For any $x, y \in \mathbb{R}^n$:

$$(Qx) \cdot (Qy) = x \cdot y$$

Hence norms are preserved: $\|Qx\| = \|x\|$.

## 3. Deriving the orthogonality condition

Start from the requirement that a linear map $Q$ preserves inner products:

$$(Qx) \cdot (Qy) = x \cdot y \quad \text{for all } x, y \in \mathbb{R}^n.$$

Write using transpose:

$$(Qx)^T (Qy) = x^T Q^T Q y.$$

This must equal $x^T y$ for all $x, y$, therefore: $Q^T Q = I$. Thus $Q$ is orthogonal.

## 4. Column-orthonormality

Let $Q = [q_1, q_2, \dots, q_n]$ with columns $q_i \in \mathbb{R}^n$. Then

$$Q^T Q = [\, q_i^T q_j \,]_{i,j=1..n}.$$

For $Q^T Q = I$ we require:

$$q_i^T q_j = 0 \text{ if } i \ne j, \quad \text{and} \quad q_i^T q_i = 1.$$

So columns are an orthonormal set.

## 5. Row-orthonormality

Because $QQ^T = I$ also holds for orthogonal $Q$, the rows of $Q$ are orthonormal as well.

## 6. Example — 2×2 rotation

Let

$$Q = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.$$

Compute $Q^T Q$; using $\cos^2\theta + \sin^2\theta = 1$ we get $I$, so $Q$ is orthogonal. This matrix represents a rotation by angle $\theta$ (determinant +1).

## 7. Proof that orthogonal $Q$ preserves lengths and inner products

For any $x \in \mathbb{R}^n$:

$$\|Qx\|^2 = (Qx)^T (Qx) = x^T Q^T Q x = x^T x = \|x\|^2.$$

For any $x, y$:

$$(Qx)\cdot(Qy) = x^T Q^T Q y = x^T y.$$

## 8. Properties

- **Inverse:** $Q^{-1} = Q^T$.
- **Determinant:** $\det(Q) = \pm 1$. Matrices with det = +1 form the special orthogonal group $SO(n)$ (rotations).
- **Eigenvalues:** all eigenvalues $\lambda$ satisfy $|\lambda| = 1$ (for real orthogonal matrices, eigenvalues are $\pm 1$ or complex conjugate pairs on the unit circle).
- **Composition:** product of orthogonal matrices is orthogonal; the set of orthogonal matrices $O(n)$ forms a group under multiplication.
- **Orthogonal diagonalization:** symmetric matrices with an orthonormal set of eigenvectors can be diagonalized as $A = Q \Lambda Q^T$ with $Q$ orthogonal.

## 9. Constructing orthogonal matrices

- Gram-Schmidt Orthogonalization

## 10. Remarks and summary

- Orthogonal matrices represent rigid motions that preserve distances and angles: rotations, reflections, and combinations.
- To verify orthogonality numerically, check that $Q^T Q \approx I$ within numerical tolerance.
- Orthogonalization algorithms (Gram–Schmidt, modified Gram–Schmidt, QR factorization) are practical ways to derive orthogonal matrices from arbitrary matrices.

[[Gram–Schmidt orthogonalization]] →

## Topics

[[Algorithm complexity]] · [[Determinant]] · [[Dot product]] · [[Eigenvalues and eigenvectors]] · [[Orthogonality]] · [[QR and Gram–Schmidt]] · [[Rotation]]
