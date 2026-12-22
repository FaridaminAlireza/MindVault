---
type: concept
subject: Calculus
---
# Differentiability

Index: [[Mathematics/Calculus/index|Calculus]]

The expression

$$f(x+h) = f(x) + L(h) + r(h)$$

is one of the *cleanest and most powerful* ways to define differentiability in higher dimensions (and it also works in one dimension).

![[differentiability.png|520]]
*Figure: Differentiability as linear approximation: f(x + h) = f(x) + L(h) + r(h), where L is linear (the tangent) and the remainder r(h) shrinks faster than h. The same definition works in higher dimensions with L a linear map.*

## Key idea

### The Concept

A function $f$ is differentiable at $x$ if, when you zoom in very closely around $x$, the function begins to look like a linear map.

To formalize that, we write:

$$f(x+h) = f(x) + L(h) + r(h)$$

where:

**1. $L(h)$ is a linear function of $h$.** This is the best linear approximation of $f$ near $x$.

- In multiple dimensions, $L(h)$ is $L(h) = Df(x)\,h$, i.e., matrix multiplication by the Jacobian.
- In 1D, this is simply $L(h) = f'(x)\,h$.

**2. $r(h)$ is the *error term*.** For differentiability, this error must become *negligible* compared to $h$ as $h \to 0$. Formally, the condition is:

$$\lim_{h\to0} \frac{r(h)}{h} = 0$$

This means:

> The error is much smaller than $|h|$; the linear part dominates for very small steps.

This is written as $r(h) = o(|h|)$.

---

### Why this matters

This definition captures the idea that:

> Differentiable functions are locally linear.

It also ensures the derivative is unique.

---

### In One Dimension (Simple Case)

For $f: \mathbb{R} \to \mathbb{R}$:

$$f(x+h) = f(x) + f'(x)h + r(h), \qquad \lim_{h\to0} \frac{r(h)}{h} = 0$$

This is just the familiar fact that the tangent line approximates the function.

### In Higher Dimensions

For $f: \mathbb{R}^n \to \mathbb{R}^m$:

$$L(h) = Df(x)\,h$$

is a linear map represented by the Jacobian matrix at $x$. Differentiability means the nonlinear part is negligible.

---

### Intuition Summary

Imagine taking a small step $h$ from point $x$.

- The *main* change in $f$ comes from the linear part $L(h)$.
- The remainder $r(h)$ becomes insignificant relative to $|h|$.

> Thus: **Differentiability = linear approximation + vanishing error**

---

## Differentiability Examples via the formula f(x+h) = f(x) + L(h) + r(h)

### Subtle counterexample: partial derivatives exist but function isn't differentiable

Define:

$$f(x,y) = \frac{x^2y}{x^4 + y^2} \quad \text{except } f(0,0) = 0.$$

Note that the following quotient rules are only valid for $(x,y) \ne (0,0)$:

$$\frac{\partial f}{\partial x} = \frac{(2xy)(x^4 + y^2) - (x^2y)(4x^3)}{(x^4 + y^2)^2} = \frac{2xy(y^2 - x^4)}{(x^4 + y^2)^2}$$

$$\frac{\partial f}{\partial y} = \frac{x^2(x^4 + y^2) - (x^2y)(2y)}{(x^4 + y^2)^2} = \frac{x^2(x^4 - y^2)}{(x^4 + y^2)^2}$$

At the point $(0,0)$, we must use the definition of partial derivatives, plugging in $h \to 0$ along the axes. When we do that, the function along the axes is zero, so the derivative is zero.

→ Partial derivatives along axes are 0.

But along the curve $y = x^2$:

$$f(x, x^2) = \frac{x^4}{2x^4} = \frac12.$$

What happens as $x \to 0$? The point $(x, x^2) \to (0,0)$, but $f(x, x^2) \to 1/2$.

→ This does not go to 0 as $(x,y) \to (0,0)$. Therefore $f$ is not differentiable at $(0,0)$. Differentiability requires:

$$\lim_{(x,y)\to(0,0)} f(x,y) = f(0,0)$$

But along this path, the limit $= 1/2 \ne 0$. So $f$ is not continuous at $(0,0)$. Therefore $f$ is not differentiable at $(0,0)$.

> → This shows partial derivatives existing does not imply differentiability.

---

### Uniqueness of the linear map

If two linear maps $L_1$ and $L_2$ satisfy the differentiability condition, subtract the two approximations and divide by $\|h\|$. The difference tends to 0, and because a linear map that shrinks faster than $\|h\|$ must be identically zero, we conclude $L_1 = L_2$. Thus the derivative is unique.

$$f(x+h) = f(x) + L_1(h) + r_1(h), \qquad f(x+h) = f(x) + L_2(h) + r_2(h)$$

with $r_1(h)/\|h\| \to 0$ and $r_2(h)/\|h\| \to 0$.

**Subtract the two expressions:**

$$L_1(h) + r_1(h) = L_2(h) + r_2(h) \quad\Rightarrow\quad L_1(h) - L_2(h) = r_2(h) - r_1(h)$$

**Divide by $\|h\|$:**

$$\frac{L_1(h) - L_2(h)}{\|h\|} = \frac{r_2(h) - r_1(h)}{\|h\|}$$

Right-hand side → 0 (difference of two things going to 0). So: $(L_1(h) - L_2(h))/\|h\| \to 0$.

**Define a new linear map** $L(h) = L_1(h) - L_2(h)$. Then $L(h)/\|h\| \to 0$.

If a linear map satisfies $L(h)/\|h\| \to 0$, then $L$ must be identically zero. So the only possibility: $L \equiv 0$.

---

### Differentiability implies continuity

If $f(x+h) = f(x) + L(h) + r(h)$, then as $h \to 0$, both $L(h) \to 0$ and $r(h) \to 0$. Hence $f(x+h) \to f(x)$.

> So differentiability implies continuity.

---

### Summary of differentiability theory

- Differentiability means the function admits a linear approximation whose error is $o(\|h\|)$.
- In 1D, the derivative is the coefficient multiplying $h$ in the expansion.
- In multiple dimensions, the derivative is the Jacobian (or gradient for scalar outputs).
- Partial derivatives alone do not guarantee differentiability.
- Differentiability implies continuity.
- The derivative (or linear approximation $L$) is unique.

## Example

### One-dimensional examples

#### Example A: f(x) = x² at x = a

Compute:

$$f(a+h) = (a+h)^2 = a^2 + 2ah + h^2.$$

Compare with $f(a+h) = f(a) + L(h) + r(h)$:

- $f(a) = a^2$,
- $L(h) = 2ah$,
- $r(h) = h^2$.

**Check differentiability:** $r(h)/|h| = |h| \to 0$. Thus $f$ is differentiable at $a$ with derivative $f'(a) = 2a$.

**Connection to the classical limit:**

$$\frac{f(a+h) - f(a)}{h} = \frac{2ah + h^2}{h} = 2a + h \to 2a.$$

#### Example B: f(x) = |x| at x = 0

Assume differentiability at 0. Then $L(h) = ch$ for some $c$. We would have:

$$|h| = ch + r(h).$$

Then $r(h)/|h| = 1 - c$ for $h>0$, and $r(h)/|h| = 1 + c$ for $h<0$. These both cannot go to 0 unless $c = 1$ and $c = -1$ simultaneously — impossible.

Hence $|x|$ is not differentiable at 0. Graph has a corner, not smooth like in $x^2$.

#### Example A vs B

| | Slopes from left and right | Derivative |
|---|---|---|
| $x^2$ | → same value | exists |
| $\lvert x\rvert$ | → different values (−1 and +1) | does not exist |

Both have a minimum, but differentiability is about the slope approaching the same value from all directions, not just about having a minimum.

- $x^2$: smooth "U", tangent at 0 is horizontal, slopes from left/right → 0
- $|x|$: sharp "V", no horizontal tangent line can touch both sides, slopes from left/right → −1 and +1

---

### Multivariable examples

#### Example A: f(x,y) = x² + y² at (a,b)

Compute:

$$f(a+h_1, b+h_2) = (a+h_1)^2 + (b+h_2)^2 = a^2 + b^2 + 2ah_1 + 2bh_2 + h_1^2 + h_2^2.$$

So:

- $L(h) = 2ah_1 + 2bh_2$ = gradient · $h$,
- $r(h) = h_1^2 + h_2^2$.

**Check:** $r(h)/\|h\| = \sqrt{h_1^2 + h_2^2} = \|h\| \to 0$. Thus differentiable.

#### Example B: f(x,y) = xy at (0,0)

$$f(x+h_1, y+h_2) = (x+h_1)(y+h_2) = xy + xh_2 + h_1y + h_1h_2$$

- Candidate linear part $L(h) = xh_2 + yh_1 = 0$.
- $r(h) = h_1h_2$.

**Check:**

$$\frac{|h_1h_2|}{\|h\|} = \frac{|h_1h_2|}{\sqrt{h_1^2 + h_2^2}}$$

Find $\displaystyle\lim_{(h_1,h_2)\to(0,0)} \frac{|h_1h_2|}{\sqrt{h_1^2 + h_2^2}}$:

- Use the inequality: $|h_1h_2| \le \dfrac{h_1^2 + h_2^2}{2}$. Then:
  $$0 \le \frac{|h_1h_2|}{\sqrt{h_1^2 + h_2^2}} \le \frac{h_1^2 + h_2^2}{2\sqrt{h_1^2 + h_2^2}}$$
- Simplify the right-hand side:
  $$\frac{h_1^2 + h_2^2}{2\sqrt{h_1^2 + h_2^2}} = \frac12\sqrt{h_1^2 + h_2^2}$$
  So: $0 \le \dfrac{|h_1h_2|}{\sqrt{h_1^2 + h_2^2}} \le \dfrac12\sqrt{h_1^2 + h_2^2}$. As $(h_1,h_2) \to (0,0)$: $\sqrt{h_1^2 + h_2^2} \to 0$.
- Therefore, by the squeeze theorem:
  $$\lim_{(h_1,h_2)\to(0,0)} \frac{|h_1h_2|}{\sqrt{h_1^2 + h_2^2}} = 0$$

So differentiable at $(0,0)$.

#### Example C: F(x,y) = (x², xy) at (1,2)

Compute:

$$(1+h_1)^2 = 1 + 2h_1 + h_1^2, \qquad (1+h_1)(2+h_2) = 2 + 2h_1 + h_2 + h_1h_2.$$

- **Jacobian:** $\begin{bmatrix} 2 & 0 \\ 2 & 1 \end{bmatrix}$
- **Linear part:** $L(h) = (2h_1,\ 2h_1 + h_2)$
- **Remainder:** $r(h) = (h_1^2,\ h_1h_2)$

Since each term is $O(\|h\|^2)$, $r(h)/\|h\| \to 0$. Hence differentiable.

---

## Proof / derivation

### Derivation of f(x+h) = f(x) + L(h) + r(h)

Starting from the definition of the derivative,

$$f'(x) = \lim_{h\to0} \frac{f(x+h) - f(x)}{h}$$

That means

$$\frac{f(x+h) - f(x)}{h} = f'(x) + \varepsilon(h), \quad \text{where } \varepsilon(h) \to 0 \text{ as } h \to 0$$

Now multiply both sides by $h$:

$$f(x+h) - f(x) = f'(x)\,h + \varepsilon(h)\,h$$

Define $r(h) = \varepsilon(h)\,h$. Then

$$f(x+h) = f(x) + f'(x)\,h + r(h), \qquad \frac{r(h)}{h} = \varepsilon(h) \to 0$$

---
