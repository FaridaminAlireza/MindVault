"""
PRINCIPAL CURVATURES, 
PRINCIPAL DIRECTIONS, 
UMBILIC POINTS,
LOCALLY SPHERICAL SURFACES, 
AND EULER'S THEOREM


1 . PRINCIPAL CURVATURES

At a point p on a surface, 
we can choose different tangent directions.

Each tangent direction defines a normal plane containing:
- The surface normal.
- The chosen tangent direction.

The plane intersects the surface in a curve. 
The normal curvature of this curve is called k_n.

If we change the tangent direction, 
the normal curvature can change.

For example, imagine a cylinder.

- Walking around the cylinder follows 
a circular direction, which has nonzero curvature.
- Walking along the cylinder's axis follows 
a straight line, which has zero curvature.

Therefore, the normal curvature depends on
the chosen tangent direction.

Among all possible normal curvatures at a point,
there is a maximum and a minimum.These are 
called the principal curvatures:

k_1 = maximum normal curvature
k_2 = minimum normal curvature

The principal curvatures describe the 
two extreme ways the surface bends at that point.

Example: A cylinder of radius R.
Using the outward normal and the sign convention 
from our previous example: k_1 = 0 k_2 = -1/R
The axial direction has zero curvature, 
while the circular direction has curvature -1/R.

These are the two principal curvatures.

Note: Some textbooks use different sign conventions 
or order the principal curvatures differently. 
Always check the definitions being used.

2. PRINCIPAL DIRECTIONS

The principal directions are the tangent directions 
in which the principal curvatures occur.

- The direction corresponding to k_1 is
 the first principal direction.
- The direction corresponding to k_2 is
 the second principal direction.

For a regular smooth surface, 
the two principal directions can be chosen 
perpendicular to each other.

Example: A cylinder.
- The direction along the cylinder's axis is
 a principal direction because its normal curvature is zero.
- The circular direction is another principal direction 
because its normal curvature is -1/R.
These directions are perpendicular.

An important detail: 
a direction and its opposite 
count as the same geometric direction. 
Moving forward or backward along the same line 
does not produce a different principal direction.

At an umbilic point, where the two principal curvatures 
are equal, every tangent direction is a principal direction.
There is no unique pair of principal directions.

3. UMBILIC POINTS

An umbilic point is a point 
where the two principal curvatures are equal:
k_1 = k_2

This means that the maximum and minimum 
normal curvatures are identical.

Consequently, every tangent direction at
that point has the same normal curvature.

Example: A sphere of radius R.
Every direction along the sphere bends equally.
Using the outward normal and our sign convention:
k_1 = k_2 = -1/R
Therefore, every point on the sphere is an umbilic point.

Example: A cylinder. k_1 = 0 k_2 = -1/R
Since the two principal curvatures differ, 
an ordinary point on the cylinder is not 
an umbilic point. The cylinder bends around 
its circumference  but not along its axis.

Another example: An ellipsoid can have isolated
umbilic points, even though the entire ellipsoid 
is not a sphere.

4. LOCALLY SPHERICAL SURFACES

We need to distinguish two ideas.
An umbilic point is a property of one point.

A locally spherical surface is a stronger property: 
a surface patch that lies on a sphere.
For a smooth, connected surface patch in
ordinary three-dimensional Euclidean space, 
if every point is umbilic, then the patch lies
on a sphere or a plane.

The distinction is:
- One umbilic point does not imply 
that the surface is locally spherical.
- If every point in a connected neighborhood 
is umbilic, the surface patch lies on a sphere 
or a plane.

A plane is the special case in which both 
principal curvatures are zero everywhere.

A plane is not literally a sphere of 
finite radius, although it can be viewed 
as a limiting case of a sphere whose 
radius tends to infinity.

5. EULER'S THEOREM FOR NORMAL CURVATURE

Euler's theorem tells us how to calculate 
the normal curvature in any tangent direction
using the two principal curvatures.

The formula is:
k_n = k_1 cos²(theta) + k_2 sin²(theta)

Where:
k_n = normal curvature in the chosen direction
k_1 = first principal curvature
k_2 = second principal curvature
theta = angle between 
the chosen unit tangent direction 
and the first principal direction.

6. EXAMPLE: EULER'S THEOREM FOR A CYLINDER

Consider a cylinder of radius R = 2.
Using the outward normal and our sign convention:
k_1 = 0
k_2 = -1/2

Suppose the chosen tangent direction 
makes an angle of 30 degrees with the
axial principal direction.

Euler's theorem gives:

k_n = k_1 cos²(30 degrees) + k_2 sin²(30 degrees)

We know:
cos²(30 degrees) = 3/4
sin²(30 degrees) = 1/4

Substitute: k_n = 0(3/4) + (-1/2)(1/4)

Therefore: k_n = -1/8

The magnitude is: |k_n| = 1/8

The curvature lies between the two principal 
curvatures, 0 and -1/2.

The chosen direction determines where between
these extreme values the normal curvature falls.

Notice that we did not need to find the intersection
curve explicitly. We only needed the two principal 
curvatures and the angle of the tangent direction.

---
The Proof of Euler Formula


"""