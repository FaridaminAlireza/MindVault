---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_tangent_direction.py
part_of: "[[Gradient and tangent directions]]"
tags: [math/geometry-processing, level/2-core]
---
# Gradient, tangent directions and the zero dot product

Part 1 of [[Gradient and tangent directions]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> Why is the gradient perpendicular to a level curve or level surface? Moving along the level set does not change the function's value, so the directional derivative $\nabla f \cdot \mathbf{t}$ in any tangent direction $\mathbf{t}$ must be zero — and a zero dot product means perpendicular. This note works through that argument with 2D and 3D examples. It is why $\nabla f$ gives the normal of an implicit surface (see [[Distance fields]], [[Plane formula]]).

## 1. The main idea

Suppose a function $f$ assigns a number to each point in space. A level set contains all points where the function has the same value:

$$f(x, y) = k$$

The number $k$ is fixed for one particular level set. Changing $k$ usually gives a different curve, surface, or higher-dimensional set.

If we move along one level set, the value of $f$ does not change. Therefore, the instantaneous rate of change of $f$ in a tangent direction is zero. The key rule is:

$$\text{gradient of } f\cdot\text{tangent direction} = 0, \qquad \nabla f\cdot v = 0$$

This means that the gradient is perpendicular to every tangent direction to the level set, provided the gradient is nonzero and the level set is smooth at the point.

## 2. What the gradient means

For a function of two variables, $f(x, y)$, the gradient is

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right)$$

For a function of three variables, $f(x, y, z)$, it is

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}\right)$$

In general, the gradient contains all the first partial derivatives. The gradient points in the direction of the function's steepest local increase. It is also normal (perpendicular) to the level set.

A tangent vector points along the level set. Moving in a tangent direction keeps the function value unchanged, at least instantaneously.

## 3. Two-dimensional example: a straight line

Consider $f(x, y) = 2x + 3y$. Its level sets are $2x + 3y = k$. For example:

| $k$ | Level line |
|---|---|
| 6 | $2x + 3y = 6$ |
| 9 | $2x + 3y = 9$ |
| 12 | $2x + 3y = 12$ |

These are different parallel lines. Changing $k$ moves the line, but does not change its orientation.

The gradient is $\nabla f = (2, 3)$. It is the same everywhere because the partial derivatives are constant. A tangent direction is $v = (3, -2)$.

Why does this direction run along each line? The change in $2x + 3y$ for a movement of $(3, -2)$ is $2(3) + 3(-2) = 6 - 6 = 0$. The dot product confirms this:

$$\nabla f\cdot v = (2, 3)\cdot(3, -2) = 2(3) + 3(-2) = 0$$

So $(3, -2)$ is perpendicular to the gradient $(2, 3)$ and parallel to every level line.

> **Important:** The same tangent direction works for every $k$ in this example because $f$ is linear and all its level sets are parallel straight lines. The lines are in different positions, but have the same orientation.

## 4. Why a zero dot product means perpendicular

For two vectors $a$ and $b$,

$$a\cdot b = |a|\,|b|\cos\theta$$

where $\theta$ is the angle between them. If both vectors are nonzero and their dot product is zero, then $\cos\theta = 0$, so the angle is 90 degrees. Therefore, the vectors are perpendicular.

For our example, $(2, 3)\cdot(3, -2) = 0$, which shows that the gradient and tangent direction are perpendicular.

## 5. Why the dot product is zero: the chain rule

Imagine moving along a curve, with position $x(t) = (x(t), y(t))$. The velocity vector is the direction and rate of movement:

$$v = \left(\frac{dx}{dt}, \frac{dy}{dt}\right)$$

Suppose the curve stays on a level set, so $f$ has the constant value $k$. Then $f(x(t), y(t)) = k$. Because $k$ does not change, its derivative with respect to $t$ is zero: $df/dt = 0$. By the multivariable chain rule,

$$\frac{df}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$$

This is exactly the dot product of the gradient and the velocity: $df/dt = \nabla f\cdot v$. Therefore,

$$\nabla f\cdot v = 0$$

This is the general reason behind the rule. It is not a coincidence specific to the example.

## 6. Three-dimensional example: a plane

Consider $f(x, y, z) = 2x + 3y + 4z$. Its level surfaces satisfy $2x + 3y + 4z = k$. Each level set is a plane. The gradient is $\nabla f = (2, 3, 4)$.

A plane has two independent tangent directions. The gradient is perpendicular to both of them. For example, choose $v_1 = (3, -2, 0)$, $v_2 = (2, 0, -1)$.

- Check the first direction: $(2, 3, 4)\cdot(3, -2, 0) = 2(3) + 3(-2) + 4(0) = 6 - 6 + 0 = 0$
- Check the second direction: $(2, 3, 4)\cdot(2, 0, -1) = 2(2) + 3(0) + 4(-1) = 4 + 0 - 4 = 0$

Both directions lie along the plane: moving in either direction does not change $2x + 3y + 4z$.

Unlike a line in 2D, a plane in 3D has more than one independent tangent direction. The gradient is perpendicular to all tangent directions in the plane.

## 7. Does the same tangent direction work for every level set?

Not always. It does for the linear examples above, but not generally for nonlinear functions. Consider

$$f(x, y) = x^2 + y^2$$

The level sets are $x^2 + y^2 = k$. For positive $k$, these are circles centered at the origin. The gradient is $\nabla f = (2x, 2y)$. Unlike the earlier example, the gradient depends on the point $(x, y)$.

- At the point $(r, 0)$, a tangent direction to the circle is $v = (0, 1)$. The gradient there is $(2r, 0)$, so $(2r, 0)\cdot(0, 1) = 0$.
- At the point $(0, r)$, a tangent direction is $v = (1, 0)$. The gradient there is $(0, 2r)$, so $(0, 2r)\cdot(1, 0) = 0$.

The tangent direction changes as we move around the circle. The direction also depends on the location on the level set.

For circles of different radii, the gradient's magnitude changes, but at corresponding points the tangent orientation is the same. In general, for nonlinear functions, tangent directions vary with position, although special symmetries can make some directions repeat.

## 8. Generalization to n dimensions

For a function of $n$ variables, $f(x_1, x_2, \dots, x_n)$, a level set is defined by $f(x_1, x_2, \dots, x_n) = k$. The gradient is

$$\nabla f = \left(\frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \dots, \frac{\partial f}{\partial x_n}\right)$$

A tangent direction is $v = (v_1, v_2, \dots, v_n)$. The dot-product condition becomes $\nabla f\cdot v = 0$. Expanded:

$$\frac{\partial f}{\partial x_1}v_1 + \frac{\partial f}{\partial x_2}v_2 + \dots + \frac{\partial f}{\partial x_n}v_n = 0$$

This says that the gradient is perpendicular to every tangent direction along which the function remains constant. The same chain-rule argument proves it in any number of dimensions:

$$\frac{df}{dt} = \nabla f\cdot v = 0$$

## 9. How the geometry changes with dimension

| Dimension | Regular level set | Independent tangent directions | Gradient |
|---|---|---|---|
| 2D | usually a curve | 1 | perpendicular to the tangent direction |
| 3D | usually a surface | 2 | perpendicular to both, and therefore to the tangent plane |
| 4D | usually a 3D hypersurface | 3 | perpendicular to all of them |
| $n$D | usually an $(n-1)$-dimensional hypersurface | $n-1$ | perpendicular to every tangent direction |

These descriptions assume the gradient is nonzero at the point. If the gradient is zero, the usual perpendicular-gradient conclusion may not identify a unique normal direction.

## 10. The key distinctions to remember

**Gradient:**

- A vector of partial derivatives.
- Points in the direction of steepest local increase.
- Is perpendicular to the level set at a regular point.

**Tangent vector:**

- Points along the curve, surface, or hypersurface.
- Describes a direction in which you can move while remaining on the level set, at least locally.

**Dot product equals zero:**

- Means the two vectors are perpendicular, provided they are nonzero.
- Here, it expresses that the function has zero instantaneous change along a tangent direction.

**Linear versus nonlinear functions:**

- For a linear function such as $f(x, y) = 2x + 3y$, the gradient is constant and all level lines are parallel. The same tangent direction works for every level line.
- For a nonlinear function such as $f(x, y) = x^2 + y^2$, the gradient usually changes with position, and tangent directions generally change along the level set.

## 11. Links to illustrations

- [Gradient perpendicular to contour lines (OpenStax Calculus Vol. 3, 4.6)](https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient)
- [Khan Academy material on the gradient and level curves](https://www.khanacademy.org/math/multivariable-calculus)
- [Search: gradient perpendicular to a level curve](https://www.google.com/search?tbm=isch&q=gradient+perpendicular+to+level+curve+tangent+vector)
- [Search: 3D plane and its normal vector](https://www.google.com/search?tbm=isch&q=3D+plane+normal+vector+two+tangent+vectors)
- [Search: contour circles and gradient vectors](https://www.google.com/search?tbm=isch&q=contour+plot+gradient+vectors+concentric+circles)

## Final summary

A level set consists of points where $f$ has a constant value. Moving along the level set does not change $f$. By the chain rule, the rate of change is the gradient dotted with the tangent direction. Since that rate is zero,

$$\nabla f\cdot v = 0$$

> Therefore, at a regular point, the gradient is perpendicular to all tangent directions. This works in 2D, 3D, and $n$ dimensions.

[[Derivative, gradient and tangent slope]] →

## Topics

[[Chain rule]] · [[Derivative]] · [[Dot product]] · [[Gradient]]
