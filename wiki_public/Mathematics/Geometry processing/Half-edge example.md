---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_geometry_processing_half_edge.py
part_of: "[[Half-edge data structure]]"
tags: [math/geometry-processing, level/2-core]
---
# Half-edge example

Part 2 of [[Half-edge data structure]] · Map: [[Geometry processing (map)]]


*V2*

A half-edge and a directed-edge data structure both store mesh connectivity, but they trade memory for speed and simplicity differently.

## Half-edge

For each half-edge, we usually store:

- twin (opposite half-edge)
- next (next half-edge around face)
- vertex (target or source vertex)
- face

That is typically 4 references/pointers per half-edge. For a triangular mesh:

- Each edge produces 2 half-edges.
- A triangle has 3 edges → 6 half-edges.

**Memory per triangle:** 6 half-edges × 4 references = 24 references. Assuming 8-byte pointers:

$$24 \times 8 = 192 \text{ bytes per triangle}$$

(ignoring vertex and face storage).

| Advantages | Disadvantages |
|---|---|
| Very general. | Higher memory usage. |
| Supports arbitrary polygons. | |
| Fast traversal around faces, edges, and vertices. | |
| Easy topological editing. | |

---

## Directed edge (Campagna et al.)

**Observation:**

- A triangle always has exactly 3 edges.
- The "next" relation inside a triangle is fixed: edge 0 → edge 1, edge 1 → edge 2, edge 2 → edge 0.

Therefore we do not store next pointers. A directed edge usually stores:

- opposite edge
- vertex

Only 2 references per directed edge. For a triangle: 3 directed edges × 2 references = 6 references. With 8-byte references:

$$6 \times 8 = 48 \text{ bytes per triangle}$$

---

## Memory comparison

| Structure | References per triangle | Approx. bytes |
|---|---|---|
| Half-edge | 24 | 192 B |
| Directed-edge | 6 | 48 B |

Directed-edge therefore uses roughly $192 / 48 = 4\times$ less memory in this simplified calculation.

In practical implementations, papers often report around 2–4× memory savings, depending on how indices, faces, and vertices are stored.

---

## Why directed-edge can remove pointers

In a triangle mesh, every directed edge can be identified by (triangle ID, local edge ID), where local edge ID ∈ {0,1,2}. Then:

$$\text{next} = (\text{triangle ID},\ (\text{edge ID}+1) \bmod 3)$$

is computed mathematically instead of stored. This is the main memory-saving idea.

---

## Summary

- **Half-edge:** stores explicit connectivity (twin, next, face, vertex), uses more memory, works for arbitrary polygon meshes, very flexible.
- **Directed-edge:** exploits the fact that faces are triangles, computes some relations instead of storing them, uses much less memory (often around 2–4× less), but is less general and mainly designed for triangle meshes.

← [[Half-edge data structure - concept]]

## Topics

[[Polygon meshes]]
