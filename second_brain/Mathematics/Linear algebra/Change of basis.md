---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_linearTransformation_change_of_basis.py
tags: [math/linear-algebra, level/2-core]
---
# Change of basis

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_linearTransformation_change_of_basis.py`

![[change_of_basis.png|560]]
*Figure: Change of basis: the point (2.2, 1.9) in standard coordinates has coordinates (1.85, 1.16) in the basis b₁ = (1, 0.4), b₂ = (0.3, 1), found by solving B c = p.*


*Understanding Linear Transformations Through Basis Vectors*

## Introduction

A useful way to understand linear transformations is to start with the idea of a basis.

In 2D, the standard basis consists of two vectors:

$$e_1 = [1, 0], \qquad e_2 = [0, 1]$$

Any vector can be written as a combination of these basis vectors. For example, $x = [3, 1]$ means:

$$x = 3e_1 + 1e_2$$

Geometrically, the vector points to the position $(3, 1)$.

The important idea is that a matrix transformation can be understood by asking:

> *"What does the transformation do to the basis vectors?"*
>
> Once we know what happens to the basis vectors, we know what happens to every other vector.

---

## 1. Matrix Transformation and Basis Vectors

Suppose we have a matrix $A$ and a vector $x$:

$$A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}, \qquad x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

Then $y = Ax$. Expanding the multiplication:

$$y = \begin{bmatrix} a_{11}x_1 + a_{12}x_2 \\ a_{21}x_1 + a_{22}x_2 \end{bmatrix}$$

There is another, more geometric way to understand this. The columns of $A$ are:

$$Ae_1 = \begin{bmatrix} a_{11} \\ a_{21} \end{bmatrix}, \qquad Ae_2 = \begin{bmatrix} a_{12} \\ a_{22} \end{bmatrix}$$

Therefore:

$$Ax = x_1(Ae_1) + x_2(Ae_2)$$

This means that $A$ transforms the original basis vectors into new vectors.

- The original vector was: $x = x_1e_1 + x_2e_2$
- After transformation: $Ax = x_1(Ae_1) + x_2(Ae_2)$

So the same coefficients $x_1$ and $x_2$ are used, but the basis vectors have been transformed.

> This is one of the most important geometric interpretations of matrix multiplication.

---

## Two Ways to Interpret a Transformation

There are two closely related ways to think about a matrix.

**First interpretation: transform the vector.** The coordinate system stays fixed, while the vector moves. For example: $x \to Ax$. The arrow representing $x$ changes its position, direction, or length. This is called an *active transformation*.

**Second interpretation: transform the basis.** Instead of imagining that the vector moves, we can imagine that the coordinate axes or basis vectors have changed.

- The vector can be viewed relative to these new basis vectors.
- This is closely related to a change of coordinates or a change of basis.

The two interpretations use the same mathematical machinery, but they answer different geometric questions.

---

## 2. Rotation

A rotation changes the direction of a vector while preserving its length. The 2D rotation matrix for an angle $\theta$ is:

$$R = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

Applying it to a vector gives $x_{\text{new}} = Rx$.

Geometrically, the coordinate system can be thought of as staying fixed while the vector rotates. But we can also look at the columns of $R$:

$$Re_1 = \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix}, \qquad Re_2 = \begin{bmatrix} -\sin\theta \\ \cos\theta \end{bmatrix}$$

These are the original basis vectors after they have been rotated.

> Therefore, a rotation matrix can be understood as: *"Rotate the basis vectors."* Then every other vector is constructed from these rotated basis vectors.

---

## 3. Scaling

Scaling changes the length of vectors. A simple 2D scaling matrix is:

$$S = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}$$

Applying it:

$$\begin{bmatrix} x_{\text{new}} \\ y_{\text{new}} \end{bmatrix} = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}$$

Therefore: $x_{\text{new}} = s_x x$, $y_{\text{new}} = s_y y$.

**For example:**

$$S = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$$

means $x_{\text{new}} = 2x$, $y_{\text{new}} = y$. So the horizontal direction is stretched by a factor of 2, while the vertical direction is unchanged.

Looking at the basis vectors:

$$Se_1 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}, \qquad Se_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$$

Therefore, the first basis vector becomes twice as long, while the second basis vector stays the same. This explains the geometric effect of scaling.

---

## 4. Shear Transformation

A shear transformation tilts an object by moving points in one direction according to their position in another direction.

A horizontal shear is:

$$H = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}$$

Applying it to $x = \begin{bmatrix} x \\ y \end{bmatrix}$ gives:

$$Hx = \begin{bmatrix} x + ky \\ y \end{bmatrix}$$

Therefore: $x_{\text{new}} = x + ky$, $y_{\text{new}} = y$.

The vertical coordinate does not change. The horizontal coordinate changes according to the height $y$. This means that points higher up move farther horizontally.

### Shear and the Basis Vectors

The easiest way to understand the shear matrix is again to look at what it does to the basis vectors. The standard basis is:

$$e_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad e_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$$

For $H = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}$ we get:

$$He_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad He_2 = \begin{bmatrix} k \\ 1 \end{bmatrix}$$

So:

- $e_1$ stays unchanged.
- $e_2$ tilts.

For example, when $k = 1$:

$$He_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad He_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$

The horizontal axis stays where it was, while the vertical basis vector becomes tilted. Consequently, a square becomes a parallelogram.

### What Happens to a Square Under Shear?

Start with the unit square: $(0,0), (1,0), (0,1), (1,1)$. Using $H = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ we transform each corner:

| Corner | → |
|---|---|
| (0,0) | (0,0) |
| (1,0) | (1,0) |
| (0,1) | (1,1) |
| (1,1) | (2,1) |

The square therefore becomes a parallelogram.

> The important point is that the object has been tilted, rather than simply rotated or uniformly stretched.

### Shear Does Not Change Area

The determinant of the horizontal shear matrix is:

$$\det(H) = 1 \cdot 1 - 0 \cdot k$$

Therefore $\det(H) = 1$. The absolute value of the determinant tells us the area-scaling factor. Since $|\det(H)| = 1$, a pure shear preserves area.

It changes the shape but not the area. For example, a unit square has area 1. After the shear, the resulting parallelogram still has area 1.

### Vertical Shear

There is also a vertical shear:

$$V = \begin{bmatrix} 1 & 0 \\ k & 1 \end{bmatrix}$$

Applying it:

$$V \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x \\ kx + y \end{bmatrix}$$

Therefore: $x_{\text{new}} = x$, $y_{\text{new}} = kx + y$.

This time, the horizontal position determines how much a point moves vertically. So:

| | $x_{\text{new}}$ | $y_{\text{new}}$ |
|---|---|---|
| Horizontal shear | $x + ky$ | $y$ |
| Vertical shear | $x$ | $y + kx$ |

---

## 5. Comparing the Main Transformations

**Rotation:** The direction of vectors changes. Length is preserved. Angles are preserved.

$$R = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

**Scaling:** The lengths of vectors change. Angles can remain unchanged for uniform scaling, but non-uniform scaling can change angles.

$$S = \begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}$$

**Horizontal shear:** The shape is tilted horizontally. $x_{\text{new}} = x + ky$, $y_{\text{new}} = y$

**Vertical shear:** The shape is tilted vertically. $x_{\text{new}} = x$, $y_{\text{new}} = y + kx$

### → The Unifying Idea

Rotation, scaling, and shear may look like very different operations, but they can all be understood through the same idea:

> **Look at what happens to the basis vectors.**

For a matrix $A = [\text{column}_1\ \ \text{column}_2]$:

- the first column tells us: *"What happens to $e_1$?"*
- the second column tells us: *"What happens to $e_2$?"*

Then any vector $x = x_1e_1 + x_2e_2$ becomes:

$$Ax = x_1(Ae_1) + x_2(Ae_2)$$

So a matrix transformation can be thought of as changing the basis vectors and then reconstructing every vector using the same coefficients.

---

## Geometric Summary

The most useful mental picture is:

- **Original basis:** $e_1$ = horizontal axis, $e_2$ = vertical axis
- A transformation changes these basis vectors.
  - **Rotation:** Both basis vectors rotate while remaining perpendicular and keeping their lengths.
  - **Scaling:** The basis vectors become longer or shorter.
  - **Shear:** One basis vector becomes tilted relative to the other.

More generally, a matrix can simultaneously rotate, stretch, shrink, reflect, and shear a shape.

> The columns of the matrix tell you exactly what happens to the original basis vectors. This is why examining the columns of a transformation matrix is such a powerful way to understand its geometry.

---

## Important Distinction: Transformation vs Change of Basis

There is one subtle point to keep separate.

When we calculate $y = Ax$, we normally interpret this as transforming the vector $x$ into a new vector $y$ while keeping the coordinate axes fixed.

But when we talk about a change of basis, we are asking a different question: *"The geometric vector stays the same, but what are its coordinates when I describe it using a different set of basis vectors?"*

The same kinds of matrices appear in both contexts, but the interpretation is different.

> The safest way to avoid confusion is to always ask: *"Am I moving the vector, or am I changing the coordinate system used to describe the vector?"*

## Topics

[[Change of basis (topic)]] · [[Determinant]] · [[Rotation]]
