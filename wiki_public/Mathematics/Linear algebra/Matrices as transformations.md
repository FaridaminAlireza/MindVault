---
type: concept
subject: Linear algebra
---
# Matrices as transformations

Index: [[Mathematics/Linear algebra/index|Linear algebra]]

![[matrix_transform.png|640]]
*Figure: A matrix as a transformation: the columns of A are where e₁ and e₂ land (Ae₁ = (2, 0.5), Ae₂ = (1, 1.5)); the whole grid follows, and the unit square becomes a parallelogram of area det A = 2.5.*

## Key idea

### Matrix transformations - basics

In matrix transformations, rows and columns play very different roles, and understanding that difference is key.

#### Core idea

When you apply a matrix to a vector:

$$y = A x$$

- **Columns** of $A$ tell you where the basis vectors go
- **Rows** of $A$ tell you how to compute each output coordinate

#### Columns = transformed basis vectors

Each column shows how the matrix transforms the standard basis vectors. For a 2D example:

$$A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$$

- First column $[2, 0]^T$: where $(1, 0)$ goes
- Second column $[1, 3]^T$: where $(0, 1)$ goes

So the columns define the geometry of the transformation (stretching, rotating, shearing).

#### Rows = how outputs are computed

Each row tells you how to compute one coordinate of the result. If:

$$x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

then:

$$A x = \begin{bmatrix} 2x_1 + 1x_2 \\ 0x_1 + 3x_2 \end{bmatrix}$$

- First row computes the first output coordinate
- Second row computes the second output coordinate

Rows act like dot products with the input vector.

#### Intuition summary

| | View | Meaning |
|---|---|---|
| **Columns** | geometric view | where basis vectors end up |
| **Rows** | algebraic view | how each output coordinate is calculated |

**Another way to see it:**

$$A x = x_1 \cdot (\text{column } 1) + x_2 \cdot (\text{column } 2)$$

So the result is a linear combination of the columns.

### Square matrices as transformations

A square matrix $A$ can be thought of as a linear transformation of space. It does not just move individual vectors—it reshapes the entire coordinate system in a consistent way.

#### 1. Matrix as a transformation of space

When you apply:

$$y = A x$$

you are mapping every point $x$ in space to a new point $y$. So instead of thinking "this matrix changes one vector," think: **"This matrix changes the whole space."**

#### 2. What happens in 2D

Start with the unit square defined by the basis vectors:

$$e_1 = (1, 0), \qquad e_2 = (0, 1)$$

When you apply $A$:

- $e_1$ becomes column 1 of $A$
- $e_2$ becomes column 2 of $A$

So the square transforms into a shape defined by these two new vectors. This shape is always a parallelogram because linear transformations:

- preserve straight lines
- preserve parallel lines
- keep the origin fixed

#### 3. What happens in 3D

Start with the unit cube: $(1,0,0), (0,1,0), (0,0,1)$

Applying a 3x3 matrix $A$: each basis vector becomes a column of $A$. The cube transforms into a parallelepiped (a skewed box).

#### 4. Columns define the new space

Any vector

$$x = x_1 e_1 + x_2 e_2$$

becomes:

$$A x = x_1 \cdot \text{column}_1 + x_2 \cdot \text{column}_2$$

So every point is a linear combination of the columns. The columns act as new building blocks of space.

#### 5. Geometric effects of a matrix

A matrix can:

- scale (stretch/shrink)
- rotate
- shear (skew shapes)
- reflect

But it always maps:

- squares → parallelograms
- cubes → parallelepipeds

#### 6. Determinant = area/volume scaling

- In 2D: determinant = area scaling
- In 3D: determinant = volume scaling

**Examples:**

- $\det(A) = 2$ → doubles size
- $\det(A) = 0$ → collapses dimension
- negative → includes a flip

#### 7. Mental model

Instead of thinking: *The vector moves in fixed axes*
Think: ***The axes themselves move, and everything follows***

#### 8. There are two equivalent ways to understand matrix transformations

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

## Example

### Matrix transformation example

*An example for the point:* **Moving the vector by $A$ is equivalent to moving the axes by $A^{-1}$.**

**Example:** understanding $A$ and $A^{-1}$ using a simple scaling matrix.

Let:

$$A = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$$

This matrix stretches space in the x-direction by a factor of 2.

#### 1. Vector transformation (standard view)

Take a point: $x = (1, 1)$

Apply $A$:

$$y = A x = (2 \cdot 1,\ 1 \cdot 1) = (2, 1)$$

So the point moves from: $(1,1) \to (2,1)$

#### 2. What is $A^{-1}$?

$A^{-1}$ is the inverse transformation that undoes $A$. So:

$$A^{-1} = \begin{bmatrix} 1/2 & 0 \\ 0 & 1 \end{bmatrix}$$

This shrinks the x-direction by a factor of 2.

#### 3. Using $A^{-1}$

Now apply $A^{-1}$ to $y$:

$$x = A^{-1} y = (1/2 \cdot 2,\ 1 \cdot 1) = (1, 1)$$

So: $(2,1) \to (1,1)$

#### 4. Key interpretation

- $A$ stretches space (or vectors)
- $A^{-1}$ restores the original space

They exactly cancel each other:

$$A^{-1} (A x) = x$$

#### 5. Geometric intuition (axes view)

If instead of moving the vector you think of changing axes:

- $A$ = stretching the space (vector view)
- $A^{-1}$ = shrinking the coordinate system so that the same point is re-measured correctly

So:

- stretching vectors is equivalent to shrinking axes
- shrinking vectors is equivalent to stretching axes
