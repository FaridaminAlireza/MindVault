---
type: concept
level: 1-foundation
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_piecewise.py
tags: [math/geometry-processing, level/1-foundation]
---
# Piecewise representations

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_piecewise.py`


*Polygon Mesh Processing — Chapter 1: Surface concepts, pages 2–10*

## 1. Surface definition

A surface is a continuous 2D manifold embedded in $\mathbb{R}^3$. Intuitively: a 2D object embedded in 3D space.

**Examples:** sphere · cylinder · cube surface

Although the surface exists in 3D, locally it behaves like a 2D object.

## 2. Manifold

The key idea is LOCAL behavior. Around a normal point on a surface, a small neighborhood looks like a flat 2D disk. For example:

```
small part of sphere
        ↓
   approximately
   like a flat disk
```

This local property is what makes it a 2D manifold.

## 3. Orientability

A surface is orientable if we can consistently choose one normal direction over the entire surface. For example, on a sphere:

```
outside
   ↑
   | normal
surface
   |
inside
```

The normal direction can be defined consistently.

## 4. Surface patch

A surface patch is a local piece of a larger surface. Instead of describing an entire complicated surface at once:

```
entire surface
      |
+-----+-----+
|     |     |
| P1  | P2  |
+-----+-----+
|     |     |
| P3  | P4  |
+-----+-----+
```

Each $P_i$ is a surface patch.

## 5. Piecewise surface

A complex surface can be represented by multiple surface patches. Conceptually:

$$S = S_1 \cup S_2 \cup S_3 \cup \dots$$

Each patch describes only a local part of the surface. This makes complex surfaces easier to represent and process.

## 6. Patch connections

When patches are combined, their boundaries must connect properly. Otherwise we can get gaps, overlaps, discontinuities. Therefore, neighboring patches must satisfy suitable continuity conditions.

## 7. Local vs global

A surface representation can be considered locally or globally.

- **Local:** describe one small region of the surface.
- **Global:** describe the complete surface.

Complex geometry is often easier to handle locally.

## 8. Approximation

In geometry processing, the original surface is often approximated. For example:

```
real object
    ↓
mathematical surface
    ↓
approximation
    ↓
polygon mesh
```

The approximation should capture the important geometric properties.

## 9. Approximation power

A representation should be able to approximate surfaces with sufficient accuracy. More local pieces generally give more flexibility. For example:

- few large patches → less local flexibility
- many small patches → more local flexibility

## 10. Three categories of surface operations

The book discusses three important categories:

1. Evaluation
2. Query
3. Modification

## 11. Evaluation

Evaluation means computing geometric information from a surface.

**Examples:** surface position · surface normal · tangent · curvature · other geometric values

**Typical question:** "What is the geometric information at this location?"

## 12. Query

A query asks a question about the geometry. Examples:

- Is this point inside or outside?
- How far is this point from the surface?
- Does a ray intersect the surface?
- What is the closest point on the surface?

Queries retrieve information without necessarily changing the surface.

## 13. Modification

Modification changes the surface or its representation.

**Examples:** deformation · smoothing · refinement · simplification · editing

Modification can affect geometry or topology.

## 14. Geometric modification

Geometric modification changes the shape while preserving the basic connectivity.

**Examples:** move vertices · smooth a surface · deform a shape

The connectivity can remain the same while positions change.

## 15. Topological modification

Topological modification changes the connectivity or structure of the surface.

**Examples:** add connections · remove connections · split a surface · merge regions · change mesh connectivity

So:

- geometry = shape
- topology = connectivity

## 16. Why local patches are useful

Complex surfaces can contain many different geometric features. Using patches allows us to handle different regions independently. For example:

- smooth region → one simple patch
- highly curved region → more/smaller patches

## 17. Surface to mesh

A polygon mesh can be viewed as a discrete approximation of a continuous surface. Conceptually:

```
continuous surface
        ↓
    discretize
        ↓
   sample points
        ↓
   connect points
        ↓
   polygons/triangles
        ↓
   polygon mesh
```

## 18. Important distinction

- **Geometry:** Where are the points?
- **Topology:** Which points are connected?

For a triangle mesh: vertices = geometric positions; edges/faces = connectivity.

## 19. Core ideas to remember

| Term | Meaning |
|---|---|
| Surface | continuous 2D object embedded in 3D. |
| Manifold | locally behaves like a 2D disk. |
| Orientable | consistent normal direction can be chosen. |
| Surface patch | local piece of a surface. |
| Piecewise surface | complete surface made from multiple patches. |
| Approximation | representing a complex surface approximately. |
| Evaluation | calculate geometric information. |
| Query | ask a geometric question. |
| Modification | change the geometry or topology. |
| Polygon mesh | discrete approximation of a surface. |

## Topics

[[Polygon meshes]]
