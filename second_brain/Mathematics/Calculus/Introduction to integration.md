---
type: concept
level: 1-foundation
subject: Calculus
source: mathematical_concepts/calc_integeration_rules.py
part_of: "[[Integration rules]]"
tags: [math/calculus, level/1-foundation]
---
# Introduction to integration

Part 1 of [[Integration rules]] · Map: [[Calculus (map)]]


Integration is one of the two fundamental operations in calculus, the other being differentiation. While differentiation measures the instantaneous rate of change of a function, integration measures accumulation. You can think of integration as the process of adding up infinitely many tiny pieces.

The most common interpretation of an integral is "the area under a curve." For a function $f(x)$, the definite integral from $a$ to $b$, written as $\int_a^b f(x)\,dx$, represents the signed area between the curve $y = f(x)$ and the x-axis.

The indefinite integral $\int f(x)\,dx$ represents the general antiderivative of the function, meaning all functions whose derivative is $f(x)$.

Integration is essentially the reverse process of differentiation. If $F'(x) = f(x)$, then

$$\int f(x)\,dx = F(x) + C,$$

where $C$ is the constant of integration.

---

## Basic integration rules

### 1. Constant Rule

$$\int c\,dx = cx + C$$

Example: $\int 7\,dx = 7x + C$

### 2. Power Rule

For any real number $n \ne -1$:

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C$$

Example: $\int x^3\,dx = x^4/4 + C$

### 3. Integral of 1/x

$$\int \frac{1}{x}\,dx = \ln|x| + C$$

### 4. Sum Rule

The integral of a sum is the sum of integrals.

$$\int (f(x) + g(x))\,dx = \int f(x)\,dx + \int g(x)\,dx$$

Example: $\int (x^2 + 3x)\,dx = \int x^2\,dx + \int 3x\,dx = \dfrac{x^3}{3} + \dfrac{3x^2}{2} + C$

### 5. Difference Rule

$$\int (f(x) - g(x))\,dx = \int f(x)\,dx - \int g(x)\,dx$$

Example: $\int (5x^4 - x)\,dx = x^5 - x^2/2 + C$

### 6. Constant Multiple Rule

$$\int k\,f(x)\,dx = k\int f(x)\,dx$$

Example: $\int 4x^3\,dx = 4\int x^3\,dx = x^4 + C$

### 7. There is NO general rule for the integral of a product

$$\int f(x)\,g(x)\,dx \ne \int f(x)\,dx \cdot \int g(x)\,dx$$

This is incorrect in general.

The term "product of integrals" refers to something else: if you have two separate integrals over the same variable or different variables, you can multiply the results after integrating them individually.

For example: $\left(\int f(x)\,dx\right)\left(\int g(x)\,dx\right)$ is valid only when you compute the integrals separately and then multiply the results afterward. But there is no simple rule for $\int f(x)g(x)\,dx$.

**Example of valid product of two separate integrals:**

- Let $\int x\,dx = x^2/2 + C_1$
- Let $\int x^2\,dx = x^3/3 + C_2$
- Then the product of these integrals is: $(x^2/2 + C_1)(x^3/3 + C_2)$

This is fine because the integrals were evaluated independently.

### 8. Integration by Substitution (reverse chain rule)

Used when the integrand contains a function and its derivative. If $u = g(x)$, then:

$$\int f(g(x))\,g'(x)\,dx = \int f(u)\,du$$

**Example:** $\int 2x(x^2 + 1)^5\,dx$. Let $u = x^2 + 1$, so $du = 2x\,dx$.

Result $= \int u^5\,du = u^6/6 + C = (x^2 + 1)^6/6 + C$

### 9. Integration of Exponential Functions

$$\int e^x\,dx = e^x + C, \qquad \int a^x\,dx = \frac{a^x}{\ln a} + C$$

### 10. Integration of Trigonometric Functions

| | |
|---|---|
| $\int \sin x\,dx$ | $-\cos x + C$ |
| $\int \cos x\,dx$ | $\sin x + C$ |
| $\int \sec^2 x\,dx$ | $\tan x + C$ |
| $\int \csc x\cot x\,dx$ | $-\csc x + C$ |

### 11. Integration of Rational Functions (special cases)

Example:

$$\int \frac{1}{x^2 + 1}\,dx = \arctan(x) + C$$

### 12. Definite Integral Rule (Fundamental Theorem of Calculus)

If $F$ is an antiderivative of $f$:

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

Example: $\int_0^2 x^2\,dx = (2^3/3) - (0^3/3) = 8/3$

---

## Summary

> Integration finds accumulated quantities like area. The common rules include constant, power, sum, difference, constant multiple, and substitution. There is no simple rule for the integral of a product of functions, but you may multiply two integrals only after evaluating them separately.

[[Fubini for separable functions]] →

## Topics

[[Derivative]] · [[Integration]] · [[Logarithm and exponential]]

## See also (other sources)

- [[Prerequisites for proofs 7a]]
