---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_simple_matrix_transformation.py
part_of: "[[Matrices as transformations]]"
tags: [math/linear-algebra, level/1-foundation]
---
# Matrix transformations: basics

Part 1 of [[Matrices as transformations]] · Map: [[Linear algebra (map)]]


In matrix transformations, rows and columns play very different roles, and understanding that difference is key.

## Core idea

When you apply a matrix to a vector:

$$y = A x$$

- **Columns** of $A$ tell you where the basis vectors go
- **Rows** of $A$ tell you how to compute each output coordinate

## Columns = transformed basis vectors

Each column shows how the matrix transforms the standard basis vectors. For a 2D example:

$$A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$$

- First column $[2, 0]^T$: where $(1, 0)$ goes
- Second column $[1, 3]^T$: where $(0, 1)$ goes

So the columns define the geometry of the transformation (stretching, rotating, shearing).

## Rows = how outputs are computed

Each row tells you how to compute one coordinate of the result. If:

$$x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

then:

$$A x = \begin{bmatrix} 2x_1 + 1x_2 \\ 0x_1 + 3x_2 \end{bmatrix}$$

- First row computes the first output coordinate
- Second row computes the second output coordinate

Rows act like dot products with the input vector.

## Intuition summary

| | View | Meaning |
|---|---|---|
| **Columns** | geometric view | where basis vectors end up |
| **Rows** | algebraic view | how each output coordinate is calculated |

**Another way to see it:**

$$A x = x_1 \cdot (\text{column } 1) + x_2 \cdot (\text{column } 2)$$

So the result is a linear combination of the columns.

[[Square matrices as transformations]] →

## Topics

[[Change of basis (topic)]]
