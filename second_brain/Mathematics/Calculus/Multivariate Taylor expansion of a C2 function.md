---
type: concept
level: 3-advanced
subject: Calculus
source: mathematical_concepts/calc_multivariable_intro.py
part_of: "[[Multivariable calculus]]"
tags: [math/calculus, level/3-advanced]
---
# Multivariate Taylor expansion of a C2 function

Part 4 of [[Multivariable calculus]] · Map: [[Calculus (map)]]


We take a general $C^2$ function $f(x, y)$. Fix a point $a = (a_1, a_2)$ and a direction vector $h = (h_1, h_2)$. Define a single-variable function:

$$g(t) = f(a_1 + t h_1,\ a_2 + t h_2) = f(a + th).$$

Differentiate $g(t)$ using the chain rule. **First derivative:**

$$g'(t) = f_x(a + th)\,h_1 + f_y(a + th)\,h_2.$$

**Differentiate again:**

$$g''(t) = \big(f_{xx}(a + th)\,h_1 + f_{xy}(a + th)\,h_2\big)h_1 + \big(f_{yx}(a + th)\,h_1 + f_{yy}(a + th)\,h_2\big)h_2.$$

**Expand:**

$$g''(t) = f_{xx}(a + th)\,h_1^2 + \big(f_{xy}(a + th) + f_{yx}(a + th)\big)h_1h_2 + f_{yy}(a + th)\,h_2^2.$$

For a $C^2$ function, the mixed partials are equal, so $f_{xy} = f_{yx}$. Evaluate at $t = 0$:

$$g''(0) = f_{xx}(a)\,h_1^2 + 2f_{xy}(a)\,h_1h_2 + f_{yy}(a)\,h_2^2.$$

This is exactly the quadratic form $h^T H_f(a)\, h$, where the Hessian matrix is:

$$H_f(a) = \begin{bmatrix} f_{xx}(a) & f_{xy}(a) \\ f_{xy}(a) & f_{yy}(a) \end{bmatrix}.$$

Thus the second-order term in the Taylor expansion is:

$$\frac12 g''(0) = \frac12\left(h^T H_f(a)\, h\right).$$

This equals:

$$\frac12\left(f_{xx}(a)\,h_1^2 + 2f_{xy}(a)\,h_1h_2 + f_{yy}(a)\,h_2^2\right).$$

---

## Non-quadratic example

Let $f(x, y) = x^3 + xy^2 + \sin(y)$. Compute derivatives:

$$f_x = 3x^2 + y^2, \qquad f_y = 2xy + \cos(y)$$

**Second partials:**

$$f_{xx} = 6x, \qquad f_{xy} = 2y, \qquad f_{yy} = 2x - \sin(y)$$

The Hessian at $a = (a_1, a_2)$ is:

$$\begin{bmatrix} 6a_1 & 2a_2 \\ 2a_2 & 2a_1 - \sin(a_2) \end{bmatrix}.$$

For $h = (h_1, h_2)$, the quadratic form becomes:

$$h^T H_f(a)\, h = 6a_1h_1^2 + 2(2a_2)\,h_1h_2 + (2a_1 - \sin(a_2))\,h_2^2.$$

So the Taylor second-order term is:

$$\frac12\left(6a_1h_1^2 + 4a_2h_1h_2 + (2a_1 - \sin(a_2))\,h_2^2\right).$$

This matches $\frac12 g''(0)$ computed from the directional derivative approach.

---

## Why the mixed term appears

The mixed term with factor 2 appears because $g''(0)$ contains two contributions:

- one from differentiating $f_x h_1$, which produces $f_{xy}h_1h_2$,
- one from differentiating $f_y h_2$, which produces $f_{yx}h_1h_2$.

Since $f_{xy} = f_{yx}$, these two terms add to give:

$$2f_{xy}h_1h_2.$$

In the general multivariate Taylor formula, the second-order term is:

$$\frac12\sum_{i,j} f_{ij}(a)\, h_i\, h_j.$$

For $i = 1, j = 2$ and $i = 2, j = 1$, the terms are:

$$\frac12 f_{12}h_1h_2, \qquad \frac12 f_{21}h_2h_1$$

Since $h_1h_2 = h_2h_1$ and $f_{12} = f_{21}$, together they produce:

$$\frac12(f_{12} + f_{21})h_1h_2 = \frac12(2f_{12})h_1h_2 = f_{12}h_1h_2.$$

> But when expressing the quadratic form $h^THh$ (which has no ½ in front), the same contribution appears as $2f_{12}h_1h_2$.

← [[Second-order term of the multivariate Taylor expansion]] · [[Why we may introduce the path variable t]] →

## Topics

[[Derivative]] · [[Hessian]] · [[Quadratic form]] · [[Taylor series]]
