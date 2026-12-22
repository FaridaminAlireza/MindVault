---
type: concept
level: 1-foundation
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_parameteric_and_implicit_views.py
tags: [math/geometry-processing, level/1-foundation]
---
# Parametric and implicit views

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_parameteric_and_implicit_views.py`


*Parametric vs implicit surfaces*

## 1. Parametric surface

A parametric surface represents a surface by directly generating its points. General form:

$$p(u,v) = \big(x(u,v),\ y(u,v),\ z(u,v)\big)$$

where $u$ and $v$ are parameters.

**Example: sphere**

$$x = R\sin u\cos v, \qquad y = R\sin u\sin v, \qquad z = R\cos u$$

with $0 \le u \le \pi$, $0 \le v < 2\pi$. Every pair $(u,v)$ produces one point on the sphere.

**Another example: plane**

$$p(u,v) = p_0 + u\,a + v\,b$$

where $p_0$ is a point and $a,b$ are two direction vectors. The parameters describe how we move across the surface.

## 2. Implicit surface

An implicit surface is defined by an equation that its points satisfy. General form:

$$F(x,y,z) = 0$$

**Example: sphere**

$$x^2 + y^2 + z^2 - R^2 = 0$$

A point belongs to the surface if the equation evaluates to zero. For $R = 1$, $(0,0,1)$ gives $0^2 + 0^2 + 1^2 - 1 = 0$, so the point lies on the surface.

An implicit function can also describe inside and outside:

| | |
|---|---|
| $F(x,y,z) < 0$ | inside |
| $F(x,y,z) = 0$ | surface |
| $F(x,y,z) > 0$ | outside |

This is useful for distance fields and isosurfaces.

## 3. Main difference

- **Parametric:** $(u,v) \to (x,y,z)$. We start with parameters and generate surface points.
- **Implicit:** $(x,y,z) \to F(x,y,z)$. We start with a spatial point and determine its function value.

## 4. Parametric strengths

A major advantage is direct control. $p(u,v)$ immediately gives a surface point. We can sample $u_0, u_1, u_2, \dots$ and $v_0, v_1, v_2, \dots$ and connect neighboring samples to create triangles.

This is convenient for: planes · spheres · cylinders · tori · surface patches.

Normals can also be obtained directly. For $p(u,v)$:

$$p_u = \frac{\partial p}{\partial u}, \qquad p_v = \frac{\partial p}{\partial v}$$

Then $n = p_u \times p_v$ gives a surface-normal direction, assuming the derivatives are independent.

## 5. Parametric weaknesses

A single parameterization may not describe complicated topology easily. For example, a sphere cannot be covered smoothly by one ordinary rectangular parameter domain without singularities. Complex surfaces may require:

- multiple patches
- complicated parameter domains
- stitching between patches

Parameterization can also introduce distortion. A uniform change in $u$ or $v$ does not necessarily correspond to the same physical distance everywhere. Therefore, a uniform parameter grid does not necessarily produce a uniform mesh on the actual surface.

## 6. Implicit strengths

Implicit surfaces handle complicated shapes and topology naturally. For example, $F(x,y,z) = 0$ can represent surfaces containing holes, disconnected components, merging regions, splitting regions — without explicitly creating separate surface patches.

They are therefore useful for: isosurfaces · volumetric modeling · level-set methods · distance fields. They also naturally provide inside/outside information.

The gradient is important:

$$\nabla F = (F_x, F_y, F_z)$$

At a regular surface point, $\nabla F$ is perpendicular to the surface. Therefore:

$$n = \frac{\nabla F}{|\nabla F|}$$

gives the unit normal.

## 7. Implicit weaknesses

An implicit equation does not directly give us a surface point. Given $F(x,y,z) = 0$, we need to find points satisfying the equation. For complicated functions this can require numerical methods.

For example, to visualize an implicit surface on a grid, we can evaluate $F$ at grid points and extract the zero-level surface. This is where methods such as Marching Cubes are useful.

Another weakness is that parameter coordinates are not automatically available. For example, $F(x,y,z) = x^2 + y^2 + z^2 - R^2$ tells us whether a point is on the sphere, but $F$ itself does not provide a natural 2D coordinate pair $(u,v)$ for that point.

## 8. Simple comparison

| | Parametric | Implicit |
|---|---|---|
| Mapping | $(u,v) \to (x,y,z)$ | $(x,y,z) \to F(x,y,z)$ |
| Main idea | "Generate the surface." | "Identify the surface." |
| Strengths | Direct point generation; natural mesh sampling; convenient surface patches; natural parameter-based operations | Handles complex topology; natural inside/outside information; convenient for volumetric data; natural for level sets; gradient gives surface normals |
| Weaknesses | Parameterization can be difficult; parameter distortion can occur; complex topology may need patches; singularities can appear | Surface extraction may be required; sampling can be computationally expensive; no natural 2D parameterization; direct mesh generation is less immediate |

## 9. Connection to mesh processing

For a parametric surface $p(u,v)$, we sample the 2D parameter domain and directly obtain surface points. Then we connect neighboring points to construct a mesh.

For an implicit surface $F(x,y,z) = c$, we sample a 3D spatial domain and extract the level set. For example, $F(x,y,z) = x^2 + y^2 + z^2$. The sphere of radius $R$ is $F(x,y,z) = R^2$. Marching Cubes can examine the sampled values and construct triangles approximating this implicit surface. Therefore:

```
PARAMETRIC:                IMPLICIT:

parameter domain           3D spatial domain
      |                          |
      v                          v
surface points             function values
      |                          |
      v                          v
mesh                       level-set extraction
                                 |
                                 v
                               mesh
```

The key conceptual difference is:

- **Parametric:** "How do I generate the surface?"
- **Implicit:** "Does this point belong to the surface?"

> Neither representation is universally better. Their strengths are useful for different types of geometry and algorithms.

---

## Where does a triangle mesh fit?

A triangular mesh is an explicit surface representation, classified as explicit polygonal representation. The distinction is:

- **Explicit representation:** directly stores the surface geometry.
- **Implicit representation:** stores a function that defines the surface.
- **Parametric representation:** defines the surface using parameters.

For a triangular mesh, the surface is explicitly described by: vertices + edges + triangles.

## Topics

[[Gradient]] · [[Parametric curves and surfaces]] · [[Polygon meshes]]
