---
type: concept
level: 3-advanced
subject: CS notes
source: programming_cookbook/notes/recurrence.txt
tags: [programming/notes, level/3-advanced]
---
# Recurrence relations

Map: [[CS notes (map)]] · Source: `programming_cookbook/notes/recurrence.txt`

> [!abstract] Overview *(added)*
> A **recurrence relation** expresses an algorithm's running time in terms of its running time on smaller inputs, e.g. merge sort's $T(n) = 2T(n/2) + n$. Solving the recurrence — by expanding it, drawing a recursion tree, or the Master Theorem — gives the closed-form complexity, here $\Theta(n \log n)$. Prerequisites: [[Complexity notations]], [[Common series]].

> [!warning] Check *(added)*
> "Total work per level is always $n^d$" holds only when $a = b^d$, as in merge sort ($a = b = 2$, $d = 1$). In general level $j$ costs $a^j (n/b^j)^d$: for Strassen ($a = 7$, $b = 2$, $d = 2$) the work grows by a factor $7/4$ per level, which is why its total is $\Theta(n^{\log_2 7})$, not $\Theta(n^2 \log n)$.

## Divide-and-conquer recurrence

For a divide-and-conquer algorithm, the recurrence is typically written as:

$$T(n) = a \cdot T(n/b) + O(n^d)$$

Where:

| Symbol | Meaning |
|---|---|
| $a$ | number of subproblems |
| $n/b$ | size of each subproblem |
| $O(n^d)$ | cost of dividing and combining at each level (outside of recursive calls) |

**1. $n^d$ represents the non-recursive work per level.** This includes operations like splitting, merging, adding, or combining subproblem results.

- Example: In Merge Sort, merging two sorted halves costs $O(n)$. Here, $d = 1$, so $n^d = n$.
- Example: In Strassen's matrix multiplication, combining matrices via addition/subtraction costs $O(n^2)$, so $d = 2$, $n^d = n^2$.

**2. $n^d$ is independent of $a$ and $b$.**

- $a$ (number of subproblems) determines how many recursive calls are made per level.
- $b$ (division factor) determines the size of each subproblem.
- $n^d$ only represents the cost of combining at the current level.

### Recursion tree example (Merge Sort)

| Level | # subproblems | Size per subproblem | Work per node | Total work per level |
|---|---|---|---|---|
| 0 | 1 | $n$ | $n$ | $n$ |
| 1 | 2 | $n/2$ | $n/2$ | $2 \cdot (n/2) = n$ |
| 2 | 4 | $n/4$ | $n/4$ | $4 \cdot (n/4) = n$ |
| ... | ... | ... | ... | ... |
| $\log_2 n$ | $n$ | 1 | 1 | $n$ |

$$\begin{aligned} T(n) &= 2\,T(n/2) + O(n) \\ T(n/2) &= 2\,T(n/4) + O(n/2) \\ &\;\;\vdots \end{aligned}$$

- Total work per level is always $n^d = n$ (for Merge Sort, $d = 1$).
- The exponent $d$ is from the combining step, not the number of recursive calls.

### Another example (Strassen's matrix multiplication)

- Recurrence: $T(n) = 7T(n/2) + O(n^2)$
- $a = 7$ (number of subproblems)
- $b = 2$ (division factor)
- $d = 2$ (cost of combining matrices)
- Here $n^d = n^2$ represents the addition/subtraction cost at each level.

---

## Solving the recurrence for merge sort by induction reasoning

Recurrence: $T(n) = 2T(n/2) + n$.

For merge sort, we use the identity:

$$T(n) = 2^i \cdot T(n / 2^i) + i \cdot n$$

### Proof by induction for the merge sort expansion identity

**1. Base case ($i = 0$).** When $i = 0$ the identity becomes $T(n) = 2^0 \cdot T(n / 2^0) + 0 \cdot n = T(n) + 0$, which is trivially true.

**2. Inductive step.** Assume the identity holds for $i = k$ (inductive hypothesis): $T(n) = 2^k \cdot T(n / 2^k) + k \cdot n$. We must show it holds for $i = k + 1$.

Start from the recurrence: $T(n) = 2\,T(n/2) + n$. Apply the inductive hypothesis to the subproblem $T(n/2)$ by replacing $n$ with $n/2$ in the hypothesis:

$$\begin{aligned} T(n/2) &= 2^k \cdot T\big((n/2) / 2^k\big) + k \cdot (n/2) \\ &= 2^k \cdot T\big(n / 2^{k+1}\big) + \frac{k \cdot n}{2} \end{aligned}$$

Substitute this expression for $T(n/2)$ into the recurrence for $T(n)$:

$$\begin{aligned} T(n) &= 2 \left[ 2^k \cdot T\big(n / 2^{k+1}\big) + \frac{k \cdot n}{2} \right] + n \\ &= 2^{k+1} \cdot T\big(n / 2^{k+1}\big) + k \cdot n + n \\ &= 2^{k+1} \cdot T\big(n / 2^{k+1}\big) + (k + 1) \cdot n \end{aligned}$$

This proves the identity for $i = k + 1$. By mathematical induction the identity holds for all integers $i \ge 0$. ■

### Applying the identity until the recursion bottoms out

Choose $i$ such that $n / 2^i = 1$, i.e. $2^i = n$, so $i = \log_2 n$ (for $n$ a power of two). Substitute $i = \log_2 n$:

$$\begin{aligned} T(n) &= 2^{\log_2 n} \cdot T(1) + (\log_2 n) \cdot n \\ &= n \cdot T(1) + n \log_2 n \end{aligned}$$

If the base cost $T(1) = c$, then

$$T(n) = n \cdot c + n \log_2 n = n(\log_2 n + c)$$

which implies the asymptotic result $\boxed{T(n) = \Theta(n \log n)}$.

### Recursion tree view example for $n = 16$

| Level | # of subproblems | Size per subproblem | Work per node | Total work per level |
|---|---|---|---|---|
| 0 | 1 | 16 | 16 | 16 |
| 1 | 2 | 8 | 8 | 16 |
| 2 | 4 | 4 | 4 | 16 |
| 3 | 8 | 2 | 2 | 16 |
| 4 (leaves) | 16 | 1 | $T(1) = c$ | $16c$ |

- Total internal (merge) work = 16 + 16 + 16 + 16 = 64
- Leaf work = $16c$
- $T(16) = 16c + 64$. If $c = 1$, $T(16) = 80$.

For $n = 16$, total merge work = 64, base work = $16c$, total = $16c + 64$.

---

## Master theorem

The same pattern generalizes to the recurrence $T(n) = a\,T(n/b) + f(n)$; repeated substitution yields the general expanded form

$$T(n) = a^i \cdot T(n / b^i) + \sum_{j=0}^{i-1} a^j \cdot f(n / b^j)$$

which forms the basis for the Master Theorem.

## Topics

[[Algorithm complexity]] · [[Recursion]] · [[Sorting algorithms]] · [[Trees]]

## See also (other sources)

- [[Octrees]]
