"""
FIRST FUNDAMENTAL FORM OF A SURFACE: CONCEPTS AND PROOF

1. The first fundamental form describes
distances,
lengths, and 
angles on a surface.

Imagine that you have a curved surface,
such as a sphere. You want to measure how far 
you move when you travel along the surface.

The first fundamental form allows you to 
calculate the length of a small movement 
along the surface, even though the surface
is curved.

It also tells us the angle between 
two directions that lie in the tangent plane.

The important point is that we can calculate 
these quantities using the local geometry 
of the surface, without needing to know how 
the surface bends in the surrounding 
three-dimensional space.

To understand why, 
we first need to understand the 
    parameterization of a surface, 
    tangent vectors, 
    the tangent plane, 
    and the normal vector.


2. PARAMETERIZATION OF A SURFACE

A surface can be described using two parameters, u and v.

We write: x(u,v) = (x(u,v), y(u,v), z(u,v))
Here, x is a vector-valued function. 
It maps each pair of parameters (u,v) to 
a point in three-dimensional space.

For example, changing u while keeping v fixed 
moves us along one family of curves on the surface.

Changing v while keeping u fixed moves us 
along another family of curves.

The parameterization gives us a way 
to describe positions and
movements on the surface.


3. WHAT ARE x_u AND x_v?

We define the partial derivatives:

x_u = ∂x/∂u

x_v = ∂x/∂v

These are vectors in three-dimensional space.

Their meanings are:
x_u describes the instantaneous change in the 
position vector x when u changes and v stays fixed.

x_v describes the instantaneous change in the 
position vector x when v changes and u stays fixed.

More precisely, for a small change du, while keeping v fixed:
dx ≈ x_u du

Similarly, for a small change dv, while keeping u fixed:
dx ≈ x_v dv

Notice that x_u and x_v are not necessarily 
the directions of steepest increase. 
They are the directions in which the position 
changes when we vary the corresponding parameter.

For example, suppose:

x(u,v) = (u, v, u² + v²)

Then:

x_u = (1, 0, 2u)

x_v = (0, 1, 2v)

At the point corresponding to
u = 1 and v = 1:

x_u = (1, 0, 2)

x_v = (0, 1, 2)

These vectors describe two particular directions 
along the surface at that point.

They are generally different at different points 
because the surface's local geometry changes.


4. WHY ARE x_u AND x_v TANGENT VECTORS?

To understand this, consider the curve obtained
by keeping v constant and changing u.

We can write this curve as: c(u) = x(u, v₀)
The derivative of this curve is: c'(u) = x_u(u, v₀)
The derivative of a curve gives its instantaneous tangent vector.
Therefore, x_u is tangent to the surface.

Similarly, if we keep u constant and vary v: c(v) = x(u₀, v)
Then: c'(v) = x_v(u₀, v)
Therefore, x_v is also tangent to the surface.

This explains why both vectors lie in the tangent plane.
For a regular surface, x_u and x_v must be linearly independent.
In other words, neither vector can be a scalar multiple 
of the other.
If they were parallel, they would not provide two 
independent directions for describing the local surface.

Mathematically: x_u × x_v ≠ 0
Here, × denotes the cross product.

5. WHAT IS THE TANGENT DIRECTION VECTOR?

A tangent direction vector is any vector 
that describes a possible instantaneous 
direction of movement along the surface 
at a particular point.

Since x_u and x_v are two independent 
tangent directions, we can combine them 
to obtain any tangent direction.

Let the changes in the parameters be du and dv.

The corresponding infinitesimal displacement is:

dx = x_u du + x_v dv
(Example:
x(u,v) = (u, v, u² + v²)
Then:
x_u = (1, 0, 2u)
x_v = (0, 1, 2v)
Therefore:
dx = (1, 0, 2u) du + (0, 1, 2v) dv
Expanding:
dx = (du, dv, 2u du + 2v dv)
Notice that dx itself is a 3D vector 
describing the infinitesimal movement, 
whereas du and dv are changes in the 
two surface parameters.)

We can also write: t = a x_u + b x_v
where a and b are arbitrary real numbers.
This vector t lies in the tangent plane 
because it is a linear combination of 
two vectors in that plane.

If we choose a = du and b = dv, 
then t represents the corresponding
first-order displacement.
For example: t = 2x_u + 3x_v
describes a tangent direction that combines 
movement in both parameter directions.

The coefficients determine how much 
each parameter direction contributes.

Important distinction:
x_u and x_v are particular tangent vectors 
determined by the parameterization.

t is a general tangent vector formed by combining them.
Also, a tangent vector does not have to be a unit vector. 
Its magnitude represents its length in the ambient 
three-dimensional space.

In other words, at a fixed point (u_0,v_0), 
changing u and v in different combinations gives
us all possible tangent directions, and these directions
form the tangent plane.

6. WHAT IS THE TANGENT PLANE?

At a regular point on a smooth surface,
the tangent plane is the plane that contains 
all tangent directions at that point.

It is the best linear approximation 
to the surface near that point.

(The tangent plane provides a locally accurate,
flat approximation to the curved surface. The error 
becomes very small for sufficiently small parameter 
changes, but it is generally not exactly zero.)

The two independent tangent vectors 
x_u and x_v span this plane.

Therefore, the tangent plane 
consists of all points of the form:

p + a x_u + b x_v
where: p = x(u₀,v₀)

and a and b are arbitrary real numbers.

Notice the difference between a tangent vector and 
a point on the tangent plane.

A tangent vector starts at the origin when 
represented as a free vector. To describe 
the tangent plane as a set of points,
we place these vectors at the surface point p.

The tangent plane is useful because it allows us
to approximate small movements on a curved surface
using ordinary vector geometry.

Although the surface may curve away from the plane,
the difference between the surface and its tangent-plane 
approximation becomes small compared with the size of 
the movement as we approach the point.

7. WHAT IS THE NORMAL VECTOR?

A normal vector is perpendicular to a plane.
Since x_u and x_v span the tangent plane, we can 
calculate a normal vector using their cross product:

n = x_u × x_v
The cross product produces a vector perpendicular 
to both x_u and x_v.

Therefore:

n · x_u = 0

n · x_v = 0

Here, · denotes the dot product.

Because x_u and x_v span the tangent plane, 
a vector perpendicular to both is perpendicular 
to every vector in the tangent plane.

Consequently, n is perpendicular to the tangent plane.

A unit normal vector is obtained by dividing by
the vector's length:

N = (x_u × x_v) / |x_u × x_v|

The unit normal has length 1.

Why do we use a unit normal?
It gives us a normal direction without introducing 
an arbitrary magnitude. This is especially useful 
when calculating curvature and other geometric quantities.

There are two possible unit normal directions: N and -N.
Both are perpendicular to the tangent plane. 
The choice depends on the orientation of the surface.

8. WHAT IS THE PLANE CREATED BY A TANGENT DIRECTION AND
THE NORMAL VECTOR?

Let t be a nonzero tangent vector at a surface point p.
Let N be the unit normal vector at p.
Because t lies in the tangent plane and N is perpendicular 
to the tangent plane:

t · N = 0

Therefore, t and N are perpendicular.

These two vectors span a plane passing through p.

We call this the normal plane associated with 
the tangent direction t.

Its points can be written as:

q = p + a t + b N

where a and b are arbitrary real numbers.

This plane contains:

1. The tangent direction t.
2. The normal direction N.
3. The surface point p.

The normal plane is important because it allows us 
to study the curvature of the surface in a particular 
tangent direction.

Imagine intersecting the surface with this plane.
The intersection generally creates a curve on 
the surface passing through p, 
provided the intersection is locally a regular curve.

The curvature of this intersection curve at p, 
measured with respect to the surface normal,
is called the normal curvature in the direction t.

This is the central idea behind directional normal curvature.

We choose a tangent direction, 
construct its normal plane, 
intersect the plane with the surface,
and examine how the resulting curve bends.

For a sphere, the normal curvature has 
the same magnitude in every tangent direction.

For a general surface, 
the normal curvature can differ depending 
on the chosen tangent direction.

Important distinction:
The tangent plane contains all tangent directions.
A normal plane contains one selected tangent direction 
and the surface normal.

The normal plane is therefore useful for examining 
how the surface bends in a particular direction. 
It is not the same as the tangent plane.


9. WHAT DOES THE FIRST FUNDAMENTAL FORM MEASURE?

Now we can introduce the first fundamental form.

Consider a small movement on the surface:

dx = x_u du + x_v dv

This vector approximates the displacement caused 
by changing the surface parameters by du and dv.

The squared length of this displacement is:
ds² = dx · dx

Since the dot product of a vector with itself equals 
its squared magnitude: ds² = |dx|²

Substituting the expression for dx gives:

ds² = (x_u du + x_v dv) · (x_u du + x_v dv)

Expanding the dot product:

ds² = (x_u · x_u) du²
    + (x_u · x_v) du dv
    + (x_v · x_u) dv du
    + (x_v · x_v) dv²

The dot product is symmetric:

x_u · x_v = x_v · x_u

Also:

du dv = dv du

Therefore, the two mixed terms are equal.

Combining them gives:

ds² = (x_u · x_u) du²
    + 2(x_u · x_v) du dv
    + (x_v · x_v) dv²

We define three coefficients:

E = x_u · x_u = |x_u|²

F = x_u · x_v

G = x_v · x_v = |x_v|²

Therefore:

ds² = E du² + 2F du dv + G dv²

This expression is the first fundamental form of the surface.


10. PROOF OF THE FIRST FUNDAMENTAL FORM, STEP BY STEP

We can now state the proof in a compact form.

Assume the surface is parameterized 
by a differentiable function: x = x(u,v)

Step 1: Write the displacement.
A small change in the parameters produces the differential:
dx = x_u du + x_v dv

This follows from the total differential of 
the vector-valued function x(u,v).

Step 2: Define the squared length.
The squared length of the displacement vector is:
ds² = dx · dx

Step 3: Substitute the differential.
ds² = (x_u du + x_v dv) · (x_u du + x_v dv)

Step 4: Apply distributivity of the dot product.
ds² = (x_u · x_u) du²
    + (x_u · x_v) du dv
    + (x_v · x_u) dv du
    + (x_v · x_v) dv²

Step 5: Combine the mixed terms.
Because the dot product is symmetric:
x_u · x_v = x_v · x_u

Therefore:
ds² = |x_u|² du²
    + 2(x_u · x_v) du dv
    + |x_v|² dv²

Step 6: Introduce the coefficients.

Let:
E = |x_u|²
F = x_u · x_v
G = |x_v|²

Then: ds² = E du² + 2F du dv + G dv²
This proves the formula for the first fundamental form.

More precisely, the first fundamental form is the quadratic
form that assigns a squared length to every tangent vector.

For a finite movement along the surface, 
ds represents an infinitesimal length. 

The total length of a curve is obtained 
by integrating ds along that curve.

(
1. ds is the infinitesimal length of a tiny 
piece of the curve.
2. To get the total length, we add all these tiny lengths.
3. The Riemann sum approximates this total: L ≈ Σ ds.
4. As the pieces become infinitely small, 
the sum becomes an integral: L = ∫ ds)

11. WHAT DO E, F, AND G MEAN GEOMETRICALLY?

E = x_u · x_u = |x_u|²

E measures the squared length of the tangent vector 
associated with changing u at unit parameter rate.
If E is large, a given small change in u produces 
a relatively large displacement, with v fixed.

G = x_v · x_v = |x_v|²

G measures the squared length of the tangent vector
associated with changing v at unit parameter rate.
If G is large, a given small change in v produces 
a relatively large displacement, with u fixed.

F = x_u · x_v

F measures the relationship between the two parameter 
directions through their dot product.

Using the dot-product formula:
x_u · x_v = |x_u| |x_v| cos(theta)

where theta is the angle between x_u and x_v.

Therefore:
F = |x_u| |x_v| cos(theta)

If F = 0, the two parameter directions are perpendicular.

If F is positive, the angle between them is acute.

If F is negative, the angle between them is obtuse.

Notice that F = 0 means the parameter directions are 
perpendicular. It does not mean that the surface is flat.


12. THE MATRIX FORM OF THE FIRST FUNDAMENTAL FORM

We can express the first fundamental form using a matrix:

I = [E  F]
    [F  G]

Let the parameter-change vector be:

w = [du]
    [dv]

Then:

ds² = wᵀ I w

Expanding the matrix multiplication gives:

ds² = E du² + 2F du dv + G dv²

The matrix I represents the metric of the surface 
in the chosen parameter coordinates.

The metric tells us how parameter changes 
correspond to actual lengths and angles on the surface.

This is important because the coordinates u and v 
do not necessarily measure physical distances directly.
For example, a change of 0.1 in u may correspond to 
a different physical distance at different points 
on the surface.
The coefficients E, F, and G account for this.

13. HOW DOES THE FIRST FUNDAMENTAL FORM CALCULATE ANGLES?

Suppose we have two tangent vectors:
t₁ = a₁ x_u + b₁ x_v
t₂ = a₂ x_u + b₂ x_v

(The purpose of introducing t₁ and t₂ is
therefore to make the first fundamental form
applicable to arbitrary tangent directions, 
rather than only to the two parameter directions.)

Their dot product is:

t₁ · t₂
= E a₁a₂
+ F(a₁b₂ + b₁a₂)
+ G b₁b₂

The angle phi between them satisfies:

cos(phi) = (t₁ · t₂) / (|t₁| |t₂|)

The first fundamental form provides 
all the dot products needed to calculate this angle.

Thus, the first fundamental form determines 
both lengths and angles on the surface.

It also allows us to calculate areas.

The area element is:

dA = |x_u × x_v| du dv

(The reason is that the cross product gives
the area of a parallelogram, and (du, dv) scales that 
area to the tiny piece of the surface we want to measure.)

Using the cross-product identity:

|x_u × x_v|² = |x_u|² |x_v|² - (x_u · x_v)²

We obtain:

dA = sqrt(EG - F²) du dv

Therefore, the first fundamental form also determines 
the local surface-area element.

(1. The cross product gives area
For two vectors a and b, the area of the parallelogram
they form is: Area = |a × b|

2. The parallelogram from small changes
For a surface x(u,v), small parameter changes 
du and dv produce two displacement vectors:

dx₁ = x_u du
dx₂ = x_v dv
These form a small parallelogram in the tangent plane, 
approximating a tiny patch of the surface.

3. Apply the cross product
The area of this parallelogram is approximately:
dA = |dx₁ × dx₂| Substitute the displacement vectors:
dA = |(x_u du) × (x_v dv)|

4. Result
Taking the scalar factors outside the cross product gives:
dA = |x_u × x_v| du dv
This is the infinitesimal surface-area element.

5. Riemann sums and integration
To calculate the total surface area, 
divide the parameter domain into many small rectangles.

Approximate each corresponding surface patch by 
a parallelogram and add their areas:
A ≈ Σ |x_u × x_v| Δu Δv

As the rectangles become smaller, 
this Riemann sum approaches the exact surface area:
A = ∬ |x_u × x_v| du dv

The double integral adds the infinitesimal 
areas over the entire parameter domain.)


14. EXAMPLE: A SPHERE

Consider a sphere of radius R parameterized by 
longitude u and latitude-like angle v:

x(u,v) = (R cos(v) cos(u),
          R cos(v) sin(u),
          R sin(v))

Calculate the partial derivatives:

x_u = (-R cos(v) sin(u),
        R cos(v) cos(u),
        0)

x_v = (-R sin(v) cos(u),
       -R sin(v) sin(u),
        R cos(v))

Now calculate E:

E = x_u · x_u

E = R² cos²(v) sin²(u)
  + R² cos²(v) cos²(u)

Using sin²(u) + cos²(u) = 1:

E = R² cos²(v)

Next, calculate G:

G = x_v · x_v

G = R² sin²(v) cos²(u)
  + R² sin²(v) sin²(u)
  + R² cos²(v)

Using sin²(u) + cos²(u) = 1:

G = R² sin²(v) + R² cos²(v)

Therefore:

G = R²

Finally, calculate F:

F = x_u · x_v

The terms involving sin(u)cos(u) cancel, 
and the remaining terms are zero.
Therefore: F = 0

The first fundamental form of the sphere is:
ds² = R² cos²(v) du² + R² dv²
This tells us the squared length of 
a small displacement along the sphere.

If we move only in the u direction, then dv = 0:
ds² = R² cos²(v) du²
Therefore:
ds = R |cos(v)| |du|
The physical distance associated with a given longitude 
change depends on the latitude-like angle v.

Near the equator, the circles of constant v have large radii.
Near the poles, these circles become smaller.
At the poles, longitude is not a regular coordinate,
which is why this parameterization becomes singular there.

If we move only in the v direction, then du = 0:

ds² = R² dv²
Therefore: ds = R |dv|
This shows that equal changes in v correspond to 
equal distances along the meridians, 
away from the coordinate singularities.


15. WHAT THE FIRST FUNDAMENTAL FORM DOES NOT TELL US

The first fundamental form measures intrinsic geometry: 
lengths, angles, and areas on the surface.

It does not, by itself, describe the complete way 
the surface bends in three-dimensional space.

For example,
Imagine wrapping a rectangular sheet around a cylinder:
- Flat sheet: Distances between nearby points
are measured on the flat sheet.
- Cylinder: The same points are now on the curved surface,
but their local distances remain unchanged.

For example, a tiny rectangle on the sheet becomes 
a tiny curved patch on the cylinder, but its lengths
and angles remain the same.
The important distinction: The sheet and cylinder have
the same intrinsic geometry, but different shapes in 3D
space. The sheet is flat, while the cylinder is curved in 3D.
This is why the first fundamental form can describe both 
surfaces identically, even though they look different.
(Important distinction: The angle measured 
on the surface stays the same. 
The angle that the lines make in 3D space 
relative to some external direction may change.)

Their first fundamental forms can be identical
under suitable parameterizations, even though one
surface is flat and the other bends in space.

To describe normal curvature and other
bending properties, we introduce the 
second fundamental form.

The first fundamental form answers:

How long is this tangent displacement?
What is the angle between these tangent directions?
What is the area of this small surface patch?

The second fundamental form helps answer:

How does the surface bend 
in a particular tangent direction?

These two forms describe different aspects
of surface geometry.

The first fundamental form measures 
the geometry within the surface. 

The second fundamental form describes 
how the surface bends relative to its normal direction.

"""