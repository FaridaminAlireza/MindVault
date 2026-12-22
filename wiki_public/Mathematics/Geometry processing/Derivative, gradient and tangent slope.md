---
type: concept
level: 1-foundation
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_conformal_mapping.py
part_of: "[[Conformal maps]]"
tags: [math/geometry-processing, level/1-foundation]
---
# Derivative, gradient and tangent slope

Part 2 of [[Conformal maps]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> Three closely related ideas are easy to mix up: the **derivative** of a one-variable function (a number, the slope), the **gradient** of a multi-variable function (a vector pointing uphill), and the **slope of a tangent line** to a curve. This note separates them with two worked examples and shows how the chain rule links them. Related: [[Gradient, tangent directions and the zero dot product]], [[Gradient and the dot product]].

## 1. The main confusion

The derivative, gradient, and tangent slope are closely related, but they are not always the same kind of object. The key distinction is:

- A **derivative** is a rate of change. For a single-variable function, it is a number.
- A **gradient** is the collection of partial derivatives. For a function of several variables, it is a vector.
- A **tangent slope** is the slope of a tangent line. In a 2D graph $y = g(x)$, this slope is the derivative $g'(x)$ at the point.

They can have the same numerical components in some settings, but their geometric roles differ.

## 2. Example A: a single-variable line

Imagine a road whose height $y$ changes with horizontal position $x$:

$$y = 2x + 1$$

The derivative is $dy/dx = 2$. This means that whenever $x$ increases by 1 unit, $y$ increases by 2 units.

The graph is a straight line. Its tangent at every point is the same line, so the tangent slope is also 2. In this single-variable setting:

| | |
|---|---|
| Derivative | 2 |
| Tangent slope | 2 |
| Gradient of the one-variable function | often written $g'(x)$, which is 2 |

These are all represented by the same number because there is only one input direction: along the x-axis.

A tangent direction vector for the graph in the xy-plane is $(1, 2)$: move 1 unit horizontally and 2 units vertically. Notice this is not the number 2; it is a vector whose slope is $2/1 = 2$.

> **This is an important distinction:** slope = 2; tangent direction vector = $(1, 2)$.

## 3. Example B: a function of two variables

Now consider

$$f(x, y) = 2x + 3y$$

This function takes two inputs, $x$ and $y$, and returns one number. Its gradient is

$$\nabla f = (2, 3)$$

The two components tell us how $f$ changes when we change each input separately:

- If $x$ increases by 1 while $y$ stays fixed, $f$ increases by 2.
- If $y$ increases by 1 while $x$ stays fixed, $f$ increases by 3.

The gradient is a vector because there are two input directions.

## 4. Level lines and tangent directions

A level line is a set of points where $f$ has a fixed value $k$: $2x + 3y = k$. Rearranging gives

$$y = -\tfrac23 x + \tfrac{k}{3}$$

The slope of every level line is $-2/3$. A tangent direction vector along the line can therefore be

$$v = (3, -2)$$

Its slope is vertical change divided by horizontal change: $-2/3$.

The gradient is $(2, 3)$, while the tangent direction is $(3, -2)$. They are not the same. Their dot product is

$$\nabla f\cdot v = (2, 3)\cdot(3, -2) = 2(3) + 3(-2) = 6 - 6 = 0$$

The dot product is zero, so the gradient and tangent direction are perpendicular.

## 5. Why the two examples look different

In Example A, $y = 2x + 1$ is a graph of a function of one variable. Its tangent slope is 2.

In Example B, $f(x, y) = 2x + 3y$ has level lines $2x + 3y = k$. The tangent slope of those level lines is $-2/3$, and the gradient is $(2, 3)$.

These are different geometric questions:

- For $y = g(x)$, we ask: how steep is the graph as $x$ changes? The answer is $g'(x)$.
- For $f(x, y) = k$, we ask: in which directions can we move without changing $f$? Those directions are tangent to the level line, and the gradient is perpendicular to them.

> Do not confuse the graph of $y = g(x)$ with a level line of a function $f(x, y)$. Both are drawn in the xy-plane, but they represent different things.

## 6. The chain-rule connection

If we move along a path $(x(t), y(t))$, the rate at which $f$ changes is

$$\frac{df}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$$

In vector form:

$$\frac{df}{dt} = \nabla f\cdot v$$

where $v = (dx/dt, dy/dt)$ is the velocity/tangent vector of the path.

If we move along a level line, $f$ remains constant. Therefore $df/dt = 0$, and so

$$\nabla f\cdot v = 0$$

This is why the gradient is perpendicular to tangent directions of a level line.

## Final takeaway

For a one-variable graph $y = g(x)$, the derivative $g'(x)$ equals the tangent slope.

For a function of two or more variables, the gradient is a vector of partial derivatives. When you move along a level curve or surface, a tangent direction $v$ satisfies

$$\nabla f\cdot v = 0$$

> So the gradient is perpendicular to the tangent directions of the level set. The derivative and tangent slope are equal in the one-variable graph setting, but the gradient vector and level-set tangent vector have different roles.

← [[Conformal maps and the gradient in a triangle]]

## Topics

[[Conformal maps (topic)]] · [[Derivative]] · [[Dot product]] · [[Gradient]] · [[Graph search]]
