---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_jacobian_review.py
tags: [math/geometry-processing, level/2-core]
---
# Jacobian review

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_jacobian_review.py`


*Jacobian, directional derivative, and local linearization*

## 1. Basic idea

For a single-variable function $y = f(x)$, the derivative $f'(x)$ tells us how a small change in $x$ affects $y$:

$$\Delta y \approx f'(x)\,\Delta x$$

So the derivative is a local "sensitivity" or "slope" of the function. For a multivariable function with multiple outputs, we need the same idea for every input-output pair. That is what the Jacobian provides.

---

## 2. Jacobian as a local "machine"

Suppose $F(x,y) = (u,v)$. There are 2 inputs ($x$, $y$) and 2 outputs ($u$, $v$). The Jacobian is

$$J = \begin{bmatrix} \partial u/\partial x & \partial u/\partial y \\ \partial v/\partial x & \partial v/\partial y \end{bmatrix}$$

The most useful interpretation is:

> The Jacobian is a local machine that tells how small input changes produce small output changes (small changes for each of the outputs).

In general,

$$\Delta F \approx J\,\Delta p, \qquad \Delta p = \begin{bmatrix} \Delta x \\ \Delta y \end{bmatrix}, \qquad \Delta F = \begin{bmatrix} \Delta u \\ \Delta v \end{bmatrix}.$$

---

## 3. Why does the Jacobian have this particular form?

The organization is:

| | input $x$ | input $y$ |
|---|---|---|
| output $u$ | $\partial u/\partial x$ | $\partial u/\partial y$ |
| output $v$ | $\partial v/\partial x$ | $\partial v/\partial y$ |

Therefore: **Rows = outputs, Columns = inputs.**

For example, $\partial u/\partial x$ means: "How does output $u$ change when input $x$ changes?" while $\partial v/\partial x$ means: "How does output $v$ change when input $x$ changes?"

The matrix arrangement is useful because ordinary matrix multiplication then combines all these effects:

$$\begin{bmatrix} \Delta u \\ \Delta v \end{bmatrix} \approx \begin{bmatrix} \partial u/\partial x & \partial u/\partial y \\ \partial v/\partial x & \partial v/\partial y \end{bmatrix}\begin{bmatrix} \Delta x \\ \Delta y \end{bmatrix}$$

Therefore,

$$\Delta u \approx \frac{\partial u}{\partial x}\Delta x + \frac{\partial u}{\partial y}\Delta y, \qquad \Delta v \approx \frac{\partial v}{\partial x}\Delta x + \frac{\partial v}{\partial y}\Delta y$$

The Jacobian therefore collects all the first-order effects in one matrix.

---

## 4. Example

Let $u = x^2 + y$, $v = xy$. Therefore, $F(x,y) = (x^2+y, xy)$. The Jacobian is

$$J = \begin{bmatrix} 2x & 1 \\ y & x \end{bmatrix}$$

At the point $(1,2)$,

$$J = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}$$

This says:

- A small change in $x$ affects $(u,v)$ according to $\begin{bmatrix} 2 \\ 2 \end{bmatrix}$.
- A small change in $y$ affects $(u,v)$ according to $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$.

These are the two columns of the Jacobian.

---

## 5. Why is this useful?

Suppose the input changes by $\Delta p = \begin{bmatrix} 0.01 \\ 0 \end{bmatrix}$. Then

$$\Delta F \approx J\,\Delta p = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 0.01 \\ 0 \end{bmatrix} = \begin{bmatrix} 0.02 \\ 0.02 \end{bmatrix}$$

So a tiny movement of 0.01 in $x$ produces approximately $\Delta u = 0.02$, $\Delta v = 0.02$ in the outputs.

We did not need to recalculate the entire nonlinear function. The Jacobian gives the local approximation immediately.

---

## 6. Directional derivative

Now suppose we do not simply change $x$ or $y$. Instead, we move in some direction $d = \begin{bmatrix} d_1 \\ d_2 \end{bmatrix}$. Then the Jacobian tells us the output change caused by movement in that direction: $Jd$. This is the vector-valued analogue of a directional derivative.

For example, using $J = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}$ and $d = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ we get

$$Jd = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$$

So moving in the x-direction causes the output to change locally in the direction $(2,2)$. If instead $d = \begin{bmatrix} 1/\sqrt2 \\ 1/\sqrt2 \end{bmatrix}$, then

$$Jd = \begin{bmatrix} 3/\sqrt2 \\ 3/\sqrt2 \end{bmatrix}$$

So the output responds differently to this different input direction.

---

## 7. Comparison with a scalar function

For a scalar function $f(x,y)$ the gradient is

$$\nabla f = \begin{bmatrix} \partial f/\partial x \\ \partial f/\partial y \end{bmatrix}$$

The directional derivative is $D_d f = \nabla f\cdot d$.

| | Scalar output | Vector output $F(x,y) = (u,v)$ |
|---|---|---|
| Operation | gradient · direction | Jacobian × direction ($Jd$) |
| Result | one number | a vector |
| Meaning | how fast the scalar function changes in that direction | how every output component changes in that direction |

---

## 8. Why the dot product appears for a scalar function

The gradient contains the partial derivatives $\nabla f = [\partial f/\partial x,\ \partial f/\partial y]^T$. Suppose the movement is $d = [d_1, d_2]^T$. Then

$$\nabla f\cdot d = \frac{\partial f}{\partial x}d_1 + \frac{\partial f}{\partial y}d_2$$

This combines the effect of both input changes into one number. So the directional derivative is essentially asking: *"Given that I move this way, what is the resulting rate of change of the output?"*

---

## 9. Jacobian as a generalized derivative

| Inputs / outputs | Derivative information |
|---|---|
| One input and one output: $y = f(x)$ | the derivative $f'(x)$ |
| Several inputs but one output: $f(x,y)$ | the gradient |
| Several inputs and several outputs: $F(x,y) = (u,v)$ | the Jacobian |

So the Jacobian is best understood as a generalization of the ordinary derivative. It is the local linear approximation of a multivariable function. In compact form:

$$F(p + \Delta p) \approx F(p) + J(p)\,\Delta p$$

The Jacobian tells us how the function behaves locally around the point $p$.

---

## 10. Geometric interpretation

A geometric interpretation is useful but is not required. For a 2-input, 2-output function, the Jacobian can be viewed as a local transformation of space. It can describe local:

- stretching
- compression
- rotation
- shearing

But the more general interpretation is the "local sensitivity machine":

```
input changes
↓
J
↓
output changes
```

This interpretation also works when the dimensions are different. For example, $F(x,y) = (u,v,w)$ has 2 inputs and 3 outputs. Its Jacobian is

$$J = \begin{bmatrix} \partial u/\partial x & \partial u/\partial y \\ \partial v/\partial x & \partial v/\partial y \\ \partial w/\partial x & \partial w/\partial y \end{bmatrix}$$

It is a 3 × 2 matrix. It still works exactly the same way: 3 output changes = $J$ × 2 input changes. Therefore, you do not need to visualize the Jacobian geometrically.

> **The conceptual definition is:** "The Jacobian tells how small changes in every input affect every output, locally."

---

## J(p)Δp vs J(p)d

$J(p)\Delta p$ and $J(p)d$ have the same mathematical form, but different meanings.

### 1. J(p)Δp

$\Delta p$ is an actual small displacement in the input.

$$F(p + \Delta p) \approx F(p) + J(p)\,\Delta p$$

So: $J(p)\Delta p \approx$ change in the output. It tells us how much the output changes for this particular small movement.

### 2. J(p)d

$d$ is a direction vector, usually a unit vector. $J(p)d$ gives the rate of output change per unit movement in direction $d$. For example:

$$J = \begin{bmatrix} \partial u/\partial x & \partial u/\partial y \\ \partial v/\partial x & \partial v/\partial y \end{bmatrix}, \qquad d = \begin{bmatrix} dx \\ dy \end{bmatrix}$$

Then:

$$Jd = \begin{bmatrix} (\partial u/\partial x)dx + (\partial u/\partial y)dy \\ (\partial v/\partial x)dx + (\partial v/\partial y)dy \end{bmatrix}$$

Each row of $J$ performs a dot product with $d$. So:

- first row · $d$ = directional change of $u$
- second row · $d$ = directional change of $v$

Therefore, $Jd$ gives the directional derivative of every output component.

### 3. Connection between them

If the actual displacement is $\Delta p = \varepsilon d$, where $\varepsilon$ is a small distance, then:

$$J\Delta p = J(\varepsilon d) = \varepsilon Jd$$

So:

- $Jd$ = change per unit distance
- $J\Delta p$ = actual approximate change

### 4. Scalar case

For a scalar function $f(x,y)$, the gradient contains the same derivative information: $\nabla f = [\partial f/\partial x, \partial f/\partial y]$. The directional derivative is $D_d f = \nabla f\cdot d$. So the scalar case is essentially one dot product.

For a vector-valued function, we do the same thing for every output: $Jd$ = directional derivative of $F$.

> The Jacobian is therefore a generalization of the gradient/derivative to multiple outputs.

## Topics

[[Derivative]] · [[Dot product]] · [[Gradient]] · [[Jacobian]]
