"""
CURVATURE AND ARC-LENGTH PARAMETERIZATION

1. What is a parametric curve?

A curve can be represented by a vector-valued function
x(t) = (x(t), y(t))
The function takes a parameter value t and
returns a point on the curve.

For example, x(t) = (t, t^2)
describes the parabola y = x^2.
For t = 0: x(0) = (0, 0)
For t = 1: x(1) = (1, 1)
For t = 2: x(2) = (2, 4)

The geometric curve is the set of 
all points produced by the function. 
The parameter t is mainly a way of labeling
those points. It does not necessarily represent 
distance.

The same geometric curve can therefore be 
described using different parameters.

2. General parameter t versus arc-length parameter s

For a general parameter t, 
the point x(t) moves along the curve as
t changes.

The derivative x'(t) is the 
velocity vector with respect to t.

Its magnitude ||x'(t)||
is the speed with respect to t.

In other words, it tells us 
how much distance is traveled
per unit change in t.

3. What is s?

Choose some starting point on the curve,
corresponding to t = t0.

Define s(t) to be the distance traveled 
along the curve from t0 to t.

Therefore,
s(t) = integral from t0 to t of ||x'(u)|| du

So s is not the total length of the curve.

It is the accumulated length from
the chosen starting point to the current point.

For example, if the whole curve has length 10:
s = 0    means the starting point
s = 3    means 3 units from the starting point
s = 7    means 7 units from the starting point
s = 10   means the endpoint
Thus s is a running distance along the curve.

4. Why does ds/dt equal ||x'(t)||?

From the definition,
s(t) = integral from t0 to t of ||x'(u)|| du

Differentiate with respect to t.

By the Fundamental Theorem of Calculus,
ds/dt = ||x'(t)||

This also has a simple physical interpretation.
||x'(t)|| is the speed: 
distance traveled per unit change in t.

ds/dt is also distance traveled per unit change in t.
Therefore they must be equal.

So, for a small change dt,
ds approximately equals ||x'(t)|| dt
where ds is the small distance 
traveled along the curve.

This is the fundamental relationship between
an arbitrary parameter t and arc length s.
ds/dt = ||x'(t)||

5. Reparameterizing the curve by arc length

We now want to use s itself as the parameter.

We already have s = s(t)

If this relationship can be inverted, we obtain
t = t(s)

(It means: "the value of the old parameter t 
as a function of the new parameter s.")

The original curve was x(t)

Substitute t(s) into it:
x_new(s) = x(t(s))

This is called an arc-length parameterization.

The geometric curve has NOT changed.

Only the parameter used to label its points has changed.

For example, the original description might say:
t = 2  -> point (2, 4)

The arc-length description might say:
s = 4.65 -> point (2, 4)

The two descriptions refer to the same geometric point.

6. Why does ||x'(s)|| equal 1?

This is one of the most important consequences
of using arc length as the parameter.

Start with

x_new(s) = x(t(s))

Differentiate using the chain rule:

dx_new/ds = dx/dt * dt/ds

Take the magnitude:
||dx_new/ds|| = ||dx/dt|| * |dt/ds|

But from the definition of arc length,
ds/dt = ||dx/dt||

Therefore,
dt/ds = 1 / ||dx/dt||

Substitute this into the previous expression:

||dx_new/ds|| = ||dx/dt|| * 1/||dx/dt|| = 1

Therefore, ||x'(s)|| = 1

This is not an additional assumption. It follows 
automatically from using arc length as the parameter.
The meaning is simple: s measures distance itself.
Therefore, increasing s by 1 means moving exactly 1 
unit along the curve.

7. What is x'(s)?

Because ||x'(s)|| = 1
the vector x'(s) is a unit vector.
It points in the direction in which the curve is moving.

Therefore x'(s) is the unit tangent vector.

Usually we call it T(s):

T(s) = x'(s)

So:

x(s)       = position
x'(s)      = unit tangent direction

8. Why can x''(s) be nonzero even though ||x'(s)|| equals 1?

This is the central idea behind curvature.

The statement ||x'(s)|| = 1
says that the LENGTH of the tangent vector is constant.
It does NOT say that the tangent vector itself is constant.
A vector can have constant length while changing direction.

For example:
->
can rotate to
↗
and then to
↑
All three vectors have length 1.
But the vector itself is changing.

Therefore, x''(s) = d/ds x'(s)
can be nonzero even though ||x'(s)|| = 1

In fact, x''(s) = dT/ds
because x'(s) is the unit tangent vector.

Thus x''(s) measures 
how rapidly the tangent direction changes
as we move along the curve.

9. General derivation of curvature

Curvature should measure how strongly 
a curve bends.

The key idea is:
curvature = rate of change of tangent direction
per unit distance traveled

Let T be the unit tangent vector.
For an arc-length parameterization,
T(s) = x'(s)

Therefore, dT/ds = x''(s)

The magnitude of this change is ||dT/ds|| = ||x''(s)||

Therefore the curvature is defined as
k(s) = ||x''(s)||


This formula works specifically 
because s is arc length.
It would NOT generally be correct to write
curvature = ||x''(t)||
when t is an arbitrary parameter.

10. General derivation using an arbitrary parameter

Suppose the curve is initially given by x(t)
but t is not arc length. We still want k = ||dT/ds||
where T is the unit tangent vector.

First calculate the tangent vector:
T = x'(t) / ||x'(t)||
We also know ds/dt = ||x'(t)||

Therefore, by the chain rule,
dT/ds = dT/dt * dt/ds
Since dt/ds = 1 / ||x'(t)||

we obtain
dT/ds = (dT/dt) / ||x'(t)||

and therefore
k = ||dT/dt|| / ||x'(t)||

This is the general curvature formula in vector form.

For a planar curve
x(t) = (x(t), y(t))

the unit tangent is
T = (x', y') / sqrt(x'^2 + y'^2)

Carrying out the differentiation and simplifying gives

k(t) = |x' y'' - y' x' '| / (x'^2 + y'^2)^(3/2)

where x' and y' are derivatives with respect to t.

This formula looks different from


k(s) = ||x''(s)||


but they describe exactly the same geometric quantity.

The difference is only that the first formula uses
an arbitrary parameter t, while the second uses arc length s.

---
11. EXAMPLE 1: CIRCLE

Consider a circle of radius R.

An arc-length parameterization is

x(s) = (R cos(s/R), R sin(s/R))

The reason for the s/R is 
that distance along a circle is
arc length = R * angle

so the angle corresponding to distance s is
angle = s/R

First derivative of the circle:

Differentiate:

x'(s)= (-sin(s/R), cos(s/R))

Its magnitude is ||x'(s)|| = 1
as required for an arc-length parameterization.
The tangent vector therefore has constant length 1.

However, its direction continuously rotates
as we move around the circle.

Second derivative of the circle:

Differentiate again:
x''(s) = (-cos(s/R)/R, -sin(s/R)/R)

Now take the magnitude:
||x''(s)|| = 1/R

Therefore, k(s) = 1/R

The curvature is constant.
This means the circle bends 
by the same amount everywhere.

A small circle has large curvature.
A large circle has small curvature.

For example:
R = 1  -> curvature = 1
R = 2  -> curvature = 1/2
R = 10 -> curvature = 1/10

Therefore, a regular planar curve with constant
nonzero curvature is a circle.

A straight line is the special case of
constant curvature zero.

---
12. EXAMPLE 2: PARABOLA

Consider x(t) = (t, t^2)
This describes the parabola y = x^2

First derivative:

Differentiate with respect to t: x'(t) = (1, 2t)
Therefore, ||x'(t)|| = sqrt(1 + 4t^2)

This is not constant. That means t is NOT arc length.
The point moves at different speeds with respect to t.

Arc length of the parabola:

Define arc length from t = 0: 
s(t) = integral from 0 to t of sqrt(1 + 4u^2) du

Therefore, ds/dt = sqrt(1 + 4t^2)
and hence dt/ds = 1/sqrt(1 + 4t^2)

Obtaining x'(s) using the chain rule: 

differentiate: dx/ds = dx/dt * dt/ds
Therefore,
x'(s) = (1, 2t) / sqrt(1 + 4t^2)

So, x'(s) = (1/sqrt(1 + 4t^2), 2t/sqrt(1 + 4t^2))

Its magnitude is ||x'(s)|| = 1 as expected.

Notice that t is still appearing in the expression.
This is completely valid.
We are calculating a quantity belonging to the arc-length
parameterization, but expressing the result using the original
parameter t.

The point itself is the same.

Obtaining x''(s):

We have x'(s) = x'(t) / ||x'(t)||

Because t depends on s, differentiate using
d/ds = (dt/ds) d/dt

Therefore,
x''(s) = d/dt[x'(s)] * dt/ds

Using dt/ds = 1/sqrt(1 + 4t^2)

and differentiating gives
x''(s) = (-4t/(1 + 4t^2)^2, 2/(1 + 4t^2)^2)

Now calculate its magnitude: ||x''(s)||

= sqrt(16t^2/(1 + 4t^2)^4 + 4/(1 + 4t^2)^4)

Combine the numerator: 16t^2 + 4 = 4(1 + 4t^2)
Therefore, ||x''(s)|| = sqrt(4(1 + 4t^2)/(1 + 4t^2)^4)
which simplifies to
||x''(s)|| = 2/(1 + 4t^2)^(3/2)

Therefore the curvature of the parabola is
k = 2/(1 + 4t^2)^(3/2)

---
Why is the parabola's curvature written in terms of t?

The definition is still k(s) = ||x''(s)||

We have simply calculated that quantity using
the original parameter t.

There is no contradiction.

Every value of t corresponds to a particular point on the curve.

That same point also has a corresponding arc-length value s.

For example: t = 1
corresponds to the point (1,1)
and to some particular arc length s.

Therefore, k(t = 1) and k(s = corresponding value)
are the curvature at the same geometric point.
We are merely using different labels for that point.

---
What does the parabola's curvature tell us?

The curvature is
k(t) = 2/(1 + 4t^2)^(3/2)

At the vertex, t = 0: k = 2
At t = 1: k = 2/5^(3/2) approximately 0.179
At t = 2:k = 2/17^(3/2) approximately 0.029
Therefore the curvature is largest near the vertex 
and decreases as we move away from it.

Geometrically:

near the vertex
-> strong bending

farther away
-> weaker bending

very far away
-> curvature approaches zero


This is different from a circle,
whose curvature stays constant everywhere.

---
13. ONE-SENTENCE SUMMARY

Arc length gives us a parameter that measures actual distance
traveled; therefore x'(s) is a unit tangent, x''(s) measures
how that tangent changes per unit distance, and the magnitude
||x''(s)|| is the curvature of the curve.

"""

"""
PROOF: x''(s) = κ(s)n(s)

1. Arc-length parameterization

Let the curve be


x = x(s)


where s is arc length.

Therefore,


|x'(s)| = 1


The derivative x'(s) is the unit tangent:


T(s) = x'(s)


Hence,


|T(s)| = 1


2. Differentiate the unit-length condition

Since


T(s) · T(s) = 1


differentiate with respect to s:

d/ds [T · T] = d/ds [1]


The dot-product derivative rule is
d/ds(A · B) = A' · B + A · B'
Therefore, using the product rule:

T' · T + T · T' = 0

Since the dot product is symmetric:

2 T' · T = 0

Therefore,

T' · T = 0

Thus T' is perpendicular to T.

So T' points in the normal direction.

3. Introduce the unit normal

The unit normal is defined as


n(s) = T'(s) / |T'(s)|


Therefore,


T'(s) = |T'(s)| n(s)


4. Use the definition of curvature

For an arc-length parameterization,
curvature is defined by


κ(s) = |T'(s)|


Therefore,


T'(s) = κ(s)n(s)


5. Relate T' to x''

Since


T(s) = x'(s)


differentiate once more:


T'(s) = x''(s)


Therefore,


┌────────────────────┐
│ x''(s) = κ(s)n(s) │
└────────────────────┘


Meaning:


x''(s) = bending vector
κ(s)   = magnitude of bending
n(s)   = direction of bending


Thus the second derivative of an
arc-length parameterized curve points
in the normal direction, with magnitude
equal to the curvature.


"Note that in this definition curvature is signed
and thus changes sign when 
the orientation of the normal is reversed."

"""