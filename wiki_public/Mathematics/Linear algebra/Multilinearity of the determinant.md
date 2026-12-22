---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_of_triangular_matrix.py
part_of: "[[Determinant properties]]"
tags: [math/linear-algebra, level/3-advanced]
---
# Multilinearity of the determinant

Part 5 of [[Determinant properties]] · Map: [[Linear algebra (map)]]


*Multilinearity of Determinant Explained*

## Step 1: Multilinearity Definition

- Determinant is linear in each row separately.
- If we change one row as a sum of two vectors: $\text{Row}_i \to \text{Row}_i + k \cdot \text{Row}_j$
- Determinant splits into sum of two determinants:

$$\det(\text{row}_1, \dots, \text{row}_i + k\,\text{row}_j, \dots, \text{row}_n) = \underbrace{\det(\text{row}_1, \dots, \text{row}_i, \dots, \text{row}_n)}_{\text{First term: original row}_i} + \underbrace{k \cdot \det(\text{row}_1, \dots, \text{row}_j, \dots, \text{row}_n)}_{\text{Second term: linear part } k\,\text{row}_j}$$

(in the second determinant, $\text{row}_i$ is replaced by $\text{row}_j$)

## Step 2: Why the second term is zero

- In the second determinant, $\text{row}_i$ and $\text{row}_j$ are identical.
- Determinant = 0 if two rows are equal.
- So only the first term remains:

$$\det(\text{row}_1, \dots, \text{row}_i + k\,\text{row}_j, \dots, \text{row}_n) = \det(\text{row}_1, \dots, \text{row}_i, \dots, \text{row}_n)$$

This shows determinant does not change.

## Step 3: Concrete 3x3 Example

$$A = \begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{vmatrix}$$

Let's add $2 \cdot$Row1 to Row2 → new Row2 = $[6\ 9\ 12]$

$$B = \begin{vmatrix} 1 & 2 & 3 \\ 6 & 9 & 12 \\ 7 & 8 & 9 \end{vmatrix}$$

Apply multilinearity:

$$\det(B) = \det(\text{Row1}, \text{Row2} + 2\,\text{Row1}, \text{Row3}) = \det(\text{Row1}, \text{Row2}, \text{Row3}) + 2 \cdot \det(\text{Row1}, \text{Row1}, \text{Row3})$$

Second term = 0 because Row1 is repeated:

$$\det(B) = \det(\text{Row1}, \text{Row2}, \text{Row3})$$

## Step 4: Explanation

- The determinant "splits" across sums in one row.
- Any term with two identical rows = 0.
- So adding multiples of one row to another does not change the determinant.

*A visual diagram showing why adding a multiple of one row to another does not change the determinant.*

---

## Visual Diagram: Adding Multiple of One Row

Note that rows and columns are interchangeable in this geometric interpretation.

```
Original Matrix A:            Add 2 * Row1 to Row2 → Row2' = Row2 + 2*Row1

Row1  → [1 2 3]               Row1  → [1 2 3]
Row2  → [4 5 6]               Row2' → [6 9 12]
Row3  → [7 8 9]               Row3  → [7 8 9]
```

**Determinant Splitting (Multilinearity):**

$$\det(\text{Row1}, \text{Row2}', \text{Row3}) = \det(\text{Row1}, \text{Row2}, \text{Row3}) + 2 \cdot \det(\text{Row1}, \text{Row1}, \text{Row3})$$

**Check second term:** $\det(\text{Row1}, \text{Row1}, \text{Row3}) = 0$ (two identical rows)

**Result:** $\det(\text{Row1}, \text{Row2}', \text{Row3}) = \det(\text{Row1}, \text{Row2}, \text{Row3})$

**Geometric Intuition:**

- Row2 slides along direction of Row1
- Shape (parallelogram or parallelepiped) volume unchanged
- Determinant = signed volume → remains same

## Step 5: Conclusion

- Adding a multiple of one row to another
- Does not change the determinant
- Explained algebraically and geometrically

← [[Row operations and the determinant]]

## Topics

[[Determinant]]
