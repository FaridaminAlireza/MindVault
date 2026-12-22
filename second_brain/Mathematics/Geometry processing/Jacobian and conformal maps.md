---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_jacobian_and_conformal_maps.py
tags: [math/geometry-processing, level/2-core]
---
# Jacobian and conformal maps

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_jacobian_and_conformal_maps.py`


*Jacobian matrices and conformal maps*

## 1. The map

A map $F$ takes an input point $(x, y)$ and produces an output point $(u, v)$. We write:

$$F(x, y) = \big(u(x, y),\ v(x, y)\big)$$

The output coordinates may depend on both input coordinates.

**Example:** $u = 2x$, $v = 2y$. This doubles both coordinates. Every point moves twice as far from the origin. The map uniformly scales the plane by two.

## 2. The Jacobian matrix

The Jacobian contains first partial derivatives:

$$J = \begin{bmatrix} u_x & u_y \\ v_x & v_y \end{bmatrix}$$

Here, $u_x$ means partial derivative of $u$ with respect to $x$. The other entries have similar meanings.

| Entry | Meaning |
|---|---|
| $u_x$ | how $u$ changes when $x$ changes, holding $y$ fixed |
| $u_y$ | how $u$ changes when $y$ changes, holding $x$ fixed |
| $v_x$ | how $v$ changes when $x$ changes, holding $y$ fixed |
| $v_y$ | how $v$ changes when $y$ changes, holding $x$ fixed |

The entries measure local output sensitivity. For $u = 2x$ and $v = 2y$:

$$J = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$$

The diagonal entries show doubling. The zero entries show no cross-dependence.

## 3. Why the Jacobian multiplies displacements

Start at point $P = (x, y)$. Take a small displacement $h = (dx, dy)$. The new point is $P + h$. Both coordinates may change slightly. For small displacements:

- change in $u$ ≈ $u_x\,dx + u_y\,dy$
- change in $v$ ≈ $v_x\,dx + v_y\,dy$

Together:

$$\begin{bmatrix} \text{change in } u \\ \text{change in } v \end{bmatrix} \approx \begin{bmatrix} u_x & u_y \\ v_x & v_y \end{bmatrix}\begin{bmatrix} dx \\ dy \end{bmatrix}$$

In short:

$$F(P + h) - F(P) \approx Jh$$

This is the local linear approximation. Even nonlinear maps behave approximately linearly near a point, for sufficiently small displacements.

## 4. The Jacobian columns

Write the columns as $c_1 = (u_x, v_x)$, $c_2 = (u_y, v_y)$.

- The first column describes the local image of the horizontal basis direction.
- The second column describes the local image of the vertical basis direction.

The standard basis vectors are $e_1 = (1, 0)$, $e_2 = (0, 1)$. Multiplying by the Jacobian gives:

$$Je_1 = c_1, \qquad Je_2 = c_2$$

Thus, the Jacobian columns show where the two basis directions go.

## 5. Conformal maps

A conformal map preserves angles locally. An orientation-preserving conformal map also preserves orientation rather than reflecting it. Locally, it acts like uniform scaling combined with rotation.

For a two-dimensional conformal map, the Jacobian columns must have equal lengths and must be perpendicular.

- Equal lengths mean both basis directions are stretched by the same amount.
- Perpendicular columns mean their right angle remains a right angle after mapping.

The conditions are:

$$\|c_1\| = \|c_2\|, \qquad c_1\cdot c_2 = 0$$

In partial derivatives:

$$u_x^2 + v_x^2 = u_y^2 + v_y^2, \qquad u_xu_y + v_xv_y = 0$$

## 6. Why the columns are enough

Any displacement can be written as a combination of the basis vectors: $h = dx\,e_1 + dy\,e_2$. Because matrix multiplication is linear:

$$Jh = dx\,Je_1 + dy\,Je_2$$

Therefore, knowing both columns tells us how every displacement direction transforms. We do not need to test infinitely many directions individually. This describes local behavior, not necessarily the map's behavior everywhere.

## 7. The general conformal Jacobian

Start with the general Jacobian $J = \begin{bmatrix} u_x & u_y \\ v_x & v_y \end{bmatrix}$. For an orientation-preserving conformal map, the matrix must have this form:

$$J = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$$

This is the general local form, not merely one example. The values $a$ and $b$ can vary from point to point. They combine local scaling and rotation.

- The local scale factor is $\sqrt{a^2 + b^2}$.
- The rotation angle is determined by the relative values of $a$ and $b$.

| Example | $J$ | Effect |
|---|---|---|
| $a = 0$, $b = 1$ | $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ | Rotates directions 90 degrees counterclockwise. It does not change lengths. |
| $a = 2$, $b = 0$ | $\begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$ | Uniformly scales lengths by two. It does not rotate directions. |
| $a = 1$, $b = 1$ | $\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ | Combines a 45-degree counterclockwise rotation with uniform scaling by $\sqrt2$. |

## 8. Orientation and the determinant

For a two-by-two matrix $J = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ the determinant is:

$$\det(J) = ad - bc$$

The absolute determinant gives the area of the parallelogram formed by the columns. The determinant sign indicates orientation.

| Determinant | Meaning |
|---|---|
| Positive | the columns preserve the standard orientation. |
| Negative | the columns reverse the standard orientation. |
| Zero | the columns are dependent, and area collapses. |

## 9. Why the determinant points out of the page

Let the columns be $c_1 = (a, c)$, $c_2 = (b, d)$. Treat them as three-dimensional vectors with z-coordinate zero. Their cross product is:

$$c_1 \times c_2 = (0, 0, ad - bc)$$

Therefore:

- Positive determinant points toward positive z, which is out of the page.
- Negative determinant points toward negative z, which is into the page.
- Zero determinant gives no nonzero cross product.

The shape does not move out of the page. The perpendicular direction represents its orientation. This interpretation uses the right-hand rule.

## 10. Reflection across the horizontal axis

Consider this map: $u = x$, $v = -y$. Its Jacobian is:

$$J = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$$

Its determinant is negative one. The horizontal direction stays unchanged. The vertical direction reverses. A point above the horizontal axis moves below it, and vice versa.

A counterclockwise traversal becomes clockwise. Thus, the map reverses orientation. The shape remains in the same plane. It has been reflected within that plane.

## 11. Rotation does not reverse orientation

A 90-degree counterclockwise rotation has:

$$J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$

Its determinant is positive one. The directions rotate, but orientation remains. This differs from reflection across an axis.

## 12. Orientation-reversing conformal maps

An orientation-reversing conformal Jacobian can be:

$$J = \begin{bmatrix} a & b \\ b & -a \end{bmatrix}$$

Its determinant is $-(a^2 + b^2)$. For a nonsingular map, this is negative. Angles remain preserved, but orientation reverses.

## 13. Why the determinant must be positive

For an orientation-preserving conformal map, $J = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, its determinant is:

$$a^2 + b^2$$

This is positive whenever $a$ and $b$ are not both zero. If both are zero, the map collapses all local directions to zero. That point is singular, not conformal in the nonsingular sense.

## 14. Checking the map, not a particular shape

We test the Jacobian's action on basis directions. This characterizes the local map itself. We do not need a particular shape to test the local angle-preserving property.

However, for a nonlinear map, the Jacobian may vary across the plane. Checking one point only establishes the behavior at that point. To establish conformality throughout a region, the conditions must hold at every point, with differentiability and nonsingularity.

For a linear map, the Jacobian is constant. Checking it once then describes the map everywhere.

## 15. Final summary

- The Jacobian describes local changes in coordinates.
- Its columns show images of the basis directions.
- For orientation-preserving conformality: the columns have equal lengths, and their dot product is zero.
- Equivalently, the Jacobian has form $J = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$. Its determinant is positive when nonsingular.
- The map locally combines rotation and uniform scaling.
- A negative determinant indicates orientation reversal, as in reflection across the horizontal axis.

> The determinant's sign is not physical movement toward or away from the page. It encodes the orientation of the transformation.

## Topics

[[Change of basis (topic)]] · [[Conformal maps (topic)]] · [[Cross product]] · [[Derivative]] · [[Determinant]] · [[Jacobian]] · [[Rotation]]
