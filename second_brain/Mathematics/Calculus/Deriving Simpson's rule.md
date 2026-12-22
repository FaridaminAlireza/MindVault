---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_simpson.py
part_of: "[[Simpson's rule]]"
tags: [math/calculus, level/2-core]
---
# Deriving Simpson's rule

Part 2 of [[Simpson's rule]] · Map: [[Calculus (map)]]


*Deriving the Simpson's rule formula using Lagrange interpolation*

## 1. Set up the interval and points

Simpson's rule is based on approximating $f(x)$ by a quadratic polynomial passing through three points. Let's take three points in the interval $[a, b]$:

- $x_0 = a$
- $x_1 = (a + b)/2$ (the midpoint)
- $x_2 = b$

We want a quadratic polynomial $P_2(x)$ that passes through these points:

$$P_2(x) = f(x_0)L_0(x) + f(x_1)L_1(x) + f(x_2)L_2(x)$$

Where $L_0, L_1, L_2$ are Lagrange basis polynomials:

$$L_0(x) = \frac{(x - x_1)(x - x_2)}{(x_0 - x_1)(x_0 - x_2)}, \quad L_1(x) = \frac{(x - x_0)(x - x_2)}{(x_1 - x_0)(x_1 - x_2)}, \quad L_2(x) = \frac{(x - x_0)(x - x_1)}{(x_2 - x_0)(x_2 - x_1)}$$

---

## 2. Approximate the integral

The integral of $f(x)$ from $a$ to $b$ is approximated by the integral of $P_2(x)$:

$$\int_a^b f(x)\,dx \approx \int_a^b P_2(x)\,dx$$

Substitute $P_2(x)$:

$$
\begin{aligned}
\int_a^b f(x)\,dx &\approx \int_a^b \left[f(x_0)L_0(x) + f(x_1)L_1(x) + f(x_2)L_2(x)\right]dx \\
&= f(x_0)\int L_0(x)\,dx + f(x_1)\int L_1(x)\,dx + f(x_2)\int L_2(x)\,dx
\end{aligned}
$$

---

## 3. Compute the integrals of Lagrange polynomials

Let $h = (b - a)/2$. Then the points are:

- $x_0 = a$
- $x_1 = a + h$
- $x_2 = a + 2h = b$

It is known (from integrating quadratics) that:

$$\int_a^b L_0(x)\,dx = \frac{h}{3}, \qquad \int_a^b L_1(x)\,dx = \frac{4h}{3}, \qquad \int_a^b L_2(x)\,dx = \frac{h}{3}$$

---

## 4. Write Simpson's rule formula

Now plug the integrals back:

$$\int_a^b f(x)\,dx \approx \frac{h}{3}\left[f(x_0) + 4f(x_1) + f(x_2)\right]$$

> This is exactly the basic Simpson's rule for a single interval.

---

## 5. Composite Simpson's rule

If the interval $[a, b]$ is divided into $n$ subintervals ($n$ even), you apply this formula over each pair of subintervals and sum the results:

$$\int_a^b f(x)\,dx \approx \frac{h}{3}\left[f(x_0) + 4f(x_1) + 2f(x_2) + 4f(x_3) + 2f(x_4) + \dots + 4f(x_{n-1}) + f(x_n)\right]$$

- $h = (b - a)/n$
- Coefficients alternate: 1, 4, 2, 4, ..., 4, 1

← [[Numerical integration and Simpson's rule]]

## Topics

[[Integration]] · [[Lagrange]] · [[Numerical integration]]
