"""
JACOBIAN MATRICES AND CONFORMAL MAPS

1. THE MAP

A map F takes an input point
(x, y) and produces an output point
(u, v).

We write:

F(x, y) = (u(x, y), v(x, y))

The output coordinates may depend on
both input coordinates.

Example:

u = 2x
v = 2y

This doubles both coordinates.
Every point moves twice as far
from the origin.
The map uniformly scales the plane by two.

2. THE JACOBIAN MATRIX

The Jacobian contains first partial derivatives.

J = [ u_x   u_y ]
    [ v_x   v_y ]

Here, u_x means partial derivative of u
with respect to x.
The other entries have similar meanings.

u_x: how u changes when x changes,
     holding y fixed.

u_y: how u changes when y changes,
     holding x fixed.

v_x: how v changes when x changes,
     holding y fixed.

v_y: how v changes when y changes,
     holding x fixed.

The entries measure local output sensitivity.

For u = 2x and v = 2y:

J = [ 2   0 ]
    [ 0   2 ]

The diagonal entries show doubling.
The zero entries show no cross-dependence.

3. WHY THE JACOBIAN MULTIPLIES DISPLACEMENTS

Start at point P = (x, y).
Take a small displacement h.

h = (dx, dy)

The new point is P + h.
Both coordinates may change slightly.

For small displacements:

change in u is approximately u_x dx + u_y dy

change in v is approximately v_x dx + v_y dy

Together:

[ change in u ]       [ u_x   u_y ] [ dx ]
[ change in v ]  ~=   [ v_x   v_y ] [ dy ]

In short:

F(P + h) - F(P) is approximately J h.

This is the local linear approximation.
Even nonlinear maps behave approximately linearly
near a point, for sufficiently small displacements.

4. THE JACOBIAN COLUMNS

Write the columns as:

c1 = (u_x, v_x)
c2 = (u_y, v_y)

The first column describes the local
image of the horizontal basis direction.

The second column describes the local
image of the vertical basis direction.

The standard basis vectors are:

e1 = (1, 0)
e2 = (0, 1)

Multiplying by the Jacobian gives:

J e1 = c1
J e2 = c2

Thus, the Jacobian columns show
where the two basis directions go.

5. CONFORMAL MAPS

A conformal map preserves angles locally.
An orientation-preserving conformal map also
preserves orientation rather than reflecting it.

Locally, it acts like uniform scaling
combined with rotation.

For a two-dimensional conformal map,
the Jacobian columns must have equal lengths
and must be perpendicular.

Equal lengths mean both basis directions
are stretched by the same amount.

Perpendicular columns mean their right angle
remains a right angle after mapping.

The conditions are:

length(c1) = length(c2)

c1 dot c2 = 0

In partial derivatives:

u_x squared + v_x squared
equals u_y squared + v_y squared

And:

u_x times u_y + v_x times v_y = 0

6. WHY THE COLUMNS ARE ENOUGH

Any displacement can be written
as a combination of the basis vectors.

h = dx e1 + dy e2

Because matrix multiplication is linear:

J h = dx J e1 + dy J e2

Therefore, knowing both columns tells us
how every displacement direction transforms.

We do not need to test
infinitely many directions individually.

This describes local behavior, not necessarily
the map's behavior everywhere.

7. THE GENERAL CONFORMAL JACOBIAN

Start with the general Jacobian:

J = [ u_x   u_y ]
    [ v_x   v_y ]

For an orientation-preserving conformal map,
the matrix must have this form:

J = [ a   -b ]
    [ b    a ]

This is the general local form,
not merely one example.

The values a and b
can vary from point to point.

They combine local scaling and rotation.

The local scale factor is:

square root of (a squared + b squared)

The rotation angle is determined
by the relative values of a and b.

Example one: a = 0, b = 1.

J = [ 0  -1 ]
    [ 1   0 ]

This rotates directions 90 degrees counterclockwise.
It does not change lengths.

Example two: a = 2, b = 0.

J = [ 2  0 ]
    [ 0  2 ]

This uniformly scales lengths by two.
It does not rotate directions.

Example three: a = 1, b = 1.

J = [ 1  -1 ]
    [ 1   1 ]

This combines a 45-degree counterclockwise rotation
with uniform scaling by square root of two.

8. ORIENTATION AND THE DETERMINANT

For a two-by-two matrix:

J = [ a  b ]
    [ c  d ]

the determinant is:

det(J) = ad - bc

The absolute determinant gives the area
of the parallelogram formed by the columns.

The determinant sign indicates orientation.

Positive determinant:
the columns preserve the standard orientation.

Negative determinant:
the columns reverse the standard orientation.

Zero determinant:
the columns are dependent, and area collapses.

9. WHY THE DETERMINANT POINTS OUT OF THE PAGE

Let the columns be:

c1 = (a, c)
c2 = (b, d)

Treat them as three-dimensional vectors
with z-coordinate zero.

Their cross product is:

c1 cross c2 = (0, 0, ad - bc)

Therefore:

positive determinant points toward positive z,
which is out of the page.

Negative determinant points toward negative z,
which is into the page.

Zero determinant gives no nonzero cross product.

The shape does not move out of the page.
The perpendicular direction represents its orientation.

This interpretation uses the right-hand rule.

10. REFLECTION ACROSS THE HORIZONTAL AXIS

Consider this map:

u = x
v = -y

Its Jacobian is:

J = [ 1   0 ]
    [ 0  -1 ]

Its determinant is negative one.

The horizontal direction stays unchanged.
The vertical direction reverses.

A point above the horizontal axis
moves below it, and vice versa.

A counterclockwise traversal becomes clockwise.
Thus, the map reverses orientation.

The shape remains in the same plane.
It has been reflected within that plane.

11. ROTATION DOES NOT REVERSE ORIENTATION

A 90-degree counterclockwise rotation has:

J = [ 0  -1 ]
    [ 1   0 ]

Its determinant is positive one.

The directions rotate, but orientation remains.
This differs from reflection across an axis.

12. ORIENTATION-REVERSING CONFORMAL MAPS

An orientation-reversing conformal Jacobian can be:

J = [ a   b ]
    [ b  -a ]

Its determinant is:

negative (a squared + b squared)

For a nonsingular map, this is negative.
Angles remain preserved, but orientation reverses.

13. WHY THE DETERMINANT MUST BE POSITIVE

For an orientation-preserving conformal map:

J = [ a  -b ]
    [ b   a ]

Its determinant is:

a squared + b squared

This is positive whenever a and b
are not both zero.

If both are zero, the map
collapses all local directions to zero.
That point is singular, not conformal
in the nonsingular sense.

14. CHECKING THE MAP, NOT A PARTICULAR SHAPE

We test the Jacobian's action on basis directions.
This characterizes the local map itself.

We do not need a particular shape
to test the local angle-preserving property.

However, for a nonlinear map,
the Jacobian may vary across the plane.

Checking one point only establishes
the behavior at that point.

To establish conformality throughout a region,
the conditions must hold at every point,
with differentiability and nonsingularity.

For a linear map, the Jacobian is constant.
Checking it once then describes the map everywhere.

15. FINAL SUMMARY

The Jacobian describes local changes in coordinates.

Its columns show images of the basis directions.

For orientation-preserving conformality:
the columns have equal lengths,
and their dot product is zero.

Equivalently, the Jacobian has form:

J = [ a  -b ]
    [ b   a ]

Its determinant is positive when nonsingular.

The map locally combines rotation and uniform scaling.

A negative determinant indicates orientation reversal,
as in reflection across the horizontal axis.

The determinant's sign is not physical movement
toward or away from the page.
It encodes the orientation of the transformation.
"""