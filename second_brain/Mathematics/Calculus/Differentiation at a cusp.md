---
type: concept
level: 1-foundation
subject: Calculus
source: mathematical_concepts/calc_differentiation_cusp_case.py
tags: [math/calculus, level/1-foundation]
---
# Differentiation at a cusp

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_differentiation_cusp_case.py`

![[cusp_sqrt.png|560]]
*Figure: f(x) = √(1 + sin x) touches 0 at x = −π/2, where it behaves like |x + π/2|/√2: the left slope is −1/√2 and the right slope +1/√2, so f is not differentiable there.*

> [!warning] Check *(added)*
> Terminology: a point where the one-sided slopes are finite but unequal (like $\lvert x \rvert$ at 0) is usually called a **corner**. A **cusp** normally means the one-sided slopes go to $+\infty$ and $-\infty$ (like $\sqrt{\lvert x \rvert}$ at 0).

A cusp happens when:

- The function approaches a point continuously ($f(x) \to f(x_0)$)
- But the slope from the left and right are finite but unequal, often with opposite signs

## General principle

If a function has the form $f(x) = \sqrt{g(x)}$ and $g(x_0) = 0$ while $g(x)$ behaves like $(x - x_0)^2$ near $x_0$, then $\sqrt{g(x)}$ behaves like $|x - x_0|$.

> Absolute-value behavior produces a cusp, and a cusp prevents differentiability.

---

## Example 1: f(x) = √(1 + sin x)

$f(x) = \sqrt{1 + \sin x}$ is NOT differentiable at

$$x_0 = \frac{3\pi}{2} + 2k\pi, \quad k \in \mathbb{Z}.$$

A function $f$ is differentiable at $x_0$ if the limit

$$f'(x_0) = \lim_{h \to 0} \frac{f(x_0 + h) - f(x_0)}{h}$$

exists and is finite.

For $f(x) = \sqrt{1 + \sin x}$: since $\sin(x_0) = -1$, we have $f(x_0) = \sqrt{1 - 1} = 0$. Therefore, the derivative at $x_0$ would be

$$f'(x_0) = \lim_{h \to 0} \frac{\sqrt{1 + \sin(x_0 + h)}}{h}$$

So we only need to study this limit.

**Use the sine addition formula:**

$$\sin(x_0 + h) = \sin x_0\cos h + \cos x_0\sin h$$

At $x_0 = 3\pi/2 + 2k\pi$: $\sin x_0 = -1$, $\cos x_0 = 0$. Thus,

$$1 + \sin(x_0 + h) = 1 - \cos h$$

**Removing the square root.** Recall the trigonometric identity:

$$1 - \cos h = 2\sin^2(h/2)$$

Therefore,

$$\sqrt{1 + \sin(x_0 + h)} = \sqrt{2}\,|\sin(h/2)|$$

Substitute this into the difference quotient:

$$\frac{\sqrt{1 + \sin(x_0 + h)}}{h} = \frac{\sqrt{2}\,|\sin(h/2)|}{h}$$

Write:

$$\frac{|\sin(h/2)|}{h} = \frac{|h/2|}{h}\cdot\frac{|\sin(h/2)|}{|h/2|}$$

So the full expression becomes:

$$\frac{\sqrt2}{2}\cdot\frac{|h|}{h}\cdot\frac{|\sin(h/2)|}{|h/2|}$$

**Taking the limit.** As $h \to 0$:

$$\frac{|\sin(h/2)|}{|h/2|} \to 1$$

But:

$$\frac{|h|}{h} = \begin{cases} 1 & h > 0 \\ -1 & h < 0 \end{cases}$$

Hence:

- Right-hand limit ($h \to 0^+$): $= \sqrt2/2$
- Left-hand limit ($h \to 0^-$): $= -\sqrt2/2$

The two one-sided limits are NOT equal.

> The non-differentiability is caused by the square root creating an absolute-value behavior near points where $1 + \sin x = 0$. This produces a cusp.

---

## Example 2: g(x) = √(1 − cos x)

$$g(x) = \sqrt{1 - \cos x}$$

At $x = 0$: $g(0) = 0$, and $1 - \cos x = 2\sin^2(x/2)$. So:

$$g(x) = \sqrt2\,|\sin(x/2)|$$

Then:

$$\frac{g(h) - g(0)}{h} = \frac{\sqrt2\,|\sin(h/2)|}{h}$$

This expression has different left- and right-hand limits at 0, so $g$ is not differentiable at 0.

---

## Example 3: g(x) = (x − 2)²

$$g(x) = (x - 2)^2, \qquad f(x) = \sqrt{g(x)} = \sqrt{(x - 2)^2} = |x - 2|$$

Check derivative near $x = 2$:

- For $x > 2$: $f(x) = x - 2$ → derivative $f'(x) = 1$
- For $x < 2$: $f(x) = 2 - x$ → derivative $f'(x) = -1$
- At $x = 2$: left-hand derivative $= -1$, right-hand derivative $= 1$

Since the left-hand and right-hand derivatives are not equal, the derivative at $x = 2$ does not exist.

> This shows that $\sqrt{g(x)}$ behaves like $|x - 2|$ near $x = 2$ and has a sharp corner at $x = 2$.

## Topics

[[Derivative]]
