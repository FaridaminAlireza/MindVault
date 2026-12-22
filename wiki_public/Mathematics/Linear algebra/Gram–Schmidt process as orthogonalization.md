---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_QR_decomposition.py
part_of: "[[QR decomposition]]"
tags: [math/linear-algebra, level/2-core]
---
# Gram–Schmidt process as orthogonalization

Part 2 of [[QR decomposition]] · Map: [[Linear algebra (map)]]


The Gram–Schmidt process is fundamentally a method to produce an orthonormal basis of the column space of a matrix.

## 1. Orthonormal basis → $Q$

Each column of $Q$ is a unit vector $q_j$ that is orthogonal to all the previous $q_i$ ($i<j$). So $Q$ stores the orthonormal basis of the column space of $A$.

## 2. Projections → $R$

Each entry $r_{ij} = q_i^T a_j$ is essentially the projection of $a_j$ onto the already computed orthonormal vectors. So $R$ stores the "recipe" for reconstructing the original columns from the orthonormal basis.

It is upper-triangular because when computing $q_j$, we only need projections onto $q_1 \dots q_j$.

## 3. Geometric intuition

- Step by step, you take a vector $a_j$, remove all components along the previously built orthonormal vectors (those subtractions are encoded in $R$), and normalize the residual to get the new orthonormal vector $q_j$.
- Hence, $Q$ contains the basis, $R$ contains the coordinates of the original vectors in that basis.

**So in short:**

- $Q$ = orthonormal basis
- $R$ = projections / coefficients that reconstruct the original matrix: $A = Q R$.

## QR decomposition

- In QR decomposition, we treat each **column of A** as a vector.
- Gram–Schmidt (or any QR method) constructs an orthonormal basis of the **column space** of $A$.
- $Q$ contains columns that are orthonormal vectors, and $R$ stores coefficients (projections) needed to reconstruct the original columns.
- Geometrically, we are projecting **columns** onto orthonormal directions.

## LU decomposition

- LU decomposition is conceptually **row-oriented**.
- It uses Gaussian elimination to transform $A$ into an upper-triangular matrix $U$.
- Each **row of A** is expressed in terms of previous rows using multipliers stored in $L$.
- Geometrically, we are eliminating entries **row by row**.

> **Intuition:**
> - QR → "orthonormalize the columns" → think column vectors
> - LU → "eliminate entries row by row" → think row operations

← [[QR factorization]]

## Topics

[[LU and Cholesky decomposition]] · [[Orthogonality]] · [[QR and Gram–Schmidt]]
