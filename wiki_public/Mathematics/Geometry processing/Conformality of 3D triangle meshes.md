---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_3D_triangular_mesh_conformality.txt
tags: [math/geometry-processing, level/3-advanced]
---
# Conformality of 3D triangle meshes

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_3D_triangular_mesh_conformality.txt`


*Study notes: a 3D triangular mesh — from triangle gradients to conformal parameterization*

## 1. The case study

We have a small triangular mesh in 3D. It contains two triangles sharing one edge. Use these vertices:

| Vertex | Position |
|---|---|
| A | $(0, 0, 0)$ |
| B | $(2, 0, 0)$ |
| C | $(0, 1, 1)$ |
| D | $(2, 1, 1)$ |

The triangles are ABC and BDC. All four vertices satisfy $z = y$. Therefore, both triangles lie in one plane. We want to map this mesh into 2D. The 2D coordinates are called $u$ and $v$.

## 2. Mapping the 3D mesh into 2D

Assign these 2D coordinates:

| Vertex | $(u, v)$ |
|---|---|
| A | $(0, 0)$ |
| B | $(2, 0)$ |
| C | $(0, \sqrt2)$ |
| D | $(2, \sqrt2)$ |

This mapping preserves lengths and angles. The 2D mesh is the flattened surface. For any surface point $P = (x, y, z)$:

$$u = x, \qquad v = \sqrt2\,y$$

These formulas apply because $z = y$. They describe the mapping across this whole mesh.

## 3. Why these 2D coordinates make sense

Look at triangle ABC first. In 3D, edge AB has length 2. Edge AC has length $\sqrt2$. Edges AB and AC are perpendicular.

In 2D, AB still has length 2. AC still has length $\sqrt2$. They remain perpendicular.

The mapping preserves this triangle's shape and scale. It does the same for triangle BDC. Thus, this example is conformal. It actually preserves lengths as well as angles.

## 4. What is a triangle gradient?

Suppose every mesh vertex has a $u$-value. The values are assigned by the 2D mapping. For triangle ABC: $u$ at A = 0, $u$ at B = 2, $u$ at C = 0.

The $u$-value increases from A toward B. It does not change when moving parallel to AC. Therefore, $\nabla u$ points along AB. Its magnitude is 1 per unit of surface distance.

For $v$ on triangle ABC: $v$ at A = 0, $v$ at B = 0, $v$ at C = $\sqrt2$. The $v$-value increases from A toward C. Its gradient points along the AC direction. Its magnitude is also 1.

So $\nabla u$ and $\nabla v$ are perpendicular. They also have equal lengths.

## 5. Why is the gradient constant inside a triangle?

Within each triangle, interpolate vertex values linearly. This creates a linear function across that triangle. A linear function has a constant gradient. That gradient does not change from point to point.

For triangle ABC, $\nabla u$ stays constant. For triangle ABC, $\nabla v$ also stays constant. You get the same gradients at every interior point. The gradient does not depend on the chosen point.

The gradient depends on vertex positions and values. Changing those values can change the gradient.

## 6. What does piecewise linear mean?

A mesh contains multiple triangles. Each triangle has its own linear interpolation. The function is linear within each triangle. It is therefore called **piecewise linear**.

The gradient is constant inside each triangle. But neighboring triangles can have different gradients. The function values agree along shared edges. However, the gradients may jump across those edges.

In our example, the mapping is globally linear. Therefore, both triangles have matching gradients. In a curved or irregular mesh, this differs. Each triangle still has a constant gradient. But gradients can differ between neighboring triangles.

## 7. The surface normal and the cross product

The mesh lies in the plane $z = y$. A unit normal is:

$$n = \frac{(0, -1, 1)}{\sqrt2}$$

This normal is perpendicular to the surface. It does not point along the surface. The surface gradient $\nabla u$ is tangent. It lies within the surface's tangent plane.

The cross product $n \times \nabla u$ rotates it. It produces a perpendicular tangent direction. With this orientation:

$$\nabla v = n \times \nabla u$$

The cross product rotates $\nabla u$ by 90 degrees. It preserves the vector's length. Reversing the cross-product order reverses direction:

$$\nabla u \times n = -\nabla v$$

This reversal comes from cross-product order. It does not mean the inverse map reverses the normal vector.

## 8. Why this is conformality

Conformality means local angles are preserved. Local stretching is equal in every direction. For our example, $\nabla u$ and $\nabla v$:

- are perpendicular
- have equal magnitudes

This is the gradient form of conformality. The normal defines the correct rotation direction.

The map preserves lengths in this special example. A general conformal map may stretch lengths. A general conformal map preserves angles locally. It may stretch different locations by different amounts.

## 9. Reversing the map: from 2D to 3D

Start with a 2D point $(u, v)$. Recover its 3D surface point using:

$$x = u, \qquad y = v/\sqrt2, \qquad z = v/\sqrt2$$

Therefore:

$$P(u, v) = \left(u,\ v/\sqrt2,\ v/\sqrt2\right)$$

This is the inverse map. It takes 2D mesh points back onto the surface.

- For example, B has $(u, v) = (2, 0)$. The inverse map returns B = $(2, 0, 0)$.
- For C, $(u, v) = (0, \sqrt2)$. The inverse map returns C = $(0, 1, 1)$.

The inverse preserves angles too. The inverse of a conformal map is conformal.

## 10. What changes on a general triangular mesh?

A general mesh may bend through 3D space. Its triangles can have different orientations.

1. Assign $u$ and $v$ values to every vertex.
2. Interpolate both values linearly per triangle.
3. Calculate $\nabla u$ on each triangle.
4. Calculate $\nabla v$ on each triangle.

Each triangle has constant gradients internally. Different triangles can have different gradients.

- If the gradients are perpendicular and equally long, the mapping is conformal within that triangle.
- If not, the mapping distorts angles there. Checking each triangle reveals local distortion.

A mesh can be conformal triangle by triangle. That does not guarantee a perfect global flattening. Vertices and edges must also fit together consistently.

## 11. The most important connections

- Triangle gradients tell us how coordinates change.
- Linear interpolation makes each triangle's gradient constant.
- Piecewise linear means linear triangle by triangle. Gradients can change when crossing triangle edges.
- Conformality adds a geometric requirement. The $u$ and $v$ gradients must be perpendicular. Their magnitudes must also be equal.
- The surface normal defines a 90-degree rotation. That gives the relation $\nabla v = n \times \nabla u$.
- The forward map sends surface points into 2D. The inverse map sends 2D points back onto the surface.
- Both maps preserve angles when conformal. The inverse does not automatically reverse the normal.

## 12. A quick self-check

| Question | Answer |
|---|---|
| Is a triangle gradient constant internally? | Yes, for linear interpolation. |
| Must neighboring triangle gradients match? | No, not for a general piecewise-linear function. |
| What does conformality require locally? | Perpendicular gradients with equal magnitudes. |
| What does the surface normal do? | It defines rotation within the tangent plane. |
| Does the inverse map preserve angles? | Yes, when the forward map is conformal. |

## Topics

[[Conformal maps (topic)]] · [[Cross product]] · [[Gradient]] · [[Interpolation]] · [[Polygon meshes]] · [[Rotation]]
