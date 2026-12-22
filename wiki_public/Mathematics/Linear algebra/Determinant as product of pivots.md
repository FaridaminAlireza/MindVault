---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_of_triangular_matrix.py
part_of: "[[Determinant properties]]"
tags: [math/linear-algebra, level/2-core]
---
# Determinant as product of pivots

Part 3 of [[Determinant properties]] · Map: [[Linear algebra (map)]]

> [!warning] Check *(added)*
> In the numerical example, Row3 − 0.5·Row1 $= [1-1,\; 1-0.5,\; 1-1.5] = [0,\; 0.5,\; -0.5]$, not $[0, 0, -0.5]$. The final answer $\det(A) = 0$ is still right, because rows 1 and 2 are proportional.

*Determinant = Product of Pivots in Row Echelon Form*

## Step 1: Gaussian Elimination and Row Echelon Form

Gaussian elimination transforms matrix $A$ into row echelon form $U$.

**Row echelon form properties:**

1. All zero rows are at the bottom.
2. Pivot is first nonzero element of each row.
3. Entries below each pivot are zero.

Let $p_1, p_2, \dots, p_n$ be the pivots.

## Step 2: Effect of Row Operations

Three types of row operations:

| Row operation | Effect on determinant |
|---|---|
| 1. Swap two rows | determinant changes sign |
| 2. Multiply a row by $k$ | multiplies determinant by $k$ |
| 3. Add multiple of one row to another | determinant unchanged |

Gaussian elimination uses type 3 only, except swaps.

## Step 3: Determinant of Triangular Matrix

Upper triangular matrix $U$ has zeros below pivots. Determinant = product of diagonal elements. Recursive expansion along first row gives product of pivots.

## Step 4: Combining Steps

Let $A$ be any square matrix. Apply Gaussian elimination to get $U$. Number of row swaps = $s$. Then

$$\det(A) = (-1)^s \cdot \det(U), \qquad \det(U) = \text{product of pivots} = p_1 \cdots p_n$$

If no swaps, $\det(A)$ = product of pivots.

## Step 5: Important Notes

- Triangular matrices: no swaps needed.
- Adding multiples of rows does not change determinant.
- General matrices may require swaps; include $(-1)^s$ sign.

## Step 6: Summary

- Gaussian elimination transforms $A \to U$ (upper triangular).
- Determinant changes only by row swaps or scaling.
- $\det(U)$ = product of pivots.
- $\det(A)$ = (sign from swaps) × (product of pivots).

---

## Numerical 3x3 Example

$$A = \begin{vmatrix} 2 & 1 & 3 \\ 4 & 2 & 6 \\ 1 & 1 & 1 \end{vmatrix}$$

**Step 1:** Pivot 1 = 2. Eliminate below pivot:

- Row2 = Row2 − 2·Row1 → $[0\ 0\ 0]$
- Row3 = Row3 − 0.5·Row1 → $[0\ 0\ {-0.5}]$

**Step 2:** Pivot 2 = 0 (skip or swap row2/row3). Swap row2 and row3: determinant sign changes. New row2 = $[0\ 0\ {-0.5}]$, row3 = $[0\ 0\ 0]$

**Step 3:** Pivot 3 = −0.5. Matrix is now upper triangular:

$$U = \begin{vmatrix} 2 & 1 & 3 \\ 0 & 0 & -0.5 \\ 0 & 0 & 0 \end{vmatrix}$$

**Step 4:** Determinant = product of pivots × swap sign

$$\det(A) = (-1)^1 \cdot 2 \cdot 0 \cdot (-0.5) = 0$$

← [[Triangular determinant - second proof example]] · [[Row operations and the determinant]] →

## Topics

[[Determinant]] · [[Normal distribution (topic)]]
