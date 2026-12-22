"""
SECOND FUNDAMENTAL FORM: CONCEPTS AND PROOF

1. Starting point: The first fundamental form

A surface can be described by a parametrization:
x(u,v) = (x(u,v), y(u,v), z(u,v))
Here, u and v are parameters that identify 
a point on the surface.

The two tangent vectors are:
x_u = partial derivative of x with respect to u
x_v = partial derivative of x with respect to v
They describe the directions in which 
the surface changes when we vary u or v.

Any tangent vector can be written as:
t = a x_u + b x_v
where a and b describe how much we move in 
each parameter direction.

The first fundamental form measures 
lengths and angles on the surface.

For a small movement (du,dv), the squared distance is:
ds^2 = E du^2 + 2F du dv + G dv^2
where:
E = x_u · x_u 
F = x_u · x_v 
G = x_v · x_v

The dot product measures 
the lengths of the tangent vectors 
and the angle between them.

Therefore, the first fundamental form tells us 
how distances and angles behave on the surface.
But it does not tell us how the surface bends in 3D space.

For example, a flat sheet and a cylinder can 
have the same local distances and angles 
when the sheet is wrapped  around the 
cylinder without stretching.

To describe bending, we need the second fundamental form.

2. The normal vector: The direction perpendicular to the surface.
At a point on a regular surface, x_u and x_v span the tangent plane.
A normal vector is perpendicular to both tangent vectors.
We can calculate it using the cross product: N = x_u × x_v
To obtain a unit normal vector, we divide by its length:
n = (x_u × x_v) / |x_u × x_v| The unit normal has length 1.
It describes the direction perpendicular to the surface 
at each point.

As we move along a curved surface, the normal vector 
may change direction. This change is important because 
it helps us measure how the surface bends.

For a plane, the unit normal is constant.
For a sphere, the unit normal changes as we 
move across the surface.

For a cylinder, the unit normal changes 
around the cylinder but remains unchanged when 
moving along its axis.

3. How can we measure the bending of a surface?

Consider moving along a curve drawn on a surface.
As we move, two things can change:

1. Our position on the surface changes.
2. The direction of the surface's normal vector may change.

The second point tells us something about the surface's bending.

To understand this, imagine walking along a circle.
The tangent direction changes continuously as you 
move around the circle.

The circle's curvature measures how quickly 
its tangent direction changes with distance travelled.

For a surface, we can study bending by examining 
how its normal vector changes as we move in a 
particular tangent direction.

However, we must distinguish between two concepts:

Curve curvature: Measures how quickly the direction of a 
curve changes.

Surface curvature: Describes how the surface bends, 
which we can investigate by examining curves lying 
on the surface.

A curve on a surface may bend in different ways
depending on the direction in which we travel.

This is why surface curvature depends on
the chosen tangent direction.

4. Normal curvature: 
The curvature of a surface in a particular direction

Choose a point p on a surface and a unit tangent direction t.
Imagine a plane passing through p that contains both:
- The tangent direction t.
- The surface normal n.

This is called the normal section plane.

The plane intersects the surface, producing a curve through p.
The curvature of this curve at p is called the normal curvature
in direction t. We denote it by: k_n(t)

The sign of normal curvature depends on
the chosen orientation of the normal vector and
the convention being used.

Intuitively:
- Positive normal curvature means the surface bends 
toward one side of the chosen normal convention.
- Negative normal curvature means it bends toward 
the opposite side.
- Zero normal curvature means there is no normal bending 
in that direction at that point.

For example:

On a sphere, normal curvature is nonzero 
in every tangent direction.

On a cylinder, normal curvature is 
nonzero around the circular direction 
but zero along the straight axis direction.

On a plane, normal curvature is zero in every direction.

The second fundamental form gives us a mathematical way 
to calculate this normal curvature.

5. The key idea behind the second fundamental form

The first fundamental form measures lengths and angles 
using the tangent vectors.

The second fundamental form measures bending 
using the surface's second derivatives and its normal vector.

The second derivatives describe how the tangent vectors 
change as we move along the surface.

For example:

x_uu = partial derivative of x_u with respect to u

x_uv = partial derivative of x_u with respect to v

x_vv = partial derivative of x_v with respect to v

These derivatives describe changes in the surface's 
tangent directions. But not all these changes represent
bending perpendicular to the surface. Some changes may 
simply describe how the tangent vectors change within
the tangent plane because of the parametrization.

(Geometrically, it means the tangent vector changes,
but the surface does not bend away from its tangent 
plane because of that change.)

(The second fundamental form measures the surface's
bending perpendicular to its tangent plane, 
not the bending of every curve that lies on the surface.)

(When we increase (u) or (v), we move to a new point on 
the surface, where the tangent plane may be different.
The second derivatives ((x_{uu}, x_{uv}, x_{vv})) measure how
the tangent vectors change as we move in specific parameter
directions. These changes can have two components:
- Within the original tangent plane: does not contribute to 
the second fundamental form.
- Perpendicular to the original tangent plane: captures the 
surface's normal bending.

We isolate the perpendicular component by taking
the dot product with the unit normal (n):
(e = n . x_{uu}, f = n . x_{uv}, g = n . x_{vv})
Example: 
A flat plane can have changing tangent vectors.
For example, the surface is flat, but the path you 
follow on it is curved.

On a cylinder, the tangent vectors 
change direction as we move around it, 
producing a nonzero normal component and
therefore nonzero normal curvature. )

To isolate the part associated with bending,
we take the dot product of each second derivative 
with the unit normal vector.

Define:

e = n · x_uu

f = n · x_uv

g = n · x_vv

These three coefficients describe the surface's 
normal bending in the parameter directions and 
their mixed direction.

The second fundamental form is:

II = e du^2 + 2f du dv + g dv^2

(we can calculate normal curvature directly 
from the tangent vector and the second fundamental form, 
without explicitly constructing a curve.)

For a tangent vector t = a x_u + b x_v, 
its corresponding quadratic form is:

II(t,t) = e a^2 + 2f ab + g b^2

If t is a unit tangent vector, 
its normal curvature is: k_n(t) = II(t,t)

If t is not a unit vector, 
we must divide by its squared length:
k_n(t) = II(t,t) / I(t,t)
where I(t,t) is the first fundamental form 
evaluated on t.

More generally, if t = a x_u + b x_v, then:

I(t,t) = E a^2 + 2F ab + G b^2

Therefore: 
k_n(t) = (e a^2 + 2f ab + gb^2) / (E a^2 + 2F ab + Gb^2)

This is the relationship between
the first and second fundamental forms.

The first fundamental form gives 
the squared length of the direction.

The second fundamental form gives 
the normal bending associated with that direction.

6. Proof of the second fundamental form

We will derive the formula step by step.

Step 1: Describe a curve on the surface.
(we want to study the curve created by intersecting 
the surface with the plane containing the surface normal 
and a chosen tangent direction.)

Let a curve on the surface be:

c(s) = x(u(s), v(s))

Here, s is the curve parameter.

Example of finding the curver:
(1. Surface: z = x² + y²
Parametrization: X(u,v) = (u, v, u² + v²)
2. Choose the cutting plane: We want the normal section
at the origin in the x-direction. The tangent direction is
along x, and the normal is along z.Therefore, the plane is y = 0.
3. Find the intersection: 
Substitute y = 0 into the surface equation: z = x²
4. Parametrize the curve: Let x = s. Then y = 0 and z = s².
Therefore, c(s) = (s, 0, s²).
5. General idea: The curve formula comes from intersecting
the surface with the chosen plane, then parametrizing the
resulting curve.)

We assume s is arc length, so the curve has unit speed:
|c'(s)| = 1

(How to reparametrize a curve using arc length:
Example: c(t) = (t, 0, t²)
1. Differentiate the curve: c'(t) = (1, 0, 2t)
2. Calculate the speed: |c'(t)| = √(1 + 4t²)
Since the speed is not constant, t is not arc length.
3. Calculate the arc length from t = 0:
s(t) = integral from 0 to t of √(1 + 4r²) dr
Here, r is a dummy integration variable.
4. Invert the relationship to obtain t = t(s).
5. Replace t with t(s) in the original curve:
c(s) = (t(s), 0, t(s)²)
Now, |dc/ds| = 1, meaning s is the arc length
parameter and the curve has unit speed.
Key idea: We replace the original parameter with the 
distance travelled along the curve.)

At a particular point, its tangent vector is:
c'(s) = x_u u' + x_v v'

The quantities u' and v' tell us how quickly 
the surface parameters change along the curve.

Step 2: Differentiate the curve again.

Differentiate c'(s) with respect to s.

Using the product rule and chain rule, we obtain:

c''(s) = x_uu (u')^2  + 2 x_uv u'v' +
         x_vv (v')^2 + x_u u'' + x_v v''

(         
c(s) = x(u(s), v(s))

c'(s) = x_u u' + x_v v'

c''(s) = x_uu (u')^2  + 2 x_uv u'v' +
         x_vv (v')^2 + x_u u'' + x_v v''
)
Why do we obtain these terms?

The first three terms come from changes in the tangent 
vectors as the point moves across the surface.
The last two terms come from changes in 
the parameter velocities u' and v'.

The vector c''(s) is the acceleration of the curve 
with respect to arc length.

For a unit-speed curve, 
its magnitude is the curve's curvature.

Step 3: Take the dot product with the surface normal.
We want to isolate the part of c''(s) 
perpendicular to the surface.

Therefore, calculate: n · c''(s)

Substituting the expression from Step 2 gives:

n · c''(s) = 
(n · x_uu) * (u')^2
+ 2 * (n · x_uv) * u' * v'
+ (n · x_vv) * (v')^2
+ (n · x_u) * u''
+ (n · x_v) * v''

But the normal vector is perpendicular
to both tangent vectors:
n · x_u = 0
n · x_v = 0
Therefore, the final two terms vanish.

We obtain:

n · c''(s) = (n · x_uu) * (u')^2
+ 2 * (n · x_uv) * u' * v'
+ (n · x_vv) * (v')^2

Using the definitions:
e = n · x_uu
f = n · x_uv
g = n · x_vv

we get:
n · c''(s) = e * (u')^2 + 2f * u'v' + g(v')^2

This is the second fundamental form evaluated 
along the curve's parameter velocity.

Step 4: Connect this result to normal curvature.
For a unit-speed curve, c''(s) describes how its 
tangent direction changes.

Its normal component, n · c''(s), 
describes the component of that change 
perpendicular to the surface.

For the normal section curve, 
this component equals its signed curvature,
using the chosen normal convention.

Therefore:

k_n(t) = e * (u')^2 + 2f * u'v' + g(v')^2

Here, t = c'(s) is a unit tangent vector.

Consequently:

II(t,t) = e * (u')^2 + 2f * u'v' + g(v')^2

and, because the curve has unit speed:
k_n(t) = II(t,t)

This proves the second fundamental form's relationship 
with normal curvature.

Step 5: Express the result for any tangent vector.

If the tangent vector is not a unit vector, 
its squared length is:
|t|^2 = E * a^2 + 2F * a * b + G * b^2

Normal curvature is measured 
per unit squared tangent length.

Thus:

k_n(t) = II(t,t) / I(t,t)

or, explicitly:

k_n(t) = 
  (e * a^2 + 2f * a * b + g * b^2)          
/ (E * a^2 + 2F * a * b + G * b^2)

This is the general formula for normal curvature.

7. Example: A cylinder

Consider a cylinder of radius R.

A parametrization is:
x(u,v) = (R * cos(u), R * sin(u), v)
Here:
- u describes movement around the cylinder.
- v describes movement along its axis.

First, calculate the tangent vectors:

x_u = (-R * sin(u), R * cos(u), 0)
x_v = (0, 0, 1)

The first fundamental form coefficients are:

E = x_u · x_u = R^2
F = x_u · x_v = 0
G = x_v · x_v = 1

Therefore: I = R^2 * du^2 + dv^2
These coefficients describe distances on the cylinder.

Now calculate the second derivatives:

x_uu = (-R * cos(u), -R * sin(u), 0)
x_uv = (0, 0, 0)
x_vv = (0, 0, 0)

The outward unit normal is:
n = (cos(u), sin(u), 0)

Calculate the second fundamental form coefficients:

e = n · x_uu = -R
f = n · x_uv = 0
g = n · x_vv = 0

Therefore: II = -R * du^2

The negative sign comes from our choice of 
outward normal and the convention k_n = n · c''.

For movement around the cylinder, 
choose a unit tangent vector in the circular direction.

Its parameter velocity satisfies:
u' = 1/R
v' = 0

Therefore:

k_n = e * (u')^2
k_n = -R * (1/R)^2
k_n = -1/R

The magnitude of the normal curvature is:
|k_n| = 1/R

(
In more details:
For a cylinder of radius R, we use the parametrization:

X(u,v) = (R cos u, R sin u, v)
Here:
- u is the angle around the cylinder,
measured in radians.
- v is the height.

To move around the circular cross-section, 
we keep v constant and change u.

Why is du/ds = 1/R?

The arc length of a circle is:
s = R u

Therefore:
u = s/R

Differentiating with respect to s gives:
du/ds = 1/R

This means that moving one unit of distance 
along the circle changes the angle by 1/R radians.

Now calculate the normal curvature.

The second fundamental form coefficient is:
e = n · X_uu = -R

Since we move around the circle, v remains constant, so:
v' = 0

The normal curvature is:
k_n = e (du/ds)²

Substituting e = -R and du/ds = 1/R:
k_n = (-R)(1/R)²
k_n = -1/R

Therefore, the magnitude of the normal curvature is:
|k_n| = 1/R

The negative sign comes from choosing 
the outward-pointing normal. 
The curvature magnitude is 1/R, as expected 
for a circle of radius R. )


This agrees with the curvature of a circle of radius R.

Now consider movement along the cylinder's axis:
u' = 0
v' = 1

Then:
k_n = e * (u')^2 + 2f * u'v' + g(v')^2
k_n = 0

Thus, the cylinder bends around its circular direction 
but has zero normal curvature along its straight axis.

"""

"""
COMPLETE LOGICAL ORDER: SECOND FUNDAMENTAL FORM

1. THE GOAL

We want to measure how a surface bends in a particular
tangent direction at a point.

We already know how to describe a direction using a
tangent vector. The question is how to measure the
surface's bending in that direction.


2. DESCRIBE THE SURFACE

Represent the surface using a parametrization:

x(u,v)

The tangent vectors are:

x_u = partial derivative of x with respect to u

x_v = partial derivative of x with respect to v

These vectors span the tangent plane at a regular point.


3. CALCULATE THE SECOND DERIVATIVES

Differentiate the tangent vectors again:

x_uu = partial derivative of x_u with respect to u

x_uv = partial derivative of x_u with respect to v

x_vv = partial derivative of x_v with respect to v

These vectors describe how the tangent basis vectors 
change as the parameters change.

However, their changes can have both tangential and normal
components. We want the normal components because they
describe the surface's normal bending.


4. EXTRACT THE NORMAL COMPONENTS

Calculate the unit normal n to the surface.

Then define:

e = n · x_uu

f = n · x_uv

g = n · x_vv

The dot product extracts the component along the normal direction.

Therefore, e, f, and g describe the normal components of
the changes in the tangent basis vectors.

If one of these coefficients is zero, the corresponding
second derivative has no normal component. This does not
necessarily mean the surface has zero curvature in
every direction.


5. WE ALREADY KNOW THE DIRECTION WE WANT

Suppose we choose a tangent vector:

T = a x_u + b x_v

The coefficients a and b describe the direction in
the tangent basis.

If T is a unit vector, we want to calculate
the normal curvature in this direction.

We do not need to construct a curve explicitly
just to perform this calculation.


6. HOW DO WE COMBINE e, f, AND g?

The second fundamental form combines them as:

II(T,T) = e a² + 2f ab + g b²

Why this combination?

To understand its origin, consider an actual curve on the surface:

C(t) = x(u(t), v(t))

This curve describes a moving point on the surface.

Its tangent vector is:

C' = x_u u' + x_v v'

Its second derivative is:

C'' = x_uu (u')² + 2x_uv u'v' + x_vv (v')²
      + x_u u'' + x_v v''

The second derivative describes how the tangent vector
of the curve changes.

Take the dot product with the surface normal n.

Because x_u and x_v lie in the tangent plane:

n · x_u = 0
n · x_v = 0

Therefore, the last two terms disappear.

Using the definitions of e, f, and g gives:

n · C'' = e(u')² + 2f u'v' + g(v')²

This is where the combination comes from.
It follows directly from differentiating the curve 
and extracting the normal component of its second derivative.

The factor 2 appears because the mixed derivative occurs
twice when applying the product and chain rules.


7. WHY INTRODUCE THE CURVE IF WE ALREADY HAVE THE TANGENT VECTOR?

The tangent vector already tells us the direction.

The curve is introduced to explain why the second 
fundamental form measures normal curvature.

C' gives the direction of travel.

C'' describes how that tangent vector changes along the curve.

n · C'' extracts the normal component of that change.

This connects the second fundamental form to
the familiar geometric idea of curvature.

The curve is useful for the derivation,
but it is not necessary for every subsequent calculation.


8. HOW DO WE OBTAIN NORMAL CURVATURE?

The expression n · C'' depends on the curve's parameter speed.

If the curve is a unit-speed normal section, then:

k_n = n · C'' = II(T,T)

Here, T is a unit tangent vector.

For a direction that is not unit length,
normal curvature is calculated by dividing
the second fundamental form by the squared
length of the direction:

k_n = II(T,T) / I(T,T)

In parameter components:

k_n = [e a² + 2f ab + g b²]
      / [E a² + 2F ab + G b²]

where:

E = x_u · x_u
F = x_u · x_v
G = x_v · x_v

The denominator accounts for the length of the direction.

For an arbitrary curve on the surface,
its total curvature may also include bending within
the tangent plane. Its total curvature is not necessarily
equal to its normal curvature.


9. THE COMPLETE REASONING IN ONE CHAIN

Goal: Measure surface bending in a chosen direction.

Choose a tangent direction T.

Calculate x_uu, x_uv, and x_vv.

Project these second derivatives onto
the surface normal to obtain e, f, and g.

Combine these coefficients according to the chosen direction:

II(T,T) = e a² + 2f ab + g b²

This gives the normal bending quantity for that direction.

Normalize by the squared direction length if T is not a unit vector.

The result is the normal curvature.

The curve C(t) is introduced to derive and explain why this formula
measures normal curvature, not because we need a curve every time we
calculate it.
"""

"""
The strength of the second foundamental form:
Q, why can we calculate the curvature of a 
specific intersection curve without actually 
finding that curve?
A, The answer is that the second fundamental form 
gives us the normal curvature of any curve on the surface,
based only on its tangent direction at the point.
"""


"""
Why the Second Fundamental Form 
Gives the Curvature of a Specific Intersection Curve

1. The original problem

Suppose we have a surface S and a point p on it.

We choose a plane that contains:
- The normal vector n of the surface at p.
- A chosen tangent direction T at p.

The plane intersects the surface and
produces a curve C.

We want to calculate the normal curvature of 
this specific intersection curve at p.

The direct formula is: k_n = c''(0) · n
where:
- c(t) is the intersection curve, parameterized by arc length.
- c''(0) is the acceleration (the rate of change in C'(0)) at p.
- n is the unit normal of the surface at p.

The problem is that finding the intersection curve c(t)
explicitly may be difficult.

The key idea is that we can calculate 
its normal curvature without finding the entire curve.

2. Express the curve using the surface parameters

Suppose the surface is parameterized by r(u,v)
where u and v are the two surface parameters.

Any curve lying on this surface can be written as
c(t) = r(u(t), v(t))
This includes the specific curve produced by 
intersecting the surface with our chosen plane.

Here:
- r(u,v) describes the surface.
- u(t) describes how the first surface parameter changes 
along the curve.
- v(t) describes how the second surface parameter changes 
along the curve.
- c(t) describes the resulting curve in 3D space.

* We do not need to find u(t) and v(t) 
for the entire intersection curve. 
-> We only need their first derivatives 
at the point of interest.

3. Derive the general formula

Starting from c(t) = r(u(t), v(t))
Differentiate with respect to t using the chain rule:

c' = r_u u' + r_v v'

Differentiate again:

c'' = r_uu (u')² + 2r_uv u'v' + r_vv (v')² + r_u u'' + r_v v''

The normal curvature is

k_n = c'' · n

Substituting the expression for c'':

k_n = [r_uu (u')² + 
       2r_uv u'v' + 
       r_vv (v')² + 
       r_u u'' + 
       r_v v''] · n

Because r_u and r_v are tangent vectors to the surface,
they are perpendicular to the surface normal n.

Therefore,

r_u · n = 0
r_v · n = 0

Consequently, the last two terms disappear:

k_n = (r_uu · n)(u')² + 2(r_uv · n)u'v' + (r_vv · n)(v')²

Define the second fundamental form coefficients:

e = r_uu · n

f = r_uv · n

g = r_vv · n

We obtain

k_n = e(u')² + 2fu'v' + g(v')²

This formula gives the normal curvature for 
any unit-speed curve on the surface.

* The important point is that the formula does 
not require us to find the curve explicitly.

* We only need:
- The surface's second fundamental form coefficients e, f, and g.
- The values of u' and v' at the point.

4. Why can we use the tangent direction instead 
of finding the intersection curve?

At the point p, the curve's velocity is
c' = r_u u' + r_v v'

Because the curve is parameterized by arc length, 
c' is a unit tangent vector T.
Therefore, T = r_u u' + r_v v'

This equation tells us that u' and v' describe 
the chosen tangent direction in terms of
the surface parameters.

Once we know the tangent direction, 
we can determine u' and v' at p.

We can then substitute them into 
the second fundamental form formula.

We do not need the entire intersection curve 
because its normal curvature at p depends only
on the surface and its tangent direction at that point.

5. Example: a cylinder

Consider a cylinder of radius R, parameterized by

r(u,v) = (R cos u, R sin u, v)

Here:
- u determines the position around the cylinder.
- v determines the height.

Suppose we choose the tangent direction that 
follows the circular cross-section of the cylinder.

The corresponding normal plane intersects the 
cylinder in a circle of radius R.

We know that the magnitude of this circle's curvature is
|k_n| = 1/R

Now we will obtain the same result using 
the second fundamental form, without explicitly 
finding the intersection circle.

Step 1: Find the surface tangent vectors

Differentiate r(u,v) with respect to u:
r_u = (-R sin u, R cos u, 0)
Differentiate r(u,v) with respect to v:
r_v = (0, 0, 1)

The vector r_u points around the cylinder,
while r_v points vertically.

Their lengths are
|r_u| = R
|r_v| = 1

Therefore, 
r_u is not a unit vector, but r_v is a unit vector.

Step 2: Understand the chosen curve's parameters
We want to follow the circular direction around
the cylinder while remaining at the same height.

Therefore, as we move along the curve:
- u changes.
- v remains constant.

Since the height remains constant,

v(t) = v_0
where v_0 is the fixed height of the circle.

Differentiating with respect to t gives
v'(t) = 0

In particular, v'(0) = 0
Now we need to determine u'(0).

Step 3: Why is u' = 1/R?

The parameter u measures the angle around the cylinder,
in radians. An angular change of du corresponds to 
a small distance ds along the circular direction.

For a circle of radius R, arc length satisfies
ds = R du

This is the usual arc-length formula for a circle.

Rearranging, du/ds = 1/R

Our curve is parameterized by arc length, 
so we use s itself as the parameter t. Thus,

u'(t) = du/dt = du/ds = 1/R

Therefore, at the point of interest,

u'(0) = 1/R

We can also verify this using the velocity vector.

The curve's velocity is c' = r_u u' + r_v v'

Since v' = 0,
c' = r_u u'

The curve is parameterized by arc length, 
so its velocity must have unit length:

|c'| = 1

Consequently,

|r_u u'| = 1

Using |r_u| = R,

R|u'| = 1

Therefore, |u'| = 1/R

For motion in the direction of increasing u,
we choose the positive sign: u' = 1/R

For motion in the opposite direction, u' = -1/R. 
Both directions give the same curvature magnitude.

We have now established
u' = 1/R
v' = 0

These values describe the circular tangent direction 
using the cylinder's surface parameters.

Step 4: Calculate the second fundamental form coefficients

The surface's second derivatives are

r_uu = (-R cos u, -R sin u, 0)

r_uv = (0, 0, 0)

r_vv = (0, 0, 0)

For the outward unit normal,

n = (cos u, sin u, 0)

The first coefficient is

e = r_uu · n

e = -R cos² u - R sin² u

Using cos² u + sin² u = 1,

e = -R

The other coefficients are

f = r_uv · n = 0

g = r_vv · n = 0

Therefore,

e = -R, f = 0, g = 0

Step 5: Apply the second fundamental form

Recall the formula

k_n = e(u')² + 2fu'v' + g(v')²

Substitute the values:

e = -R

f = 0

g = 0

u' = 1/R

v' = 0

We obtain

k_n = (-R)(1/R)² + 2(0)(1/R)(0) + (0)(0)²

The last two terms are zero, so

k_n = -R(1/R²)

Therefore,

k_n = -1/R

The magnitude is

|k_n| = 1/R

This is exactly the curvature of a circle of radius R.

The negative sign results from our choice of 
outward normal and the convention used for normal curvature.

6. What did we accomplish?
We started with a specific curve: 
the intersection of a normal plane 
and the cylinder.

We could have explicitly parameterized that 
circle and differentiated it twice.

Instead, we used the cylinder's surface parameterization
and identified the tangent direction:

u' = 1/R
v' = 0

Then we substituted those values into 
the second fundamental form.

We obtained the same curvature without 
explicitly calculating the intersection curve.

The reason this works is that the second fundamental form
captures the normal component of the surface's second derivatives.
At a given point, that component determines 
the normal curvature once the tangent direction is specified.

The intersection plane determines 
the tangent direction of the curve at the point. 
The second fundamental form then gives the curve's 
normal curvature directly.

**Main takeaway:** We do not need to find the whole 
intersection curve. We only need its tangent direction 
at the point, because the surface and that tangent direction
uniquely determine its normal curvature.

"""