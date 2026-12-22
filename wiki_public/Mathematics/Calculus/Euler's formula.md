---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_complex_analysis_eulers_formula.ipynb
tags: [math/calculus, level/2-core]
---
# Euler's formula

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_complex_analysis_eulers_formula.ipynb`

![[euler_formula.png|560]]
*Figure: Euler's formula: e^(iθ) is the point at angle θ on the unit circle in the complex plane, with real part cos θ and imaginary part sin θ.*


## Euler's Formula and Complex Numbers

Euler's formula is one of the most beautiful and fundamental equations in mathematics. It connects complex numbers with trigonometric functions and exponentials:

$$e^{ix} = \cos(x) + i\sin(x)$$

Where:

- $e$ is the base of the natural logarithm,
- $i$ is the imaginary unit, with $i^2 = -1$,
- $x$ is a real number (usually in radians),
- $\cos(x)$ and $\sin(x)$ are the cosine and sine of $x$, respectively.

---

### Special Case: Euler's Identity

When $x = \pi$, the formula becomes:

$$e^{i\pi} + 1 = 0$$

This is called **Euler's identity**, often praised for its elegance because it links five of the most important constants in mathematics: $e, i, \pi, 1, 0$.

---

### Why It Works

Euler's formula comes from the Taylor series (Maclaurin series) expansions of the exponential, sine, and cosine functions:

$$e^{ix} = 1 + ix + \frac{(ix)^2}{2!} + \frac{(ix)^3}{3!} + \cdots$$

Expanding and grouping the real and imaginary parts:

$$e^{ix} = \left(1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots \right) + i\left(x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots \right)$$

Which is:

$$e^{ix} = \cos(x) + i\sin(x)$$

---

> **Notice:**
> - The Maclaurin series converges exactly to $f(x)$ only if $x$ is inside its radius of convergence. The radius of convergence can be finite or infinite depending on the function.
> - For $e^x$, the radius of convergence is infinite. That means the Maclaurin series converges to the actual value for any real number $x$, no matter how far from 0.
> - $\sin x$ and $\cos x$ are periodic, smooth, and infinitely differentiable. Their Maclaurin series converge for all real $x$ (radius of convergence = ∞).

This formula is extremely useful in fields like signal processing, quantum mechanics, and anywhere periodic motion or rotations are involved.

## Topics

[[Euler's formula and complex numbers]] · [[Taylor series]]
