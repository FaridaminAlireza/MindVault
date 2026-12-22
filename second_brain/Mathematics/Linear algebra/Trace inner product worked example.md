---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_trace_in_matrix_inner_product.py
part_of: "[[Trace and the matrix inner product]]"
tags: [math/linear-algebra, level/2-core]
---
# Trace inner product worked example

Part 2 of [[Trace and the matrix inner product]] · Map: [[Linear algebra (map)]]


Let's make a fully worked-out visual-style example showing:

- $X$ and $Y$ as aligned observations
- $A$ as a weighting matrix
- Full interaction matrix $X^T A Y$
- Trace picking the diagonal (corresponding columns)

## Example: 3×3 with weighting matrix $A$

Suppose we have 3 observations (columns) in 3D features:

$$X = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{bmatrix}, \qquad Y = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$$

Weighting (geometry) matrix:

$$A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

Diagonal of $A$ weights each feature differently: Feature 1 ×2, Feature 2 ×3, Feature 3 ×1.

---

### Step 1: Compute $A Y$ (apply weighting)

- Column 1: $[2\cdot2 + 0\cdot1 + 0\cdot0,\ 0\cdot2 + 3\cdot1 + 0\cdot0,\ 0\cdot2 + 0\cdot1 + 1\cdot0]$ → $[4, 3, 0]$
- Column 2: $[2\cdot1 + 0\cdot3 + 0\cdot1,\ 0\cdot1 + 3\cdot3 + 0\cdot1,\ 0\cdot1 + 0\cdot3 + 1\cdot1]$ → $[2, 9, 1]$
- Column 3: $[2\cdot0 + 0\cdot1 + 0\cdot2,\ 0\cdot0 + 3\cdot1 + 0\cdot2,\ 0\cdot0 + 0\cdot1 + 1\cdot2]$ → $[0, 3, 2]$

So

$$A Y = \begin{bmatrix} 4 & 2 & 0 \\ 3 & 9 & 3 \\ 0 & 1 & 2 \end{bmatrix}$$

---

### Step 2: Compute $X^T (A Y)$ → 3×3 interaction matrix

$$X^T = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 2 & 1 & 0 \end{bmatrix}$$

Compute each entry (row $i$, column $j$ = $x_i^T (A y_j)$):

| Entry | Computation | Value |
|---|---|---|
| (1,1) | $[1,0,1]\cdot[4,3,0] = 1\cdot4 + 0\cdot3 + 1\cdot0$ | 4 |
| (1,2) | $[1,0,1]\cdot[2,9,1] = 1\cdot2 + 0\cdot9 + 1\cdot1$ | 3 |
| (1,3) | $[1,0,1]\cdot[0,3,2] = 1\cdot0 + 0\cdot3 + 1\cdot2$ | 2 |
| (2,1) | $[0,1,1]\cdot[4,3,0] = 0\cdot4 + 1\cdot3 + 1\cdot0$ | 3 |
| (2,2) | $[0,1,1]\cdot[2,9,1] = 0\cdot2 + 1\cdot9 + 1\cdot1$ | 10 |
| (2,3) | $[0,1,1]\cdot[0,3,2] = 0\cdot0 + 1\cdot3 + 1\cdot2$ | 5 |
| (3,1) | $[2,1,0]\cdot[4,3,0] = 2\cdot4 + 1\cdot3 + 0\cdot0$ | 11 |
| (3,2) | $[2,1,0]\cdot[2,9,1] = 2\cdot2 + 1\cdot9 + 0\cdot1$ | 13 |
| (3,3) | $[2,1,0]\cdot[0,3,2] = 2\cdot0 + 1\cdot3 + 0\cdot2$ | 3 |

So

$$X^T A Y = \begin{bmatrix} 4 & 3 & 2 \\ 3 & 10 & 5 \\ 11 & 13 & 3 \end{bmatrix}$$

---

### Step 3: Take the trace

$$\operatorname{trace}(X^T A Y) = 4 + 10 + 3 = 17$$

- Off-diagonal entries (3, 2, 5, etc.) = cross-column interactions → ignored

Scalar summary of weighted similarity = **17**

---

## Summary

1. **Columns of $X$ and $Y$:** observations or feature vectors, aligned meaningfully
2. **$A$ matrix:** weights features (importance, geometry)
3. **$X^T A Y$:** full pairwise weighted inner-product matrix
4. **Trace:** sums only matching columns (diagonal) → total weighted similarity

> Trace is crucial because it compresses all relevant matching-column interactions into one meaningful scalar, ignoring unrelated cross-column interactions.

← [[Trace of a matrix]]

## Topics

[[Dot product]]
