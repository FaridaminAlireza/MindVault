---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_lagrange.py
tags: [math/calculus, level/2-core]
---
# Lagrange interpolation (calculus notes)

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_lagrange.py`

![[lagrange_interp.png|560]]
*Figure: Lagrange interpolation through (1, 2), (2, 3), (4, 1): each basis polynomial is 1 at its own point and 0 at the others, so the weighted sum passes through all three points.*

> [!abstract] Overview *(added)*
> A shorter version of [[Lagrange interpolation]]: the unique polynomial of degree $\le n$ through $n+1$ points, built from basis polynomials $L_i(x)$ that equal 1 at $x_i$ and 0 at the other points, with 2- and 3-point examples.

## Definition

Given points $(x_0, y_0), (x_1, y_1), \dots, (x_n, y_n)$, find polynomial $P(x)$ of degree $\le n$ that passes through all points.

## Formula

$$P(x) = \sum_{i=0}^{n} y_i\, L_i(x), \qquad L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}$$

- $L_i(x_j) = 1$ if $i=j$, $0$ if $i \ne j$

## Example with 3 points

Points: $(1,2), (2,3), (4,1)$

- $L_0(x) = \dfrac{(x-2)(x-4)}{3}$
- $L_1(x) = -\dfrac{(x-1)(x-4)}{2}$
- $L_2(x) = \dfrac{(x-1)(x-2)}{6}$

**Polynomial:**

$$P(x) = 2L_0(x) + 3L_1(x) + 1L_2(x) = \frac{2(x-2)(x-4)}{3} - \frac{3(x-1)(x-4)}{2} + \frac{(x-1)(x-2)}{6}$$

**Check:** $P(1)=2$, $P(2)=3$, $P(4)=1$

## Example with 2 points

Points: $(1,5), (3,9)$

- $L_0(x) = \dfrac{x-3}{1-3} = -\dfrac{x-3}{2}$
- $L_1(x) = \dfrac{x-1}{3-1} = \dfrac{x-1}{2}$

**Polynomial:**

$$
\begin{aligned}
P(x) &= 5L_0(x) + 9L_1(x) \\
&= 5\left(-\frac{x-3}{2}\right) + 9\left(\frac{x-1}{2}\right) \\
&= -\frac{5(x-3)}{2} + \frac{9(x-1)}{2} \\
&= \frac{-(5x-15) + (9x-9)}{2} = \frac{4x+6}{2} = 2x+3
\end{aligned}
$$

**Check:** $P(1)=5$, $P(3)=9$

## Trick to Make Lᵢ(xᵢ) = 1

- **Numerator:** product of $(x - x_j)$ for $j \ne i$ → zero at all points except $x_i$
- **Denominator:** numerator evaluated at $x_i$ → normalizes to 1
- At $x=x_i$, numerator = denominator → $L_i(x_i)=1$
- At $x=x_j$, $j \ne i$, numerator contains $(x_j-x_j)=0$ → $L_i(x_j)=0$

## Summary

1. Each $L_i(x)$ peaks at 1 for its own $x$ and 0 for others.
2. No need to solve systems of equations.
3. Degree = number of points − 1.
4. Works for any number of distinct points.
5. Numerator/denominator trick ensures correct scaling.

## Topics

[[Interpolation]] · [[Lagrange]]
