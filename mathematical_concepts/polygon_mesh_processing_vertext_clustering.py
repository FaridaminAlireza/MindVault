"""
===============================================================================
       MATHEMATICAL FOUNDATIONS OF THE QUADRIC ERROR METRIC (QEM)
===============================================================================
A Comprehensive Guide to Surface Simplification, Geometric Error Formulation, 
                  and Linear Matrix Optimization
===============================================================================

This document synthesizes the geometric intuition, mathematical derivation, 
algebraic proofs, and optimization algorithms behind the Quadric Error Metric (QEM), 
a cornerstone concept in 3D computer graphics and mesh simplification.

-------------------------------------------------------------------------------
TABLE OF CONTENTS
-------------------------------------------------------------------------------
1. Geometric Background & The Surface Assumption
2. The Supporting Plane: Geometry and the Offset Scalar (d_i)
3. Measuring Distance to a Supporting Plane
4. The Homogeneous Coordinate Trick & Matrix Derivation
5. Grouping Geometry: The Distributive Property and Matrix Factoring
6. Understanding the Quadratic Form
7. The Optimization Algorithm: Solving for the Minimum Error Vertex
8. Edge Cases and Fallback Strategies

===============================================================================
1. GEOMETRIC BACKGROUND & THE SURFACE ASSUMPTION
===============================================================================
When reducing the complexity of a 3D mesh (vertex clustering or edge collapse), 
an algorithm groups several adjacent triangles inside a local spatial cell 
(an epsilon-cell) and merges them into a single representative vertex. To prevent 
sharp structural features (like crisp edges or sharp corners) from melting or 
blunting during this process, mesh processing frameworks rely on a crucial 
topological assumption:

  "Either the associated normal cone has a small opening angle (totally flat) 
   or the patch can be split into a small number of sectors for which the 
   normal cone has a small opening angle."

Breaking down this concept:
- Normal Cone: Take all the normal vectors (perpendicular arrows) of the 
  triangles in a cluster, align their tails at the origin (0,0,0), and find 
  the tightest enclosing cone. The width of this cone is its opening angle.
- Flat Surface (Case 1): If the opening angle is small, all triangles face 
  nearly the exact same direction. The patch is smooth or completely flat.
- Sharp Feature (Case 2): If the opening angle is wide, the surface bends 
  sharply. However, if the patch can be split into a small number of distinct 
  sectors (each with a small internal opening angle), it indicates a clean, 
  piecewise-flat feature:
    * 2 Sectors: A sharp crease or ridge line (e.g., a roof ridge).
    * 3+ Sectors: A sharp corner or apex (e.g., the corner of a cube).

By analyzing these configurations, the algorithm can calculate exactly where 
flat surfaces intersect in space (Tangent Plane Intersection), placing the 
newly simplified vertex precisely on the crisp edge or corner.

===============================================================================
2. THE SUPPORTING PLANE: GEOMETRY AND THE OFFSET SCALAR (d_i)
===============================================================================
Let a single triangle inside a cell be denoted by t_i. Every triangle sits on an 
infinite, flat, invisible geometric sheet known as its supporting plane (P_i).
To mathematically define this infinite plane, we use two parameters:
  - x_i: An arbitrary vertex belonging to the triangle (acting as a point on the plane).
  - n_i: The unit normal vector of the triangle (a vector of length 1 pointing 
         perfectly perpendicular to the triangle surface).

The text defines a scalar parameter d_i as:
  d_i = n_i^T * x_i   (which is the vector dot product: n_i . x_i)

--- PROOF / GEOMETRIC EXPLANATION: WHY d_i IS THE ORIGIN OFFSET DISTANCE ---
The shortest, most direct distance from the absolute origin of our world (0,0,0) 
to any infinite plane is always a straight line that strikes the plane at a 
perfect 90-degree right angle. Because the unit normal vector n_i is already 
defined as perpendicular to the plane, this path of shortest distance runs 
perfectly parallel to the direction of n_i.

Now, imagine drawing a vector arrow x_i from the origin (0,0,0) directly to our 
triangle vertex on the plane. This vector x_i can point at any arbitrary, skewed 
diagonal angle. 

By applying a standard vector projection, taking the dot product of any vector 
with a unit normal vector calculates the scalar projection. This extracts how 
far that vector extends exclusively along the normal's direction.

Geometrically, this forms a right-angled triangle where:
  - The hypotenuse is the length of the diagonal vector ||x_i||.
  - The angle between x_i and n_i is theta.
  - The adjacent side is the perpendicular path running directly to the plane.

Using basic trigonometry:
  Shortest Perpendicular Distance = ||x_i|| * cos(theta)

By the algebraic definition of the dot product:
  n_i^T * x_i = ||n_i|| * ||x_i|| * cos(theta)

Because n_i is a unit vector, its magnitude is exactly 1 (||n_i|| = 1). Substituting 
this value yields:
  n_i^T * x_i = (1) * ||x_i|| * cos(theta) = ||x_i|| * cos(theta)

Therefore:
  d_i = n_i^T * x_i represents the absolute perpendicular distance from the 
  origin (0,0,0) to the infinite plane P_i. 
  
  Note on Directionality: If d_i is positive, the plane is located in the direction 
  n_i points; if negative, it lies in the opposite direction. Thus, d_i serves 
  as the signed coordinate offset of the plane relative to the origin.

===============================================================================
3. MEASURING DISTANCE TO A SUPPORTING PLANE
===============================================================================
Now, let us introduce a completely random test point x floating anywhere in 3D 
space. We want to measure the perpendicular distance from this point x to our 
infinite plane P_i.

We can think of this by breaking down coordinates into a shared directional axis (n_i):
  1. The term (n_i^T * x) projects the test point x onto the normal axis, calculating 
     how far x is from the origin (0,0,0) in that perpendicular direction.
  2. The term d_i tells us how far the plane itself is from the origin along that axis.

Subtracting these two values yields the net perpendicular distance between the 
point x and the plane P_i:
  dist(x, P_i) = n_i^T * x - d_i

To compute the squared distance (ensuring the error metric is always positive, 
whether the point hovers above or below the plane), we square the entire expression:
  dist^2(x, P_i) = (n_i^T * x - d_i)^2

===============================================================================
4. THE HOMOGENEOUS COORDINATE TRICK & MATRIX DERIVATION
===============================================================================
Evaluating the expression (n_i^T * x - d_i)^2 directly across millions of 
triangles is highly inefficient because it requires separate vector multiplication, 
scalar subtraction, and squaring operations for every point evaluated.

To compress this into a single, highly optimized matrix operation, the QEM algorithm 
deploys homogeneous coordinates, transforming standard 3D spatial problems into 4D 
projective space vector math.

We define two 4-dimensional vectors (indicated by the bars over the variables):
  - x_bar = (x, 1)      -> The 3D point vector with a trailing 1 appended: (x, y, z, 1)
  - n_bar_i = (n_i, -d_i) -> The 3D unit normal with the negative plane offset 
                            appended: (n_x, n_y, n_z, -d_i)

Let us compute the 4D vector dot product (n_bar_i^T * x_bar):
  n_bar_i^T * x_bar = (n_x * x) + (n_y * y) + (n_z * z) + (-d_i * 1)
                    = (n_i^T * x) - d_i

The subtraction is automatically handled inside the dot product structure. Consequently, 
the squared distance can be elegantly rewritten as:
  dist^2(x, P_i) = (n_bar_i^T * x_bar)^2

--- PROOF: CONVERTING THE SQUARED VECTOR TO A QUADRATIC MATRIX SANDWICH ---
By linear algebra matrix distribution laws, squaring a scalar dot product vector 
is identical to multiplying the vector transpose sequence. We can re-associate 
the terms as follows:
  (n_bar_i^T * x_bar)^2 = (n_bar_i^T * x_bar) * (n_bar_i^T * x_bar)

Since the dot product of two vectors commutes and can be re-ordered via transpose 
manipulation (knowing that a scalar transposed is just itself, so n_bar_i^T * x_bar 
is equal to x_bar^T * n_bar_i):
  (n_bar_i^T * x_bar) * (n_bar_i^T * x_bar) = (x_bar^T * n_bar_i) * (n_bar_i^T * x_bar)

By applying associative groupings, we pull the x_bar vectors to the outer boundaries:
  = x_bar^T * (n_bar_i * n_bar_i^T) * x_bar

Look closely at the inner term: (n_bar_i * n_bar_i^T). Multiplying a 4x1 column 
vector by a 1x4 row vector results in a symmetric, 4x4 matrix grid. We define 
this matrix as Q_i:
  Q_i = n_bar_i * n_bar_i^T

This 4x4 matrix Q_i represents the complete, immutable geometric signature of 
that specific triangle plane. The final squared distance formula becomes:
  dist^2(x, P_i) = x_bar^T * Q_i * x_bar

===============================================================================
5. GROUPING GEOMETRY: THE DISTRIBUTIVE PROPERTY AND MATRIX FACTORING
===============================================================================
When collapsing a local mesh region containing several triangles, our goal is to 
find a singular vertex location x that minimizes the total squared distance to 
ALL triangles within that cluster simultaneously.

Let a cluster contain k triangles. The Total Error is the sum of squared distances:
  Total Error = dist^2(x, P_1) + dist^2(x, P_2) + ... + dist^2(x, P_k)

Substituting our matrix sandwich derivation into each individual term:
  Total Error = (x_bar^T * Q_1 * x_bar) + (x_bar^T * Q_2 * x_bar) + ... + (x_bar^T * Q_k * x_bar)

Notice that every single expression is bound by the exact same test point vectors: 
x_bar^T on the left and x_bar on the right. Because matrix multiplication distributes 
cleanly over addition, we can factor out x_bar^T and x_bar to the outer boundaries:
  Total Error = x_bar^T * (Q_1 + Q_2 + ... + Q_k) * x_bar

By pre-calculating the sum of all individual 4x4 matrices inside the cell and 
storing them in a single aggregated 4x4 matrix, Q_total:
  Q_total = Q_1 + Q_2 + ... + Q_k

The entire multi-plane error assessment condenses into a single operation:
  Total Error = x_bar^T * Q_total * x_bar

This is the core computational efficiency of QEM: whether a spatial cell contains 
3 triangles or 3,000 triangles, their geometric profiles merge into one fixed-size 
4x4 matrix. Candidate vertex locations can be evaluated instantly without re-looping 
through individual triangles.

===============================================================================
6. UNDERSTANDING THE QUADRATIC FORM
===============================================================================
An equation structured as (x^T * A * x) is called a Quadratic Form. It dictates 
an algebraic expression where every term has a combined degree of exactly two 
(e.g., x^2, y^2, or xy), containing no isolated linear variables or independent 
constants.

The total error matrix Q_total forms a positive semi-definite quadratic form. 
Geometrically, plotting this multi-dimensional equation generates a continuous, 
smooth 3D bowl shape (an elliptic paraboloid) floating in space. 

The height of this bowl at any given coordinate represents the total geometric 
distortion (error) introduced if the new vertex is placed there. Because the 
quadratic form represents an upward-curving bowl, it is mathematically guaranteed 
to possess a single, distinct global minimum point—the absolute lowest bottom 
of the bowl, which represents our optimal feature-preserving vertex position.

===============================================================================
7. THE OPTIMIZATION ALGORITHM: SOLVING FOR THE MINIMUM ERROR VERTEX
===============================================================================
To find the absolute best coordinate x* = (x, y, z) that minimizes the Total Error, 
we use calculus: take the derivative (gradient), set it to zero, and isolate x.

First, let's unpack the combined 4x4 Q_total matrix into distinct structural blocks, 
separating the 3D spatial properties from the 1D scaling factors:

  Q_total = [  A_3x3    b_3x1  ]
            [  b^T_1x3   c_1x1  ]

Where:
  - A: A 3x3 symmetric matrix summarizing face orientations.
  - b: A 3x1 column vector tracking shifted plane offsets.
  - c: A 1x1 scalar tracking the combined squared distances to the origin.

Expanding the homogeneous matrix sandwich x_bar^T * Q_total * x_bar using these 
fractional blocks (recalling that x_bar = (x, 1)) transforms the 4D matrix 
multiplication back into a standard 3D vector-quadratic polynomial equation:
  Total Error(x) = x^T * A * x + 2 * b^T * x + c

Now, we execute the optimization tracking steps:

Step 1: Compute the Gradient
  Take the partial derivatives of the error function with respect to the spatial 
  coordinates x, y, and z. The gradient vector (nabla) of a quadratic form is:
    nabla(Total Error) = 2 * A * x + 2 * b

Step 2: Set the Gradient to Zero
  To locate the absolute absolute minimum point (the bottom of the error bowl), 
  set the directional derivative to zero:
    2 * A * x + 2 * b = 0
    A * x + b = 0
    A * x = -b

Step 3: Solve the Linear System
  This results in a fundamental system of 3 linear equations with 3 variables 
  (x, y, z). To isolate the optimal position x*, we compute the inverse of 
  matrix A:
    x* = -A^-1 * b

By running a fast matrix inversion or using Cramer's Rule / Gaussian Elimination 
on the 3x3 matrix A, the algorithm calculates the exact 3D coordinates where 
the new vertex should be placed to minimize geometric error.

===============================================================================
8. EDGE CASES AND FALLBACK STRATEGIES
===============================================================================
In practical mesh processing, the matrix A is not always invertible. The 3x3 matrix 
A lacks a valid inverse if its determinant equals zero (det(A) = 0), indicating 
a singular matrix.

When does this happen geometrically?
  If all the original triangles clustered inside the cell are perfectly parallel 
  or completely co-planar (flat), there isn't a single, unique intersection point 
  that minimizes error. Instead, there is an entire infinite plane of optimal 
  solutions, causing the matrix inversion step to fail due to division by zero.

Fallback Strategies:
  If matrix A is found to be non-invertible or numerically unstable (low determinant):
  1. Boundary Evaluation: The algorithm abandons the gradient calculation and 
     evaluates the Total Error equation (x_bar^T * Q_total * x_bar) directly at 
     the original endpoints of the edge being collapsed (v_1, v_2) and its 
     midpoint ((v_1 + v_2) / 2).
  2. Optimal Selection: It explicitly compares these three discrete error values 
     and snaps the final vertex position to whichever coordinate yields the lowest 
     geometric distortion.

This dual-path optimization architecture ensures that QEM remains perfectly robust, 
reconstructing crisp, sharp corners when tangent surfaces intersect, while falling 
back safely to midpoint snapping across uniform flat regions.
===============================================================================

"""