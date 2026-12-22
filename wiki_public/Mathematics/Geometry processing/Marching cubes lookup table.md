---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_marching_cubes.py
part_of: "[[Marching cubes]]"
tags: [math/geometry-processing, level/3-advanced]
---
# Marching cubes lookup table

Part 2 of [[Marching cubes]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> The heart of [[Marching cubes - method|marching cubes]] is a precomputed table: each of the $2^8 = 256$ inside/outside patterns of a cube's corners is encoded as an 8-bit index, and the table entry lists which edges are crossed and how to connect the crossing points into triangles. This note explains how the index is built, what the table stores, and how symmetry reduces the 256 cases to 15 basic ones.

## Configurations and the cube index

Marching Cubes processes one cube at a time. A cube has 8 vertices, and each vertex has a scalar value $f$. We choose an isovalue, called the **isolevel**. At every vertex, we compare $f$ with the isolevel. If $f$ is above the isolevel, we can call the vertex inside; if $f$ is below it, we call it outside.

Therefore each of the 8 vertices has two possible states. This gives $2^8 = 256$ possible inside/outside configurations. These 256 configurations are the 256 entries of the Marching Cubes lookup table.

The 8 inside/outside states are encoded as an 8-bit binary number. For example:

| Configuration | Binary | Cube index |
|---|---|---|
| only vertex 0 is inside | `00000001` | 1 |
| vertices 0 and 1 are inside | `00000011` | 3 |
| all vertices are outside | `00000000` | 0 |
| all vertices are inside | `11111111` | 255 |

The decimal value of this binary number is called the **cube index**.

## Crossed edges and the table entry

The cube has 12 edges. An edge is intersected by the isosurface exactly when its two endpoint vertices have different states. In other words, if one endpoint is inside and the other is outside, the surface must cross that edge. The lookup table tells us which edges are crossed and, more importantly, how the resulting intersection points should be connected into triangles.

The table does not usually store the actual coordinates of the intersection points. Instead, it stores edge numbers. Suppose an entry says that edges 0, 3, and 8 are used. We calculate one intersection point on each of these three edges. These three points form one triangle.

If an entry contains six edge numbers, such as 0, 3, 8, 1, 2, 10, these are interpreted as two triangles: (0,3,8) and (1,2,10).

> Therefore the lookup table determines the **topology**, while interpolation determines the exact **geometry**.

## Interpolation along an edge

For an intersected edge connecting points $P_0$ and $P_1$ with scalar values $f_0$ and $f_1$, the intersection parameter is

$$t = \frac{\text{isolevel} - f_0}{f_1 - f_0}$$

The actual intersection point is

$$P = P_0 + t(P_1 - P_0)$$

The same $t$ is valid for the whole edge because $P(t)$ is the parametric description of that edge. The lookup table therefore tells us which edges need interpolation, and interpolation tells us where the surface crosses them.

## Example cases

**Case 0 and case 255.** The simplest case is case 0: `00000000`. Every vertex is outside, so no edge has endpoints with different states. There are no intersection points and therefore no triangles. Case 255: `11111111` is the complementary configuration. Every vertex is inside, so again there are no crossings and no triangles.

**Case 1.** A useful basic example. With a common vertex numbering, `00000001` means that only vertex 0 is inside. Vertex 0 has three incident edges. Because the other endpoints are outside, all three of these edges are crossed by the isosurface. We therefore obtain three intersection points, and these three points form one triangle.

**Case 2.** `00000010` has only vertex 1 inside. It also produces one triangle and is essentially the same geometric type as case 1 after rotating the cube.

**Case 3.** `00000011` has two adjacent inside vertices. The surface can cross four edges around this region. We therefore obtain four intersection points. These form a quadrilateral-like patch, which is represented using two triangles. For example, four points $p_0, p_1, p_2, p_3$ can be triangulated as $(p_0,p_1,p_2)$ and $(p_0,p_2,p_3)$.

**Two opposite inside vertices.** Cases with two opposite inside vertices are more interesting because the inside vertices do not share an edge. The surface can still intersect four edges, but the connectivity of those intersection points has to be specified by the lookup table. This is one reason we cannot simply calculate all intersection points and connect whichever points appear closest to each other. The lookup table contains the intended topology.

**Four inside vertices.** Four-inside-vertex configurations are also important. There are several ways to choose four inside vertices. They can form connected regions, separated regions, or checkerboard-like arrangements. Some of these configurations lead to topological ambiguities. In particular, when opposite corners of a face have different states, there can be more than one plausible way to connect the intersection points. Standard Marching Cubes therefore has special ambiguous cases, and improved variants such as the **asymptotic decider** can be used to resolve some of these ambiguities.

## Symmetry and complementary pairs

Although there are 256 table entries, they are not 256 fundamentally different shapes. Many configurations are equivalent through cube rotations and reflections. For example, a configuration with one inside vertex can be rotated so that any of the other seven vertices becomes the inside vertex. All of these are fundamentally the same type of configuration: one inside vertex producing one triangular patch. Similarly, many configurations with two adjacent vertices, two opposite vertices, or other arrangements can be transformed into each other through cube symmetries.

There is another important simplification: **complementary configurations**. If we exchange inside and outside everywhere, a configuration such as `00000001` becomes `11111110`. These two configurations describe complementary sides of the same local surface structure. The 256 cases can therefore be grouped into 128 complementary pairs. Case 0 and case 255 form one such pair, although both happen to produce no triangles.

So there are three different ideas that should not be confused:

1. 256 indexed configurations,
2. fewer fundamental configurations after considering cube symmetry,
3. complementary pairs obtained by swapping inside and outside.

The lookup table normally keeps all 256 indexed cases because this makes implementation simple: calculate the cube index, directly access the corresponding table entry, interpolate the required edges, and create the listed triangles.

## What the table encodes

The table therefore acts as a precomputed geometric-topological rule. For each of the 256 possible binary configurations, it answers: *which cube edges are intersected, and how should those intersection points be grouped into triangles?* The scalar values are not themselves stored in the table. They are used during interpolation after the appropriate edges have been identified.

## The whole process

A useful way to remember the whole process is:

1. Classify the 8 cube vertices as inside or outside.
2. Convert those 8 binary states into a cube index from 0 to 255.
3. Use that index to access the lookup table.
4. Obtain the intersected edge numbers.
5. Linearly interpolate along those edges to obtain the actual surface points.
6. Connect those points according to the table to create the triangles.

## Number of triangles

The number of triangles varies by configuration.

| Configuration | Triangles |
|---|---|
| Case 0 and case 255 | 0 |
| A single inside vertex | 1 |
| Two adjacent inside vertices | commonly 2 |
| More complicated configurations | several |

In the standard Marching Cubes construction, a single cube can produce at most 5 triangles. Thus the lookup table is essentially a compact description of all possible local surface patches that can occur inside one cube.

← [[Marching cubes - method]]

## Topics

[[Interpolation]]
