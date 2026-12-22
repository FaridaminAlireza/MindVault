---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_of_triangular_matrix.py
part_of: "[[Determinant properties]]"
tags: [math/linear-algebra, level/2-core]
---
# Triangular determinant: second proof example

Part 2 of [[Determinant properties]] · Map: [[Linear algebra (map)]]


*Example for the second proof*

## Pivot in Gaussian Elimination

- A **pivot** is the first nonzero element in a row (from left to right) used to eliminate entries below it in that column.
- During Gaussian elimination, we transform a matrix into row echelon form (upper triangular form).
- The determinant of a matrix equals the product of its pivots, up to sign changes if rows are swapped.
- For triangular matrices, no row swaps are needed, so the determinant = product of diagonal elements.

---

## Example: Triangular Matrix

Consider a 3x3 lower triangular matrix:

$$A = \begin{vmatrix} 2 & 0 & 0 \\ 3 & 4 & 0 \\ 1 & -2 & 5 \end{vmatrix}$$

We want to compute $\det(A)$ and show the determinant rule holds.

### Step 1: Identify pivots

Since $A$ is lower triangular, the pivots are the diagonal elements:

- Pivot 1 = $a_{11}$ = 2
- Pivot 2 = $a_{22}$ = 4
- Pivot 3 = $a_{33}$ = 5

### Step 2: Gaussian elimination (for demonstration)

We perform elimination to make entries below the diagonal zero, but they are already zero above the diagonal.

- Row 1 pivot = 2 → no elimination needed (row 2 and 3 already have zeros above column 1 in upper triangular form, but let's simulate). Eliminate below pivot:
  - row2 = row2 − (3/2)·row1 → new row2 = $[0, 4, 0]$
  - row3 = row3 − (1/2)·row1 → new row3 = $[0, -2, 5]$
- Row 2 pivot = 4 → eliminate below:
  - row3 = row3 − (−2/4)·row2 = row3 + 0.5·row2 → new row3 = $[0, 0, 5]$

Now matrix is upper triangular:

$$U = \begin{vmatrix} 2 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 5 \end{vmatrix}$$

### Step 3: Determinant from pivots

Determinant = product of pivots = $2 \cdot 4 \cdot 5 = 40$

### Step 4: Verify determinant using original formula

For a lower triangular matrix, determinant = product of diagonal elements:

$$\det(A) = a_{11} \cdot a_{22} \cdot a_{33} = 2 \cdot 4 \cdot 5 = 40 \quad \text{True}$$

### Step 5: Conclusion

- The pivots in Gaussian elimination are the diagonal elements for triangular matrices.
- Gaussian elimination provides an algebraic confirmation of the rule (the determinant for triangular matrices (product of diagonal elements)).
- This method works for upper or lower triangular matrices and scales to any $n \times n$ matrix.

← [[Determinant of a triangular matrix]] · [[Determinant as product of pivots]] →

## Topics

[[Determinant]] · [[Normal distribution (topic)]]
