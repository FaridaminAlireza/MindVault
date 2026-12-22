"""
HALF-EDGE STRUCTURE

Definition:
A half-edge structure represents a polygonal
mesh by explicitly storing its connectivity.

The key idea is:

    1 geometric edge
    =
    2 oppositely directed half-edges

Example:
Two triangles share the edge (v0,v1):

    f0 = (v0,v1,v2)
    f1 = (v1,v0,v3)

The shared edge is represented as:

    h0 = v0 -> v1
    h3 = v1 -> v0

These are twins:

    h0.twin = h3
    h3.twin = h0

For face f0:

    h0 = v0 -> v1
    h1 = v1 -> v2
    h2 = v2 -> v0

Their connectivity is:

    h0.next = h1
    h1.next = h2
    h2.next = h0

Therefore:

    h0 -> h1 -> h2 -> h0

traverses the entire face.

Each half-edge typically stores:

    origin
    twin
    next
    face

Meaning:

    origin:
    starting vertex of the half-edge

    twin:
    opposite half-edge of
    the same geometric edge

    next:
    next half-edge around
    the same face

    face:
    face containing the half-edge

Main advantage:
If h0 is:

    h0 = v0 -> v1

then:

    h0.twin

directly gives the half-edge on
the other side of the edge.

Thus, the neighboring face can be
found without searching all faces.

Also:

    next

allows traversal around a face.

And:

    twin + next

allows traversal around a vertex,
which is useful for finding its
one-ring neighborhood.

Comparison:

    Simple mesh:
        vertices + faces

    Half-edge mesh:
        vertices
        edges
        half-edges
        faces
        explicit connectivity

Therefore, half-edge structures make
mesh traversal and topology operations
such as finding adjacent faces,
one-ring neighborhoods, and modifying
connectivity much easier.

Key intuition:

    Edge:
        v0 -------- v1

    Half-edges:
        v0 --------> v1
        v0 <-------- v1

The two directed half-edges together
represent one undirected geometric edge.

---
BOUNDARIES AND CORNERS IN A HALF-EDGE STRUCTURE

Boundary as an empty face:
In a half-edge structure, a boundary edge
has no real face on its outside.

Instead of treating this as a special case,
we can conceptually represent the boundary
as an "empty face."

For example, consider a mesh with an outer
boundary:

    v0 -------- v1
    |            |
    |    mesh    |
    |            |
    v3 -------- v2

The edges around the outside form a boundary:

    v0 -> v1
    v1 -> v2
    v2 -> v3
    v3 -> v0

There is no actual mesh face outside this
boundary.

We can nevertheless think of the outside
as an empty face:

    empty face:
        (v0,v1,v2,v3)

This empty face has degree 4 because its
boundary contains four half-edges.

Therefore, a boundary can be treated as
an empty face with potentially high degree.

The advantage is that boundary traversal
can use the same half-edge operations as
ordinary face traversal, instead of requiring
a completely separate representation.

---
HALF-EDGE AND CORNERS

A half-edge also identifies a unique corner
of a face.

Consider one triangle:

        v2
        /\
       /  \
      /    \
     v0----v1

The face has three corners:

    corner 0: v0
    corner 1: v1
    corner 2: v2

Its three half-edges are:

    h0 = v0 -> v1
    h1 = v1 -> v2
    h2 = v2 -> v0

Each half-edge therefore corresponds to
one corner of the face:

    h0 -> corner at v0
    h1 -> corner at v1
    h2 -> corner at v2

So we can think of:

    half-edge
        =
    directed edge + unique face corner

---
WHY CORNER ATTRIBUTES ARE USEFUL

Some attributes should belong to a corner,
rather than to the geometric vertex.

For example:

    texture coordinates
    corner normals
    colors
    tangents

A single geometric vertex can have
different values in different faces.

Example:

        f0
       /  \
      /    \
     v0-----v1
      \
       \
        f1

Suppose v0 is shared by f0 and f1.

The texture coordinate of v0 in f0
can be different from its texture
coordinate in f1.

Therefore, we cannot always store
one texture coordinate per geometric
vertex.

Instead, we can store:

    texture coordinate
    per face corner

Since each half-edge identifies one
unique corner, we can attach the
attribute to the half-edge.

For example:

    h0:
        vertex = v0
        texcoord = (u0,v0)

    h2:
        vertex = v0
        texcoord = (u1,v1)

Both half-edges may refer to the same
geometric vertex v0, but they can have
different corner attributes.

---
KEY IDEA

A half-edge structure gives us:

    half-edge
        -> one directed edge
        -> one face
        -> one unique face corner

Therefore:

    geometric vertex
        can have multiple corners

and consequently:

    texture coordinates,
    normals,
    colors, etc.

can be stored independently for each
corner when necessary.

This is especially important at texture
seams or sharp edges, where the same
geometric vertex may need different
attributes for different faces.
"""