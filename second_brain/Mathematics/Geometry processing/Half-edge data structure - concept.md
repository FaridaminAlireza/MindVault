---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_geometry_processing_half_edge.py
part_of: "[[Half-edge data structure]]"
tags: [math/geometry-processing, level/2-core]
---
# Half-edge data structure: concept

Part 1 of [[Half-edge data structure]] · Map: [[Geometry processing (map)]]


A half-edge data structure stores mesh connectivity explicitly. Typically, each vertex stores one outgoing half-edge reference plus its geometric position. In the implementation discussed in the book, this corresponds to:

- **Vertex:** 16 bytes (e.g., 12 bytes for position + 4 bytes for one half-edge index, or an equivalent layout).
- **Half-edge:** 8 bytes (4 bytes for the opposite/twin half-edge index + 4 bytes for the next half-edge index).

The total memory is therefore:

$$\text{Memory} = 16V + 8H$$

where $V$ is the number of vertices and $H$ is the number of half-edges. For a large triangular manifold mesh:

- Each edge generates 2 half-edges.
- $E \approx 3V$ (from Euler's formula).
- Therefore $H = 2E \approx 6V$.

Substituting:

$$\text{Memory} = 16V + 8(6V) = 16V + 48V = 64V$$

Thus the memory consumption is approximately **64 bytes/vertex**.

The same memory can also be expressed per triangle. For a triangular manifold mesh, $F \approx 2V$ or $V \approx F/2$. Substituting into the previous formula:

$$\text{Memory} = 64V = 64(F/2) = 32F$$

Hence **32 bytes/triangle**. The two numbers describe exactly the same storage:

$$64 \text{ bytes/vertex} = 32 \text{ bytes/triangle}$$

because a large triangular manifold mesh contains roughly twice as many triangles as vertices.

You can also derive the 32 bytes/triangle directly. Each triangle contains 3 half-edges: $3 \times 8 = 24$ bytes of half-edge storage. Since $F \approx 2V$, each triangle corresponds on average to half a vertex: $16 \times \tfrac12 = 8$ bytes of vertex storage. Therefore:

$$24 + 8 = 32 \text{ bytes/triangle}$$

which matches the previous calculation.

---

## Directed-edge data structure

The directed-edge data structure reduces memory by exploiting the fact that every face is a triangle. In a half-edge structure, the "next" relation is stored explicitly. In a directed-edge structure, the local edge numbering inside a triangle is fixed: edge 0 → edge 1, edge 1 → edge 2, edge 2 → edge 0.

Therefore the next edge can be computed instead of stored. A directed edge typically stores only:

- opposite edge
- vertex

so fewer references are required. As a result, directed-edge representations often require roughly 2–4 times less memory than half-edge representations, depending on the exact implementation.

## Comparison

| Half-edge | Directed-edge |
|---|---|
| Stores opposite and next explicitly. | Computes next from triangle-local numbering. |
| Supports arbitrary polygon meshes. | Mainly designed for triangle meshes. |
| Very flexible for traversal and mesh editing. | Lower memory usage. |
| Typical memory in the book: about 64 bytes/vertex (32 bytes/triangle). | Typically around 2–4× less memory than half-edge structures. |

> The main idea is that half-edge spends memory to store connectivity explicitly, while directed-edge saves memory by exploiting the fixed structure of triangular meshes and computing part of the connectivity on demand.

[[Half-edge example]] →

## Topics

[[Polygon meshes]]
