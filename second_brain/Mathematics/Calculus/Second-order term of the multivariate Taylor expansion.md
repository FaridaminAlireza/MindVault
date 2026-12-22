---
type: concept
level: 3-advanced
subject: Calculus
source: mathematical_concepts/calc_multivariable_intro.py
part_of: "[[Multivariable calculus]]"
tags: [math/calculus, level/3-advanced]
---
# Second-order term of the multivariate Taylor expansion

Part 3 of [[Multivariable calculus]] · Map: [[Calculus (map)]]


The formula for the second-order term of the multivariate Taylor expansion is the matrix expression

$$\frac{1}{2}\, h^T H_f(a)\, h.$$

The change from the single-variable $f''(a)h^2$ to this matrix form is necessary to correctly incorporate all the partial derivatives and ensure the result is a scalar value (a single number), as per matrix multiplication rules.

## Why the single-variable formula doesn't work directly

In the univariate case, $f''(a)$ is a scalar, and $h^2$ is a scalar. Multiplying them results in a scalar.

In the multivariate case:

- $H_f(a)$ is an $n \times n$ matrix.
- $h$ is an $n \times 1$ column vector.
- $h^T$ is a $1 \times n$ row vector.

The expression $H_f(a)h^2$ is not a valid mathematical operation. The expression $h^Th\,H_f(a)$ is also incorrect; it results in a scalar multiplied by a matrix, giving a matrix result, not the scalar value needed for the Taylor expansion term.

## Why it changes to ½ hᵀ H_f(a) h

The change is necessary to maintain dimensional consistency and capture all cross-partial derivatives. The full expanded form of $h^T H_f(a) h$ is a quadratic form:

$$h^T H_f(a)\, h = \sum_{i=1}^{n} \sum_{j=1}^{n} h_i\, h_j\, \frac{\partial^2 f}{\partial x_i\, \partial x_j}(a)$$

This double summation correctly captures every second partial derivative term, weighted by the appropriate components of $h$ ($h_i$ and $h_j$).

By using matrix multiplication in the order $h^T$ (row vector) × $H_f$ (matrix) × $h$ (column vector), we get:

$$(1 \times n) \times (n \times n) \times (n \times 1) = (1 \times n) \times (n \times 1) = (1 \times 1)$$

> The result is a scalar value, which can be correctly added to the other scalar terms in the Taylor expansion.

← [[Second derivative test - Hessian determinant and eigenvalues]] · [[Multivariate Taylor expansion of a C2 function]] →

## Topics

[[Derivative]] · [[Taylor series]]
