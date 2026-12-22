---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_rules.py
part_of: "[[Integration rules]]"
tags: [math/calculus, level/2-core]
---
# Separable integration rule

Part 3 of [[Integration rules]] · Map: [[Calculus (map)]]


*Separable integration rule (verbose version)*

Let $f(x)$ be an integrable function on a domain $A$ (a subset of the real line). Let $g(y)$ be an integrable function on a domain $B$.

Then the following rule always holds:

$$\left(\int_A f(x)\,dx\right)\left(\int_B g(y)\,dy\right) = \iint_{A \times B} f(x)\,g(y)\,dx\,dy.$$

> **In words:** If you multiply two integrals over independent variables ($x$ and $y$), that is the same as taking a double integral of the product $f(x)g(y)$ over the 2-dimensional region $A \times B$.

This is NOT a formula for $\int f(x)g(x)\,dx$. This is a formula for integrals where one function depends only on $x$ and the other depends only on $y$.

This property follows from Fubini's Theorem, but it is itself a valid rule.

---

## Examples of the rule

**Example 1: Gaussian case**

$f(x) = e^{-Bx^2}$ on $(-\infty, \infty)$, $g(y) = e^{-By^2}$ on $(-\infty, \infty)$. Then:

$$\left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-By^2}\,dy\right) = \iint_{\mathbb{R}^2} e^{-B(x^2 + y^2)}\,dx\,dy.$$

This evaluates to $\pi / B$.

**Example 2: Simple separable function**

$f(x) = x$, $g(y) = y^2$. Domains: $x \in [0, 1]$, $y \in [0, 2]$. Then:

- **Left side:**
  $$\left(\int_0^1 x\,dx\right)\left(\int_0^2 y^2\,dy\right) = \frac12 \cdot \frac83 = \frac43.$$
- **Right side:**
  $$\int_{x=0}^{1}\int_{y=0}^{2} x\,y^2\,dy\,dx = \text{same result } \frac43.$$

---

## n-dimensional generalization

If a function is fully separable, meaning:

$$F(x_1, x_2, \dots, x_n) = f_1(x_1)\, f_2(x_2) \cdots f_n(x_n)$$

and each $f_i$ is integrable on its domain $A_i$, then the product of all $n$ single-variable integrals is equal to the $n$-dimensional integral:

$$\left(\int_{A_1} f_1(x_1)\,dx_1\right)\left(\int_{A_2} f_2(x_2)\,dx_2\right) \cdots \left(\int_{A_n} f_n(x_n)\,dx_n\right) = \int\!\!\int\!\cdots\!\int_{A_1 \times A_2 \times \dots \times A_n} F(x_1, x_2, \dots, x_n)\,dx_1\,dx_2 \cdots dx_n.$$

This is the fully general separable integration rule.

← [[Fubini for separable functions]] · [[2D integral numerical example]] →

## Topics

[[Integration]]
