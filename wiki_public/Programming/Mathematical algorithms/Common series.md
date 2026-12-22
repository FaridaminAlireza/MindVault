---
type: concept
level: 2-core
subject: Mathematical algorithms
source: programming_cookbook/mathematical_alg/common_series.txt
tags: [programming/mathematical-alg, level/2-core]
---
# Common series

Map: [[Mathematical algorithms (map)]] · Source: `programming_cookbook/mathematical_alg/common_series.txt`

> [!warning] Check *(added)*
> Section 4: $1 \cdot \log 1 + 2 \cdot \log 2 + \dots + n \log n$ grows like $\Theta(n^2 \log n)$, not $O(n \log n)$. It is $\log 1 + \log 2 + \dots + \log n = \log(n!)$ that is $\Theta(n \log n)$ (by [[Stirling's approximation]]). The section numbers also skip 5.

*Common geometric and other series — handy for CS / complexity analysis*

## 1. Arithmetic series

| Series | Closed form | Growth |
|---|---|---|
| Sum of first $n$ integers: $1 + 2 + 3 + \dots + n$ | $\dfrac{n(n + 1)}{2}$ | $O(n^2)$ |
| Sum of first $n$ integers starting from $a$: $a + (a+1) + \dots + (a+n-1)$ | $\dfrac{n}{2}(2a + n - 1)$ | |
| Sum of squares: $1^2 + 2^2 + \dots + n^2$ | $\dfrac{n(n + 1)(2n + 1)}{6}$ | $O(n^3)$ |
| Sum of cubes: $1^3 + 2^3 + \dots + n^3$ | $\left[\dfrac{n(n + 1)}{2}\right]^2$ | $O(n^4)$ |

## 2. Geometric series

Sum of first $n$ terms of geometric series:

$$a + ar + ar^2 + \dots + ar^{n-1} = \frac{a(1 - r^n)}{1 - r}, \qquad r \neq 1$$

Infinite geometric series ($\lvert r \rvert < 1$):

$$a + ar + ar^2 + \dots = \frac{a}{1 - r}$$

Special case ($r = 2$):

$$1 + 2 + 4 + 8 + \dots + 2^{n-1} = 2^n - 1 \approx O(2^n)$$

## 3. Harmonic series

Harmonic series (sum of reciprocals):

$$H_n = 1 + \frac12 + \frac13 + \dots + \frac1n \approx \ln n + \gamma$$

where $\gamma \approx 0.5772$ (Euler–Mascheroni constant). Useful in algorithms like analysis of heap operations, amortized complexity.

## 4. Logarithmic series

Sum of logarithms:

$$1 \cdot \log 1 + 2 \cdot \log 2 + \dots + n \cdot \log n \approx O(n \log n)$$

Often appears in divide and conquer recurrence relations.

## 6. Power series

Sum of $i^k$ for small $k$ (useful in analysis of nested loops):

| $k$ | $\sum_{i=1}^n i^k$ |
|---|---|
| 0 | $n$ |
| 1 | $n(n+1)/2$ |
| 2 | $n(n+1)(2n+1)/6$ |
| 3 | $[n(n+1)/2]^2$ |

## 7. Recurrence-based sums

| Recurrence | Formula | Total |
|---|---|---|
| Merge sort | $T(n) = 2T(n/2) + O(n)$ | $O(n \log n)$ |
| Binary search | $T(n) = T(n/2) + O(1)$ | $O(\log n)$ |
| Exponential | $T(n) = 2T(n-1) + O(1)$ | $O(2^n)$ |

See [[Recurrence relations]].

## 8. Miscellaneous useful identities

- Sum of first $n$ odd numbers: $1 + 3 + 5 + \dots + (2n-1) = n^2$
- Sum of first $n$ even numbers: $2 + 4 + 6 + \dots + 2n = n(n+1)$
- Telescoping sum: $\displaystyle\sum_{i=1}^{n} \left(\frac1i - \frac{1}{i+1}\right) = 1 - \frac{1}{n+1}$
- Geometric progression sum in algorithms: often used in doubling / halving loops

## Topics

[[Algorithm complexity]] · [[Fourier series]] · [[Geometric distribution]] · [[Logarithm and exponential]]
