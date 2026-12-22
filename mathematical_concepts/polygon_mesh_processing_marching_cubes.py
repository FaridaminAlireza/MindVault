"""
 Marching Cubes

Goal

Marching Cubes is an algorithm for extracting 
a triangle mesh from an implicit surface.

Given a scalar field: f(x,y,z)

and an isovalue: c

(An isovalue is a specific, constant numerical value 
used to identify and connect points of equal magnitude 
within a multi-dimensional data set or scalar field.
In 2D data, connecting these points creates an isoline
or contour line (like elevation lines on a map). In 3D data,
connecting them forms a 3D boundary called an isosurface)

the desired surface is:

f(x,y,z) = c

The scalar field is sampled on a regular 3D grid.
The algorithm examines one grid cube at a time 
and determines how the isosurface passes through
that cube.

---
Step 1: Classify Cube Vertices

Each cube has 8 vertices.

For every vertex, 
compare its scalar value with the isovalue c.

* If f > c, mark the vertex as inside.
* If f < c, mark the vertex as outside.

Each vertex therefore has two possible states.
Since there are 8 vertices:
2⁸ = 256
possible configurations exist.

Each configuration describes a different way 
the surface can pass through the cube.

---
Step 2: Detect Edge Intersections

A cube contains 12 edges.

The surface intersects an edge only if the two edge
endpoints lie on opposite sides of the isovalue.

For an edge with endpoints:

p₁ , p₂

and scalar values:

f₁ , f₂

an intersection exists if:

(f₁ − c)(f₂ − c) < 0

This means one endpoint is inside and the other is outside.
---
Step 3: Compute the Intersection Point

Assume the scalar field varies linearly along the edge.

A point on the edge is:

p(t) = (1 − t)p₁ + tp₂

where:

0 ≤ t ≤ 1

The scalar value along the edge is approximated by:
f(t) = (1 − t)f₁ + tf₂

The isosurface occurs where: f(t) = c

Substituting:

(1 − t)f₁ + tf₂ = c

Solving for t:

t = (c − f₁)/(f₂ − f₁)

The intersection point becomes:

p = p₁ + ((c − f₁)/(f₂ − f₁))(p₂ − p₁)

This is the interpolation formula 
used by Marching Cubes.

* Important note: we make the assumption 
that the scalar field varies linearly 
along that same edge. Therefore, we can 
use the same t range for
p(t) = (1 − t)p₁ + tp₂ and 
f(t) = (1-t)f1 + tf2.
---
Proof of the Interpolation Formula

Define:

g(t) = (1 − t)f₁ + tf₂

Since g(t) is linear and continuous:

g(0) = f₁
g(1) = f₂
If f₁ and f₂ are on opposite sides of c, then:
(g(0) − c)(g(1) − c) < 0
By continuity, a solution exists in [0,1].

Because g(t) is linear, only one solution exists.

Solving:

g(t) = c

gives:
t = (c − f₁)/(f₂ − f₁)

Therefore each crossed edge contains exactly 
one isosurface point.

---
Step 4: Encode the Cube Configuration

Each vertex contributes one bit:

* 1 = inside
* 0 = outside

The eight bits form a binary number.

Example:

11110000

This binary pattern is converted into
an integer index between: 0 and 255

The index uniquely identifies the cube configuration.

---
Step 5: Lookup Table

A precomputed lookup table stores the triangle pattern 
associated with each cube configuration.

The table specifies:

* which edges are intersected,
* which intersection points should be connected,
* how many triangles must be generated.

Instead of computing topology from scratch,
the algorithm simply reads the corresponding entry.

This is the reason Marching Cubes is efficient.

---
Example

Suppose the four bottom cube vertices satisfy:
f < c

and the four top cube vertices satisfy:
f > c

The isosurface must separate the top half 
from the bottom half.

The four vertical edges connect 
vertices with opposite signs.

Therefore the surface intersects all four vertical edges.

Linear interpolation computes four intersection points.

The lookup table connects these points into two triangles.

Together these triangles form a square-like patch through
the center of the cube.

---
Why It Is Called "Marching Cubes"

The algorithm processes cubes one 
after another across the grid.

For each cube it:

1. Classifies vertices.
2. Detects crossed edges.
3. Interpolates intersection points.
4. Generates triangles.

The algorithm effectively "marches" through 
all cubes in the volume.

---
Marching Cubes: 
traditionally uses a uniform cubic grid.
Marching Tetrahedra / more general isosurface extraction: 
can naturally work with more general cell geometries.
Nonuniform Marching Cubes variants: 
also exist and adapt the algorithm to nonuniform grids.
---
Final Result

After every cube has been processed:

* all generated triangles are collected,
* neighboring cubes share edge intersections,
* the triangles form a connected mesh approximating
the isosurface.

The resulting mesh is a piecewise-linear approximation of:
f(x,y,z) = c

and is widely used in medical imaging, volume visualization,
signed-distance fields, geometry processing, 
and scientific computing.
"""

"""
Marching Cubes lookup table

Marching Cubes processes one cube at a time.
A cube has 8 vertices, and each vertex has a scalar value f.
We choose an isovalue, called the isolevel. At every vertex,
we compare f with the isolevel. If f is above the isolevel,
we can call the vertex inside; if f is below it, we call it
outside. Therefore each of the 8 vertices has two possible 
states. This gives 2^8 = 256 possible inside/outside 
configurations. These 256 configurations are the 256 entries 
of the Marching Cubes lookup table.

The 8 inside/outside states are encoded as an 8-bit binary
number. For example, if only vertex 0 is inside,
the configuration can be represented as 00000001. 
If vertices 0 and 1 are inside, it is 00000011. 
If all vertices are outside, it is 00000000. 
If all vertices are inside, it is 11111111. 
The decimal value of this binary number 
is called the cube index. Thus 00000001 corresponds 
to case 1, 00000011 to case 3, and 11111111 to case 255.

The cube has 12 edges. An edge is intersected by 
the isosurface exactly when its two endpoint vertices
have different states. In other words, if one endpoint 
is inside and the other is outside, the surface must 
cross that edge. The lookup table tells us which edges 
are crossed and, more importantly, how the resulting 
intersection points should be connected into triangles.

The table does not usually store the actual coordinates 
of the intersection points. Instead, it stores edge numbers.
Suppose an entry says that edges 0, 3, and 8 are used. 
We calculate one intersection point on each of these three
edges. These three points form one triangle. 
If an entry contains six edge numbers, such as 
0, 3, 8, 1, 2, 10, these are interpreted as two triangles: 
(0,3,8) and (1,2,10). Therefore the lookup table determines 
the topology, while interpolation determines the exact 
geometry.

For an intersected edge connecting points P0 and P1 
with scalar values f0 and f1, the intersection parameter 
is t = (isolevel - f0)/(f1 - f0). The actual intersection 
point is P = P0 + t(P1 - P0). The same t is valid for 
the whole edge because P(t) is the parametric description 
of that edge. The lookup table therefore tells us which 
edges need interpolation, and interpolation tells us 
where the surface crosses them.

The simplest case is case 0: 00000000. 
Every vertex is outside, so no edge has 
endpoints with different states. 
There are no intersection points and 
therefore no triangles. Case 255: 11111111 is
the complementary configuration. Every vertex
is inside, so again there are no crossings 
and no triangles.

Case 1 is a useful basic example. With a common 
vertex numbering, 00000001 means that only vertex 
0 is inside. Vertex 0 has three incident edges. 
Because the other endpoints are outside, all three 
of these edges are crossed by the isosurface. 
We therefore obtain three intersection points, 
and these three points form one triangle. 
Case 2, 00000010, has only vertex 1 inside. 
It also produces one triangle and is essentially 
the same geometric type as case 1 after rotating the cube.

Case 3, 00000011, has two adjacent inside vertices. 
The surface can cross four edges around this region.
We therefore obtain four intersection points. 
These form a quadrilateral-like patch, 
which is represented using two triangles. 
For example, four points p0, p1, p2, p3 can be 
triangulated as (p0,p1,p2) and (p0,p2,p3).

Cases with two opposite inside vertices are 
more interesting because the inside vertices 
do not share an edge. The surface can still 
intersect four edges, but the connectivity of 
those intersection points has to be specified by
the lookup table. This is one reason we cannot
simply calculate all intersection points and
connect whichever points appear closest to each other.
The lookup table contains the intended topology.

Four-inside-vertex configurations are also important.
There are several ways to choose four inside vertices.
They can form connected regions, separated regions,
or checkerboard-like arrangements. Some of these 
configurations lead to topological ambiguities. In 
particular, when opposite corners of a face have different
states, there can be more than one plausible way to connect
the intersection points. Standard Marching Cubes therefore
has special ambiguous cases, and improved variants such as
the asymptotic decider can be used to resolve some of these
ambiguities.

Although there are 256 table entries, they are not 256 
fundamentally different shapes. Many configurations are
equivalent through cube rotations and reflections.
For example, a configuration with one inside vertex 
can be rotated so that any of the other seven vertices 
becomes the inside vertex. All of these are fundamentally 
the same type of configuration: one inside vertex producing 
one triangular patch. Similarly, many configurations with two 
adjacent vertices, two opposite vertices, or other arrangements 
can be transformed into each other through cube symmetries.

There is another important simplification: 
complementary configurations. 
If we exchange inside and outside everywhere,
a configuration such as 00000001 becomes 11111110.
These two configurations describe complementary sides
of the same local surface structure. The 256 cases can
therefore be grouped into 128 complementary pairs. 
Case 0 and case 255 form one such pair, although both
happen to produce no triangles.

So there are three different ideas that should
not be confused: 256 indexed configurations,
fewer fundamental configurations after considering
cube symmetry, and complementary pairs obtained
by swapping inside and outside. The lookup table
normally keeps all 256 indexed cases because this
makes implementation simple: calculate the cube index,
directly access the corresponding table entry,
interpolate the required edges, and create the listed
triangles.

The table therefore acts as a precomputed
geometric-topological rule. For each of 
the 256 possible binary configurations,
it answers: which cube edges are intersected, 
and how should those intersection points 
be grouped into triangles? The scalar values
are not themselves stored in the table. 
They are used during interpolation after 
the appropriate edges have been identified.

A useful way to remember the whole process is:
first classify the 8 cube vertices as inside
or outside; second convert those 8 binary states
into a cube index from 0 to 255; third use that index
to access the lookup table; fourth obtain the intersected
edge numbers; fifth linearly interpolate along those edges
to obtain the actual surface points; sixth connect those 
points according to the table to create the triangles.

The number of triangles varies by configuration. Case 0
and case 255 produce zero triangles. A single inside vertex
produces one triangle. Two adjacent inside vertices commonly
produce two triangles. More complicated configurations can
produce several triangles. In the standard Marching Cubes
construction, a single cube can produce at most 5 triangles.
Thus the lookup table is essentially a compact description
of all possible local surface patches that can occur inside
one cube.

"""