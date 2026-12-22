"""MEAN VALUE WEIGHTS 

1. BIG PICTURE: WHAT ARE WE TRYING TO DO?

We have a triangle mesh. Each vertex has a position,
such as x_i, and a function value, such as f_i = f(x_i).

We want to define a discrete Laplacian at vertex i. 
The Laplacian compares the value at i with the values at
its neighboring vertices. To do this on an irregular mesh,
we need weights that account for the geometry.

The mean value weights in the formula are

a_ij = 
[tan(delta_ij / 2) + tan(gamma_ij / 2)] / length(x_i - x_j), 
 for i != j

and

a_ii = - sum of a_ij over all j != i.

Here:
- x_i and x_j are neighboring vertex positions.
- length(x_i - x_j) is the length of the edge connecting them.
- delta_ij and gamma_ij are the two adjacent angles associated
with that edge (from x_i to x_j) in the figure.
- tan means tangent.
- a_ij is the weight connecting vertex i to vertex j.
- a_ii is the diagonal weight at vertex i.

Important distinction: 
these are mean value weights, not cotangent weights. 
The two constructions are related  in their use for
mesh Laplacians,  but they come from different ideas.

2. WHAT DOES “MEAN VALUE” MEAN HERE?

Here, “mean value” does not mean the calculus Mean Value Theorem, 
which says that at some point a derivative equals the slope of 
a secant line.

Instead, mean value coordinates and weights are based on 
expressing a value using weighted contributions from surrounding 
vertices. The weights depend on the local geometry.

A typical discrete Laplacian expression is

(L f)_i = sum over neighbors j of a_ij * (f_j - f_i).

This means:
- If f_j is greater than f_i, that neighbor contributes positively.
- If f_j is less than f_i, that neighbor contributes negatively.
- If every neighbor has the same value as f_i, every difference is zero,
so the Laplacian is zero.

The question is: how should we choose a_ij? 
Mean value weights use the angles and edge lengths 
around the vertex.

3. WHY DOES THE FORMULA DIVIDE BY EDGE LENGTH?
Let the edge length be l_ij = length(x_i - x_j).
The weight contains 1 / l_ij. Suppose two edges 
have the same adjacent angles, but one edge is twice 
as long as the other. The longer edge receives half the weight, 
because 1 / (2*l) is half of 1/l.

So the edge length controls how the angular contribution 
is scaled by distance. The angles describe the local geometry; 
the edge length describes the scale of the connection.

4. WHY ARE THERE TWO ANGLES?

An interior edge x_i x_j is normally shared by two triangles. 
The local geometry around the edge therefore has a contribution 
from each side.

In the formula, those two contributions are labelled 
delta_ij and gamma_ij. Their half-angle tangent terms are added:

a_ij = [tan(delta_ij / 2) + tan(gamma_ij / 2)] / l_ij.

We add the contributions because both sides of the edge participate 
in the local mesh geometry.


5. WHY TANGENT OF HALF THE ANGLE?

The formula uses tan(theta / 2), not tan(theta).
First, the half-angle tangent has a clear geometric meaning. 
In a right triangle,

tan(theta / 2) = opposite side / adjacent side,
where the angle in that ratio is theta / 2.

There is also the identity
tan(theta / 2) = sin(theta) / [1 + cos(theta)].

This expresses the half-angle tangent using the full angle theta.

For example:
- If theta = 30 degrees, tan(theta / 2) = tan(15 degrees), about 0.268.
- If theta = 60 degrees, tan(theta / 2) = tan(30 degrees), about 0.577.
- If theta = 90 degrees, tan(theta / 2) = tan(45 degrees), equal to 1.
- If theta = 120 degrees, tan(theta / 2) = tan(60 degrees), about 1.732.

As theta increases between 0 and 180 degrees, tan(theta / 2) increases.

However, these examples only show how the expression behaves. 
They do not, by themselves, derive the mean value formula. 

The half-angle tangent arises from the geometric mean-value 
construction, where angular contributions around a vertex 
are represented using ratios involving the directions around 
that vertex. 

To reproduce every step of the derivation, we need 
the following setup and definitions

6. BUILDING THE FORMULA FROM ITS INGREDIENTS

The construction combines three ingredients.

Ingredient 1: angular contribution.
One side of the edge contributes tan(delta_ij / 2). 
The other side contributes tan(gamma_ij / 2).

Ingredient 2: distance.
The angular contributions are divided by 
the edge length l_ij.

Ingredient 3: combine both sides.
The result is

a_ij = [tan(delta_ij / 2) + tan(gamma_ij / 2)] / l_ij.

This is the mean value weight for the edge.

The formula is not obtained by simply applying 
the classical Mean Value Theorem. It comes from 
the mean-value approach to interpolation and mesh mappings.

7. NUMERICAL EXAMPLE

Suppose:
- Edge length l_ij = 2.
- delta_ij = 60 degrees.
- gamma_ij = 90 degrees.

Step 1: Halve the angles.

delta_ij / 2 = 30 degrees.
gamma_ij / 2 = 45 degrees.

Step 2: Calculate the tangents.

tan(30 degrees) is about 0.577.
tan(45 degrees) equals 1.

Step 3: Add the two contributions.

0.577 + 1 = 1.577.

Step 4: Divide by the edge length.

a_ij = 1.577 / 2, which is about 0.789.

So the weight is approximately 0.789.

If the edge length stayed fixed but 
the two angles became smaller, the weight would decrease. 
If the angles stayed fixed but the edge became longer, 
the weight would also decrease.

8. WHY ARE MEAN VALUE WEIGHTS ALWAYS POSITIVE?

For a valid, nondegenerate triangle, 
the relevant angles lie between 0 and 180 degrees.

Their half-angles therefore lie between 0 and 90 degrees. 
Tangent is positive throughout that interval. Thus:

tan(delta_ij / 2) > 0
tan(gamma_ij / 2) > 0

Their sum is positive. The edge length is also positive. Therefore:

a_ij > 0, for i != j.

This is a key difference from cotangent weights. 
The cotangent of an obtuse angle is negative, 
so cotangent edge weights can be negative. 
Mean value weights avoid that issue because 
they use tangent of half-angles, which are 
positive for angles between 0 and 180 degrees.

9. WHY DEFINE THE DIAGONAL WEIGHT THIS WAY?

The formula defines
a_ii = - sum over all j != i of a_ij.

In words: the diagonal entry is the negative sum 
of the other weights in row i.

For example, suppose vertex i has three neighbors with weights:
- a_i1 = 0.5
- a_i2 = 0.8
- a_i3 = 0.7

Then a_ii = -(0.5 + 0.8 + 0.7) = -2.

The discrete operator can be written as

(L f)_i = sum over j != i of a_ij*f_j + a_ii*f_i.

Substituting the definition of a_ii gives

(L f)_i = sum over j != i of a_ij*(f_j - f_i).

This form makes the role of the diagonal weight clear.

If f is constant, then f_j - f_i = 0 for every neighbor. 
Therefore, the discrete Laplacian is zero. 
This is the expected behavior for a constant function.

10. WHY DOES POSITIVITY HELP WITH ONE-TO-ONE MAPPINGS?

(What does one-to-one mean?
Imagine mapping a mesh from a flat shape into another shape.
A mapping is one-to-one if two different points in the original 
mesh never end up at the same point in the mapped mesh.

For example, if two different triangles overlap after mapping, 
the mapping may no longer be one-to-one. This is a kind of folding.
)

In a discrete harmonic map, an interior vertex value 
u_i may satisfy sum over neighbors j of a_ij*(u_j - u_i) = 0.

Rearranging gives
u_i = 
[sum over neighbors j of a_ij*u_j] / [sum over neighbors j of a_ij].

Define a normalized weight

lambda_ij = a_ij / [sum over neighbors k of a_ik].
(This means we divide each individual weight by 
the sum of all the weights around vertex (i).)

Because all a_ij are positive, each lambda_ij is positive, 
and all the lambda_ij values sum to one.

Therefore, u_i is a weighted average of its neighboring values. 
For a scalar coordinate, this means u_i lies between the smallest 
and largest neighbor values.

This averaging property helps prevent unwanted folding 
in mesh mappings. Under suitable assumptions on the mesh,
the boundary mapping, and the construction, 
positivity supports proofs that the resulting map is one-to-one.

Positive weights mean each interior vertex is a weighted 
average of its neighbors, with all weights greater than zero 
and their sum equal to one.

Therefore, each interior vertex lies inside the convex hull 
of its neighbors. This prevents negative weights from pulling 
vertices outside that region.

This helps prevent folding, but positivity alone does not 
guarantee a one-to-one mapping.

Important qualification: 
A one-to-one guarantee requires additional conditions, 
such as a suitable mesh structure and a boundary mapped to a 
convex polygon without crossing. Under these conditions, 
a theorem such as Tutte's embedding theorem guarantees a 
crossing-free mapping


Why do positive weights matter locally?

For an interior vertex i, its value is calculated as 
a weighted average of its neighboring vertices:

u_i = sum of (lambda_ij * u_j)

The weights must satisfy two conditions:
- Every weight is positive: lambda_ij > 0.
- All weights add up to 1.

Imagine that the neighboring vertices have positions in a plane.
The positive weights determine how much each neighbor contributes 
to the position of vertex i.

Because the weights are positive and add up to 1, 
the resulting position stays inside the convex hull of the 
neighboring vertices.

The convex hull is the smallest convex region 
that contains all the neighboring vertices. 
You can imagine stretching a rubber band around those points: 
the enclosed region is their convex hull.

Example with positive weights:
Suppose two neighboring vertices 
have positions 0 and 10, 
with weights 0.5 and 0.5.

u_i = 0.5 * 0 + 0.5 * 10 = 5
The resulting position is between 0 and 10.

Now consider negative weights:
Suppose the weights are 1.2 and -0.2. 
They still add up to 1, but: 
u_i = 1.2 * 0 + (-0.2) * 10 = -2

The resulting position is -2, 
outside the interval from 0 to 10.

Therefore, positive weights prevent this kind of 
outward displacement: they ensure that 
the weighted average stays within the
convex hull of the neighbors.

However, this is only a local property. 
It helps control individual vertex positions, 
but does not by itself guarantee that the entire mesh 
mapping is free of folding.

11. MEAN VALUE WEIGHTS VERSUS COTANGENT WEIGHTS

Mean value weights:
- Use tangent of half-angles.
- Include division by edge length.
- Have positive off-diagonal weights for valid angles.
- Come from a mean-value interpolation construction.
- Their positivity is useful for proving one-to-one mapping results 
under suitable assumptions.

Cotangent weights:
- Use cotangents of angles opposite an edge.
- Arise naturally from the triangle-based Dirichlet energy construction.
- Can be negative when relevant angles are obtuse.
- Are closely connected to the discrete Laplacian derived 
from piecewise-linear functions and energy.

These formulas have different normalizations and meanings, 
so their numerical values should not be compared directly 
without checking the conventions.

12. SUMMARY: THE LOGIC CHAIN

1. We want a discrete Laplacian that compares a vertex value 
with neighboring values.
2. On an irregular mesh, the weights should account for the geometry.
3. The mean-value construction represents angular contributions 
around a vertex.
4. Each side of an edge contributes a half-angle tangent.
5. We add the two contributions and divide by the edge length.
6. This gives a positive weight for each valid edge.
7. The diagonal weight is chosen so each row sums to zero.
8. The discrete Laplacian becomes a weighted sum of differences 
from neighboring values.
9. Positive weights make harmonic values weighted averages 
of their neighbors.
10. Under suitable assumptions, this averaging property helps 
establish that a mesh mapping is one-to-one.

Central distinction:

Mean value weights encode local geometry using 
positive angular contributions. 

Cotangent weights arise naturally from the energy of 
piecewise-linear functions on triangles.
"""