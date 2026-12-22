---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_hessian_and_jacobian.py
tags: [math/calculus, level/2-core]
---
# Hessian and Jacobian

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_hessian_and_jacobian.py`


*Hessian matrix and a Jacobian matrix*

## Jacobian Matrix

- The Jacobian is the matrix of **first-order** partial derivatives.
- It describes how a vector-valued function changes with respect to its inputs.
- If you have a function
  $$f(x) = [f_1(x), f_2(x), \dots, f_m(x)]$$
  where $x = (x_1, x_2, \dots, x_n)$, then the Jacobian $J$ is an $m \times n$ matrix:
  $$J_{ij} = \frac{\partial f_i}{\partial x_j}$$
- The Jacobian captures rates of change (slopes) in multiple dimensions.
- **Used in:** optimization, differential equations, neural networks, transformations, change of variables.

---

## Hessian Matrix

- The Hessian is the matrix of **second-order** partial derivatives.
- It describes how the gradient itself changes.
- It applies to scalar-valued functions (functions that output one number). For a function $g(x) : \mathbb{R}^n \to \mathbb{R}$ the Hessian $H$ is an $n \times n$ matrix:
  $$H_{ij} = \frac{\partial^2 g}{\partial x_i\,\partial x_j}$$
- The Hessian captures curvature:
  - Positive definite → local minimum
  - Negative definite → local maximum
  - Indefinite → saddle point
- **Used in:** second-order optimization (Newton's method), convexity analysis, machine learning, physics.

---

## "Mixed partials" in Hessian

A mixed partial derivative $\dfrac{\partial^2 f}{\partial x\,\partial y}$ means:

1. first see how $f$ changes with $y$ (take $\partial f/\partial y$), i.e. take the slope in the y-direction;
2. then see how that slope (the function $\partial f/\partial y$) changes when you vary $x$ (take $\partial/\partial x$ of that slope).

> **Another viewpoint:** mixed partials measure interaction or coupling between variables. If $\partial^2 f/\partial x\partial y \ne 0$, then changing $x$ changes how $f$ will respond to changes in $y$ (and vice versa).

### Example A — mixed partials = 0 (independent variables)

Let $f(x,y) = g(x) + h(y)$. Example: $f(x,y) = x^2 + 3y$.

**Step 1: compute first partials**

$$\frac{\partial f}{\partial x} = 2x, \qquad \frac{\partial f}{\partial y} = 3$$

**Step 2: compute mixed partials**

$$\frac{\partial^2 f}{\partial x\partial y} = \frac{\partial}{\partial x}\left(\frac{\partial f}{\partial y}\right) = \frac{\partial}{\partial x}(3) = 0, \qquad \frac{\partial^2 f}{\partial y\partial x} = \frac{\partial}{\partial y}\left(\frac{\partial f}{\partial x}\right) = \frac{\partial}{\partial y}(2x) = 0$$

**Interpretation:**

- The slope in $y$ (which is constant 3) does not depend on $x$, so changing $x$ does not change the y-slope.
- There is no coupling — $x$ and $y$ affect $f$ independently.

### Example B — mixed partials ≠ 0 (variables interact)

Let $f(x,y) = xy$ (simple product). Another, slightly richer example: $f(x,y) = x^2y + 3xy$.

**Step 1: compute first partials for $f(x,y) = x^2y + 3xy$**

$$\frac{\partial f}{\partial x} = 2xy + 3y = y(2x + 3), \qquad \frac{\partial f}{\partial y} = x^2 + 3x = x(x + 3)$$

**Step 2: compute mixed partials**

$$\frac{\partial^2 f}{\partial x\partial y} = \frac{\partial}{\partial x}\left[x(x + 3)\right] = \frac{\partial}{\partial x}(x^2 + 3x) = 2x + 3$$

$$\frac{\partial^2 f}{\partial y\partial x} = \frac{\partial}{\partial y}\left[y(2x + 3)\right] = 2x + 3$$

Both mixed partials are the same ($2x + 3$) — they depend on $x$ and are not zero unless $x = -3/2$.

**Interpretation:**

- The slope in $y$ ($\partial f/\partial y = x^2 + 3x$) depends on $x$. If you change $x$, the y-slope changes by $2x + 3$.
- So $x$ affects how $f$ responds to changes in $y$ — coupling between $x$ and $y$.

---

## Step-by-step geometric intuition (2D surface)

Imagine the surface $z = f(x,y)$ above the $(x,y)$ plane.

1. Fix $y$ and move in the x-direction. You see a curve $x \mapsto f(x, y_{\text{fixed}})$. The slope of that curve is $\partial f/\partial x$ (for that fixed $y$).
2. Now change $y$ a little. Does that x-slope change? The rate at which the x-slope changes with $y$ is $\partial^2 f/\partial y\partial x$.
   - If $\partial^2 f/\partial y\partial x > 0$: increasing $y$ makes the slope in $x$ more positive (surface tilts so the x-direction rises faster).
   - If $\partial^2 f/\partial y\partial x < 0$: increasing $y$ makes the slope in $x$ more negative (surface tilts to reduce rise in x-direction).

---

## Mixed partials in the 2nd-order Taylor expansion (why cross-terms appear)

**Taylor expansion of two variables:**

$$f(x,y) = \sum_{n=0}^{\infty} \frac{1}{n!}\left[(x-a)\frac{\partial}{\partial x} + (y-b)\frac{\partial}{\partial y}\right]^n f(a,b)$$

**Second-order Taylor expansion** of $f$ near $(x_0, y_0)$ (using $dx = x - x_0$, $dy = y - y_0$):

$$f(x_0+dx, y_0+dy) \approx f(x_0,y_0) + \underbrace{f_x\,dx + f_y\,dy}_{\text{first-order terms}} + \underbrace{\tfrac12\left[f_{xx}\,dx^2 + 2f_{xy}\,dx\,dy + f_{yy}\,dy^2\right]}_{\text{second-order terms}}$$

Note the cross-term: $2f_{xy}\,dx\,dy$.

- That term comes directly from mixed partials.
- It contributes when both $dx$ and $dy$ are nonzero: it shows that the combined change in $x$ and $y$ produces an effect that is not explained by separate $x^2$ and $y^2$ curvature alone.
- The coefficient 2 appears because when you expand the quadratic form $(dx, dy)\,H\,(dx, dy)^T$ you get two identical off-diagonal contributions.

---

## Symmetry (Clairaut / Young)

Under mild conditions (continuous second partials in a neighborhood), mixed partials are equal:

$$\frac{\partial^2 f}{\partial x\partial y} = \frac{\partial^2 f}{\partial y\partial x}$$

This is useful because:

- It means the Hessian matrix is symmetric.
- The quadratic form $v^THv$ is well-defined and obeys usual rules for curvature.

If equality fails, the function's second derivatives are not "nice" (discontinuous or singular behavior).

---

## Numeric illustration (small numbers)

Take $f(x,y) = x^2y$. Evaluate near $(x_0,y_0) = (1,2)$. Let $dx = 0.1$, $dy = -0.05$.

**Compute second derivatives at the point:**

| | Formula | At (1,2) |
|---|---|---|
| $f_{xx}$ | $\partial^2/\partial x^2\,(x^2y) = 2y$ | $2 \cdot 2 = 4$ |
| $f_{yy}$ | $\partial^2/\partial y^2\,(x^2y) = 0$ | 0 |
| $f_{xy}$ | $\partial^2/\partial x\partial y\,(x^2y) = 2x$ | $2 \cdot 1 = 2$ |

**Second-order Taylor correction:**

$$
\begin{aligned}
&\approx \tfrac12\left[f_{xx}\,dx^2 + 2f_{xy}\,dx\,dy + f_{yy}\,dy^2\right] \\
&= \tfrac12\left[4(0.1)^2 + 2 \cdot 2 \cdot (0.1)(-0.05) + 0 \cdot (\dots)\right] \\
&= \tfrac12\left[4 \cdot 0.01 + 4(-0.005)\right] \\
&= \tfrac12\left[0.04 - 0.02\right] \\
&= \tfrac12 \cdot 0.02 = 0.01
\end{aligned}
$$

Notice how the mixed term $2f_{xy}\,dx\,dy = 4(-0.005) = -0.02$ reduces the pure $dx^2$ contribution 0.04. So the interaction of $dx$ and $dy$ changed the overall second-order change.

**Interpretation:**

- Even though $dy$ is small and $f_{yy} = 0$, the product $dx \cdot dy$ and nonzero $f_{xy}$ significantly affected the second-order correction.
- This is exactly why mixed partials matter in approximations and optimization.

---

## Summary

- Mixed partials $\partial^2 f/\partial x\partial y$ measure how the slope in one variable changes when you vary the other variable.
- They appear as cross-terms ($dx\,dy$) in the second-order Taylor expansion and are essential for understanding curvature in mixed directions.
- Mixed terms capture coupling: they tell you how joint small changes ($dx$ and $dy$ together) influence the function differently than separate changes.
- If second partials are continuous, $\partial^2 f/\partial x\partial y = \partial^2 f/\partial y\partial x$ and the Hessian is symmetric.

## Topics

[[Curvature]] · [[Derivative]] · [[Hessian]] · [[Jacobian]] · [[Quadratic form]] · [[Taylor series]]
