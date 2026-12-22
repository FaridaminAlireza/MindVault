---
type: concept
subject: Geometry processing
---
# Half-edge data structure

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

![[halfedge.png|500]]
*Figure: Half-edge data structure: the edge v0–v1 is split into two directed half-edges, h (inside the upper face) and its twin (inside the lower face). Each half-edge stores its origin vertex, its twin, the next half-edge around its face and that face, so walking around a face or a vertex takes constant time per step.*

## Key idea

### Half-edge data structure - concept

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

#### Directed-edge data structure

The directed-edge data structure reduces memory by exploiting the fact that every face is a triangle. In a half-edge structure, the "next" relation is stored explicitly. In a directed-edge structure, the local edge numbering inside a triangle is fixed: edge 0 → edge 1, edge 1 → edge 2, edge 2 → edge 0.

Therefore the next edge can be computed instead of stored. A directed edge typically stores only:

- opposite edge
- vertex

so fewer references are required. As a result, directed-edge representations often require roughly 2–4 times less memory than half-edge representations, depending on the exact implementation.

#### Comparison

| Half-edge | Directed-edge |
|---|---|
| Stores opposite and next explicitly. | Computes next from triangle-local numbering. |
| Supports arbitrary polygon meshes. | Mainly designed for triangle meshes. |
| Very flexible for traversal and mesh editing. | Lower memory usage. |
| Typical memory in the book: about 64 bytes/vertex (32 bytes/triangle). | Typically around 2–4× less memory than half-edge structures. |

> The main idea is that half-edge spends memory to store connectivity explicitly, while directed-edge saves memory by exploiting the fixed structure of triangular meshes and computing part of the connectivity on demand.

## Example

### Half-edge example

*V2*

A half-edge and a directed-edge data structure both store mesh connectivity, but they trade memory for speed and simplicity differently.

#### Half-edge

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

#### Directed edge (Campagna et al.)

**Observation:**

- A triangle always has exactly 3 edges.
- The "next" relation inside a triangle is fixed: edge 0 → edge 1, edge 1 → edge 2, edge 2 → edge 0.

Therefore we do not store next pointers. A directed edge usually stores:

- opposite edge
- vertex

Only 2 references per directed edge. For a triangle: 3 directed edges × 2 references = 6 references. With 8-byte references:

$$6 \times 8 = 48 \text{ bytes per triangle}$$

---

#### Memory comparison

| Structure | References per triangle | Approx. bytes |
|---|---|---|
| Half-edge | 24 | 192 B |
| Directed-edge | 6 | 48 B |

Directed-edge therefore uses roughly $192 / 48 = 4\times$ less memory in this simplified calculation.

In practical implementations, papers often report around 2–4× memory savings, depending on how indices, faces, and vertices are stored.

---

#### Why directed-edge can remove pointers

In a triangle mesh, every directed edge can be identified by (triangle ID, local edge ID), where local edge ID ∈ {0,1,2}. Then:

$$\text{next} = (\text{triangle ID},\ (\text{edge ID}+1) \bmod 3)$$

is computed mathematically instead of stored. This is the main memory-saving idea.

---

#### Summary

- **Half-edge:** stores explicit connectivity (twin, next, face, vertex), uses more memory, works for arbitrary polygon meshes, very flexible.
- **Directed-edge:** exploits the fact that faces are triangles, computes some relations instead of storing them, uses much less memory (often around 2–4× less), but is less general and mainly designed for triangle meshes.
