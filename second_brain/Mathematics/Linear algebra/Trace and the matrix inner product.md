---
type: concept
subject: Linear algebra
---
# Trace and the matrix inner product

Index: [[Mathematics/Linear algebra/index|Linear algebra index]]

## Key idea

### Trace of a matrix

> [!abstract] ⁂
> The **trace** of a square matrix is the sum of its diagonal entries; it also equals the sum of its eigenvalues. This note shows how the trace turns into an **inner product between matrices**, $\langle X, Y \rangle = \operatorname{tr}(X^\top Y)$ (and its weighted form $\operatorname{tr}(X^\top A Y)$), and how to read that sum through the columns of $X$ and $Y$. Related: [[Trace and the matrix inner product]], [[Trace and the matrix inner product#Trace inner product worked example|Trace inner product worked example]].

#### Concept of Trace

- For a square matrix $M$:
  $$\operatorname{trace}(M) = \text{sum of diagonal elements} = \sum_i M_{ii}$$
- Diagonal elements usually represent self-interactions, off-diagonal = cross-interactions
- Trace reduces a matrix to a single scalar while preserving key properties

---

#### Why Trace Appears in Matrix Inner Products

- For matrices $X$, $Y$ and symmetric positive-definite $A$:
  $$\langle X, Y \rangle_A = \operatorname{trace}(X^T A Y)$$
- $X^T A Y$ contains all pairwise weighted inner products between columns of $X$ and $Y$
- Trace picks out the sum of corresponding column $(X_i, Y_i)$ interactions → meaningful scalar

---

#### Example 1: 2x2 matrices, A = I

$$X = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}, \quad Y = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}, \quad A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$$

**Step 1:** Compute $X^T A Y = X^T Y$

$$X^T = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$$

$$X^T Y = \begin{bmatrix} 1\cdot3 + 2\cdot1 & 1\cdot1 + 2\cdot2 \\ 0\cdot3 + 1\cdot1 & 0\cdot1 + 1\cdot2 \end{bmatrix} = \begin{bmatrix} 5 & 5 \\ 1 & 2 \end{bmatrix}$$

**Step 2:** Take trace

$$\operatorname{trace}(X^T A Y) = 5 + 2 = 7$$

> **Interpretation:** sum of inner products of corresponding columns $(X_i, Y_i)$

---

#### Example 2: Weighted by A

$$X = \begin{bmatrix} 1 & 0 \\ 1 & 2 \end{bmatrix}, \quad Y = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}, \quad A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$$

**Step 1:** Compute $AY$

$$AY = \begin{bmatrix} 2\cdot2 + 0\cdot0 & 2\cdot1 + 0\cdot1 \\ 0\cdot2 + 3\cdot0 & 0\cdot1 + 3\cdot1 \end{bmatrix} = \begin{bmatrix} 4 & 2 \\ 0 & 3 \end{bmatrix}$$

**Step 2:** Compute $X^T (AY)$

$$X^T = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$$

$$X^T (AY) = \begin{bmatrix} 1\cdot4 + 1\cdot0 & 1\cdot2 + 1\cdot3 \\ 0\cdot4 + 2\cdot0 & 0\cdot2 + 2\cdot3 \end{bmatrix} = \begin{bmatrix} 4 & 5 \\ 0 & 6 \end{bmatrix}$$

**Step 3:** Take trace

$$\operatorname{trace}(X^T A Y) = 4 + 6 = 10$$

> **Interpretation:** weighted similarity of corresponding columns, scalar summary

---

#### Interpretation: Columns of X and Y

Let's consider:

$$X = [x_1\ \ x_2\ \ x_3], \qquad Y = [y_1\ \ y_2\ \ y_3]$$

- Each column of $X$ is a vector in some feature space
  - Could represent a data point, a signal, or a feature vector
- Each column of $Y$ is also a vector in the same dimensional space
  - Same dimension as $X$'s columns (necessary for inner products)

**Key:** $X$ and $Y$ must be compatible dimensionally.

#### How X and Y are related

There are multiple interpretations depending on context:

##### A) Matched observations (same domain)

- $X$ and $Y$ represent two versions of the same data, e.g.,
  - $X$ = measurements today
  - $Y$ = measurements yesterday
- Corresponding columns = "same observation across time or condition"
- Trace sums similarities of matching columns, giving a scalar measure of how similar $X$ and $Y$ are overall.

##### B) Features across different domains

- Suppose $X$ = features of one type, $Y$ = features of another type, but aligned meaningfully:
  - $X$ = "height, weight, age" vectors
  - $Y$ = "blood pressure, heart rate, BMI" vectors
- Corresponding columns = same sample/patient across two feature domains
- Trace sums the weighted similarities of matching samples, giving a scalar measure of correlation between the two sets.

##### C) Completely unrelated columns

- If columns are totally unrelated, the diagonal sum may not make sense
- Trace still produces a scalar, but its interpretation as "similarity" is meaningless
- Usually in practice, $X$ and $Y$ are aligned so column $i$ in $X$ corresponds to column $i$ in $Y$.

---

#### Numeric 3×3 example

$$X = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{bmatrix}, \qquad Y = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$$

- Columns are observations or feature vectors in the same domain (3D vectors)
- Column 1 of $X$ ($x_1 = [1,0,1]$) corresponds to column 1 of $Y$ ($y_1 = [2,1,0]$) → same "observation"
- Column 2 of $X$ corresponds to column 2 of $Y$ → same observation
- Column 3 → same

$$\operatorname{trace}(X^T Y) = 2 + 4 + 1 = 7$$

→ scalar summary of total similarity of corresponding observations.

---

#### Conceptual Takeaways

- Trace sums matching (diagonal) interactions, ignoring off-diagonal cross-talk
- Reduces matrix of interactions to one scalar
- Acts as a generalization of dot product for matrices
- Widely used in covariance, similarity measures, signal energy, and weighted inner products

#### Key Insight

- Columns must correspond: otherwise, trace doesn't capture meaningful similarity
- The trace sums the "like-with-like" comparisons, ignoring unrelated cross-column interactions
- This is why in statistics, ML, or signal processing, $X$ and $Y$ are aligned datasets, same observations in rows, features in columns (or vice versa depending on convention)

> **One-liner:** Trace works because it only sums matching columns; for it to be meaningful, $X$ and $Y$ must be aligned along these corresponding columns, either as observations or features across compatible domains.

## Example

### Trace inner product worked example

Let's make a fully worked-out visual-style example showing:

- $X$ and $Y$ as aligned observations
- $A$ as a weighting matrix
- Full interaction matrix $X^T A Y$
- Trace picking the diagonal (corresponding columns)

#### Example: 3×3 with weighting matrix $A$

Suppose we have 3 observations (columns) in 3D features:

$$X = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{bmatrix}, \qquad Y = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$$

Weighting (geometry) matrix:

$$A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

Diagonal of $A$ weights each feature differently: Feature 1 ×2, Feature 2 ×3, Feature 3 ×1.

---

##### Step 1: Compute $A Y$ (apply weighting)

- Column 1: $[2\cdot2 + 0\cdot1 + 0\cdot0,\ 0\cdot2 + 3\cdot1 + 0\cdot0,\ 0\cdot2 + 0\cdot1 + 1\cdot0]$ → $[4, 3, 0]$
- Column 2: $[2\cdot1 + 0\cdot3 + 0\cdot1,\ 0\cdot1 + 3\cdot3 + 0\cdot1,\ 0\cdot1 + 0\cdot3 + 1\cdot1]$ → $[2, 9, 1]$
- Column 3: $[2\cdot0 + 0\cdot1 + 0\cdot2,\ 0\cdot0 + 3\cdot1 + 0\cdot2,\ 0\cdot0 + 0\cdot1 + 1\cdot2]$ → $[0, 3, 2]$

So

$$A Y = \begin{bmatrix} 4 & 2 & 0 \\ 3 & 9 & 3 \\ 0 & 1 & 2 \end{bmatrix}$$

---

##### Step 2: Compute $X^T (A Y)$ → 3×3 interaction matrix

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

##### Step 3: Take the trace

$$\operatorname{trace}(X^T A Y) = 4 + 10 + 3 = 17$$

- Off-diagonal entries (3, 2, 5, etc.) = cross-column interactions → ignored

Scalar summary of weighted similarity = **17**

---

#### Summary

1. **Columns of $X$ and $Y$:** observations or feature vectors, aligned meaningfully
2. **$A$ matrix:** weights features (importance, geometry)
3. **$X^T A Y$:** full pairwise weighted inner-product matrix
4. **Trace:** sums only matching columns (diagonal) → total weighted similarity

> Trace is crucial because it compresses all relevant matching-column interactions into one meaningful scalar, ignoring unrelated cross-column interactions.
