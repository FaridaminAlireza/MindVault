"""
GRADIENT, TANGENT DIRECTIONS, AND THE ZERO DOT PRODUCT

1. THE MAIN IDEA

Suppose a function f assigns a number to each point in space.

A level set contains all points where the function has
the same value:

    f(x, y) = k

The number k is fixed for one particular level set. 
Changing k usually gives a different curve, surface,
or higher-dimensional set.

If we move along one level set, the value of f does not change. 
Therefore, the instantaneous rate of change of f in a tangent
direction is zero.

The key rule is:

    gradient of f · tangent direction = 0

In symbols:

    ∇f · v = 0

This means that the gradient is perpendicular to every 
tangent direction to the level set, provided the gradient
is nonzero and the level set is smooth at the point.

2. WHAT THE GRADIENT MEANS

For a function of two variables, f(x, y), the gradient is

    ∇f = (∂f/∂x, ∂f/∂y)

For a function of three variables, f(x, y, z), it is

    ∇f = (∂f/∂x, ∂f/∂y, ∂f/∂z)

In general, the gradient contains all the first partial derivatives.

The gradient points in the direction of the function's steepest
local increase. It is also normal (perpendicular) to the level set.

A tangent vector points along the level set. 
Moving in a tangent direction keeps the function value unchanged,
at least instantaneously.

3. TWO-DIMENSIONAL EXAMPLE: A STRAIGHT LINE

Consider

    f(x, y) = 2x + 3y

Its level sets are

    2x + 3y = k

For example:

    k = 6:   2x + 3y = 6
    k = 9:   2x + 3y = 9
    k = 12:  2x + 3y = 12

These are different parallel lines. Changing k moves the line,
but does not change its orientation.

The gradient is

    ∇f = (2, 3)

It is the same everywhere because the partial derivatives are constant.

A tangent direction is

    v = (3, -2)

Why does this direction run along each line?
The change in 2x + 3y for a movement of (3, -2) is

    2(3) + 3(-2) = 6 - 6 = 0

The dot product confirms this:

    ∇f · v = (2, 3) · (3, -2)
           = 2(3) + 3(-2)
           = 0

So (3, -2) is perpendicular to the gradient (2, 3) 
and parallel to every level line.

IMPORTANT: The same tangent direction works for 
every k in this example because f is linear and
all its level sets are parallel straight lines.
The lines are in different positions, 
but have the same orientation.

4. WHY A ZERO DOT PRODUCT MEANS PERPENDICULAR

For two vectors a and b,

    a · b = |a| |b| cos(theta)

where theta is the angle between them.

If both vectors are nonzero and their dot product is zero, 
then cos(theta) = 0

so the angle is 90 degrees. 
Therefore, the vectors are perpendicular.

For our example, (2, 3) · (3, -2) = 0

which shows that the gradient and
tangent direction are perpendicular.

5. WHY THE DOT PRODUCT IS ZERO: THE CHAIN RULE

Imagine moving along a curve, with position
    x(t) = (x(t), y(t))

The velocity vector is the direction and rate of movement:
    v = (dx/dt, dy/dt)

Suppose the curve stays on a level set, 
so f has the constant value k. Then

    f(x(t), y(t)) = k

Because k does not change, 
its derivative with respect to t is zero:

    d f/dt = 0

By the multivariable chain rule,

    d f/dt = (∂f/∂x)(dx/dt) + (∂f/∂y)(dy/dt)

This is exactly the dot product of the gradient and the velocity:

    d f/dt = ∇f · v

Therefore,

    ∇f · v = 0

This is the general reason behind the rule.
It is not a coincidence specific to the example.

6. THREE-DIMENSIONAL EXAMPLE: A PLANE

Consider

    f(x, y, z) = 2x + 3y + 4z

Its level surfaces satisfy

    2x + 3y + 4z = k

Each level set is a plane.

The gradient is

    ∇f = (2, 3, 4)

A plane has two independent tangent directions.
The gradient is perpendicular to both of them.

For example, choose

    v1 = (3, -2, 0)
    v2 = (2, 0, -1)

Check the first direction:

    (2, 3, 4) · (3, -2, 0)
    = 2(3) + 3(-2) + 4(0)
    = 6 - 6 + 0
    = 0

Check the second direction:

    (2, 3, 4) · (2, 0, -1)
    = 2(2) + 3(0) + 4(-1)
    = 4 + 0 - 4
    = 0

Both directions lie along the plane: 
moving in either direction does not change 2x + 3y + 4z.

Unlike a line in 2D, a plane in 3D has 
more than one independent tangent direction. 
The gradient is perpendicular to all 
tangent directions in the plane.

7. DOES THE SAME TANGENT DIRECTION WORK FOR EVERY LEVEL SET?

Not always. It does for the linear examples above, 
but not generally for nonlinear functions.

Consider

    f(x, y) = x^2 + y^2

The level sets are

    x^2 + y^2 = k

For positive k, these are circles centered at the origin.

The gradient is

    ∇f = (2x, 2y)

Unlike the earlier example, 
the gradient depends on the point (x, y).

At the point (r, 0), a tangent direction to the circle is

    v = (0, 1)

The gradient there is (2r, 0), so

    (2r, 0) · (0, 1) = 0

At the point (0, r), a tangent direction is

    v = (1, 0)

The gradient there is (0, 2r), so

    (0, 2r) · (1, 0) = 0

The tangent direction changes as we move around the circle. 
The direction also depends on the location on the level set.

For circles of different radii, 
the gradient's magnitude changes, but at corresponding points 
the tangent orientation is the same.
In general, for nonlinear functions, tangent directions vary 
with position, although special symmetries can make some directions
repeat.

8. GENERALIZATION TO N DIMENSIONS

For a function of n variables,

    f(x1, x2, ..., xn)

a level set is defined by

    f(x1, x2, ..., xn) = k

The gradient is

    ∇f = (∂f/∂x1, ∂f/∂x2, ..., ∂f/∂xn)

A tangent direction is

    v = (v1, v2, ..., vn)

The dot-product condition becomes

    ∇f · v = 0

Expanded:

    (∂f/∂x1)v1 + (∂f/∂x2)v2 + ... + (∂f/∂xn)vn = 0

This says that the gradient is perpendicular to every 
tangent direction along which the function remains constant.

The same chain-rule argument proves it in any number of dimensions:

    d f/dt = ∇f · v = 0

9. HOW THE GEOMETRY CHANGES WITH DIMENSION

In 2D:
- A regular level set is usually a curve.
- There is one independent tangent direction.
- The gradient is perpendicular to the tangent direction.

In 3D:
- A regular level set is usually a surface.
- There are two independent tangent directions.
- The gradient is perpendicular to both, 
and therefore to the tangent plane.

In 4D:
- A regular level set is usually a 3D hypersurface.
- There are three independent tangent directions.
- The gradient is perpendicular to all of them.

In n dimensions:
- A regular level set is usually an (n - 1)-dimensional hypersurface.
- It has n - 1 independent tangent directions.
- The gradient is perpendicular to every tangent direction.

These descriptions assume the gradient is nonzero at the point.
If the gradient is zero, the usual perpendicular-gradient conclusion 
may not identify a unique normal direction.

10. THE KEY DISTINCTIONS TO REMEMBER

Gradient:
- A vector of partial derivatives.
- Points in the direction of steepest local increase.
- Is perpendicular to the level set at a regular point.

Tangent vector:
- Points along the curve, surface, or hypersurface.
- Describes a direction in which you can move 
while remaining on the level set, at least locally.

Dot product equals zero:
- Means the two vectors are perpendicular, provided they are nonzero.
- Here, it expresses that the function has zero instantaneous 
change along a tangent direction.

Linear versus nonlinear functions:
- For a linear function such as f(x, y) = 2x + 3y, 
the gradient is constant and all level lines are parallel. 
The same tangent direction works for every level line.

- For a nonlinear function such as f(x, y) = x^2 + y^2, 
the gradient usually changes with position, 
and tangent directions generally change along the level set.

11. LINKS TO ILLUSTRATIONS

Gradient perpendicular to contour lines:
https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient

Khan Academy material on the gradient and level curves:
https://www.khanacademy.org/math/multivariable-calculus

Search for a visual of a gradient perpendicular to a level curve:
https://www.google.com/search?tbm=isch&q=gradient+perpendicular+to+level+curve+tangent+vector

Search for a 3D plane and its normal vector:
https://www.google.com/search?tbm=isch&q=3D+plane+normal+vector+two+tangent+vectors

Search for contour circles and gradient vectors:
https://www.google.com/search?tbm=isch&q=contour+plot+gradient+vectors+concentric+circles

FINAL SUMMARY
A level set consists of points where f has a constant value. 
Moving along the level set does not change f. 
By the chain rule, the rate of change is the gradient dotted with
the tangent direction. Since that rate is zero,

    ∇f · v = 0

Therefore, at a regular point, the gradient is perpendicular 
to all tangent directions. This works in 2D, 3D, and n dimensions.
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