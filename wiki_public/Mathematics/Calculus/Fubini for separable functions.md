---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_rules.py
part_of: "[[Integration rules]]"
tags: [math/calculus, level/2-core]
---
# Fubini for separable functions

Part 2 of [[Integration rules]] · Map: [[Calculus (map)]]


*Fubini for separable functions*

A rule about **separable functions over independent variables**, i.e. functions of the form $f(x)\,g(y)$.

## General rule: product of separate integrals

(also called "separability of integrals" or "Fubini for separable functions")

If $f(x)$ is integrable on domain $A$ and $g(y)$ is integrable on domain $B$, then:

$$\left(\int_A f(x)\,dx\right)\left(\int_B g(y)\,dy\right) = \iint_{A \times B} f(x)\,g(y)\,dx\,dy.$$

> **In words:** Multiplying two **independent** integrals in $x$ and $y$ is equivalent to taking the double integral of the product $f(x)g(y)$ over the rectangular region $A \times B$.

This rule follows from **Fubini's Theorem**, but it *is* a perfectly valid standalone rule you can use.

---

## Why this is different from ∫ f(x)g(x) dx

Because $x$ and $y$ are **independent**, the functions are separable:

- $f(x)$ depends only on $x$
- $g(y)$ depends only on $y$

But $\int f(x)g(x)\,dx$ mixes the variables and has no general closed rule.

## Example (in Gaussian case)

Let $f(x) = e^{-Bx^2}$, $g(y) = e^{-By^2}$. Then:

$$\left(\int_{-\infty}^{\infty} e^{-Bx^2}\,dx\right)\left(\int_{-\infty}^{\infty} e^{-By^2}\,dy\right) = \iint_{\mathbb{R}^2} e^{-B(x^2 + y^2)}\,dx\,dy.$$

Each 1D Gaussian integral is $\sqrt{\pi/B}$, so:

$$I_2 = \left(\sqrt{\pi/B}\right)\left(\sqrt{\pi/B}\right) = \pi/B.$$

---

## Formal statement of the rule

**Separable Integration Rule (2D):** If $f : A \to \mathbb{R}$ and $g : B \to \mathbb{R}$ are integrable, then

$$\int_A f(x)\,dx \int_B g(y)\,dy = \int_A \int_B f(x)\,g(y)\,dy\,dx = \int_B \int_A f(x)\,g(y)\,dx\,dy = \iint_{A \times B} f(x)\,g(y)\,d(x,y).$$

This extends naturally to higher dimensions.

← [[Introduction to integration]] · [[Separable integration rule]] →

## Topics

[[Integration]] · [[Normal distribution (topic)]]
