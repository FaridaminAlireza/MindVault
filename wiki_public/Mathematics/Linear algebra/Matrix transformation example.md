---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_simple_matrix_transformation.py
part_of: "[[Matrices as transformations]]"
tags: [math/linear-algebra, level/1-foundation]
---
# Matrix transformation example

Part 3 of [[Matrices as transformations]] · Map: [[Linear algebra (map)]]


*An example for the point:* **Moving the vector by $A$ is equivalent to moving the axes by $A^{-1}$.**

**Example:** understanding $A$ and $A^{-1}$ using a simple scaling matrix.

Let:

$$A = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$$

This matrix stretches space in the x-direction by a factor of 2.

## 1. Vector transformation (standard view)

Take a point: $x = (1, 1)$

Apply $A$:

$$y = A x = (2 \cdot 1,\ 1 \cdot 1) = (2, 1)$$

So the point moves from: $(1,1) \to (2,1)$

## 2. What is $A^{-1}$?

$A^{-1}$ is the inverse transformation that undoes $A$. So:

$$A^{-1} = \begin{bmatrix} 1/2 & 0 \\ 0 & 1 \end{bmatrix}$$

This shrinks the x-direction by a factor of 2.

## 3. Using $A^{-1}$

Now apply $A^{-1}$ to $y$:

$$x = A^{-1} y = (1/2 \cdot 2,\ 1 \cdot 1) = (1, 1)$$

So: $(2,1) \to (1,1)$

## 4. Key interpretation

- $A$ stretches space (or vectors)
- $A^{-1}$ restores the original space

They exactly cancel each other:

$$A^{-1} (A x) = x$$

## 5. Geometric intuition (axes view)

If instead of moving the vector you think of changing axes:

- $A$ = stretching the space (vector view)
- $A^{-1}$ = shrinking the coordinate system so that the same point is re-measured correctly

So:

- stretching vectors is equivalent to shrinking axes
- shrinking vectors is equivalent to stretching axes

← [[Square matrices as transformations]]
