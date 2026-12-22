---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_linalg_gradient_dot_product.py
tags: [math/calculus, level/2-core]
---
# Gradient and the dot product

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_linalg_gradient_dot_product.py`

![[gradient_contours.png|560]]
*Figure: Gradient arrows of f(x, y) = x² + 2y² cross every level curve at right angles and point to the steepest increase; along a level curve the directional derivative ∇f·u is 0.*


*Gradient Dot Product*

## 1. Definition

The **gradient** of a scalar function $f(x, y, z, \dots)$ is the vector of its partial derivatives:

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}, \dots\right)$$

The **dot product** of the gradient $\nabla f$ with another vector $\mathbf{v}$ gives the **directional derivative** of $f$ along the direction of $v$:

$$D_v f = \nabla f \cdot v$$

- $\nabla f \cdot v = \dfrac{\partial f}{\partial x}v_x + \dfrac{\partial f}{\partial y}v_y + \dfrac{\partial f}{\partial z}v_z + \dots$
- This measures the rate of change of $f$ in the direction of vector $v$.
- If $v$ is a unit vector, it gives the rate of change per unit distance along $v$.

---

## 2. Example 1 (2D function)

Let $f(x, y) = x^2 + y^2$, and let $v = (1, 2)$.

**Step 1:** Compute the gradient

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right) = (2x, 2y)$$

**Step 2:** Compute the dot product with $v$

$$\nabla f \cdot v = (2x, 2y) \cdot (1, 2) = (2x)(1) + (2y)(2) = 2x + 4y$$

**Step 3:** Example at point $(x, y) = (1, 3)$

$$\nabla f \cdot v = 2(1) + 4(3) = 2 + 12 = 14$$

So the rate of change of $f$ in the direction of $v$ at $(1, 3)$ is 14.

---

## 3. Example 2 (3D function)

Let $f(x, y, z) = xyz$, and $v = (1, -1, 2)$.

**Step 1:** Compute the gradient

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}\right) = (yz, xz, xy)$$

**Step 2:** Dot product with $v$

$$\nabla f \cdot v = (yz, xz, xy) \cdot (1, -1, 2) = yz \cdot 1 + xz \cdot (-1) + xy \cdot 2 = yz - xz + 2xy$$

**Step 3:** Example at point $(x, y, z) = (1, 2, 3)$

$$\nabla f \cdot v = (2\cdot3) - (1\cdot3) + 2(1\cdot2) = 6 - 3 + 4 = 7$$

So the rate of change of $f$ along $v$ at $(1, 2, 3)$ is 7.

---

## 4. Key Points

- The gradient points in the **direction of maximum increase** of the function.
- The dot product with a vector $v$ measures how much the function increases in that specific direction.
- If $\nabla f \cdot v = 0$, the function does **not change** in the direction of $v$ ($v$ is tangent to a level surface).

## Topics

[[Derivative]] · [[Dot product]] · [[Gradient]]
