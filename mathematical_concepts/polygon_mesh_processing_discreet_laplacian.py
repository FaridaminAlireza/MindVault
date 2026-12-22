"""
DISCRETE LAPLACIAN AND COTANGENT LAPLACIAN
Personal study notes

1. THE BIG PICTURE

We want a discrete version of the Laplacian for 
a function defined on a set of points, or on the
vertices of a triangle mesh.

The main ideas connect in this order:

1. The continuous Laplacian measures how a function differs locally
   from its surrounding values.
2. On a regular grid, derivatives can be approximated by finite
   differences. This gives the ordinary discrete Laplacian.
3. On a triangle mesh, vertices are not arranged in a regular grid.
   We need weights that account for the triangles' geometry.
4. A standard way to obtain those weights is to start from the
   Dirichlet energy, which measures how much the function changes.
5. If the function is assumed to be linear inside each triangle,
   the triangle's energy can be written using cotangents of angles.
6. Combining the triangle contributions gives cotangent edge weights.
7. These weights produce a discrete Laplacian on the mesh.

The cotangent weights are not chosen just because nearby vertices
should count more. They arise naturally from the geometry of triangles
and the energy of a piecewise-linear function.



2. WHAT IS THE CONTINUOUS LAPLACIAN?


Let f(x,y) be a scalar-valued function on a flat 2D region.

Its first derivatives are:

    f_x = change in f when moving in the x direction
    f_y = change in f when moving in the y direction

The gradient is:

    grad f = (f_x, f_y)

The gradient describes the direction and rate of steepest increase.

The Laplacian is the divergence of the gradient. In Cartesian
coordinates on a flat plane, it is:
    Laplacian f = f_xx + f_yy
Here:
    f_xx = second derivative in the x direction
    f_yy = second derivative in the y direction

Intuition:
The Laplacian measures the local imbalance between 
the value at a point and how the function behaves 
around that point.

For example, if a point has a value much higher 
than its surroundings, the Laplacian under one 
common sign convention tends to be negative there. 
If the point is lower than its surroundings, 
it tends to be positive.

There are two common sign conventions. 
Some authors define the Laplacian as div(grad f); 
others use its negative. Therefore, signs in discrete 
formulas can differ between books.


3. THE ORDINARY DISCRETE LAPLACIAN ON A REGULAR GRID

Suppose f is known on a regular square grid, 
with spacing h in both the x and y directions.

At a grid point (i,j), its four direct neighbors are:

    left:   f(i-1,j)
    right:  f(i+1,j)
    down:   f(i,j-1)
    up:     f(i,j+1)

The second derivative in the x direction can be approximated by:

    f_xx(i,j) ~= [f(i+1,j) - 2*f(i,j) + f(i-1,j)] / h^2

Similarly, in the y direction:

    f_yy(i,j) ~= [f(i,j+1) - 2*f(i,j) + f(i,j-1)] / h^2

Adding them gives the five-point discrete Laplacian:

    Laplacian f(i,j) ~=
      [f(i+1,j) + f(i-1,j) + f(i,j+1) + f(i,j-1)
       - 4*f(i,j)] / h^2

Equivalent form:

    Laplacian f(i,j) ~=
      [sum of the four neighboring values - 4*f(i,j)] / h^2

This is a weighted sum of differences between neighboring values:

    Laplacian f(i,j) ~=
      [f(right)-f(center)
       + f(left)-f(center)
       + f(up)-f(center)
       + f(down)-f(center)] / h^2

Each of the four neighbors has the same weight because the grid is
regular and symmetric.

If h = 1, the factor 1/h^2 is 1.

Why the factor 1/h^2?
A second derivative measures change in slope, so it has units of
function-value divided by distance squared. Dividing by h^2 gives
the correct scale.

This formula works naturally on a regular grid. On an irregular
triangle mesh, vertices can have different numbers of neighbors and
edges point in different directions, so this simple equal-weight
formula is generally not appropriate.

4. WHY USE A DIFFERENT FORMULA ON A TRIANGLE MESH?

A triangle mesh consists of vertices connected by edges, forming
triangles.

Let f_i be the function value at vertex i. The neighboring vertices
of i are denoted by N(i).

A general neighbor-based discrete Laplacian has the form:

    Laplacian f at i ~= (1 / area_i) *
      sum over neighbors j of [weight_ij * (f_j - f_i)]

The exact factor and sign depend on the convention being used.

Each term contains:

    f_j - f_i
        How different neighbor j is from vertex i.

    weight_ij
        How the mesh geometry says this neighbor should contribute.

    area_i
        A local area factor that accounts for the size of the region
        represented by vertex i.

On a regular grid, the weights and area factor can be chosen to
recover the familiar finite-difference formula.

On a triangle mesh, a common geometry-aware choice is the cotangent
weight. To understand why, we derive it from energy.


5. PIECEWISE-LINEAR INTERPOLATION ON A TRIANGLE MESH

A triangle mesh stores function values at vertices. To define the
function between vertices, we need an interpolation rule.

The standard piecewise-linear rule says:

    Inside each triangle, f(x,y) = p*x + q*y + r

Here p, q, and r are constants for that triangle.

Why is it called "piecewise linear"?

    "Piecewise" means separately on each piece, here each triangle.
    "Linear" means the function has a linear/affine form inside that
    triangle.

Different triangles can have different p, q, and r. The function
values agree along shared edges, so the function is continuous across
the mesh, but its gradient can change from triangle to triangle.

Important distinction:
Continuity alone does NOT imply linearity. A continuous function
could curve inside a triangle. Piecewise-linearity is an additional
interpolation assumption that we choose.

For f(x,y) = p*x + q*y + r:

    grad f = (p,q)

This gradient is constant throughout that triangle. That fact makes
the triangle's energy particularly simple to calculate.



6. DIRICHLET ENERGY: MEASURING HOW MUCH THE FUNCTION CHANGES


The Dirichlet energy of a function over a flat region is:

    E(f) = (1/2) * integral of |grad f|^2 over the region

In words:

    1. Find the gradient at each point.
    2. Square its magnitude.
    3. Integrate that quantity over the region.
    4. Multiply by 1/2 (a conventional factor).

The squared gradient magnitude is:

    |grad f|^2 = f_x^2 + f_y^2

The energy is large when the function changes steeply over a
substantial area. It is zero if the function is constant everywhere.

Why is this useful?
It converts the local rate of change into a single quantity that can
be calculated for each triangle and then summed over the mesh.

For a piecewise-linear function, the gradient is constant within one
flat triangle T. If its area is Area(T), then:

    E_T = (1/2) * Area(T) * |grad f|^2

This follows because the integrand |grad f|^2 is constant inside T,
so its integral is simply that constant times the triangle's area.



7. ENERGY ON ONE TRIANGLE: SETUP


Take one flat triangle with vertices A, B, and C.

Let the function values at the vertices be:

    f_A, f_B, f_C

Let the opposite angles be:

    angle A is opposite edge BC
    angle B is opposite edge AC
    angle C is opposite edge AB

Let the triangle's area be S.

Because interpolation is linear, there is one constant gradient
grad f = (p,q) on this triangle.

We can calculate the gradient from the vertex positions and values.
After expressing the result using triangle geometry and simplifying,
the energy can be written entirely in terms of vertex-value
differences and triangle angles:

    E_T = (1/4) * [
        cot(angle C) * (f_A - f_B)^2
      + cot(angle B) * (f_A - f_C)^2
      + cot(angle A) * (f_B - f_C)^2
    ]

This is the cotangent energy formula for one triangle.

Read each term carefully:

    (f_A - f_B)^2
        Measures the squared difference between the values at A and B.

    cot(angle C)
        The cotangent of the angle opposite edge AB.

    Their product
        Gives the contribution associated with edge AB in this
        triangle's energy expression.

Likewise:
    edge AC is paired with cot(angle B)
    edge BC is paired with cot(angle A)

The angle is always the angle OPPOSITE the edge whose value difference
is being squared.

This identity is exact for a flat triangle with piecewise-linear
interpolation; it is not merely an approximation.

The factor 1/4 belongs to this particular definition of energy,
E = (1/2) * integral |grad f|^2, together with the edge-sum convention
used here.



8. WHY DO COTANGENTS APPEAR?


The cotangent is:

    cot(angle) = cos(angle) / sin(angle)

The triangle energy begins with the gradient's squared magnitude.
The gradient depends on how vertex-value differences are spread over
the triangle's geometry. When the gradient expression is rewritten
using edge differences and triangle geometry, the trigonometric
factors simplify to cotangents of the opposite angles.

So cotangent weights are not an arbitrary preference for short edges.
They emerge from the exact energy of linear interpolation on triangles.

A cotangent weight is dimensionless and depends on triangle angles.
It does not depend only on the length of its edge.

Consequences:

    - A short edge does not necessarily have a large cotangent weight.
    - Two edges of the same length can have different weights if their
      surrounding triangle angles differ.
    - Scaling every edge length by the same factor leaves the angles
      and cotangent weights unchanged.
    - The area factor in the Laplacian changes with mesh scale.

Cotangent weights can also be zero or negative:
    - cot(90 degrees) = 0
    - cot(angle) is positive for an acute angle
    - cot(angle) is negative for an obtuse angle

Thus, individual cotangent contributions are not always positive.
For an interior edge, the sum of the two opposite-angle cotangents
is commonly positive for well-behaved triangulations, but it can be
negative in some meshes.



9. FROM ONE TRIANGLE TO AN EDGE WEIGHT


Consider an interior edge AB shared by two triangles:

    Triangle ABC, with opposite angle angle C
    Triangle ABD, with opposite angle angle D

From triangle ABC, the part of the energy involving edge AB is:

    (1/4) * cot(angle C) * (f_A - f_B)^2

From triangle ABD, the part involving edge AB is:

    (1/4) * cot(angle D) * (f_A - f_B)^2

Add these two contributions:

    (1/4) * [cot(angle C) + cot(angle D)]
           * (f_A - f_B)^2

The same edge-value difference appears in both triangles, so we can
combine the two cotangents into one edge weight.

Define:

    w_AB = cot(angle C) + cot(angle D)

Therefore, the combined energy contribution for edge AB is:

    (1/4) * w_AB * (f_A - f_B)^2

This is why the standard cotangent edge weight for an interior edge
is the sum of the cotangents of the two angles opposite that edge.

For a boundary edge, there is only one adjacent triangle, so its
basic cotangent contribution has only one opposite angle. Boundary
handling can depend on the particular method being used.

Some references define the edge weight as:

    w_AB = (1/2) * [cot(angle C) + cot(angle D)]

That is a different factor convention. Always check how a source
defines its energy, stiffness matrix, and Laplacian before comparing
formulas.



10. ENERGY SUM OVER THE WHOLE MESH


Each triangle contributes its triangle energy. Summing all triangle
energies gives the mesh energy.

Equivalently, grouping contributions by mesh edges gives:

    E(f) = (1/4) * sum over edges AB of
           [w_AB * (f_A - f_B)^2]

For an interior edge:

    w_AB = cot(angle opposite AB in first triangle)
         + cot(angle opposite AB in second triangle)

Why does grouping by edges work?
Each triangle's formula contains one term for each of its three
edges. When two triangles share an edge, both contribute a term
involving the same squared vertex-value difference. Those two terms
combine into the edge's cotangent weight.

This energy is a sum of weighted squared differences. It penalizes
variation in f across the mesh, with the geometry determining the
weights.



11. FROM ENERGY TO THE DISCRETE LAPLACIAN


The connection between energy and Laplacian can be understood by
asking:

    How does the energy change if we change one vertex value f_i?

For the mesh energy

    E(f) = (1/4) * sum over edges ij of
           [w_ij * (f_i - f_j)^2]

the derivative with respect to f_i is:

    dE/df_i = (1/2) * sum over neighbors j of
              [w_ij * (f_i - f_j)]

The factor 1/2 appears because differentiating a squared difference
produces a factor of 2, which combines with the 1/4 in the energy.

Equivalently:

    dE/df_i = -(1/2) * sum over neighbors j of
              [w_ij * (f_j - f_i)]

This derivative tells us how the energy changes when f_i changes.

To turn this into a Laplacian per unit area, divide by a vertex-area
quantity. One common convention is:

    Laplacian f at vertex i =
      (1 / (2 * Area_i)) *
      sum over neighbors j of [w_ij * (f_j - f_i)]

Here:

    w_ij
        Cotangent edge weight.

    f_j - f_i
        Difference between neighbor j and the center vertex i.

    Area_i
        Chosen local area associated with vertex i.

This convention corresponds to the sign where a high value relative
to its neighbors tends to give a negative Laplacian.

A common choice for Area_i is the "barycentric" area: one third of
the area of every triangle incident to vertex i, added together.
Other choices, such as a mixed Voronoi area, are also used.

Important:
Different books may use a factor of 1/2 in the cotangent weight,
a different vertex area, or the opposite Laplacian sign. Such formulas
can be equivalent after accounting for the conventions.



12. COMPARING THE REGULAR-GRID AND MESH FORMULAS


Regular square grid:

    Laplacian f(i,j) ~=
      [f(right) + f(left) + f(up) + f(down) - 4*f(center)] / h^2

Each of four neighbors has the same weight, because the grid is
regular and symmetric.

Triangle mesh:

    Laplacian f_i ~=
      (1 / (2 * Area_i)) *
      sum over neighbors j of [w_ij * (f_j - f_i)]

The neighbors may be in different directions, edges may have
different lengths, and triangles may have different shapes. The
cotangent weights account for this geometry, while the area factor
accounts for local area.

Both formulas have the same broad structure:

    weighted neighbor differences / local area or length scale

The mesh formula is not simply inverse-distance weighting. Cotangent
weights depend on the angles opposite each edge, because they come
from the triangle energy.



13. WHAT DOES THE LAPLACIAN TELL US AT A VERTEX?


Consider:

    Laplacian f_i ~=
      (1 / (2 * Area_i)) *
      sum_j [w_ij * (f_j - f_i)]

For each neighbor j:

    1. Compare f_j with f_i.
    2. Multiply the difference by w_ij.
    3. Add the contributions from all neighbors.
    4. Divide by twice the chosen vertex area.

If f is constant across all vertices, then every difference is zero,
so the Laplacian is zero.

If f_i is higher than the surrounding values and the relevant weights
are positive, the terms f_j - f_i tend to be negative. The Laplacian
then tends to be negative under this sign convention.

If f_i is lower than the surrounding values, the terms tend to be
positive.

This is the same general intuition as the regular-grid Laplacian,
but adapted to the geometry of a triangle mesh.



14. SHORT SUMMARY OF THE LOGIC


1. We want a Laplacian on an irregular triangle mesh.

2. The mesh stores values at vertices, so we need a rule for values
   inside triangles.

3. We choose piecewise-linear interpolation: within each triangle,
   f(x,y) = p*x + q*y + r. Its gradient is constant in that triangle.

4. Define the Dirichlet energy:
       E = (1/2) * integral |grad f|^2 dA

5. For one triangle, linear interpolation lets us rewrite the energy
   as a sum of squared edge-value differences multiplied by the
   cotangents of the opposite angles.

6. When two triangles share an interior edge, their contributions
   add. This gives:
       w_ij = cot(angle opposite edge ij in triangle 1)
            + cot(angle opposite edge ij in triangle 2)

7. Sum the weighted squared differences over all edges to get the
   total mesh energy.

8. Differentiate the energy with respect to a vertex value and
   divide by a local area to obtain a discrete Laplacian.

9. One common convention is:
       Laplacian f_i =
         (1 / (2 * Area_i)) *
         sum over neighbors j of [w_ij * (f_j - f_i)]

10. The exact factors and sign can vary by convention, but the core
    idea remains: cotangent weights arise from the geometry of the
    triangles and the energy of piecewise-linear interpolation.



15. NOTATION AND CONVENTION WARNING


The following choices affect the appearance of formulas:

    - Whether energy is defined with a factor 1/2.
    - Whether the edge weight includes a factor 1/2.
    - Whether the Laplacian is div(grad f) or -div(grad f).
    - Which local vertex area is used.

For the conventions used in these notes:

    E = (1/2) * integral |grad f|^2 dA

    E_T = (1/4) * [
      cot(angle C)*(f_A-f_B)^2
      + cot(angle B)*(f_A-f_C)^2
      + cot(angle A)*(f_B-f_C)^2
    ]

    w_AB = cot(angle C) + cot(angle D) for an interior edge AB

    Laplacian f_i =
      (1 / (2 * Area_i)) *
      sum_j [w_ij * (f_j - f_i)]

When comparing with a textbook or paper, first identify its
definitions of energy, edge weights, vertex areas, and Laplacian sign.
"""