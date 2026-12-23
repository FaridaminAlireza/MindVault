---
type: concept
subject: CS notes
---
# Complexity notations

Index: [[Programming/CS notes/index|CS notes]]

![[complexity_growth.png|560]]
*Figure: Growth of common complexity classes: for n = 20, log₂ n ≈ 4.3, n log n ≈ 86, n² = 400 and 2ⁿ ≈ 1 million, which is why the class matters more than constant factors for large inputs.*

> [!abstract] ⁂
> Complexity notations describe how an algorithm's running time or memory grows as the input size $n$ grows, ignoring constants and machine details. They let you compare algorithms before running them: an $O(n \log n)$ sort beats an $O(n^2)$ one for large $n$, whatever the hardware. Related: [[Recurrence relations]], [[Common series]].

## Asymptotic notations

Asymptotic notations are mathematical tools used to describe the time complexity or growth rate of algorithms. They help analyze how the running time or space requirement of an algorithm changes with the input size $n$.

There are three main asymptotic notations.

## 1. Big O notation — $O(f(n))$

**Meaning:** Describes the upper bound of an algorithm's growth rate. It gives the worst-case scenario — the maximum time or space an algorithm can take.

**Example:**

```cpp
for (int i = 0; i < n; i++) {
    cout << i;
}
```

This loop runs $n$ times → $O(n)$.

**Another example:**

```cpp
for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
        cout << i << j;
    }
}
```

This nested loop runs $n \cdot n$ times → $O(n^2)$.

**Summary:**

| Growth | Notation |
|---|---|
| Constant time | $O(1)$ |
| Linear time | $O(n)$ |
| Quadratic time | $O(n^2)$ |
| Logarithmic time | $O(\log n)$ |

## 2. Omega notation — $\Omega(f(n))$

**Meaning:** Describes the lower bound of an algorithm's growth rate. It gives the best-case scenario — the minimum time an algorithm will take.

**Example:**

```cpp
for (int i = 0; i < n; i++) {
    cout << i;
}
```

This loop always runs $n$ times → $\Omega(n)$.

**Another example:** In a linear search of an element in an array:

- Best case: element is found at the first position → $\Omega(1)$
- Worst case: element is at the end → $O(n)$

## 3. Theta notation — $\Theta(f(n))$

**Meaning:** Describes the tight bound — when the algorithm's running time is both upper and lower bounded by the same function. It gives the exact growth rate; this is not the same as the average case. ⁂✓

**Example:**

```cpp
for (int i = 0; i < n; i++) {
    cout << i;
}
```

This loop runs exactly $n$ times in all cases → $\Theta(n)$.

## Comparison summary

| Notation | Represents | Meaning | Example |
|---|---|---|---|
| $O(f(n))$ | Upper bound | grows at most like $f(n)$ | $O(n^2)$ ⁂✓ |
| $\Omega(f(n))$ | Lower bound | grows at least like $f(n)$ | $\Omega(n)$ |
| $\Theta(f(n))$ | Tight bound | grows exactly like $f(n)$ | $\Theta(n \log n)$ |

## Example summary table

| Algorithm | Best case | Worst case | Average case |
|---|---|---|---|
| Linear search | $\Theta(1)$ | $\Theta(n)$ | $\Theta(n)$ |
| Binary search | $\Theta(1)$ | $\Theta(\log n)$ | $\Theta(\log n)$ |
| Bubble sort | $\Theta(n)$\* | $\Theta(n^2)$ | $\Theta(n^2)$ |
| Merge sort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ |

\* For the version that stops when a pass makes no swaps.

Each case (best, worst, average) is its own function of $n$, and each can be described with $O$, $\Omega$ or $\Theta$; here every bound is tight, so $\Theta$ is used throughout.

## Key idea

> Asymptotic notation ignores constants and lower-order terms because they have little effect as $n$ becomes large.

**Example:**

$$T(n) = 3n^2 + 5n + 10 \;\rightarrow\; O(n^2)$$

As $n$ grows, $n^2$ dominates the growth, so constant factors (3, 5, 10) are ignored.

