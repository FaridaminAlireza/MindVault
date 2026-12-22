---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_of_triangular_matrix.py
part_of: "[[Determinant properties]]"
tags: [math/linear-algebra, level/1-foundation]
---
# Determinant of a triangular matrix

Part 1 of [[Determinant properties]] · Map: [[Linear algebra (map)]]

*Lower Triangular Matrix Determinant*

## Definition

A square matrix $A = [a_{ij}]$ of size $n \times n$ is **lower triangular** if all entries above the main diagonal are zero:

$$a_{ij} = 0 \quad \text{for all } i < j$$

**Example (3x3 lower triangular matrix):**

$$A = \begin{pmatrix} a_{11} & 0 & 0 \\ a_{21} & a_{22} & 0 \\ a_{31} & a_{32} & a_{33} \end{pmatrix}$$

## Claim

For a lower triangular matrix, the determinant is the product of the diagonal elements:

$$\det(A) = a_{11} \cdot a_{22} \cdots a_{nn} = \prod_{i=1}^{n} a_{ii}$$

## Proof by Induction

**Step 1: Base case ($n=1$)**

$A = [a_{11}]$ → $\det(A) = a_{11}$ ✓ True

**Step 2: Inductive hypothesis**

Assume true for $(n-1)\times(n-1)$ lower triangular matrix $B$:

$$\det(B) = \prod_{i=1}^{n-1} b_{ii}$$

**Step 3: Inductive step**

Consider $n \times n$ lower triangular matrix:

$$A = \begin{pmatrix} a_{11} & 0 & 0 & \dots & 0 \\ a_{21} & a_{22} & 0 & \dots & 0 \\ a_{31} & a_{32} & a_{33} & \dots & 0 \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ a_{n1} & a_{n2} & a_{n3} & \dots & a_{nn} \end{pmatrix}$$

Use cofactor expansion along the first row:

$$\det(A) = \sum_{j=1}^{n} (-1)^{1+j} a_{1j} \det(M_{1j})$$

**Step 4: Simplify using triangular structure**

- For $j>1$, $a_{1j} = 0$
- Only $j=1$ survives:
  $$\det(A) = a_{11} \cdot \det(M_{11})$$

$M_{11}$ is $(n-1)\times(n-1)$ lower triangular with diagonal elements $a_{22}, a_{33}, \dots, a_{nn}$. By inductive hypothesis:

$$\det(M_{11}) = \prod_{i=2}^{n} a_{ii}$$

**Step 5: Combine**

$$\det(A) = a_{11} \cdot \prod_{i=2}^{n} a_{ii} = \prod_{i=1}^{n} a_{ii} \quad \text{Proven} \ \blacksquare$$

---

## Quick Algebraic Proof Using Row Operations

1. Determinant is unchanged if we add a multiple of one row to another row below it.
2. In a lower triangular matrix, all entries above the diagonal are already zero.
3. No row operations are needed to create zeros above the diagonal.
4. Determinant of a triangular matrix = product of diagonal entries (because determinant is the product of pivots in Gaussian elimination).

Thus, $\det(A) = a_{11} \cdot a_{22} \cdots a_{nn}$.

[[Triangular determinant - second proof example]] →

## Topics

[[Determinant]]
