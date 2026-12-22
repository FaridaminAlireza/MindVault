---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_of_triangular_matrix.py
part_of: "[[Determinant properties]]"
tags: [math/linear-algebra, level/2-core]
---
# Row operations and the determinant

Part 4 of [[Determinant properties]] · Map: [[Linear algebra (map)]]


*Why Adding a Linear Combination of One Row to Another Row Does Not Change the Determinant?*

## Step 1: Definition

Let $A$ be an $n \times n$ matrix. Suppose we form matrix $B$ by:

$$\text{Row}_i(B) = \text{Row}_i(A) + k \cdot \text{Row}_j(A), \quad i \ne j$$

All other rows are unchanged. We want to prove $\det(B) = \det(A)$.

## Step 2: Determinant is Linear in Each Row

- Determinant is a multilinear function of rows.
- If we fix all rows except $\text{row}_i$:

$$\det(\text{row}_1, \dots, \text{row}_i + k\,\text{row}_j, \dots, \text{row}_n) = \det(\text{row}_1, \dots, \text{row}_i, \dots, \text{row}_n) + k \cdot \det(\text{row}_1, \dots, \text{row}_j, \dots, \text{row}_n)$$

(the last determinant with $\text{row}_i$ replaced by $\text{row}_j$)

## Step 3: Determinant is Zero if Two Rows Are Equal

- If two rows are identical, determinant = 0.
- In our formula, the second term becomes:
  $\det(\text{row}_1, \dots, \text{row}_j, \dots, \text{row}_n \text{ with row}_i \text{ replaced by row}_j) = 0$
  because $\text{row}_i$ and $\text{row}_j$ are now identical.

## Step 4: Combine Results

$$\det(B) = \det(\text{row}_1, \dots, \text{row}_i, \dots, \text{row}_n) + 0 \quad\Rightarrow\quad \det(B) = \det(A)$$

## Step 5: Example (3x3)

$$A = \begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{vmatrix}$$

Add $2 \cdot \text{Row1}$ to Row2 → new Row2 = $[6\ 9\ 12]$

$$B = \begin{vmatrix} 1 & 2 & 3 \\ 6 & 9 & 12 \\ 7 & 8 & 9 \end{vmatrix}$$

Check determinant: $\det(B) = \det(A) = 0$

## Step 6: Conclusion

- Adding multiples of one row to another preserves determinant.
- This is because determinant is linear in rows and vanishes when two rows are equal.
- This property is fundamental in Gaussian elimination, allowing elimination without changing determinant.

← [[Determinant as product of pivots]] · [[Multilinearity of the determinant]] →

## Topics

[[Determinant]]
