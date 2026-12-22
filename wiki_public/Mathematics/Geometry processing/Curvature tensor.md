---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_curvature_tensor.py
tags: [math/geometry-processing, level/3-advanced]
---
# Curvature tensor

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_curvature_tensor.py`


*Curvature tensor, mean curvature, and Gaussian curvature*

## 1. Curvature tensor

The curvature tensor describes how a surface bends in different tangent directions at a point.

To understand it, first recall the principal curvatures. At a point on a surface, there are infinitely many tangent directions. Each direction has a normal curvature, which measures how much the surface bends in that direction. The two principal curvatures are:

- $k_1$ = maximum normal curvature
- $k_2$ = minimum normal curvature

Their corresponding directions are called the **principal directions**.

The curvature tensor is a mathematical object that represents this directional curvature information. For a surface in 3D, we can represent the curvature tensor using a 2 × 2 matrix in an orthonormal basis of principal directions:

$$K = \begin{bmatrix} k_1 & 0 \\ 0 & k_2 \end{bmatrix}$$

The zero off-diagonal terms mean that the principal directions are perpendicular and that the curvature operator has no mixing between these directions.

If a unit tangent direction makes an angle $\theta$ with the first principal direction, its normal curvature is:

$$k_n = k_1\cos^2\theta + k_2\sin^2\theta$$

This is **Euler's theorem** on normal curvature.

**Example:** Suppose $k_1 = 3$ and $k_2 = 1$.

- In the first principal direction: $k_n = 3$
- In the second principal direction: $k_n = 1$
- At 45 degrees: $k_n = 3(1/2) + 1(1/2) = 2$

With

$$K = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}, \qquad v = \begin{bmatrix} \cos45° \\ \sin45° \end{bmatrix} = \begin{bmatrix} 1/\sqrt2 \\ 1/\sqrt2 \end{bmatrix}$$

$$Kv = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1/\sqrt2 \\ 1/\sqrt2 \end{bmatrix} = \begin{bmatrix} 3/\sqrt2 \\ 1/\sqrt2 \end{bmatrix}$$

$$k_n = v^TKv = 2$$

Therefore, the curvature tensor allows us to calculate the normal curvature in any tangent direction.

> **Note:** In differential geometry, the precise name for this operator is the **shape operator**, or **Weingarten map**. The curvature tensor terminology can refer to other related objects, including the Riemann curvature tensor, depending on the context.

## 2. Mean curvature

Mean curvature describes the average of the two principal curvatures at a point. Its formula is:

$$H = \frac{k_1 + k_2}{2}$$

In words: Mean curvature = (maximum principal curvature + minimum principal curvature) / 2.

**Example 1: Sphere.** For a sphere of radius $R$, using the outward normal and the convention $k_1 = k_2 = -1/R$:

$$H = \frac{-1/R - 1/R}{2} = -\frac1R$$

The sign depends on the convention used for the surface normal. The important fact is that the mean curvature has the same magnitude everywhere on the sphere.

**Example 2: Cylinder.** For a cylinder of radius $R$: $k_1 = 1/R$, $k_2 = 0$. Here, we choose the curvature sign convention so that the circular curvature is positive.

$$H = \frac{1/R + 0}{2} = \frac{1}{2R}$$

Mean curvature averages these two effects.

**Example 3: Saddle surface.** Suppose $k_1 = 2$, $k_2 = -2$. Then:

$$H = \frac{2 - 2}{2} = 0$$

The mean curvature is zero because the positive and negative principal curvatures cancel. This does NOT mean the surface is flat. A saddle can bend upward in one direction and downward in the other.

## 3. Gaussian curvature

Gaussian curvature measures the combined effect of the two principal curvatures by multiplying them. Its formula is:

$$K = k_1 \times k_2$$

Unlike mean curvature, Gaussian curvature tells us whether the surface bends in the same or opposite directions along its principal directions.

**Example 1: Sphere.** For a sphere of radius $R$: $k_1 = 1/R$, $k_2 = 1/R$.

$$K = (1/R)(1/R) = 1/R^2$$

Gaussian curvature is positive.

**Example 2: Cylinder.** For a cylinder: $k_1 = 1/R$, $k_2 = 0$.

$$K = (1/R)(0) = 0$$

The cylinder has zero Gaussian curvature even though it bends in the circular direction. (In the usual classification, a parabolic point has one principal curvature equal to zero and the other nonzero.)

This explains why a flat sheet can be wrapped into a cylinder without stretching: both surfaces have zero Gaussian curvature.

**Example 3: Saddle.** Suppose $k_1 = 2$, $k_2 = -2$.

$$K = (2)(-2) = -4$$

Gaussian curvature is negative because the surface bends in opposite directions.

## 4. Comparison

| Quantity | Formula | Meaning |
|---|---|---|
| Mean curvature | $H = (k_1 + k_2)/2$ | the average of the two principal curvatures |
| Gaussian curvature | $K = k_1 \times k_2$ | their product |
| Curvature tensor / shape operator | — | represents the directional curvature information and allows us to determine the normal curvature in any tangent direction |

## 5. How to interpret the sign of Gaussian curvature

| | Principal curvatures | Local shape | Example |
|---|---|---|---|
| $K > 0$ | same sign | sphere-like, or elliptic | sphere |
| $K < 0$ | opposite signs | saddle-like, or hyperbolic | saddle surface |
| $K = 0$ | at least one is zero | flat in at least one principal direction | cylinder and plane |

> **Be careful:** $K = 0$ does not necessarily mean the whole surface is flat. A cylinder is curved, but its Gaussian curvature is zero.

## Topics

[[Circular statistics]] · [[Curvature]] · [[Normal distribution (topic)]]
