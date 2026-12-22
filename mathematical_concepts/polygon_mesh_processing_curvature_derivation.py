"""
Derivation of the Plane Curve Curvature Formula

Given a plane curve

r(t) = (x(t), y(t))

the unit tangent vector is

T(t) = (x', y') / v

where

v = sqrt(x'^2 + y'^2)

Curvature is defined as

k = ||dT/ds||

Since arc length satisfies

ds/dt = v

we can write

dT/ds = (dT/dt)/(ds/dt)
      = (1/v) dT/dt

Therefore, the main task is to compute dT/dt.

--------------------------------------------------
1. Differentiate the unit tangent
--------------------------------------------------

Starting from

T = (x', y') / v

use the quotient rule (or product rule with v^(-1)):

dT/dt
=
(x'', y'')/v
-
(x', y')(v')/v²

To continue, we need v'.

--------------------------------------------------
2. Differentiate the speed v
--------------------------------------------------

Since

v = sqrt(x'^2 + y'^2)

apply the chain rule:

v'
=
(1/2)(x'^2+y'^2)^(-1/2)
· (2x'x'' + 2y'y'')

=
(x'x'' + y'y'')
/
sqrt(x'^2+y'^2)

=
(x'x'' + y'y'') / v

Substituting into dT/dt gives

dT/dt
=
(x'', y'')/v
-
(x', y')
(x'x'' + y'y'')
/v³

Putting everything over the common denominator v³:

dT/dt
=
[
v²(x'', y'')
-
(x'x'' + y'y'')(x', y')
]
/v³

where

v² = x'^2 + y'^2

--------------------------------------------------
3. Simplify the numerator
--------------------------------------------------

First component:

(x'^2+y'^2)x''
-
x'(x'x''+y'y'')

=
x'^2x'' + y'^2x''
-
x'^2x''
-
x'y'y''

=
y'^2x'' - x'y'y''

=
y'(y'x'' - x'y'')

Second component:

(x'^2+y'^2)y''
-
y'(x'x''+y'y'')

=
x'^2y'' + y'^2y''
-
x'y'x''
-
y'^2y''

=
x'^2y'' - x'y'x''

=
x'(x'y'' - y'x'')

Therefore

dT/dt
=
(
y'(y'x''-x'y''),
x'(x'y''-y'x'')
)
/v³

Notice that

y'x'' - x'y''
=
-(x'y'' - y'x'')

so both components contain the common factor

(x'y'' - y'x'')

Factoring it out gives

dT/dt
=
(x'y'' - y'x'')
(-y', x')
/v³

--------------------------------------------------
4. Compute the magnitude
--------------------------------------------------

Take the norm:

||dT/dt||

=
|x'y'' - y'x''|
· ||(-y', x')||
/v³

The vector (-y', x') has length

||(-y', x')||
=
sqrt((-y')² + (x')²)

=
sqrt(x'^2 + y'^2)

=
v

Therefore

||dT/dt||

=
|x'y'' - y'x''|
/v²

--------------------------------------------------
5. Convert to curvature
--------------------------------------------------

Since

k = ||dT/ds||

and

dT/ds = (1/v)dT/dt

we obtain

k
=
(1/v)
·
|x'y'' - y'x''|
/v²

=
|x'y'' - y'x''|
/v³

Finally, replacing

v = sqrt(x'^2 + y'^2)

gives

k(t)
=
|x'y'' - y'x''|
/
(x'^2 + y'^2)^(3/2)

This is the standard curvature formula for a plane curve 
parameterized by an arbitrary parameter t.
"""