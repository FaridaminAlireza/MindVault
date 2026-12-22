---
type: concept
subject: Geometry processing
---
# Half-edge structure

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

> [!abstract] ⁂
> The **half-edge data structure** stores a polygon mesh so that neighbourhood questions (which faces surround this vertex? what is across this edge?) are answered in constant time per step. Each edge is split into two directed half-edges, one for each adjacent face, and each half-edge points to its twin, the next half-edge around its face, its face and its start vertex. See also [[Half-edge data structure#Half-edge data structure - concept|Half-edge data structure - concept]], [[Half-edge data structure#Half-edge example|Half-edge example]], [[Polygon mesh basic definitions]].

![[halfedge.png|500]]
*Figure: Half-edge data structure: the edge v0–v1 is split into two directed half-edges, h (inside the upper face) and its twin (inside the lower face). Each half-edge stores its origin vertex, its twin, the next half-edge around its face and that face, so walking around a face or a vertex takes constant time per step.*

## Half-edge structure

**Definition:** A half-edge structure represents a polygonal mesh by explicitly storing its connectivity. The key idea is:

> 1 geometric edge = 2 oppositely directed half-edges

**Example:** Two triangles share the edge $(v_0,v_1)$:

- $f_0 = (v_0,v_1,v_2)$
- $f_1 = (v_1,v_0,v_3)$

The shared edge is represented as $h_0 = v_0 \to v_1$ and $h_3 = v_1 \to v_0$. These are twins:

```
h0.twin = h3
h3.twin = h0
```

For face $f_0$: $h_0 = v_0 \to v_1$, $h_1 = v_1 \to v_2$, $h_2 = v_2 \to v_0$. Their connectivity is:

```
h0.next = h1
h1.next = h2
h2.next = h0
```

Therefore $h_0 \to h_1 \to h_2 \to h_0$ traverses the entire face.

Each half-edge typically stores:

| Field | Meaning |
|---|---|
| origin | starting vertex of the half-edge |
| twin | opposite half-edge of the same geometric edge |
| next | next half-edge around the same face |
| face | face containing the half-edge |

**Main advantage:** If $h_0$ is $v_0 \to v_1$, then `h0.twin` directly gives the half-edge on the other side of the edge. Thus, the neighboring face can be found without searching all faces.

- Also: `next` allows traversal around a face.
- And: `twin + next` allows traversal around a vertex, which is useful for finding its one-ring neighborhood.

**Comparison:**

| Simple mesh | Half-edge mesh |
|---|---|
| vertices + faces | vertices, edges, half-edges, faces, explicit connectivity |

Therefore, half-edge structures make mesh traversal and topology operations such as finding adjacent faces, one-ring neighborhoods, and modifying connectivity much easier.

**Key intuition:**

```
Edge:
    v0 -------- v1

Half-edges:
    v0 --------> v1
    v0 <-------- v1
```

The two directed half-edges together represent one undirected geometric edge.

---

## Boundaries and corners in a half-edge structure

### Boundary as an empty face

In a half-edge structure, a boundary edge has no real face on its outside. Instead of treating this as a special case, we can conceptually represent the boundary as an "empty face."

For example, consider a mesh with an outer boundary:

```
v0 -------- v1
|            |
|    mesh    |
|            |
v3 -------- v2
```

The edges around the outside form a boundary: $v_0 \to v_1$, $v_1 \to v_2$, $v_2 \to v_3$, $v_3 \to v_0$. There is no actual mesh face outside this boundary.

We can nevertheless think of the outside as an empty face: empty face $(v_0,v_1,v_2,v_3)$. This empty face has degree 4 because its boundary contains four half-edges. Therefore, a boundary can be treated as an empty face with potentially high degree.

The advantage is that boundary traversal can use the same half-edge operations as ordinary face traversal, instead of requiring a completely separate representation.

---

## Half-edge and corners

A half-edge also identifies a unique corner of a face. Consider one triangle:

```
    v2
    /\
   /  \
  /    \
 v0----v1
```

The face has three corners: corner 0: $v_0$, corner 1: $v_1$, corner 2: $v_2$. Its three half-edges are $h_0 = v_0 \to v_1$, $h_1 = v_1 \to v_2$, $h_2 = v_2 \to v_0$. Each half-edge therefore corresponds to one corner of the face:

- $h_0$ → corner at $v_0$
- $h_1$ → corner at $v_1$
- $h_2$ → corner at $v_2$

So we can think of:

> half-edge = directed edge + unique face corner

---

## Why corner attributes are useful

Some attributes should belong to a corner, rather than to the geometric vertex. For example: texture coordinates, corner normals, colors, tangents. A single geometric vertex can have different values in different faces. Example:

```
    f0
   /  \
  /    \
 v0-----v1
  \
   \
    f1
```

Suppose $v_0$ is shared by $f_0$ and $f_1$. The texture coordinate of $v_0$ in $f_0$ can be different from its texture coordinate in $f_1$. Therefore, we cannot always store one texture coordinate per geometric vertex.

Instead, we can store texture coordinate per face corner. Since each half-edge identifies one unique corner, we can attach the attribute to the half-edge. For example:

```
h0:
    vertex = v0
    texcoord = (u0,v0)

h2:
    vertex = v0
    texcoord = (u1,v1)
```

Both half-edges may refer to the same geometric vertex $v_0$, but they can have different corner attributes.

---

## Key idea

A half-edge structure gives us:

```
half-edge
    -> one directed edge
    -> one face
    -> one unique face corner
```

Therefore a geometric vertex can have multiple corners, and consequently texture coordinates, normals, colors, etc. can be stored independently for each corner when necessary.

> This is especially important at texture seams or sharp edges, where the same geometric vertex may need different attributes for different faces.

