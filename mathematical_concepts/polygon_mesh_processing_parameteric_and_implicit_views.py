"""
PARAMETRIC VS IMPLICIT SURFACES

1. PARAMETRIC SURFACE

A parametric surface represents a surface
by directly generating its points.

General form:

p(u,v) = (x(u,v), y(u,v), z(u,v))

where u and v are parameters.

Example: sphere

x = R sin(u) cos(v)
y = R sin(u) sin(v)
z = R cos(u)

with:

0 <= u <= pi
0 <= v < 2pi

Every pair (u,v) produces one point
on the sphere.

Another example: plane

p(u,v) = p0 + u*a + v*b

where p0 is a point and
a,b are two direction vectors.

The parameters describe how we move
across the surface.

2. IMPLICIT SURFACE

An implicit surface is defined by
an equation that its points satisfy.

General form:

F(x,y,z) = 0

Example: sphere

x^2 + y^2 + z^2 - R^2 = 0

A point belongs to the surface
if the equation evaluates to zero.

For R = 1:

(0,0,1)

gives:

0^2 + 0^2 + 1^2 - 1 = 0

so the point lies on the surface.

An implicit function can also
describe inside and outside:

F(x,y,z) < 0    inside
F(x,y,z) = 0    surface
F(x,y,z) > 0    outside

This is useful for distance fields
and isosurfaces.

3. MAIN DIFFERENCE

Parametric:

(u,v) -> (x,y,z)

We start with parameters
and generate surface points.

Implicit:

(x,y,z) -> F(x,y,z)

We start with a spatial point
and determine its function value.

4. PARAMETRIC STRENGTHS

A major advantage is direct control.

p(u,v) immediately gives
a surface point.

We can sample:

u0, u1, u2, ...
v0, v1, v2, ...

and connect neighboring samples
to create triangles.

This is convenient for:

planes
spheres
cylinders
tori
surface patches

Normals can also be obtained directly.

For p(u,v):

p_u = partial p / partial u
p_v = partial p / partial v

Then:

n = p_u x p_v

gives a surface-normal direction,
assuming the derivatives are independent.

5. PARAMETRIC WEAKNESSES

A single parameterization may not
describe complicated topology easily.

For example, a sphere cannot be covered
smoothly by one ordinary rectangular
parameter domain without singularities.

Complex surfaces may require:

multiple patches
complicated parameter domains
stitching between patches

Parameterization can also introduce
distortion.

A uniform change in u or v does not
necessarily correspond to the same
physical distance everywhere.

Therefore, a uniform parameter grid
does not necessarily produce a uniform
mesh on the actual surface.

6. IMPLICIT STRENGTHS

Implicit surfaces handle complicated
shapes and topology naturally.

For example:

F(x,y,z) = 0

can represent surfaces containing:

holes
disconnected components
merging regions
splitting regions

without explicitly creating separate
surface patches.

They are therefore useful for:

isosurfaces
volumetric modeling
level-set methods
distance fields

They also naturally provide
inside/outside information.

The gradient is important:

grad F = (Fx,Fy,Fz)

At a regular surface point,
grad F is perpendicular to the surface.

Therefore:

n = grad F / |grad F|

gives the unit normal.

7. IMPLICIT WEAKNESSES

An implicit equation does not directly
give us a surface point.

Given:

F(x,y,z) = 0

we need to find points satisfying
the equation.

For complicated functions this can
require numerical methods.

For example, to visualize an implicit
surface on a grid, we can evaluate F
at grid points and extract the
zero-level surface.

This is where methods such as
Marching Cubes are useful.

Another weakness is that parameter
coordinates are not automatically
available.

For example:

F(x,y,z) = x^2 + y^2 + z^2 - R^2

tells us whether a point is on
the sphere, but F itself does not
provide a natural 2D coordinate pair
(u,v) for that point.

8. SIMPLE COMPARISON

PARAMETRIC

(u,v) -> (x,y,z)

Main idea:

"Generate the surface."

Strengths:
- Direct point generation
- Natural mesh sampling
- Convenient surface patches
- Natural parameter-based operations

Weaknesses:
- Parameterization can be difficult
- Parameter distortion can occur
- Complex topology may need patches
- Singularities can appear

IMPLICIT

(x,y,z) -> F(x,y,z)

Main idea:

"Identify the surface."

Strengths:
- Handles complex topology
- Natural inside/outside information
- Convenient for volumetric data
- Natural for level sets
- Gradient gives surface normals

Weaknesses:
- Surface extraction may be required
- Sampling can be computationally expensive
- No natural 2D parameterization
- Direct mesh generation is less immediate

9. CONNECTION TO MESH PROCESSING

For a parametric surface:

p(u,v)

we sample the 2D parameter domain
and directly obtain surface points.

Then we connect neighboring points
to construct a mesh.

For an implicit surface:

F(x,y,z) = c

we sample a 3D spatial domain
and extract the level set.

For example:

F(x,y,z) = x^2 + y^2 + z^2

The sphere of radius R is:

F(x,y,z) = R^2

Marching Cubes can examine the sampled
values and construct triangles
approximating this implicit surface.

Therefore:

PARAMETRIC:

parameter domain
      |
      v
surface points
      |
      v
mesh

IMPLICIT:

3D spatial domain
      |
      v
function values
      |
      v
level-set extraction
      |
      v
mesh

The key conceptual difference is:

Parametric:
"How do I generate the surface?"

Implicit:
"Does this point belong to
the surface?"

Neither representation is universally
better. Their strengths are useful for
different types of geometry and algorithms.

---
A triangular mesh is an explicit surface representation,
classified as explicit polygonal representation.

The distinction is:
Explicit representation: 
directly stores the surface geometry.
Implicit representation: 
stores a function that defines the surface.
Parametric representation: 
defines the surface using parameters.

For a triangular mesh, 
the surface is explicitly described by:
vertices + edges + triangles


"""