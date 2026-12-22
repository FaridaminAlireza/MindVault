---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_substitution_ex.py
part_of: "[[Integration by substitution examples]]"
tags: [math/calculus, level/2-core]
---
# Substitution example

Part 1 of [[Integration by substitution examples]] · Map: [[Calculus (map)]]


*Substitution example for integrals with $\sqrt{a^2 - x^2}$*

## 1. Recognizing the pattern

When an integral contains $\sqrt{a^2 - x^2}$, this matches the trigonometric identity:

$$\sin^2\theta + \cos^2\theta = 1$$

Rewriting:

$$1 - \sin^2\theta = \cos^2\theta$$

So we choose the substitution:

$$x = a\sin\theta$$

---

## 2. Example integral

Compute:

$$\int \sqrt{a^2 - x^2}\,dx$$

---

## 3. Perform the substitution

**Step 1: Substitute $x$** — $x = a\sin\theta$

**Step 2: Differentiate $x$** — $dx = a\cos\theta\,d\theta$

**Step 3: Substitute inside the square root**

$$
\begin{aligned}
\sqrt{a^2 - x^2} &= \sqrt{a^2 - a^2\sin^2\theta} \\
&= \sqrt{a^2(1 - \sin^2\theta)} \\
&= \sqrt{a^2\cos^2\theta} \\
&= a\cos\theta
\end{aligned}
$$

---

## 4. Rewrite the integral ∫ √(a² − x²) dx

- $\sqrt{a^2 - x^2} = a\cos\theta$
- $dx = a\cos\theta\,d\theta$
- $\displaystyle\int \sqrt{a^2 - x^2}\,dx = \int (a\cos\theta)(a\cos\theta\,d\theta) = \int a^2\cos^2\theta\,d\theta$

---

## 5. Simplify the integral

Use the identity:

$$\cos^2\theta = \frac{1 + \cos 2\theta}{2}$$

So:

$$\int a^2\cos^2\theta\,d\theta = \frac{a^2}{2}\int (1 + \cos 2\theta)\,d\theta = \frac{a^2}{2}\left(\theta + \frac{\sin 2\theta}{2}\right) + C$$

---

## 6. Convert back to x

From the substitution:

$$x = a\sin\theta, \qquad \theta = \arcsin(x / a)$$

Also:

$$\sin 2\theta = 2\sin\theta\cos\theta$$

$$\sin\theta = x / a, \qquad \cos\theta = \frac{\sqrt{a^2 - x^2}}{a}$$

So:

$$\sin 2\theta = \frac{2x\sqrt{a^2 - x^2}}{a^2}$$

---

## 7. Final answer

Replacing in the result:

- $\sin 2\theta = \dfrac{2x\sqrt{a^2 - x^2}}{a^2}$
- $\theta = \arcsin(x / a)$

$$\int \sqrt{a^2 - x^2}\,dx = \frac{a^2}{2}\left(\theta + \frac{\sin 2\theta}{2}\right) + C = \frac{a^2}{2}\arcsin(x/a) + \frac{x}{2}\sqrt{a^2 - x^2} + C$$

---

## 8. Useful substitution rules

| Integrand contains | Substitution |
|---|---|
| $\sqrt{a^2 - x^2}$ | $x = a\sin\theta$ |
| $\sqrt{a^2 + x^2}$ | $x = a\tan\theta$ |
| $\sqrt{x^2 - a^2}$ | $x = a\sec\theta$ |

[[Hyperbolic substitution example]] →

## Topics

[[Integration]]
