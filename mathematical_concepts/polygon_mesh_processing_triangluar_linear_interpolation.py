"""
Triangle Linear Interpolation: 
Basis Functions and Gradients


1. What are we trying to calculate?
-----------------------------------
A triangle has three vertices: i, j, and k.

Each vertex may have a known value.
For example, these values might be temperatures.

We want to estimate the value anywhere inside
the triangle, not only at its vertices.

Linear interpolation provides this estimate.

2. Why define basis functions?
------------------------------
We define one basis function for each vertex.

phi_i represents the contribution associated with vertex i.
phi_j represents the contribution associated with vertex j.
phi_k represents the contribution associated with vertex k.

Each basis function has a special property.

At vertex i:
    phi_i = 1, phi_j = 0, phi_k = 0

At vertex j:
    phi_i = 0, phi_j = 1, phi_k = 0

At vertex k:
    phi_i = 0, phi_j = 0, phi_k = 1

These properties let us reconstruct values inside
the triangle from the values at its vertices.

For example, suppose the vertex values are:
    value at i = 10
    value at j = 20
    value at k = 30

The interpolated value is:
    f(x,y) = 10 phi_i + 20 phi_j + 30 phi_k

At vertex i, the basis functions are 1, 0, and 0.
So the formula returns 10, as required.

At interior points, the three basis functions
determine how much each vertex contributes.

For linear interpolation inside a triangle:
    phi_i + phi_j + phi_k = 1

3. What does one basis function mean?
-------------------------------------
Focus on phi_i, the basis function for vertex i.

At vertex i:
    phi_i = 1

At vertices j and k:
    phi_i = 0

Along the opposite edge jk:
    phi_i = 0 everywhere on that edge

Moving from edge jk toward vertex i:
    phi_i increases from 0 to 1

Because the function is linear, the increase
is uniform in the perpendicular direction.

4. What are level lines?
------------------------
A level line connects points where a function
has the same value.

For phi_i, examples include:
    phi_i = 0
    phi_i = 0.5
    phi_i = 0.8

The line where phi_i = 0 is the opposite edge jk.

The line where phi_i = 0.5 lies halfway
between edge jk and vertex i, measured perpendicularly.

The line where phi_i = 0.8 lies closer to vertex i.

These are imaginary lines used to understand
how the function changes. They are not extra
edges in the triangle mesh.

For a linear basis function, its level lines
are parallel to the opposite edge jk.

5. Why is the gradient perpendicular to level lines?
----------------------------------------------------
Along a level line, the function value stays constant.

Across the level lines, the function value changes.

The gradient points in the direction of
the greatest increase in the function.

Therefore, the gradient is perpendicular
to the level lines.

Since the level lines of phi_i are parallel
to edge jk, grad(phi_i) is perpendicular to jk.

The same reasoning applies to all three vertices:
    grad(phi_i) is perpendicular to edge jk
    grad(phi_j) is perpendicular to edge ik
    grad(phi_k) is perpendicular to edge ij

6. The gradient vector for phi_i
--------------------------------
The formula is:
grad(phi_i) = 1/(2 A_T) * (Y_j - Y_k, X_k - X_j)

Here:
    A_T is the triangle's area
    X_j, Y_j are the coordinates of vertex j
    X_k, Y_k are the coordinates of vertex k

The vector in the numerator is:
    v = (Y_j - Y_k, X_k - X_j)

This vector is perpendicular to edge jk.

Why? The edge vector from k to j is:

    e = (X_j - X_k, Y_j - Y_k)

The dot product of e and v is zero:

    (X_j - X_k)(Y_j - Y_k)
  + (Y_j - Y_k)(X_k - X_j) = 0

The two terms cancel, so the vectors
are perpendicular.

7. The numerator's length is the opposite edge length
------------------------------------------------------
The magnitude of v is:

    |v| = sqrt((Y_j - Y_k)^2 + (X_k - X_j)^2)

This is exactly the length of edge jk.

Call that edge length b:

    b = sqrt((Y_j - Y_k)^2 + (X_k - X_j)^2)

So the numerator vector has two useful properties:
    Its direction is perpendicular to edge jk.
    Its length is the length b of edge jk.

So to get the unitless gradient, 
we need to: 1, divide (Y_j - Y_k, X_k - X_j) by b.
2, divide by h


8. Find the gradient magnitude
------------------------------------------
Let h be the perpendicular height from vertex i
to the opposite edge jk.

The basis function changes from 0 to 1
over this perpendicular distance h.

So its rate of change is:
change in phi_i / distance = (1 - 0)/h

Therefore: |grad(phi_i)| = 1/h
The graident magnitude equal 1/height

The triangle area formula is:
A_T = (1/2) b h
Multiply by 2: 2 A_T = b h
Rearrange: h = 2 A_T / b
Take the reciprocal: 1/h = b/(2 A_T)
Therefore: |grad(phi_i)| = b/(2 A_T) = 1/h

This explains why twice the area appears
in the denominator of the gradient formula.

Since b is length of (Y_j - Y_k, X_k - X_j),
we also need to divide by b to make a unit normal.
Therefore b in b/(2 A_T), will be cancelled out, 
and we get the denumerator 1/(2 A_T).

10. A numerical example
-----------------------
Suppose the triangle has vertices:

    j = (0,0)
    k = (4,0)
    i = (0,3)

The opposite edge jk is horizontal.
Its length is b = 4.
The perpendicular height is h = 3.
The area is: A_T = (1/2)(4)(3) = 6
Therefore: 2 A_T = 12
The basis function phi_i changes from 0 to 1
over a perpendicular distance of 3.

So its gradient magnitude is: |grad(phi_i)| = 1/3
Using the edge-length formula gives the same result:
|grad(phi_i)| = b/(2 A_T) = 4/12 = 1/3

For this particular triangle, the gradient points
straight upward, so: grad(phi_i) = (0, 1/3)

11. Where the matrix comes from
-------------------------------
Each basis-function gradient is calculated
from the coordinates of the opposite edge.

For vertex i, opposite edge jk:

    grad(phi_i) = 1/(2 A_T) * (Y_j - Y_k, X_k - X_j)

For vertex j, opposite edge ik:

    grad(phi_j) = 1/(2 A_T) * (Y_k - Y_i, X_i - X_k)

For vertex k, opposite edge ij:

    grad(phi_k) = 1/(2 A_T) * (Y_i - Y_j, X_j - X_i)

The exact row/column arrangement depends
on the convention used for the gradient matrix.

The geometric pattern remains the same:
    Use the opposite edge's coordinate differences.
    Rotate those differences to get a perpendicular vector.
    Divide by twice the triangle's area.

The gradient matrix encodes these directions
and magnitudes using the triangle's coordinates.

Gradient of u = (1 / 2A) ×

[ Yj - Yk    Yk - Yi    Yi - Yj ]
[ Xk - Xj    Xi - Xk    Xj - Xi ]

× [ ui ]
  [ uj ]
  [ uk ]

  
Example, 
Consider
i = (0, 3)
j = (0, 0)
k = (4, 0)


The triangle's area is 6.
Therefore, 2A = 12.
Suppose the vertex values are:
ui = 1
uj = 0
uk = 0

Gradient of u = (1 / 12) ×

[ 0 - 0    0 - 3    3 - 0 ]
[ 0 - 4    0 - 0    0 - 0 ]

× [ 1 ]
  [ 0 ]
  [ 0 ]

Only the first column contributes,
because ui = 1 and the others are zero.

Therefore:
Gradient of u = (1 / 12) ×
[  0 ]
[ -4 ]
 = [  0   ]
   [ -1/3 ]

Geometric meaning
- The gradient points downward.
- It is perpendicular to edge jk.
- Its magnitude is 1/3.
- The function changes by 1 over height 3.

We chose these values
ui = 1
uj = 0
uk = 0
to isolate the contribution
of vertex i and understand its gradient.

Important: These values are not mandatory.
They are a convenient choice for studying
one basis function at a time.

To get the gradient at a point inside the triangle, 
we use the values at all three vertices.

Important: For a linear function over a triangle, 
the gradient is constant everywhere inside that triangle. 
So we do not need to specify an interior point to 
calculate it.

The matrix calculates the gradient throughout the triangle,
using the three vertex values.

13. An example of Interpolation
-------------------------------
The formula:

u(x,y) =  ui * phi_i(x,y)
        + uj * phi_j(x,y)
        + uk * phi_k(x,y)

Here:
- ui, uj, uk are the known vertex values.
- phi_i, phi_j, phi_k are the basis functions.
- x, y are the coordinates of the point.

Each basis function determines how much
its vertex contributes to the interpolated value.

Example:

Use our triangle:
i = (0, 3), with ui = 5
j = (0, 0), with uj = 2
k = (4, 0), with uk = 8

We want the value at point P = (1, 1).

The basis functions are:

phi_i(x,y) = y / 3
phi_k(x,y) = x / 4
phi_j(x,y) = 1 - y/3 - x/4

At P = (1, 1):

phi_i = 1/3
phi_k = 1/4
phi_j = 1 - 1/3 - 1/4 = 5/12

The weights add up to 1:
1/3 + 1/4 + 5/12 = 1

Calculate the interpolated value:

u(P) = 5 * (1/3) + 2 * (5/12) + 8 * (1/4)
= 5/3 + 5/6 + 2 = 4.5

Therefore: u(1,1) = 4.5

The intuition:

The point receives contributions 
from all three vertices.

- Vertex i contributes 5 * 1/3.
- Vertex j contributes 2 * 5/12.
- Vertex k contributes 8 * 1/4.

We add these contributions to estimate
the value at point P.

Remember:
The gradient tells us how the value changes.
Interpolation tells us the value at a point.

"""

"""
Gradient in a Triangle -

1. Same Function, Same Gradient

Suppose the vertex values are:

ui = 5
uj = 2
uk = 8

These values define one function, u.

Inside the triangle, u is linear.

Therefore, its gradient is constant.

Near edge ij: gradient of u = G

Near edge jk: gradient of u = G

Near edge ki: gradient of u = G

G represents the same gradient vector.

The gradient does not change position
within this triangle.

2. Different Basis Functions, Different Gradients

Each basis function has different vertex values.

phi_i: values (1, 0, 0)

phi_j: values (0, 1, 0)

phi_k: values (0, 0, 1)

Each basis function defines a different function.

Their gradients are generally different.

Gradient of phi_i:
Perpendicular to opposite edge jk.

Gradient of phi_j:
Perpendicular to opposite edge ki.

Gradient of phi_k:
Perpendicular to opposite edge ij.

Each function changes in a different direction.

Therefore, their gradients are different.

3. How Are These Gradients Connected?

The interpolated function combines the basis functions.

u = ui * phi_i
    + uj * phi_j
    + uk * phi_k

Its gradient combines their gradients.

Gradient of u =
  ui * gradient of phi_i
+ uj * gradient of phi_j
+ uk * gradient of phi_k

The vertex values determine each contribution.

The resulting gradient remains constant
throughout the triangle.

4. Main Takeaway

- Each basis function has its own gradient.
- Each basis-function gradient is constant.
- Their combination gives the gradient of u.
- The gradient of u is also constant.
- These different gradients are not necessarily equal.

"""

"""
The expression (1 - 0) / h is the rate of change
between two extreme points.

1. At one edge, phi_i = 0.
2. At the opposite vertex, phi_i = 1.
3. The perpendicular distance between them is h.

Therefore:
Rate of change = (1 - 0) / h = 1/h

Why is this the gradient magnitude?

The gradient measures the local rate of change
in the direction of steepest increase.

Here, phi_i is linear inside the triangle.
Therefore, its rate of change is constant.

Consequently, the rate between the two extreme
points equals the local gradient magnitude.
|grad(phi_i)| = 1/h

The distinction:
- Rate of change: change in function value
  divided by distance.
- Gradient: vector describing the direction
  and rate of steepest increase.
- Gradient magnitude: the size of that rate.

In this particular case, the gradient points
perpendicular to the opposite edge.

"""

