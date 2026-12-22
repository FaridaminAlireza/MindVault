---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_LU_decomposition_intuition.py
tags: [math/linear-algebra, level/2-core]
---
# LU decomposition intuition

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_LU_decomposition_intuition.py`


*LU Decomposition — Intuition and Reasoning*

**Goal:** Understand $L \cdot U = A$ and why the multipliers in Gaussian elimination go into $L$.

## 1. Gaussian elimination = a sequence of linear transformations

When you perform Gaussian elimination on $A$, you're doing row operations to eliminate entries below the diagonal. Each of those row operations can be represented by multiplying $A$ by a special matrix.

**Example of a single elimination step:** Suppose you eliminate $a_{21}$ ($a_{(\text{row}=2)(\text{column}=1)}$) using the first row. Compute $m_{21} = a_{21}/a_{11}$ and do:

$$R_2 \leftarrow R_2 - m_{21} R_1$$

That's equivalent to multiplying $A$ on the left by an elimination matrix $E_1$:

$$E_1 = \begin{bmatrix} 1 & 0 & 0 \\ -m_{21} & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

Then:

$$E_1 A = A^{(1)} \quad \text{(after eliminating the first column below the pivot)}$$

---

## 2. Elimination matrices are invertible — and their inverses are easy

The inverse of $E_1$ reverses the elimination:

$$E_1^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ m_{21} & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

This inverse matrix has exactly the structure of $L$.

---

## 3. Chaining all elimination steps

For a 3×3 matrix, you perform two elimination steps:

$$E_2 E_1 A = U$$

Rearrange to get:

$$A = E_1^{-1} E_2^{-1} U$$

Let $L = E_1^{-1} E_2^{-1}$. Then:

$$A = L U$$

So, $L$ is the product of the inverses of the elimination matrices — which encode the multipliers used in elimination.

---

## 4. Why $L$ has the multipliers

Each inverse elimination matrix $E_k^{-1}$ looks like:

$$E_k^{-1} = I + m_{ik}\, e_{ik}$$

where $e_{ik}$ has 1 at (row $i$, column $k$) (and 0 elsewhere). When you multiply all such inverses, their product accumulates the multipliers $m_{ik}$ below the diagonal — exactly the entries stored in $L$.

Thus, $L$ records how much of one row was subtracted from another during elimination.

---

## 5. Checking what happens when we multiply $L \times U$

**Example:**

$$L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 7 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & 3 & 1 \\ 0 & 1 & 5 \\ 0 & 0 & -29 \end{bmatrix}$$

Compute $L \cdot U$:

**Step 1: First row of A** — Row1(L) = $[1, 0, 0]$ → Picks Row1(U) → $[2, 3, 1]$ → Matches A's first row.

**Step 2: Second row of A** — Row2(L) = $[2, 1, 0]$

$$\text{Row2}(A) = 2\times\text{Row1}(U) + 1\times\text{Row2}(U) = [4,7,7]$$

→ Matches A's second row.

**Step 3: Third row of A** — Row3(L) = $[-1, 7, 1]$

$$\text{Row3}(A) = -1\times\text{Row1}(U) + 7\times\text{Row2}(U) + 1\times\text{Row3}(U) = [-2,4,5]$$

→ Matches A's third row.

Therefore, $L \cdot U$ reconstructs $A$ exactly.

---

## 6. Intuitive Summary

| | |
|---|---|
| **Gaussian elimination** | Turns $A$ into upper-triangular $U$ by subtracting multiples of rows |
| **Multipliers** | How much of a row was subtracted — stored in $L$ |
| **$L$** | Product of inverse elimination matrices (records elimination history) |
| **$U$** | the result after elimination |
| **$A = L \times U$** | Applying all elimination inverses ($L$) to $U$ reconstructs $A$ |

## 7. Another way to see it

When you multiply $L \times U$, you're reapplying the same combinations of rows that you did during elimination — but in reverse — to rebuild $A$ exactly. Each row of $A$ is formed as a linear combination of rows of $U$, with the coefficients (multipliers) stored in $L$. That's why $L \cdot U = A$.

## Topics

[[LU and Cholesky decomposition]] · [[Normal distribution (topic)]]
