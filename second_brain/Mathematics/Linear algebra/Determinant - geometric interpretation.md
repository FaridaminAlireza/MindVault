---
type: concept
level: 1-foundation
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_geometric_interpretaion.py
tags: [math/linear-algebra, level/1-foundation]
---
# Determinant: geometric interpretation

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_determinant_geometric_interpretaion.py`

![[determinant_area.png|560]]
*Figure: The determinant as an area scale: A maps the unit square to the parallelogram spanned by its columns, whose area is |det A| = 2.5.*

> [!abstract] Overview *(added)*
> The determinant of a square matrix is the factor by which the matrix scales **areas** (2D) or **volumes** (3D) — with a negative sign when it also flips orientation. This single picture explains the main facts: $\det(AB) = \det A \det B$, and $\det A = 0$ exactly when the matrix squashes space into a lower dimension, so it cannot be inverted. Related: [[Determinant of a 2x2 matrix]], [[Determinant and inverse]], [[Determinant properties]].

## 1. Only square matrices have a determinant

A determinant is only defined for square matrices ($n \times n$). **Why?** The determinant has a geometric meaning:

- For a square matrix: it measures volume scaling in $n$ dimensions
- But a non-square matrix does not map $\mathbb{R}^n \to \mathbb{R}^n$; instead it maps $\mathbb{R}^n \to \mathbb{R}^m$ (different dimension)

So: you cannot define a "volume scaling factor" in the same way → hence no determinant.

**Example:**

$$A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix} \quad (2 \times 3 \text{ matrix})$$

$\det(A)$ does not exist.

**What you can do instead:**

1. **Rank** → number of independent rows/columns
2. **Minors** → determinants of square submatrices (e.g., 2×2 parts)
3. **Form square matrices:** $A^TA$ or $AA^T$ (these are square, so determinants exist)

The determinant is a number associated with a square matrix. Although it can be calculated algebraically, its most useful interpretation is geometric.

A matrix represents a transformation of space. The determinant tells us what happens to the overall size of objects under that transformation.

| | |
|---|---|
| In 2D | $|\det(A)|$ = area scaling factor |
| In 3D | $|\det(A)|$ = volume scaling factor |
| More generally | $|\det(A)|$ = $n$-dimensional volume scaling factor |

The determinant also tells us whether a transformation has collapsed a dimension and whether the matrix has an inverse.

---

## 2. Determinant as a geometric scaling factor

Imagine starting with a square having area 1. If a transformation changes it into a shape with area 6: $|\det(A)| = 6$. The transformation has multiplied the area by 6.

- If $|\det(A)| = 0.5$: the area has been reduced by half.
- If $|\det(A)| = 1$: the area has remained unchanged.

Therefore: **determinant = overall area/volume scaling**

> **Important:** The determinant does NOT tell us the exact new shape. A transformation can rotate, stretch, compress, or shear an object while the determinant only describes the overall area or volume scaling.

---

## 3. Example: scaling in 3D

Consider the transformation:

$$A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}$$

This transformation does:

- $x$ direction: multiplied by 2
- $y$ direction: unchanged
- $z$ direction: multiplied by 2

Its determinant is:

$$\det(A) = 2 \cdot 1 \cdot 2 = 4$$

Therefore: new volume $= 4 \times$ original volume.

**Example:** Suppose an object initially has dimensions $3 \times 5 \times 2$. Its volume is $3 \cdot 5 \cdot 2 = 30$.

After the transformation: $3 \to 6$, $5 \to 5$, $2 \to 4$. The new volume is $6 \cdot 5 \cdot 4 = 120$.

Therefore $120 / 30 = 4$, which agrees with $\det(A) = 4$.

---

## 4. Why can the determinant be negative?

The determinant is actually a **signed** scaling factor.

- The absolute value tells us how much area or volume changes: $|\det(A)|$ = amount of scaling
- The sign tells us whether the orientation has been reversed.

For example:

| | Volume | Orientation |
|---|---|---|
| $\det(A) = 2$ | multiplied by 2 | preserved |
| $\det(A) = -2$ | multiplied by 2 | reversed |

Therefore: **sign of $\det(A)$ = orientation information**

---

## 5. The most important case: det(A) = 0

Now consider:

$$A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$$

Apply this matrix to $x = \begin{bmatrix} x \\ y \end{bmatrix}$. We get:

$$Ax = \begin{bmatrix} x \\ 0 \end{bmatrix}$$

Therefore $(x, y) \to (x, 0)$. The entire 2D plane is being mapped onto the x-axis.

```
Before:

          y
          ^
          |
    .------------.
    |            |
    |   2D       |
    |   region   |
    |            |
    '------------' ---> x

After:

          y
          ^
          |
          |
    ==================> x
```

Everything has been compressed onto one line.

### Why is this called "flattening"?

Originally the object occupied 2 dimensions. After the transformation, it occupies only 1 dimension. Therefore: 2D → 1D.

The area has become: area $= 0$, because a line has no 2D area. This is what "flattening" means in this context. A dimension has completely disappeared.

In 3D, the same idea can happen: 3D → 2D. For example: a solid object → flat plane. Then: volume $= 0$. It could also collapse further: 3D → 1D or: 3D → 0D.

> → The important idea is: $\det(A) = 0$ means that the transformation has collapsed at least one dimension.

### Why does flattening mean information loss?

Consider two different points:

$$x_1 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}, \qquad x_2 = \begin{bmatrix} 2 \\ 7 \end{bmatrix}$$

Using $A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ we obtain:

$$Ax_1 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}, \qquad Ax_2 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$$

Two different inputs produce exactly the same output. This means that after the transformation, we cannot determine which original point we had.

For example, if we only see $\begin{bmatrix} 2 \\ 0 \end{bmatrix}$, the original point could have been $\begin{bmatrix} 2 \\ 3 \end{bmatrix}$ or any point of the form $\begin{bmatrix} 2 \\ y \end{bmatrix}$. The $y$ information has disappeared.

Therefore: **dimension collapse → information loss**

---

## 6. Determinant and invertibility

An inverse transformation is supposed to undo the original transformation. For matrix $A$:

$$A^{-1} A = I$$

where $I$ is the identity matrix. But if different inputs produce the same output, there is no unique way to reverse the transformation. Therefore: $\det(A) = 0$ → $A$ is not invertible.

The fundamental relationship is:

> $\det(A) = 0$ → information is lost → transformation cannot be uniquely reversed → $A$ has no inverse

Conversely:

> $\det(A) \ne 0$ → no complete dimension collapse → $A$ is invertible → the original point can be uniquely recovered

---

## 7. Determinant and eigenvalues

There is an important connection between the determinant and eigenvalues. For an $n \times n$ matrix:

$$\det(A) = \lambda_1 \lambda_2 \cdots \lambda_n$$

where the $\lambda$ values are the eigenvalues.

Recall the eigenvector equation:

$$A q_i = \lambda_i q_i$$

This means: $q_i$ = special direction, and $\lambda_i$ = scaling along that direction.

Therefore, the eigenvalues can be thought of as directional scaling factors along the eigenvector directions. The determinant combines all of these scaling factors:

> **determinant = product of directional scaling factors**

### Example: eigenvalues and volume

Suppose a 3D transformation has eigenvalues $\lambda_1 = 2$, $\lambda_2 = 1$, $\lambda_3 = 2$. The transformation therefore scales its three eigenvector directions by 2, 1, 2. The total volume scaling is $2 \cdot 1 \cdot 2 = 4$. Therefore $\det(A) = 4$.

This gives a useful geometric interpretation:

- eigenvalues → scaling in individual directions
- product of eigenvalues → overall volume scaling
- determinant → overall volume scaling

---

## 8. Zero eigenvalue and flattening

Suppose instead $\lambda_1 = 2$, $\lambda_2 = 1$, $\lambda_3 = 0$. For the third eigenvector: $Aq_3 = 0\,q_3$. Therefore $Aq_3 = 0$.

The entire third direction has been collapsed. There is no remaining length in that direction. Consequently:

$$\det(A) = 2 \cdot 1 \cdot 0 = 0$$

So:

> zero eigenvalue → one direction completely disappears → dimension is lost → volume becomes zero → determinant is zero → matrix is not invertible

This is one of the clearest connections between eigenvalues and determinants.

---

## 9. How different transformations affect the determinant

| Transformation | Determinant | Effect |
|---|---|---|
| **Scaling** e.g. $\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$ | $\det(A) = 6$ | Area is multiplied by 6. |
| **Rotation** | $|\det(A)| = 1$ | It changes orientation in space but does not change area or volume. Determinant magnitude = 1 |
| **Shearing** | $\det(A) = 1$ (typical 2D shear) | A shear can dramatically change the shape of an object while preserving its area or volume. Shape changes, area stays the same |
| **Reflection** | $\det(A) = -1$ | The size of the object stays the same, but its orientation is reversed. |
| **Flattening** | $\det(A) = 0$ | At least one dimension is completely collapsed. |

---

## 10. Main applications of the determinant

The determinant is useful for several reasons.

**Checking invertibility**

- If $\det(A) \ne 0$ then $A$ has an inverse.
- If $\det(A) = 0$ then $A$ has no inverse.

**Measuring area or volume scaling**

- In 2D: $|\det(A)|$ = area scaling
- In 3D: $|\det(A)|$ = volume scaling

**Detecting dimensional collapse** — If $\det(A) = 0$ then the transformation has lost at least one dimension. This means information has been lost.

**Understanding eigenvalues** — Because $\det(A) = \lambda_1 \lambda_2 \cdots \lambda_n$, the determinant gives the combined effect of all eigen-direction scalings.

**Linear systems** — For a system $Ax = b$:

- a nonzero determinant means $A$ is invertible, so there is a unique solution.
- a zero determinant means $A$ is not invertible, so the system does not have a unique solution.

---

## 11. Connection to PCA

The determinant is not the main operation used to perform PCA, but it helps connect several important ideas.

PCA starts with a covariance matrix $C$. The covariance matrix describes how the data spreads.

- Its eigenvectors give the principal directions.
- Its eigenvalues give the variance along those directions.

The determinant of the covariance matrix is:

$$\det(C) = \lambda_1 \lambda_2 \cdots \lambda_n$$

Therefore, the determinant is the product of the variances along the principal directions.

Geometrically, the covariance matrix can be associated with an ellipsoid describing the spread of the data. The eigenvectors give the principal axes of that ellipsoid. The eigenvalues describe the amount of variance along those axes. The determinant combines all of them into an overall volume-related quantity.

---

## 12. The key conceptual chain

```
MATRIX
   |
   v
TRANSFORMATION
   |
   v
CHANGES VECTORS AND SHAPES
   |
   v
EIGENVECTORS
   |
   v
SPECIAL DIRECTIONS
   |
   v
EIGENVALUES
   |
   v
SCALING IN THOSE DIRECTIONS
   |
   v
PRODUCT OF EIGENVALUES
   |
   v
DETERMINANT
   |
   v
OVERALL AREA / VOLUME SCALING
```

For the special case of flattening:

```
DET(A) = 0
     |
     v
VOLUME = 0
     |
     v
AT LEAST ONE DIMENSION COLLAPSES
     |
     v
INFORMATION IS LOST
     |
     v
MATRIX IS NOT INVERTIBLE
```

## Topics

[[Covariance]] · [[Determinant]] · [[Eigenvalues and eigenvectors]] · [[Linear systems]] · [[Principal component analysis]] · [[Rotation]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[PCA = eigen-decomposition of the covariance]]
- [[PCA (principal component analysis)]]
