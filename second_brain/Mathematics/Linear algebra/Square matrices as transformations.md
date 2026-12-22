---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_simple_matrix_transformation.py
part_of: "[[Matrices as transformations]]"
tags: [math/linear-algebra, level/1-foundation]
---
# Square matrices as transformations

Part 2 of [[Matrices as transformations]] · Map: [[Linear algebra (map)]]


A square matrix $A$ can be thought of as a linear transformation of space. It does not just move individual vectors—it reshapes the entire coordinate system in a consistent way.

## 1. Matrix as a transformation of space

When you apply:

$$y = A x$$

you are mapping every point $x$ in space to a new point $y$. So instead of thinking "this matrix changes one vector," think: **"This matrix changes the whole space."**

## 2. What happens in 2D

Start with the unit square defined by the basis vectors:

$$e_1 = (1, 0), \qquad e_2 = (0, 1)$$

When you apply $A$:

- $e_1$ becomes column 1 of $A$
- $e_2$ becomes column 2 of $A$

So the square transforms into a shape defined by these two new vectors. This shape is always a parallelogram because linear transformations:

- preserve straight lines
- preserve parallel lines
- keep the origin fixed

## 3. What happens in 3D

Start with the unit cube: $(1,0,0), (0,1,0), (0,0,1)$

Applying a 3x3 matrix $A$: each basis vector becomes a column of $A$. The cube transforms into a parallelepiped (a skewed box).

## 4. Columns define the new space

Any vector

$$x = x_1 e_1 + x_2 e_2$$

becomes:

$$A x = x_1 \cdot \text{column}_1 + x_2 \cdot \text{column}_2$$

So every point is a linear combination of the columns. The columns act as new building blocks of space.

## 5. Geometric effects of a matrix

A matrix can:

- scale (stretch/shrink)
- rotate
- shear (skew shapes)
- reflect

But it always maps:

- squares → parallelograms
- cubes → parallelepipeds

## 6. Determinant = area/volume scaling

- In 2D: determinant = area scaling
- In 3D: determinant = volume scaling

**Examples:**

- $\det(A) = 2$ → doubles size
- $\det(A) = 0$ → collapses dimension
- negative → includes a flip

## 7. Mental model

Instead of thinking: *The vector moves in fixed axes*
Think: ***The axes themselves move, and everything follows***

## 8. There are two equivalent ways to understand matrix transformations

**A. Standard view (most common)**

$$y = A x$$

- axes stay fixed
- vector moves

So $(x_1, x_2)$ becomes a different point in the same coordinate system.

**B. Change of basis view (your intuition)**

- axes move
- coordinates stay the same

So $(x_1, x_2)$ represents a different point because the axes changed.

> **Key insight:**
> - Moving the vector by $A$ is equivalent to moving the axes by $A^{-1}$
> - These are two perspectives of the same transformation.
> - Coordinates do not have meaning by themselves. They only have meaning relative to a choice of axes.
> - **Interpretation:** After transformation, the coordinates $(x_1, x_2)$ stay the same, but their meaning changes because the axes (basis vectors) have changed.

← [[Matrix transformations - basics]] · [[Matrix transformation example]] →

## Topics

[[Change of basis (topic)]] · [[Determinant]]
