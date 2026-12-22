---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_multivariable_intro.py
part_of: "[[Multivariable calculus]]"
tags: [math/calculus, level/2-core]
---
# Multivariable calculus: introduction

Part 1 of [[Multivariable calculus]] · Map: [[Calculus (map)]]


*Multivariable calculus — intro*

Multivariable calculus extends ordinary calculus (which deals with one variable, like $f(x)$) to functions that depend on two or more variables, such as $f(x, y) = x^2 + y^2$ or $f(x, y, z) = x^2y + e^z$.

Instead of dealing with curves, you now deal with surfaces (for two variables) or hypersurfaces (for higher dimensions). It focuses on how functions change when more than one variable changes — finding slopes, tangents, maxima/minima, and directions of fastest change in multidimensional space.

---

## 2. Partial Derivatives

For a function $f(x, y)$, a partial derivative measures how $f$ changes with respect to one variable while keeping the others constant.

**Example:** $f(x, y) = x^2y + 3x$

- Partial derivative with respect to $x$: $\dfrac{\partial f}{\partial x} = 2xy + 3$ (treat $y$ as constant)
- Partial derivative with respect to $y$: $\dfrac{\partial f}{\partial y} = x^2$ (treat $x$ as constant)

These represent the "slopes" of the surface in the $x$ and $y$ directions.

## 3. Gradient (∇f)

The gradient of a scalar function $f(x, y, z, \dots)$ is the vector of all its partial derivatives:

$$\nabla f = \left[\frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \dots, \frac{\partial f}{\partial x_n}\right]^T$$

**Example:** $f(x, y) = x^2 + y^2$, $\nabla f(x, y) = [2x, 2y]$

**Meaning:**

- The direction of $\nabla f$ points to where $f$ increases the fastest.
- The magnitude of $\nabla f$ gives the rate of that maximum increase.

> If you imagine a mountain surface $f(x, y)$, the gradient points "uphill" in the steepest direction.

---

## 4. Critical Points (where ∇f = 0)

A critical point occurs where the gradient is zero: $\nabla f(x, y) = 0$. That means all partial derivatives are zero:

$$\frac{\partial f}{\partial x} = 0, \qquad \frac{\partial f}{\partial y} = 0$$

At such points, the function may have:

- A local minimum (bottom of a valley)
- A local maximum (top of a hill)
- A saddle point (neither min nor max, like a horse saddle)

We use the second derivative test (Hessian) to classify them.

**Example:** $f(x, y) = x^2 + y^2$, $\nabla f = [2x, 2y]$. Set $\nabla f = 0$ → $(x, y) = (0, 0)$. Since $f(x, y) \ge 0$ and minimal at $(0, 0)$, it is a local (and global) minimum.

---

## 5. Hessian Matrix

The Hessian matrix of a function $f(x, y)$ is a square matrix of second-order partial derivatives:

$$H(f) = \begin{bmatrix} \dfrac{\partial^2 f}{\partial x^2} & \dfrac{\partial^2 f}{\partial x\,\partial y} \\[2mm] \dfrac{\partial^2 f}{\partial y\,\partial x} & \dfrac{\partial^2 f}{\partial y^2} \end{bmatrix}$$

It captures the curvature of the function in multiple directions.

---

## 6. Second Derivative (Hessian) Test for Two Variables

Suppose $(x_0, y_0)$ is a critical point (where $\nabla f = 0$). Compute the determinant of the Hessian:

$$D = f_{xx}(x_0, y_0)\,f_{yy}(x_0, y_0) - \left(f_{xy}(x_0, y_0)\right)^2$$

Then:

- If $D > 0$ and $f_{xx} > 0$ → local minimum
- If $D > 0$ and $f_{xx} < 0$ → local maximum
- If $D < 0$ → saddle point
- If $D = 0$ → inconclusive (need further analysis)

---

## 7. Example 1 — Minimum

$f(x, y) = x^2 + y^2$

- $f_x = 2x$, $f_y = 2y$ → critical point $(0, 0)$
- $f_{xx} = 2$, $f_{yy} = 2$, $f_{xy} = 0$
- $D = (2)(2) - 0 = 4 > 0$, $f_{xx} = 2 > 0$

→ $(0,0)$ is a local (and global) minimum.

## 8. Example 2 — Saddle Point

$f(x, y) = x^2 - y^2$

- $f_x = 2x$, $f_y = -2y$ → critical point $(0, 0)$
- $f_{xx} = 2$, $f_{yy} = -2$, $f_{xy} = 0$
- $D = (2)(-2) - 0 = -4 < 0$

→ $(0,0)$ is a saddle point.

## 9. Example 3 — Maximum

$f(x, y) = -x^2 - y^2$

- $f_x = -2x$, $f_y = -2y$ → critical point $(0, 0)$
- $f_{xx} = -2$, $f_{yy} = -2$, $f_{xy} = 0$
- $D = (-2)(-2) - 0 = 4 > 0$, $f_{xx} = -2 < 0$

→ $(0,0)$ is a local (and global) maximum.

---

## 10. Summary Table

| Case | D | $f_{xx}$ | Type |
|---|---|---|---|
| $D > 0$, $f_{xx} > 0$ | + | + | Local minimum |
| $D > 0$, $f_{xx} < 0$ | + | − | Local maximum |
| $D < 0$ | − | — | Saddle point |
| $D = 0$ | 0 | — | Inconclusive |

---

## 11. Higher Dimensions

For functions $f(x_1, x_2, \dots, x_n)$, the Hessian is an $n \times n$ matrix. Classification uses eigenvalues:

- All eigenvalues $> 0$ → local minimum
- All eigenvalues $< 0$ → local maximum
- Mixed signs → saddle point

[[Second derivative test - Hessian determinant and eigenvalues]] →

## Topics

[[Behaviour classification]] · [[Derivative]] · [[Determinant]] · [[Eigenvalues and eigenvectors]] · [[Gradient]] · [[Hessian]]
