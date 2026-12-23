---
type: concept
subject: Geometry processing
---
# Polygon mesh basic definitions

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

![[mesh_manifold.png|660]]
*Figure: Mesh vocabulary: vertices, edges and faces (left). In a manifold mesh every edge borders at most two faces and every vertex neighbourhood is a single fan; an edge shared by three faces (middle) or two faces touching at one vertex (right) is non-manifold.*

## Key idea

### Topology

Topology describes how the parts of a shape are connected, independently of exact geometric measurements such as lengths, angles, or coordinates. For a mesh, topology describes things such as:

- which vertices are connected by edges
- which edges belong to which faces
- which faces are adjacent
- whether the surface has boundaries
- whether the surface has holes
- how many separate components exist

For example, a cube and a deformed cube have different vertex coordinates but the same topology if their connectivity is the same.

In mesh processing, topology is therefore mainly about connectivity and neighborhood relationships.

### Manifold mesh

A manifold surface is a surface whose local neighborhood behaves like an ordinary 2D surface.

- For an interior point, a small neighborhood around the point should look like a disk.
- For a boundary point, a small neighborhood should look like a half-disk.

For a triangle mesh, this means:

- At an interior vertex, the incident triangles form one continuous fan around the vertex.
- At a boundary vertex, the incident triangles form one continuous chain.
- An interior edge normally has exactly two incident faces.
- A boundary edge has exactly one incident face.

Example of a manifold vertex:

```
        triangle
       /       \
      /         \
   triangle --- triangle
      \         /
       \       /
        vertex
```

The triangles form one continuous neighborhood around the vertex.

### Non-manifold mesh

A non-manifold mesh violates the local surface condition. A common example is two surfaces touching only along an edge:

```
      surface A
       /     \
      /       \
----- edge -----
      \       /
       \     /
      surface B
```

The shared edge belongs to more than two faces. This cannot be interpreted as one ordinary 2D surface around that edge.

Another example is two surfaces touching at only one vertex:

```
      surface A
          \
           \
            O
           /
          /
      surface B
```

The neighborhood around O consists of separate surface pieces that meet only at O. So a useful intuition is:

- **Manifold:** every local neighborhood looks like a surface.
- **Non-manifold:** somewhere the local neighborhood branches, overlaps, or otherwise fails to look like a surface.

> **Important:** A mesh can have multiple disconnected components and still be manifold. "Disconnected" and "non-manifold" are different concepts.

### Polygon soup

A polygon soup is a collection of polygons that does not necessarily have consistent connectivity information. For example, imagine storing:

```
triangle 1 = (p1, p2, p3)
triangle 2 = (p4, p5, p6)
triangle 3 = (p7, p8, p9)
```

Even if p1 and p4 have exactly the same coordinates, they may be stored as different vertices. The polygons are therefore just a collection of independent pieces rather than a properly connected mesh. A polygon soup may contain:

- duplicated vertices
- duplicated polygons
- gaps
- intersecting polygons
- inconsistent orientations
- non-manifold configurations
- disconnected components

Therefore:

| Term | Meaning |
|---|---|
| **Polygon soup** | polygons with little or no reliable connectivity structure. |
| **Mesh** | polygons plus explicit, consistent connectivity information. |
| **Manifold mesh** | a mesh whose local connectivity satisfies the manifold surface conditions. |

### Relationship

The concepts can be viewed like this:

```
polygon soup
    |
    | establish/connect
    v
mesh
    |
    | check local topology
    v
manifold mesh
    or
non-manifold mesh
```

Topology is the underlying concept used to describe and analyze these connectivity relationships.

- **Geometry** tells us: "Where are the vertices?"
- **Topology** tells us: "Which vertices, edges, and faces are connected?"

For example:

- **Geometry:** $v_1 = (0,0,0)$, $v_2 = (1,0,0)$, $v_3 = (0,1,0)$
- **Topology:** face = $(v_1, v_2, v_3)$

Thus geometry describes the shape numerically, while topology describes its connectivity.

### Angle-weighted pseudo-normals

A triangle has a well-defined face normal. But an edge or vertex usually belongs to several faces, so it does not have one obvious geometric normal. An angle-weighted pseudo-normal provides a consistent normal for faces, edges, and vertices.

#### 1. Face pseudo-normal

For a face $c$, simply use its unit normal: $n(c)$ = normalized face normal. For a triangle with vertices $a, b, c$:

$$n(c) = \text{normalize}\big((b-a) \times (c-a)\big)$$

This points to the chosen "outside" side of the triangle.

#### 2. Edge pseudo-normal

Suppose an edge belongs to two faces:

```
                 face 1
                /
               /
              e
               \
                \
                 face 2
```

Let their unit normals be $n_1$, $n_2$. A simple edge normal could be:

$$n(e) = \text{normalize}(n_1 + n_2)$$

But this treats both faces equally. The angle-weighted version uses the angle that each face makes around the edge. Let $\alpha_1$ = angle associated with face 1, $\alpha_2$ = angle associated with face 2. Then:

$$n(e) = \text{normalize}(\alpha_1n_1 + \alpha_2n_2)$$

The resulting vector lies between the normals of the neighboring faces. It represents the normal of the surface near the edge.

#### 3. Vertex pseudo-normal

A vertex can belong to many faces. For example:

```
             face
            /
           /
          v------ face
         / \
        /   \
     face   face
```

Let the incident faces be $f_1, f_2, \dots, f_k$. Each face has a unit normal $n_1, n_2, \dots, n_k$. For each face, calculate the angle of that face at the vertex: $\alpha_1, \alpha_2, \dots, \alpha_k$. Then construct:

$$n(v) = \text{normalize}(\alpha_1n_1 + \alpha_2n_2 + \dots + \alpha_kn_k)$$

This is the angle-weighted vertex pseudo-normal. The important idea is:

- larger angle → larger contribution
- smaller angle → smaller contribution

Therefore the pseudo-normal reflects the geometry surrounding the vertex more accurately than simply averaging all face normals equally.

#### Why angle weighting?

Consider two faces meeting at a vertex. Face A occupies a very small angular region. Face B occupies a large angular region. Giving them equal weights would imply that they contribute equally to the local surface geometry.

Angle weighting instead gives: contribution proportional to the amount of surface angle represented by the face. This makes the vertex pseudo-normal behave more naturally.

#### Inside / outside sign test

Suppose $c$ = a point on the mesh, $g$ = a query point near $c$, $n(c)$ = pseudo-normal at $c$. Consider:

$$(g - c)^Tn(c)$$

This is simply a dot product: $(g-c)\cdot n(c)$. The vector $g-c$ points from the surface point $c$ toward the query point $g$. The normal $n(c)$ points toward the chosen outside direction. Therefore $(g-c)^Tn(c) > 0$ means that $g$ lies on the side of the surface toward which the normal points.

If the normal is defined to point OUTWARD:

- positive → outside
- negative → inside

So $(g-c)^Tn(c) < 0$ indicates that $g$ is on the inside side of the surface.

#### Geometric interpretation

Imagine a surface point $c$:

```
                   g = query point
                   *
                  /
                 /   g-c
                /
               c
               |
               | n(c)
               |
               v
            outside
```

- If $g-c$ points opposite to $n(c)$: angle > 90 degrees. Therefore $(g-c)\cdot n(c) < 0$ and $g$ is classified as being on the inside side.
- If $g-c$ points in the same direction as $n(c)$: angle < 90 degrees. Therefore $(g-c)\cdot n(c) > 0$ and $g$ is classified as being on the outside side.

#### Why "pseudo"-normal?

At a face, the normal is a true geometric normal. At a sharp edge or vertex, however, there may not be one unique mathematical surface normal. For example, at a sharp edge:

```
       face 1
          /
         /
        /____ edge
             \
              \
             face 2
```

The two faces have different normals. There is no unique normal exactly at the edge. The angle-weighted combination creates a useful artificial normal: the **pseudo-normal**. It is constructed from the normals of the neighboring faces and is used for operations such as:

- inside/outside tests
- signed distance calculations
- mesh queries
- collision detection
- point-to-mesh classification

### One-ring neighbourhood

In a triangular mesh, the one-ring neighbourhood of a vertex is the set of vertices, edges, and faces directly connected to that vertex.

The one-ring is important because it describes the local neighbourhood around a vertex. Many mesh-processing operations use only this local information, such as computing vertex normals, curvature, smoothing, Laplacians, subdivision, and detecting local geometric properties.

For a manifold interior vertex, the one-ring faces form a closed cycle around the vertex. If the vertex has valence $n$, it normally has $n$ neighbouring vertices and $n$ incident triangular faces. (The word interior means that the vertex is not on the boundary of the mesh.)

For a boundary vertex, the one-ring is not closed: the incident faces form a chain rather than a complete cycle.

> [!abstract] ⁂
> Basic vocabulary for working with polygon meshes: **topology** (how vertices, edges and faces connect), **manifold** versus **non-manifold** meshes (whether every small neighbourhood looks like a disc), and **polygon soup** (faces with no connectivity at all). The second half explains angle-weighted pseudo-normals, which give a reliable inside/outside test for points near a mesh. Next: [[Half-edge structure]].
