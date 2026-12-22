"""
Suppose a surface is parameterized by x = x(u,v)

The two tangent vectors are
x_u = ∂x/∂u
x_v = ∂x/∂v


1. The first fundamental form

The fundamental form is

I =
[ E  F ]
[ F  G ]

where

E = x_u · x_u
F = x_u · x_v
G = x_v · x_v

So I contains the lengths and angle 
information of the two tangent directions.

2. Area of a small surface patch

A small parameter-space rectangle has area
du dv
On the surface, it becomes approximately a parallelogram
spanned by

x_u du
x_v dv

Its area is therefore

dA = ||x_u × x_v|| du dv


3. Calculate the cross-product magnitude

Use

||a × b||² = ||a||² ||b||² - (a · b)²


Therefore,


||x_u × x_v||² = ||x_u||² ||x_v||² - (x_u · x_v)²

Using E, F, G:

||x_u × x_v||² = EG - F²


Therefore, ||x_u × x_v|| = sqrt(EG - F²)
and dA = sqrt(EG - F²) du dv

4. Why does det(I) appear?

The determinant of the fundamental form is

det(I) =
| E  F |
| F  G |

= EG - F²


Therefore,

dA = sqrt(det(I)) du dv


So the total surface area is

A = ∫∫ sqrt(det(I)) du dv


which is the same as

A = ∫∫ sqrt(EG - F²) du dv


5. Main idea

The parameter-space area is

du dv

The factor sqrt(det(I))

converts this parameter-space area
into actual surface area.

So:

parameter area
      ↓
    du dv
      ↓
multiply by sqrt(det(I))
      ↓
surface area dA

In short:

sqrt(det(I)) is the local area-scaling factor 
of the parameterization.

---
More details:
A surface is parameterized by x(u,v). Consider 
a very small rectangle in parameter space with
side lengths du and dv, so its area is du dv. 
If we move a tiny amount du in the u-direction
while keeping v fixed, the surface point changes
approximately by x_u du, where x_u = ∂x/∂u. 

Similarly, moving a tiny amount dv in the v-direction
changes the surface point approximately by x_v dv,
where x_v = ∂x/∂v. Therefore, the small parameter-space
rectangle is mapped onto a tiny surface patch that is
approximately a parallelogram spanned by the vectors
x_u du and x_v dv. The area of a parallelogram 
spanned by two vectors a and b is ||a × b||,
because ||a × b|| = ||a|| ||b|| sin(θ), which equals 
base × height. Applying this to the surface patch gives
dA = ||(x_u du) × (x_v dv)||. 
Using the property (ca) × (db) = cd(a × b) 
where c and d are constants, we obtain 
dA = ||x_u × x_v|| du dv. Thus, ||x_u × x_v|| measures
how much the parameter-space area is stretched when 
mapped onto the surface, and is called the area scaling
factor (or Jacobian factor) of the parameterization. 
Therefore, the area element of the surface is 
dA = ||x_u × x_v|| du dv.

---
A surface parameterization is a mapping x(u,v) 
from a 2D parameter domain to a surface in [3D space].
The parameters of the surface are exactly u and v;
there is no separate set of "actual surface parameters."
The role of u and v is to identify points on the surface,
while x(u,v) gives the corresponding position in 3D space.
For example, x(u,v) = (u, v, u² + v²) 
maps each parameter pair (u,v) to a point with 
Cartesian coordinates (x,y,z) = (u, v, u² + v²), producing 
a paraboloid surface. 

Similarly, a sphere can be parameterized 
by x(u,v) = (r sin(u)cos(v),r sin(u)sin(v),r cos(u)), 
where u and v are the surface parameters and 
the resulting point has Cartesian coordinates (x,y,z).
Thus, (u,v) are coordinates in the parameter domain, 
while (x,y,z) are coordinates in 3D space. 
The surface itself is the collection of all points x(u,v)
as u and v vary over the domain. 
In short, u and v tell us which point on the surface 
we are referring to, and x(u,v) tells us where that point 
is located in 3D space.
"""


"""
FIRST FUNDAMENTAL FORM, COVARIANCE, AND ANISOTROPY

1. First fundamental form

For a surface parametrization

x(u,v),

the tangent vectors are

x_u and x_v.

The first fundamental form is

I =
[ E  F ]
[ F  G ]

where

E = x_u · x_u
F = x_u · x_v
G = x_v · x_v.

For a parameter-space displacement

d = [du, dv]^T,

the squared surface length is

ds² = d^T I d.

So I tells us how the surface converts parameter-space
movements into actual distances on the surface.

2. Similarity to a covariance matrix

A covariance matrix has the form

C =
[ σx²   σxy ]
[ σxy   σy² ].

For a direction d,

d^T C d

gives the variance in that direction.

Similarly,

d^T I d

gives the squared surface length produced by that direction.

Therefore, they have a very similar mathematical role:

Covariance matrix:

* describes data spread.
* eigenvectors = principal spread directions.
* eigenvalues = variances in those directions.

First fundamental form:

* describes surface stretching.
* eigenvectors = principal stretching directions.
* eigenvalues = squared stretching factors.

3. Eigenvectors of I

Suppose

I e_i = λ_i e_i.

Then e_i is a direction in parameter space.

It is a principal direction of surface stretching.

If we move in direction e_i, the surface does not mix 
this direction with another principal direction.

For a unit eigenvector,

ds² = e_i^T I e_i = λ_i.

Therefore,

ds = √λ_i.

So √λ_i is the actual stretching factor.

4. Eigenvalues of I

The eigenvalue λ_i represents the squared stretching
in its eigenvector direction.

For example,

λ1 = 9
λ2 = 1.

Then

√λ1 = 3
√λ2 = 1.

Therefore:

* direction e1 is stretched by factor 3.
* direction e2 is stretched by factor 1.

5. Geometric picture

Imagine a small circle in parameter space.

The surface mapping transforms this tiny circle 
approximately into an ellipse.

The ellipse's principal directions are the eigenvectors of I.

Its axis lengths are proportional to

√λ1 and √λ2.

Thus:

circle → ellipse

The more different the two eigenvalues are,
the more elongated the ellipse becomes.

6. Isotropy

A metric is isotropic when stretching is the same in every direction.

This means

λ1 = λ2.

Equivalently,

I = λ I_2.

A small circle remains a circle, up to uniform scaling.

No direction is preferred.

7. Anisotropy

A metric is anisotropic when stretching depends on direction.

This means

λ1 ≠ λ2.

A small circle becomes an ellipse.

Different directions are stretched by different amounts.

For example,

λ1 = 100
λ2 = 1.

The corresponding stretching factors are

10 and 1.

So one direction is stretched ten times more than the other.

8. Measuring anisotropy

A simple anisotropy ratio is

λmax / λmin.

If

λmax / λmin = 1,

the metric is isotropic.

If it is greater than 1,

the metric is anisotropic.

The larger the ratio, the stronger the directional difference.

MAIN IDEA

The covariance matrix describes directional variation in data.

The first fundamental form describes directional stretching 
of a surface.

In both cases:

eigenvectors → important/principal directions

eigenvalues → amount of variation or stretching in those directions

For I specifically:

eigenvalue λ → squared stretching

√λ → stretching

unequal eigenvalues → anisotropy
equal eigenvalues → isotropy

"""

"""
We start with the first fundamental form:

I = [ E  F
      F  G ]

We want to find its eigenvalues σ1 and σ2.

1. Start from the eigenvalue equation

I v = σ v

Move everything to one side:

(I - σI₂)v = 0

For a nonzero eigenvector v to exist,

det(I - σI₂) = 0.

Here I₂ is the 2×2 identity matrix.

Therefore,

det [ E-σ    F
F      G-σ ] = 0

2. Calculate the determinant

(E-σ)(G-σ) - F² = 0

Expand the product:

EG - Eσ - Gσ + σ² - F² = 0

Rearrange:

σ² - (E+G)σ + EG - F² = 0

So we have a quadratic equation in σ:

σ² - (E+G)σ + (EG-F²) = 0

3. Apply the quadratic formula

For

aσ² + bσ + c = 0,

the solutions are

σ = [-b ± √(b² - 4ac)] / 2a.

Here,

a = 1
b = -(E+G)
c = EG-F².

Therefore,

σ = [(E+G) ± √((E+G)² - 4(EG-F²))] / 2

4. Simplify the expression inside the square root

Expand:

(E+G)² = E² + 2EG + G²

Therefore,

(E+G)² - 4(EG-F²)

= E² + 2EG + G² - 4EG + 4F²

= E² - 2EG + G² + 4F²

Notice that

E² - 2EG + G² = (E-G)².

Therefore,

(E+G)² - 4(EG-F²)

= (E-G)² + 4F².

5. Substitute this back

We obtain

σ = [(E+G) ± √((E-G)² + 4F²)] / 2.

Separate the two solutions:

σ1 = 1/2(E+G) + 1/2√((E-G)² + 4F²)

σ2 = 1/2(E+G) - 1/2√((E-G)² + 4F²)

Equivalently,

σ1 = (E+G)/2 + √((E-G)² + 4F²)/2

σ2 = (E+G)/2 - √((E-G)² + 4F²)/2

These are the two eigenvalues of the first fundamental form I.

Important: the square root applies to the entire expression

(E-G)² + 4F².

Also, these σ1 and σ2 are the eigenvalues of I, 
so the corresponding principal stretching factors are

√σ1 and √σ2.

"""