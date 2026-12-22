---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_span_and_rank.py
part_of: "[[Span and rank]]"
tags: [math/linear-algebra, level/2-core]
---
# Span, rank and linear independence

Part 1 of [[Span and rank]] · Map: [[Linear algebra (map)]]


*Span, rank, and linear independence*

## Linear independence

Vectors are said to be **LINEARLY INDEPENDENT** if none of them can be written as a linear combination of the others.

Formally, a set of vectors $\{v_1, v_2, \dots, v_k\}$ is linearly independent if the only solution to:

$$c_1 v_1 + c_2 v_2 + \dots + c_k v_k = 0$$

is $c_1 = c_2 = \dots = c_k = 0$.

If there exists a non-zero combination (some $c_i \ne 0$) that makes the sum zero, then the vectors are **LINEARLY DEPENDENT**.

**Example:**

- $v_1 = (1, 0)$, $v_2 = (0, 1)$: These are independent because no scalar multiple of $v_1$ can produce $v_2$.
- $v_1 = (1, 2)$, $v_2 = (2, 4)$: These are dependent because $v_2 = 2 v_1$.

Linear independence is important because it tells us whether vectors add "new directions" to the space.

---

## Span

The **SPAN** of a set of vectors is the set of all possible linear combinations of those vectors.

**Mathematically:**

$$\operatorname{Span}\{v_1, v_2, \dots, v_k\} = \{\, c_1 v_1 + c_2 v_2 + \dots + c_k v_k \mid c_1, c_2, \dots, c_k \in \mathbb{R} \,\}$$

**Geometric meaning:**

- In $\mathbb{R}^2$: the span of one nonzero vector is a line through the origin.
- In $\mathbb{R}^2$: the span of two independent vectors is the whole plane.
- In $\mathbb{R}^3$: the span of three independent vectors is the whole 3D space.

**Examples:**

- **Example 1:** $v_1 = (1, 0)$, $v_2 = (0, 1)$ → $\operatorname{Span}\{v_1, v_2\}$ = all of $\mathbb{R}^2$ (the entire 2D plane)
- **Example 2:** $v_1 = (1, 2)$ → $\operatorname{Span}\{v_1\}$ = all multiples of $(1, 2)$, i.e., a line through the origin.
- **Example 3:** $v_1 = (1, 2)$, $v_2 = (2, 4)$. Since $v_2 = 2 v_1$, they are dependent → $\operatorname{Span}\{v_1, v_2\} = \operatorname{Span}\{v_1\}$ = a line.

---

## Rank

The **RANK** of a matrix is the number of linearly independent rows or columns. It tells you the dimension of the space spanned by the rows (row rank) or columns (column rank).

$$\text{Row rank} = \text{Column rank} = \operatorname{Rank}(A)$$

So:

$$\operatorname{Rank}(A) = \text{dimension of Span(columns of } A) = \text{number of independent columns.}$$

**How to find rank:**

- **Method 1: Gaussian Elimination** — Reduce the matrix to row echelon form. Count the number of non-zero rows. That count = rank.
- **Method 2:** Check independence manually for small matrices.

**Examples:**

**Example 1:** $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$

Row2 = 2 · Row1 → dependent ⇒ Only one independent row ⇒ $\operatorname{Rank}(A) = 1$ ⇒ Column span is a line in $\mathbb{R}^2$

**Example 2:** $B = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$

No row or column is a multiple of another ⇒ Both are independent ⇒ $\operatorname{Rank}(B) = 2$ ⇒ Column span = $\mathbb{R}^2$ (the whole 2D plane)

**Example 3:** $C = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{bmatrix}$

Perform row operations:

- $R_2 = R_2 - 2R_1$ → $[0, 0, 0]$
- $R_3 = R_3 - R_1$ → $[0, -1, -2]$

Now we have two non-zero rows → rank = 2. So, $\operatorname{Rank}(C) = 2$, meaning the columns (or rows) span a 2D subspace of $\mathbb{R}^3$.

---

## Relation between span, independence, and rank

- The **span** of a set of vectors tells you the "space covered".
- The **rank** tells you the DIMENSION of that span (how many independent directions it has).
- **Linear independence** determines whether adding a vector increases the span.

If you keep adding vectors:

- Each new independent vector increases the dimension of the span by 1.
- Once a vector is dependent, the span does NOT grow anymore.

**Example:** $v_1 = (1, 0)$, $v_2 = (0, 1)$, $v_3 = (1, 1)$

$\operatorname{Span}\{v_1, v_2\} = \mathbb{R}^2$. Adding $v_3$ does NOT expand it because $v_3 = v_1 + v_2$ → dependent. So Rank = 2 (two independent vectors).

[[Orthonormal sets, subspaces and bases]] →

## Topics

[[Span and rank (topic)]]
