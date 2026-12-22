"""

TOPOLOGY

Topology describes how the parts of a shape are connected,
independently of exact geometric measurements such as lengths,
angles, or coordinates.

For a mesh, topology describes things such as:

- which vertices are connected by edges
- which edges belong to which faces
- which faces are adjacent
- whether the surface has boundaries
- whether the surface has holes
- how many separate components exist

For example, a cube and a deformed cube have different vertex
coordinates but the same topology if their connectivity is the same.

In mesh processing, topology is therefore mainly about
connectivity and neighborhood relationships.


MANIFOLD MESH

A manifold surface is a surface whose local neighborhood behaves
like an ordinary 2D surface.

For an interior point, a small neighborhood around the point
should look like a disk.

For a boundary point, a small neighborhood should look like a
half-disk.

For a triangle mesh, this means:

- At an interior vertex, the incident triangles form one
  continuous fan around the vertex.

- At a boundary vertex, the incident triangles form one
  continuous chain.

- An interior edge normally has exactly two incident faces.

- A boundary edge has exactly one incident face.

Example of a manifold vertex:

        triangle
       /       \
      /         \
   triangle --- triangle
      \         /
       \       /
        vertex

The triangles form one continuous neighborhood around the vertex.


NON-MANIFOLD MESH

A non-manifold mesh violates the local surface condition.

A common example is two surfaces touching only along an edge:

      surface A
       /     \
      /       \
----- edge -----
      \       /
       \     /
      surface B

The shared edge belongs to more than two faces.

This cannot be interpreted as one ordinary 2D surface around
that edge.

Another example is two surfaces touching at only one vertex:

      surface A
          \
           \
            O
           /
          /
      surface B

The neighborhood around O consists of separate surface pieces
that meet only at O.

So a useful intuition is:

MANIFOLD:
  every local neighborhood looks like a surface.

NON-MANIFOLD:
  somewhere the local neighborhood branches,
  overlaps, or otherwise fails to look like a surface.

Important:
A mesh can have multiple disconnected components and still be
manifold. "Disconnected" and "non-manifold" are different concepts.


POLYGON SOUP

A polygon soup is a collection of polygons that does not
necessarily have consistent connectivity information.

For example, imagine storing:

    triangle 1 = (p1, p2, p3)
    triangle 2 = (p4, p5, p6)
    triangle 3 = (p7, p8, p9)

Even if p1 and p4 have exactly the same coordinates,
they may be stored as different vertices.

The polygons are therefore just a collection of independent
pieces rather than a properly connected mesh.

A polygon soup may contain:

- duplicated vertices
- duplicated polygons
- gaps
- intersecting polygons
- inconsistent orientations
- non-manifold configurations
- disconnected components

Therefore:

POLYGON SOUP
  = polygons with little or no reliable connectivity structure.

MESH
  = polygons plus explicit, consistent connectivity information.

MANIFOLD MESH
  = a mesh whose local connectivity satisfies the manifold
    surface conditions.


RELATIONSHIP

The concepts can be viewed like this:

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

Topology is the underlying concept used to describe and analyze
these connectivity relationships.

Geometry tells us:
    "Where are the vertices?"

Topology tells us:
    "Which vertices, edges, and faces are connected?"

For example:

Geometry:
    v1 = (0,0,0)
    v2 = (1,0,0)
    v3 = (0,1,0)

Topology:
    face = (v1, v2, v3)

Thus geometry describes the shape numerically,
while topology describes its connectivity.
------

ANGLE-WEIGHTED PSEUDO-NORMALS

A triangle has a well-defined face normal.

But an edge or vertex usually belongs to several faces,
so it does not have one obvious geometric normal.

An angle-weighted pseudo-normal provides a consistent normal
for faces, edges, and vertices.

---
1. FACE PSEUDO-NORMAL
---

For a face c, simply use its unit normal:

    n(c) = normalized face normal

For a triangle with vertices a, b, c:

    n(c) = normalized((b-a) x (c-a))

This points to the chosen "outside" side of the triangle.

---
2. EDGE PSEUDO-NORMAL
---

Suppose an edge belongs to two faces:

                 face 1
                /
               /
              e
               \
                \
                 face 2

Let their unit normals be:

    n1
    n2

A simple edge normal could be:

    n(e) = normalize(n1 + n2)

But this treats both faces equally.

The angle-weighted version uses the angle that each face
makes around the edge.

Let:

    alpha1 = angle associated with face 1
    alpha2 = angle associated with face 2

Then:

    n(e) =
        normalize(alpha1*n1 + alpha2*n2)

The resulting vector lies between the normals of the
neighboring faces.

It represents the normal of the surface near the edge.

---
3. VERTEX PSEUDO-NORMAL
---

A vertex can belong to many faces.

For example:

             face
            /
           /
          v------ face
         / \
        /   \
     face   face

Let the incident faces be:

    f1, f2, ..., fk

Each face has a unit normal:

    n1, n2, ..., nk

For each face, calculate the angle of that face at the vertex:

    alpha1, alpha2, ..., alphak

Then construct:

    n(v) =
        normalize(
            alpha1*n1
          + alpha2*n2
          + ...
          + alphak*nk
        )

This is the angle-weighted vertex pseudo-normal.

The important idea is:

    larger angle
        -> larger contribution

    smaller angle
        -> smaller contribution

Therefore the pseudo-normal reflects the geometry
surrounding the vertex more accurately than simply averaging
all face normals equally.


---
WHY ANGLE WEIGHTING?
---

Consider two faces meeting at a vertex.

Face A occupies a very small angular region.

Face B occupies a large angular region.

Giving them equal weights would imply that they contribute
equally to the local surface geometry.

Angle weighting instead gives:

    contribution proportional to
    the amount of surface angle represented by the face.

This makes the vertex pseudo-normal behave more naturally.


---
INSIDE / OUTSIDE SIGN TEST
---

Suppose:

    c = a point on the mesh

    g = a query point near c

    n(c) = pseudo-normal at c

Consider:

    (g - c)^T n(c)

This is simply a dot product:

    (g-c) dot n(c)

The vector:

    g-c

points from the surface point c toward the query point g.

The normal:

    n(c)

points toward the chosen outside direction.

Therefore:

    (g-c)^T n(c) > 0

means that g lies on the side of the surface toward which
the normal points.

If the normal is defined to point OUTWARD:

    positive -> outside
    negative -> inside

So:

    (g-c)^T n(c) < 0

indicates that g is on the inside side of the surface.


---
GEOMETRIC INTERPRETATION
---

Imagine a surface point c:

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

If g-c points opposite to n(c):

    angle > 90 degrees

Therefore:

    (g-c) dot n(c) < 0

and g is classified as being on the inside side.


If g-c points in the same direction as n(c):

    angle < 90 degrees

Therefore:

    (g-c) dot n(c) > 0

and g is classified as being on the outside side.


---
WHY "PSEUDO"-NORMAL?
---

At a face, the normal is a true geometric normal.

At a sharp edge or vertex, however, there may not be one
unique mathematical surface normal.

For example, at a sharp edge:

       face 1
          /
         /
        /____ edge
             \
              \
             face 2

The two faces have different normals.

There is no unique normal exactly at the edge.

The angle-weighted combination creates a useful artificial
normal:

    pseudo-normal

It is constructed from the normals of the neighboring faces
and is used for operations such as:

- inside/outside tests
- signed distance calculations
- mesh queries
- collision detection
- point-to-mesh classification
---

ONE-RING NEIGHBOURHOOD

In a triangular mesh, the one-ring neighbourhood of a
vertex is the set of vertices, edges, and faces directly
connected to that vertex.

The one-ring is important because it describes the local
neighbourhood around a vertex. Many mesh-processing 
operations use only this local information, such as 
computing vertex normals, curvature, smoothing, 
Laplacians, subdivision, and detecting local 
geometric properties.

For a manifold interior vertex, the one-ring faces form
a closed cycle around the vertex. If the vertex has
valence n, it normally has n neighbouring vertices and
n incident triangular faces. (The word interior means 
that the vertex is not on the boundary of the mesh.)

For a boundary vertex, the one-ring is not closed: 
the incident faces form a chain rather than a complete
cycle.

"""