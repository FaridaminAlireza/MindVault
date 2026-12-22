"""
CURVATURE TENSOR,
MEAN CURVATURE, AND 
GAUSSIAN CURVATURE

1. CURVATURE TENSOR

The curvature tensor describes how 
a surface bends in different tangent directions
at a point.

To understand it, 
first recall the principal curvatures.
At a point on a surface, there are 
infinitely many tangent directions. 
Each direction has a normal curvature,
which measures how much the surface bends
in that direction.

The two principal curvatures are:
k1 = maximum normal curvature
k2 = minimum normal curvature
Their corresponding directions 
are called the principal directions.

* The curvature tensor is a mathematical object
that represents this directional curvature information.

For a surface in 3D, 
we can represent the curvature tensor 
using a 2 × 2 matrix 
in an orthonormal basis of principal directions:

K = [ k1   0  ]     
    [  0   k2 ]

The zero off-diagonal terms mean that 
the principal directions are perpendicular 
and that the curvature operator has no mixing
between these directions.

If a unit tangent direction makes 
an angle theta with the first principal direction,
its normal curvature is:
k_n = k1 cos²(theta) + k2 sin²(theta)
This is Euler's theorem on normal curvature.

Example:

Suppose k1 = 3 and k2 = 1.
In the first principal direction: k_n = 3
In the second principal direction: k_n = 1
At 45 degrees: k_n = 3(1/2) + 1(1/2) = 2

K = [ 3   0 ]
    [ 0   1 ]

v = [ cos(theta=45) ]
    [ sin(theta=45) ]

cos(45) = sin(45) = 1/sqrt(2)
v = [ 1/sqrt(2) ]
    [ 1/sqrt(2) ]

K v = [ 3   0 ] [ 1/sqrt(2) ]
      [ 0   1 ] [ 1/sqrt(2) ]

    = [ 3/sqrt(2) ]
      [ 1/sqrt(2) ]

k_n = vᵀ K v
k_n = 2
      

Therefore, the curvature tensor allows us to 
calculate the normal curvature in any tangent 
direction.

Note: In differential geometry, the precise name
for this operator is the shape operator, 
or Weingarten map. The curvature tensor terminology 
can refer to other related objects,
including the Riemann curvature tensor,
depending on the context.

2. MEAN CURVATURE

Mean curvature describes the average 
of the two principal curvatures at a point.

Its formula is: H = (k1 + k2) / 2

In words: Mean curvature = 
(maximum principal curvature + 
minimum principal curvature) / 2

Example 1: Sphere
For a sphere of radius R, 
using the outward normal and
 the convention k1 = k2 = -1/R:
k1 = -1/R
k2 = -1/R
H = (-1/R - 1/R) / 2
H = -1/R
The sign depends on the convention 
used for the surface normal. 
The important fact is that the mean curvature 
has the same magnitude everywhere on the sphere.

Example 2: Cylinder
For a cylinder of radius R:
k1 = 1/R
k2 = 0
Here, we choose the curvature sign convention so 
that the circular curvature is positive.
H = (1/R + 0) / 2
H = 1/(2R)
Mean curvature averages these two effects.

Example 3: Saddle surface
Suppose:
k1 = 2
k2 = -2
Then:
H = (2 - 2) / 2 = 0
The mean curvature is zero because the 
positive and negative principal curvatures cancel.
This does NOT mean the surface is flat. 
A saddle can bend upward in one direction 
and downward in the other.

3. GAUSSIAN CURVATURE
Gaussian curvature measures the combined effect 
of the two principal curvatures by multiplying them.
Its formula is: K = k1 × k2

Unlike mean curvature, Gaussian curvature tells us 
whether the surface bends in the same or opposite directions 
along its principal directions.

Example 1: Sphere
For a sphere of radius R:
k1 = 1/R
k2 = 1/R
K = (1/R)(1/R)
K = 1/R²
Gaussian curvature is positive.

Example 2: Cylinder
For a cylinder:
k1 = 1/R
k2 = 0
K = (1/R)(0)
K = 0
The cylinder has zero Gaussian curvature 
even though it bends in the circular direction.
(In the usual classification, 
a parabolic point has one 
principal curvature equal to zero 
and the other nonzero.)

This explains why a flat sheet can be wrapped 
into a cylinder without stretching: 
both surfaces have zero Gaussian curvature.

Example 3: Saddle
Suppose:
k1 = 2
k2 = -2
K = (2)(-2)
K = -4
Gaussian curvature is negative because 
the surface bends in opposite directions.

4. COMPARISON
Mean curvature: H = (k1 + k2) / 2
It measures the average of the two principal curvatures.
Gaussian curvature: K = k1 × k2 
It measures their product.

Curvature tensor / shape operator:
It represents the directional curvature information 
and allows us to determine the normal curvature 
in any tangent direction.

5. HOW TO INTERPRET THE SIGN OF GAUSSIAN CURVATURE

If K > 0: Both principal curvatures have the same sign.
The surface is locally sphere-like, or elliptic, at that point.
Example: sphere.

If K < 0: The principal curvatures have opposite signs.
The surface is locally saddle-like, or hyperbolic, at that point.
Example: saddle surface. 

If K = 0: At least one principal curvature is zero.
The surface is locally flat in at least one principal direction.
Examples: cylinder and plane.

Be careful: K = 0 does not necessarily mean 
the whole surface is flat. A cylinder is curved, 
but its Gaussian curvature is zero.
"""
