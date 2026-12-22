---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_determinant_and_inverse.py
tags: [math/linear-algebra, level/2-core]
---
# Determinant and inverse

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_determinant_and_inverse.py`

> [!abstract] Overview *(added)*
> A square matrix has an inverse **exactly when its determinant is non-zero**. Geometrically, $\det A = 0$ means $A$ flattens space (a nonzero volume becomes zero volume), so different inputs land on the same output and the map cannot be undone. This note gives the intuition, the definition of the inverse, 2D and 3D examples, and a proof via linear dependence of the columns. See [[Determinant - geometric interpretation]].

## Why a Matrix with Determinant 0 Has No Inverse

### 1. Intuition: Determinant as Volume Scaling

A square matrix $A$ can be thought of as a linear transformation of space:

- In 2D, it transforms a square into a parallelogram.
- In 3D, it transforms a cube into a parallelepiped.

The determinant $\det(A)$ tells us how the matrix scales volume:

- $\det(A) \ne 0$ → space is scaled but not collapsed → matrix is **invertible**.
- $\det(A) = 0$ → space is flattened to a lower dimension → matrix is **non-invertible**.

> **Intuition:** If space collapses, multiple points map to the same output. Therefore, the transformation cannot be reversed uniquely.

### 2. Definition of Inverse

A square matrix $A$ is invertible if there exists a matrix $A^{-1}$ such that:

$$A A^{-1} = A^{-1} A = I$$

(where $I$ is the identity matrix). If $\det(A) = 0$, no such $A^{-1}$ exists because $A$ is singular.

### 3. Example in 2D

Let $A = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$

- Determinant: $\det(A) = 2\cdot2 - 4\cdot1 = 0$
- Formula for 2x2 inverse: $A^{-1} = \dfrac{1}{\det(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$ → division by 0, impossible.

**Geometric intuition:** The second row is half of the first row. Outputs lie along a line in 2D, so there is no unique inverse.

### 4. Proof via Linear Dependence

- $\det(A) = 0 \iff$ rows or columns are linearly dependent
- Then the system $A x = b$ cannot have a unique solution
- Proof using determinant property:
  $$\det(A A^{-1}) = \det(A) \det(A^{-1}) = \det(I) = 1$$
  If $\det(A) = 0$, left-hand side = 0, which is a contradiction. Hence, no inverse exists.

### 5. Determinant in 3D

**a) Definition for 3x3 matrix**

Let $A = [v_1\ v_2\ v_3]$ with columns $v_1, v_2, v_3$:

$$\det(A) = v_1 \cdot (v_2 \times v_3)$$

- This is the signed volume of the parallelepiped formed by the three vectors.
- $\det(A) = 0$ → vectors are coplanar → volume = 0 → no inverse.

**b) Transformation viewpoint**

- Apply $A$ to a unit cube: edges $e_1, e_2, e_3$ transform to $Ae_1, Ae_2, Ae_3$
- Volume of transformed parallelepiped = $|\det(A)|$
- If $\det(A) = 0$ → cube collapses → transformation flattens space → no inverse.

**Example 3x3**

$$A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 0 & 1 & 1 \end{bmatrix}$$

- $\det(A) = 0$
- Columns are linearly dependent → vectors lie in a plane → no inverse.

### 6. Non-Unit Cube Case

- Determinant measures volume scaling.
- For any parallelepiped (not necessarily a unit cube):
  $$\text{Volume}_{\text{new}} = |\det(A)| \cdot \text{Volume}_{\text{original}}$$
- If $\det(A) = 0$ → $\text{Volume}_{\text{new}} = 0$ → space collapses → no inverse

### 7. Summary

| | |
|---|---|
| $\det(A) \ne 0$ | Matrix is invertible, transformation preserves volume |
| $\det(A) = 0$ | Matrix is singular, columns/rows dependent, transformation collapses space → no inverse |

---

## The determinant of a matrix $A$ tells you

**how much $A$ scales volume (or area) when it transforms space**

When you apply $A$:

- A single point → moves somewhere else
- A shape (square/cube/region) → gets transformed
- that shape's volume/area is scaled by: $\det(A)$

**What actually gets scaled.** If you take a square (2D area = 1) or a cube (3D volume = 1) and apply $A$, its area/volume becomes:

$$|A| \times \text{original volume}$$

**Example.** Let

$$A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$$

Then: $\det(A) = 2 \times 3 = 6$. So:

- a unit square → becomes a parallelogram with area 6
- a unit cube (if extended in 3D analog) → volume scales similarly

> **Important insight:** If you take many vectors forming a shape, $x_1, x_2, x_3$ forming a cube/parallelepiped, then:
> $$\text{volume}(Ax_1, Ax_2, Ax_3) = |\det(A)| \times \text{volume}(x_1, x_2, x_3)$$

## Topics

[[Determinant]]
