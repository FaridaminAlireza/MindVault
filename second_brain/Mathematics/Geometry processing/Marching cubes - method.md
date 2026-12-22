---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_marching_cubes.py
part_of: "[[Marching cubes]]"
tags: [math/geometry-processing, level/2-core]
---
# Marching cubes: method

Part 1 of [[Marching cubes]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> **Marching cubes** turns an implicit surface $f(x,y,z) = c$ (for example, a level of a CT scan or a [[Distance fields|signed distance field]]) into a triangle mesh. The space is divided into small cubes; for each cube, the signs of $f - c$ at its 8 corners decide which edges the surface crosses, linear interpolation places a vertex on each crossed edge, and a precomputed table says how to connect those vertices into triangles. Related: [[Marching cubes lookup table]], [[Grids and voxels]].

## Goal

Marching Cubes is an algorithm for extracting a triangle mesh from an implicit surface. Given a scalar field $f(x,y,z)$ and an isovalue $c$, the desired surface is:

$$f(x,y,z) = c$$

> An **isovalue** is a specific, constant numerical value used to identify and connect points of equal magnitude within a multi-dimensional data set or scalar field. In 2D data, connecting these points creates an isoline or contour line (like elevation lines on a map). In 3D data, connecting them forms a 3D boundary called an isosurface.

The scalar field is sampled on a regular 3D grid. The algorithm examines one grid cube at a time and determines how the isosurface passes through that cube.

---

## Step 1: Classify cube vertices

Each cube has 8 vertices. For every vertex, compare its scalar value with the isovalue $c$.

- If $f > c$, mark the vertex as inside.
- If $f < c$, mark the vertex as outside.

Each vertex therefore has two possible states. Since there are 8 vertices, $2^8 = 256$ possible configurations exist. Each configuration describes a different way the surface can pass through the cube.

---

## Step 2: Detect edge intersections

A cube contains 12 edges. The surface intersects an edge only if the two edge endpoints lie on opposite sides of the isovalue. For an edge with endpoints $p_1, p_2$ and scalar values $f_1, f_2$, an intersection exists if:

$$(f_1 - c)(f_2 - c) < 0$$

This means one endpoint is inside and the other is outside.

## Step 3: Compute the intersection point

Assume the scalar field varies linearly along the edge. A point on the edge is:

$$p(t) = (1 - t)\,p_1 + t\,p_2, \qquad 0 \le t \le 1$$

The scalar value along the edge is approximated by:

$$f(t) = (1 - t)\,f_1 + t\,f_2$$

The isosurface occurs where $f(t) = c$. Substituting:

$$(1 - t)\,f_1 + t\,f_2 = c$$

Solving for $t$:

$$t = \frac{c - f_1}{f_2 - f_1}$$

The intersection point becomes:

$$p = p_1 + \frac{c - f_1}{f_2 - f_1}\,(p_2 - p_1)$$

This is the interpolation formula used by Marching Cubes.

> **Important note:** we make the assumption that the scalar field varies linearly along that same edge. Therefore, we can use the same $t$ range for $p(t) = (1 - t)p_1 + tp_2$ and $f(t) = (1-t)f_1 + tf_2$.

### Proof of the interpolation formula

Define $g(t) = (1 - t)f_1 + tf_2$. Since $g(t)$ is linear and continuous: $g(0) = f_1$, $g(1) = f_2$.

If $f_1$ and $f_2$ are on opposite sides of $c$, then $(g(0) - c)(g(1) - c) < 0$. By continuity, a solution exists in $[0,1]$. Because $g(t)$ is linear, only one solution exists. Solving $g(t) = c$ gives:

$$t = \frac{c - f_1}{f_2 - f_1}$$

Therefore each crossed edge contains exactly one isosurface point. ■

---

## Step 4: Encode the cube configuration

Each vertex contributes one bit: 1 = inside, 0 = outside. The eight bits form a binary number. Example: `11110000`. This binary pattern is converted into an integer index between 0 and 255. The index uniquely identifies the cube configuration.

---

## Step 5: Lookup table

A precomputed lookup table stores the triangle pattern associated with each cube configuration. The table specifies:

- which edges are intersected,
- which intersection points should be connected,
- how many triangles must be generated.

Instead of computing topology from scratch, the algorithm simply reads the corresponding entry. This is the reason Marching Cubes is efficient.

---

## Example

Suppose the four bottom cube vertices satisfy $f < c$ and the four top cube vertices satisfy $f > c$. The isosurface must separate the top half from the bottom half.

The four vertical edges connect vertices with opposite signs. Therefore the surface intersects all four vertical edges. Linear interpolation computes four intersection points. The lookup table connects these points into two triangles. Together these triangles form a square-like patch through the center of the cube.

---

## Why it is called "Marching Cubes"

The algorithm processes cubes one after another across the grid. For each cube it:

1. Classifies vertices.
2. Detects crossed edges.
3. Interpolates intersection points.
4. Generates triangles.

The algorithm effectively "marches" through all cubes in the volume.

---

## Grid types

- **Marching Cubes:** traditionally uses a uniform cubic grid.
- **Marching Tetrahedra / more general isosurface extraction:** can naturally work with more general cell geometries.
- **Nonuniform Marching Cubes variants:** also exist and adapt the algorithm to nonuniform grids.

## Final result

After every cube has been processed:

- all generated triangles are collected,
- neighboring cubes share edge intersections,
- the triangles form a connected mesh approximating the isosurface.

The resulting mesh is a piecewise-linear approximation of $f(x,y,z) = c$ and is widely used in medical imaging, volume visualization, signed-distance fields, geometry processing, and scientific computing.

[[Marching cubes lookup table]] →

## Topics

[[Behaviour classification]] · [[Bit manipulation]] · [[Interpolation]] · [[Polygon meshes]]
