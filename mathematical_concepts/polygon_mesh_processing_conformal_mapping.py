"""CONFORMAL MAPS AND THE GRADIENT IN A TRIANGLE

PART I. CONFORMAL MAPS

1. Big picture

A conformal map is a transformation that preserves angles locally.

Imagine drawing a tiny cross on a sheet of paper. After a conformal map,
the cross may be rotated, enlarged, or reduced, but the angle between its
two arms stays the same (provided the map is regular at that point).

A conformal map can change:
- lengths;
- areas;
- distances between points;
- the overall shape and size of a region.

It preserves:
- angles between intersecting curves, locally;
- the orientation of angles if the map is orientation-preserving.

"Locally" is important. A map can preserve angles around each point 
while still bending or distorting the global appearance of a large 
region.

2. What does "preserve an angle" mean?

Suppose two smooth curves meet at a point P. Each curve has a tangent
direction at P. The angle between those tangent directions is the angle
between the curves.

A map sends the curves to new curves. It is conformal at P if the angle
between the two image tangent directions equals the original angle.

For a differentiable map F, small displacements near P are approximately
transformed by its derivative, called the Jacobian or differential.

(
A differential map (dF) describes 
how a tiny movement near a point 
changes under a function.
Example: 
Map: F(x, y) = (2x, 2y)
- Point: (1, 2) → (2, 4)
- Tiny movement: (0.1, 0) → (0.2, 0)
The differential tells us that the movement doubles.

Main distinction:
- Map F: transforms points.
- Differential dF: transforms tiny movements.

Connection to conformal maps: If the differential scales all 
directions equally (possibly rotating them), 
it preserves angles locally.

Non-conformal example
Map: F(x, y) = (2x, y)
Its differential is:

dF = [ 2  0 ]
     [ 0  1 ]

- Horizontal movement: (1, 0) → (2, 0).
- Vertical movement: (0, 1) → (0, 1).

Why is it not conformal? It stretches horizontally by 2 
but vertically by 1, so it can change angles.

For example, two perpendicular directions, (1, 1) and (1, -1), 
are no longer perpendicular after the transformation.

Main point: A conformal map preserves angles locally; 
a non-conformal map can change them.
)

So the local question is:
"What does the derivative do to tiny arrows starting at P?"

A conformal map locally acts like:
- a rotation or reflection; and
- a uniform scaling by the same factor in every direction.

It does NOT stretch one direction more than 
a perpendicular direction.
That is the key geometric idea.

3. A simple contrast: uniform scaling versus unequal scaling

Uniform scaling:
    (x, y) -> (2x, 2y)

Every tiny arrow doubles in length. 
Angles do not change. This is conformal.

Unequal scaling: (x, y) -> (2x, y)

A horizontal arrow doubles in length, 
but a vertical arrow keeps its length.
A diagonal arrow changes direction relative to other arrows,
so angles can change. This is generally not conformal.

Rotation: (x, y) -> (x cos a - y sin a, x sin a + y cos a)
All directions rotate by the same angle a. Angles are preserved.

These examples explain the local rule: 
the transformation must scale all directions equally, 
rather than stretching different directions differently.

4. The mathematical condition in two dimensions

Write a map from the plane to the plane as

    F(x, y) = (u(x, y), v(x, y))

Here u and v are the two output coordinates.

Its derivative is the Jacobian matrix:

    J = [ u_x   u_y ]
        [ v_x   v_y ]

where u_x means the partial derivative of u with respect to x, 
and so on.

For a tiny displacement vector h, 
the map behaves approximately as

    F(P + h) - F(P) ≈ J h

Thus J describes the local action of the map.

For an orientation-preserving conformal map, 
the two columns of J must:

- have the same length;
- be perpendicular.

(plese refer to jacobian_and_conformal_maps for further description)

(This point can be ignored if  Cauchy-Riemann is unfamiliar.
5. Connection to complex numbers and the Cauchy-Riemann equations

A point in the plane can be represented by a complex number

    z = x + i y

where i is the imaginary unit and i² = -1.

A map of the plane can then be written as

    w = f(z) = u(x, y) + i v(x, y)

A complex-differentiable function satisfies 
the Cauchy-Riemann equations:

    u_x = v_y
    u_y = -v_x

These equations make the Jacobian look like

    J = [ a  -b ]
        [ b   a ]

where a = u_x and b = v_x.

This matrix is a rotation combined with a uniform scaling.
Its scale factor is

    s = sqrt(a² + b²)

So, wherever the derivative f'(z) exists and is nonzero, a complex-
differentiable map is locally conformal and orientation-preserving.

Important qualification:
If f'(z) = 0, the first-order map collapses all directions to zero.
The usual local angle-preservation argument fails at that point. Such a
point is called a critical point; conformality is normally stated where
the derivative is nonzero.)

6. Example: f(z) = z²

Let z = x + i y. Then

    f(z) = (x + i y)²
         = x² - y² + i(2xy)

So

    u(x, y) = x² - y²
    v(x, y) = 2xy

The partial derivatives are

    u_x = 2x       u_y = -2y
    v_x = 2y       v_y = 2x

Check the Cauchy-Riemann equations:

    u_x = v_y = 2x
    u_y = -v_x = -2y

They hold everywhere. The derivative is f'(z) = 2z, 
so the local scale factor is |2z| = 2|z|.

Therefore, z² is conformal everywhere except z = 0, 
where its derivative is zero.

The map can change distances and areas significantly, 
but near any nonzero point it preserves angles.

7. What conformal maps are useful for
Conformal maps are useful when angles or 
local shape matter more than preserving distances.

Examples include:
- map projections: some projections preserve local angles,
though they distort area and distance;
- complex analysis: studying functions by their geometric action;
- fluid flow: certain two-dimensional potential-flow problems can be
  transformed into easier geometries;
- geometry processing: parameterizing a curved surface onto a plane while
  trying to preserve local angles;
- texture mapping: placing a flat image over a 3D surface with controlled
  angular distortion.

For a surface mesh, a conformal parameterization 
maps mesh vertices from a curved surface into a 2D plane. 

The goal is to preserve angles as much as possible. 
It cannot generally preserve every angle and every length
globally when flattening a curved surface.

8. Conformal is not the same as isometric

An isometry preserves distances. 
A conformal map preserves angles.

A rigid rotation or translation preserves both distances and angles.
Uniform scaling preserves angles but changes distances, so it is conformal
but not an isometry unless the scale is 1.

A general conformal map can use a different scale factor at different
locations. Thus it can preserve angles locally while stretching one region
more than another.

9. A quick mental test

Ask: "At one point, what happens to a tiny circle?"

Under a differentiable conformal map with nonzero derivative, 
a tiny circle is approximately transformed into a tiny circle, 
possibly rotated and rescaled.

Under a general transformation, a tiny circle may become an ellipse.
That means some directions have been stretched more than others, which
usually changes angles.

This is a local test, not a claim that a large circle must map to a circle.

10. Summary of Part I

Conformal means locally angle-preserving.

The derivative describes the transformation at tiny scales. In two
dimensions, a regular orientation-preserving conformal map has a derivative
that is a rotation combined with uniform scaling.

(A conformal map can do both things to tiny arrows:
1. Rotate them by the same angle.
2. Scale them by the same factor.
For example, every arrow might rotate 30 degrees and double in length.
Because all arrows turn together and stretch equally, 
the angle between any two arrows stays the same.)

For complex functions, the Cauchy-Riemann equations express this condition.
The derivative must also be nonzero at the point for the standard local
conformality result to apply.

PART II. THE GRADIENT IN A TRIANGLE

Context: In triangle-mesh geometry, a scalar function is often stored at
mesh vertices. Inside each triangle, we interpolate those vertex values
linearly. The resulting function is affine on each triangle, and its
gradient is constant within that triangle.

This is the gradient used in the derivation of triangle-based Dirichlet
energy and, ultimately, the cotangent Laplacian.

1. First: what is a scalar function on a triangle?

Imagine one flat triangle in the x-y plane, with vertices

    A = (x₁, y₁)
    B = (x₂, y₂)
    C = (x₃, y₃)

At the vertices, a scalar function f has values

    f(A) = f₁
    f(B) = f₂
    f(C) = f₃

A scalar value is just one number at each point. 
It could represent height, temperature, pressure, 
or a sampled quantity on a mesh.

We want to define f at every point inside the triangle,
not just at its three vertices.

For a piecewise-linear triangle mesh, 
we interpolate linearly inside each triangle. 
This means that inside this triangle,

    f(x, y) = p x + q y + r

Here p, q, and r are constants for this triangle.

This is called an affine function. 
Its graph over the x-y plane is a flat, tilted plane. 
It can slope upward in one direction, downward in
another, or be flat.

2. What is the gradient?

For a differentiable scalar function f(x, y), the gradient is

    grad f = (∂f/∂x, ∂f/∂y)

The symbol ∂f/∂x means: how quickly f changes when x changes while y
is held fixed. Likewise for ∂f/∂y.

The gradient is a vector. Its direction points toward the fastest local
increase of f, and its length measures the rate of increase per unit
distance in that direction.

For our affine function,

    f(x, y) = p x + q y + r

differentiate with respect to x:

    ∂f/∂x = p

Differentiate with respect to y:

    ∂f/∂y = q

Therefore,

    grad f = (p, q)

Because p and q are constants, the gradient is the same everywhere inside
the triangle.

This is the central fact: a linear interpolation over a flat triangle has
a constant gradient within that triangle.

3. Geometric intuition: the triangle as a tilted flat surface

Think of f(x, y) as a height above the x-y plane. The points (x, y) give
the horizontal position, and f(x, y) gives the height.

The equation

    f(x, y) = p x + q y + r

describes a plane in 3D.

The gradient (p, q) tells us how that plane rises as we move horizontally:
- p tells the height change per unit movement in the x direction;
- q tells the height change per unit movement in the y direction.

For example, if

    f(x, y) = 3x + 4y + 2

then

    grad f = (3, 4)

Moving one unit in the x direction changes f by 3. Moving one unit in
the y direction changes f by 4. Moving in other directions combines
these effects.

The gradient's magnitude is

    |grad f| = sqrt(p² + q²)

For this example, |grad f| = 5. This is the maximum rate of increase per
unit distance.

The gradient is not generally a 3D vector tangent to the height plane.
It is a 2D vector in the x-y domain, describing how the scalar value
changes as we move through that domain.

4. Why three vertex values determine the gradient

There are three unknown constants in

    f(x, y) = p x + q y + r

The three vertex values give three equations:

    f₁ = p x₁ + q y₁ + r
    f₂ = p x₂ + q y₂ + r
    f₃ = p x₃ + q y₃ + r

Subtract the first equation from the second:

    f₂ - f₁ = p(x₂ - x₁) + q(y₂ - y₁)

Subtract the first equation from the third:

    f₃ - f₁ = p(x₃ - x₁) + q(y₃ - y₁)

These are two equations for p and q. 
Once p and q are found, r follows from the first equation.

If the triangle is non-degenerate (its vertices are not on one straight
line), these equations determine p and q uniquely.

So the gradient can be computed directly from the three vertex positions
and the three scalar values.

5. Derivation using edge vectors

Define two edge vectors starting at A:

    e₁ = B - A = (x₂ - x₁, y₂ - y₁)
    e₂ = C - A = (x₃ - x₁, y₃ - y₁)

The change in the function along edge AB is

    f₂ - f₁

The change along edge AC is

    f₃ - f₁

For an affine function, the directional change along any vector e is

    grad f · e

where the dot means the dot product.

Therefore,

    grad f · e₁ = f₂ - f₁
    grad f · e₂ = f₃ - f₁

Write grad f = (p, q). Then

    p(x₂ - x₁) + q(y₂ - y₁) = f₂ - f₁
    p(x₃ - x₁) + q(y₃ - y₁) = f₃ - f₁

This gives a geometric interpretation of the gradient:
its dot product with an edge vector equals the change in f along that edge.

The gradient must satisfy both edge-change conditions simultaneously.
Since the two edges are not parallel in a non-degenerate triangle, they
determine one unique gradient vector.

6. Proof of the directional-change formula

Why is the change along a vector e equal to grad f · e?

Let a point move from P to P + e. 
For a differentiable function, the first-order change is

    f(P + e) - f(P) ≈ grad f(P) · e

For an affine function, there are no higher-order terms, 
so this is exact: f(P + e) - f(P) = grad f · e

You can also verify it directly. 
Let e = (a, b) and f(x, y) = p x + q y + r.

Then
    f(x + a, y + b)
      = p(x + a) + q(y + b) + r
      = p x + q y + r + p a + q b
      = f(x, y) + p a + q b
Thus
    f(x + a, y + b) - f(x, y) = p a + q b

Since grad f = (p, q), 
the dot product grad f · e is p a + q b.
Therefore, change in f = grad f · e exactly.

7. Solving for the gradient explicitly

For shorter notation, define

    a = x₂ - x₁
    b = y₂ - y₁
    c = x₃ - x₁
    d = y₃ - y₁
    Δf₂ = f₂ - f₁
    Δf₃ = f₃ - f₁

Then the equations are

    a p + b q = Δf₂
    c p + d q = Δf₃

The determinant is

    D = a d - b c

For a non-degenerate triangle, 
D is nonzero. 
Solving the two equations gives

p = (d Δf₂ - b Δf₃) / D
q = (a Δf₃ - c Δf₂) / D

Therefore, grad f = (p, q)

This is an explicit formula for the gradient using 
the triangle's geometry and the changes in the 
vertex values.

The determinant D is related to 
the signed area of the triangle:

    signed area = D / 2

The ordinary area is

    A = |D| / 2

If A = 0, the triangle has collapsed into a line, 
and the 2D gradient cannot be uniquely determined 
from the two edge directions.

8. A fully worked numerical example

Take the triangle

    A = (0, 0)
    B = (2, 0)
    C = (0, 1)

and assign values

    f₁ = 1 at A
    f₂ = 5 at B
    f₃ = 4 at C

Assume f(x, y) = p x + q y + r.

At A = (0, 0):

    1 = p(0) + q(0) + r
    r = 1

At B = (2, 0):

    5 = 2p + 1
    2p = 4
    p = 2

At C = (0, 1):

    4 = q + 1
    q = 3

So the interpolated function is

    f(x, y) = 2x + 3y + 1

and its gradient is

    grad f = (2, 3)

Check the edge changes.

From A to B, the edge vector is (2, 0).
The dot product is (2, 3) · (2, 0) = 4

The function changes from 1 to 5, also a change of 4.

From A to C, the edge vector is (0, 1). 
The dot product is (2, 3) · (0, 1) = 3

The function changes from 1 to 4, also a change of 3.

Both conditions hold.
The gradient is constant throughout this triangle, 
even though f itself has different values at different points.

9. Why the gradient is perpendicular to level lines

A level line is a set of points where f has the same value.

For the example

    f(x, y) = 2x + 3y + 1

a level line f(x, y) = k satisfies

    2x + 3y + 1 = k

or

    2x + 3y = k - 1

A direction vector along this line is (3, -2), because

    (2, 3) · (3, -2) = 6 - 6 = 0

The gradient (2, 3) is perpendicular to the level line.

Why in general? If we move along a level line,
f does not change. For a small movement e tangent 
to that line, change in f = grad f · e = 0

So the tangent direction is perpendicular to the gradient,
unless the gradient is zero.

This gives a useful picture: the gradient points across the contour lines,
toward increasing values, while the contour lines run along directions
where the value stays constant.

10. Why does the gradient point toward the fastest increase?

Suppose we move a unit distance in direction n, where |n| = 1.

The directional derivative is

    rate of change = grad f · n

Using the dot-product formula,

    grad f · n = |grad f| |n| cos θ
               = |grad f| cos θ

where θ is the angle between the gradient and the direction n.

Since cos θ is at most 1, the largest possible rate is |grad f|. This
happens when θ = 0, meaning n points in the same direction as grad f.

Therefore:
- grad f points in the direction of fastest increase;
- -grad f points in the direction of fastest decrease;
- |grad f| is the maximum rate of increase per unit distance.

If grad f = (0, 0), there is no first-order increase in any direction.

11. The gradient on a 3D triangle mesh

A triangle in a mesh may lie in 3D rather than in the x-y plane. Its
vertices are 3D points, but the scalar function still assigns one number
to each vertex.

Within a single flat triangle, the piecewise-linear interpolant changes
linearly along the triangle. Its surface gradient lies in the triangle's
tangent plane and is constant over the triangle.

One way to understand it is to use local 2D coordinates on the triangle.
Choose two coordinate directions along the triangle, compute the gradient
there using the method above, and interpret the resulting vector in 3D.

The 3D gradient is tangent to the triangle: it has no component normal
to the triangle, because moving in the normal direction does not move
within the triangle's surface.

Across neighboring triangles, the gradient usually changes. Each triangle
has its own constant gradient, because each triangle has its own plane and
its own three vertex values.

The function may be continuous across a shared edge, but its gradient
usually is not. The two adjacent flat pieces can have different slopes.

12. Why this matters for triangle energy

A common quantity in geometry processing is the Dirichlet energy:

    E = integral over the surface of |grad f|² dA

In words:
- compute the gradient of f;
- square its magnitude;
- integrate that value over the surface area.

The energy is large where f changes rapidly across space. It is small
where f varies gently. A constant function has zero gradient and zero
Dirichlet energy.

For one flat triangle T, the gradient is constant. Therefore,

    E_T = area(T) × |grad f on T|²

There is no need to integrate a changing value over that triangle, because
the squared gradient is constant there.

For a mesh made of triangles, add the contributions:

    E = sum over triangles T of
        area(T) × |grad f on T|²

This formula is a bridge between local triangle geometry and the global
energy of the function on the mesh.

13. How this leads toward cotangent weights

When the triangle energy is rewritten in terms of the vertex values,
the contributions from neighboring triangles can be collected by mesh
edges. This leads to the familiar cotangent-weight expression.

For an interior edge ij shared by two triangles, let α and β be the angles
opposite that edge in the two triangles. A common cotangent weight is

    w_ij = (cot α + cot β) / 2

The discrete Laplacian then combines differences between neighboring
vertex values, with weights related to these opposite angles.

The important conceptual sequence is:

    vertex values
        -> linear interpolation on each triangle
        -> constant gradient on each triangle
        -> triangle energy = area × squared gradient
        -> sum energies over triangles
        -> collect terms by edges
        -> cotangent weights and the discrete Laplacian

The cotangent formula does not appear by magic. It arises when the
gradient-based energy is expressed using only vertex values and triangle
geometry.

A caution: the cotangent weights can be negative for obtuse opposite
angles. The local gradient and energy derivation still makes sense, but
some properties of the resulting discrete operator depend on the mesh
geometry.

14. Important distinction: gradient versus vertex differences

The difference f₂ - f₁ tells us how much the function changes from one
vertex to another. By itself, it is not a gradient.

To get a rate of change, we must account for distance and direction.
For example, a change of 4 over an edge of length 2 corresponds to an
average change of 2 per unit length along that edge.

In 2D, the gradient has two components, p and q. The edge changes constrain
those two components through dot products. Two independent edge directions
are needed to determine the full gradient.

This is why the triangle is useful: its two independent edge directions
provide enough information to determine a 2D gradient.

15. Common misunderstandings

Misunderstanding 1: "The gradient is the function value."
No. f(x, y) is a scalar value; grad f is a vector describing change.

Misunderstanding 2: "The gradient points uphill on the 3D drawing."
For a height function over the x-y plane, this is a useful intuition.
Strictly, grad f is represented in the domain plane and tells how the
height changes as the horizontal position moves.

Misunderstanding 3: "The gradient varies inside every triangle."
Not for a piecewise-linear interpolant on a flat triangle. The function
is affine there, so its gradient is constant.

Misunderstanding 4: "A constant gradient means a constant function."
No. A constant gradient means a constant rate and direction of change.
The function is constant only when the gradient is zero.

Misunderstanding 5: "The gradient must be perpendicular to every edge."
No. It is perpendicular to level lines, not generally to triangle edges.
Its dot product with each edge gives the function change along that edge.

Misunderstanding 6: "The formula works if the triangle has zero area."
No. A degenerate triangle does not provide two independent edge directions,
so the 2D gradient cannot be uniquely recovered this way.

16. Final summary

Conformal maps:
- preserve angles locally;
- can change lengths, areas, and global shape;
- locally act like a rotation plus equal scaling in every direction;
- for complex maps, satisfy the Cauchy-Riemann equations where regular;
- require a nonzero derivative for the usual local conformality statement.

Gradient in a triangle:
- assign scalar values to the three vertices;
- interpolate linearly inside the triangle;
- the interpolant has the form f(x, y) = p x + q y + r;
- its gradient is grad f = (p, q), constant throughout the triangle;
- the change along an edge e is exactly grad f · e;
- two independent edge changes determine the gradient;
- the triangle energy is area × |grad f|²;
- summing these energies over a mesh leads to cotangent weights and the
  discrete Laplacian.

The deepest intuition:
The vertex values tell us how much the function changes along the edges.
The gradient is the single vector whose dot products with those edge
vectors reproduce those changes. Once that vector is known, it describes
the function's slope everywhere inside that flat triangle.
"""

"""DERIVATIVE, GRADIENT, AND TANGENT SLOPE

1. THE MAIN CONFUSION

The derivative, gradient, and tangent slope are closely related, 
but they are not always the same kind of object.

The key distinction is:
- A derivative is a rate of change. For a single-variable function,
 it is a number.
- A gradient is the collection of partial derivatives.
 For a function of several variables, it is a vector.
- A tangent slope is the slope of a tangent line. 
In a 2D graph y = g(x), this slope is the derivative g'(x) 
at the point.

They can have the same numerical components in some settings,
but their geometric roles differ.

2. EXAMPLE A: A SINGLE-VARIABLE LINE
Imagine a road whose height y changes with horizontal position x:
y = 2x + 1
The derivative is dy/dx = 2

This means that whenever x increases by 1 unit, 
y increases by 2 units.

The graph is a straight line. 
Its tangent at every point is the same line,
so the tangent slope is also 2.

In this single-variable setting:
- Derivative: 2
- Tangent slope: 2
- Gradient of the one-variable function: 
often written g'(x), which is 2

These are all represented by the same number because there is 
only one input direction: along the x-axis.

A tangent direction vector for the graph in the xy-plane is (1, 2):
move 1 unit horizontally and 2 units vertically. 
Notice this is not the number 2; 
it is a vector whose slope is 2/1 = 2.

This is an important distinction:
    slope = 2
    tangent direction vector = (1, 2)

3. EXAMPLE B: A FUNCTION OF TWO VARIABLES

Now consider

    f(x, y) = 2x + 3y

This function takes two inputs,
x and y, and returns one number.

Its gradient is

    ∇f = (2, 3)

The two components tell us how f changes 
when we change each input separately:
- If x increases by 1 while y stays fixed, f increases by 2.
- If y increases by 1 while x stays fixed, f increases by 3.

The gradient is a vector because there are two input directions.

4. LEVEL LINES AND TANGENT DIRECTIONS

A level line is a set of points where f has a fixed value k:

    2x + 3y = k

Rearranging gives

    y = -(2/3)x + k/3

The slope of every level line is

    -2/3

A tangent direction vector along the line can therefore be

    v = (3, -2)

Its slope is vertical change divided by horizontal change:

    -2/3

The gradient is (2, 3), while the tangent direction is (3, -2).
They are not the same.

Their dot product is

    ∇f · v = (2, 3) · (3, -2)
           = 2(3) + 3(-2)
           = 6 - 6
           = 0

The dot product is zero, so the gradient and tangent direction 
are perpendicular.

5. WHY THE TWO EXAMPLES LOOK DIFFERENT

In Example A, y = 2x + 1 is a graph of a function 
of one variable. Its tangent slope is 2.

In Example B, f(x, y) = 2x + 3y has level lines 2x + 3y = k.
The tangent slope of those level lines is -2/3, 
and the gradient is (2, 3).

These are different geometric questions:
- For y = g(x), we ask: how steep is the graph as x changes? 
The answer is g'(x).
- For f(x, y) = k, we ask: in which directions can we move without
changing f? Those directions are tangent to the level line, 
and the gradient is perpendicular to them.

Do not confuse the graph of y = g(x) with a level line
of a function f(x, y). Both are drawn in the xy-plane,
but they represent different things.

6. THE CHAIN-RULE CONNECTION

If we move along a path (x(t), y(t)), the rate at which f changes is

    df/dt = (∂f/∂x)(dx/dt) + (∂f/∂y)(dy/dt)

In vector form:

    df/dt = ∇f · v

where v = (dx/dt, dy/dt) is the velocity/tangent vector of the path.

If we move along a level line, f remains constant. Therefore,

    df/dt = 0

and so

    ∇f · v = 0

This is why the gradient is perpendicular to tangent 
directions of a level line.

FINAL TAKEAWAY

For a one-variable graph y = g(x), 
the derivative g'(x) equals the tangent slope.

For a function of two or more variables, 
the gradient is a vector of partial derivatives. 
When you move along a level curve or surface, 
a tangent direction v satisfies

    ∇f · v = 0

So the gradient is perpendicular to the tangent directions 
of the level set. The derivative and tangent slope are equal
in the one-variable graph setting, but the gradient vector 
and level-set tangent vector have different roles.
"""