""" TUTTE'S THEOREM AND MEAN VALUE WEIGHTS

1. THE PROBLEM: FLATTENING A 3D MESH

A 3D surface mesh is made of vertices, edges, and triangles.
A parameterization assigns each 3D vertex a 2D position (u, v).

The goal is to flatten the surface while preserving which vertices
are connected. Each original triangle becomes a 2D triangle.

A good parameterization should not have flipped triangles or
overlapping triangles. It will usually distort lengths and angles:
flattening a curved surface cannot generally preserve everything.

2. WHAT TUTTE'S THEOREM SAYS

In the setting used here, Tutte's theorem gives a guarantee for
a suitable triangulated disk-like mesh.

The main conditions are:
- The mesh has one boundary loop and no holes. (for the original mesh)
- The mesh graph satisfies the theorem's connectivity assumptions. 
(for the original mesh connectivity)
- Boundary vertices are placed, in their original order, on a
  strictly convex polygon. (for the 2d transformed mesh)
- Each interior vertex is placed at a weighted average of its
  neighboring vertices. (for the Transformed 2D positions)
- Every weight is strictly positive, and the weights at each
  interior vertex sum to 1. (The equations used to 
  calculate the 2D positions)

The key distinction is that the mesh's connectivity stays 
the same during parameterization, but its vertex coordinates 
change from 3D to 2D.
  
Under these conditions, the resulting straight-line drawing is a
valid planar embedding: triangles do not flip or overlap, and
they fill the polygon.

The theorem gives a global guarantee for the whole mesh. It is
stronger than saying that each vertex lies near its neighbors.

3. WHAT DOES A WEIGHTED AVERAGE MEAN?

For an interior vertex i:
 u_i = sum_j(lambda_ij * u_j)

Here:
- u_i is the 2D position of vertex i.
- j ranges over vertices directly connected to i.
- lambda_ij is the weight assigned to neighbor j.

The weights satisfy:

    lambda_ij > 0
    sum_j(lambda_ij) = 1

Because the weights are positive and sum to 1, the result is a
convex combination: the new point lies inside the convex hull of
the neighboring points.

Simple example:
Suppose three neighbors have 2D positions
    u_1 = (0, 0), u_2 = (2, 0), u_3 = (0, 2)
and all weights are 1/3.

Then:
    u_i = (u_1 + u_2 + u_3)/3
        = (2/3, 2/3)

This explains the local averaging rule. By itself, however, this
local fact does not prove that the entire mesh is overlap-free.
Tutte's theorem supplies that global guarantee under its assumptions.

4. WHAT MEAN VALUE WEIGHTS ARE

Mean value weights are one way to choose the positive weights.

For an interior vertex i and neighboring vertex j, the unnormalized
mean value weight is:

    w_ij = [tan(alpha_ij/2) + tan(beta_ij/2)] / length(v_j - v_i)

alpha_ij and beta_ij are the two angles opposite edge ij in the
two triangles sharing that edge. The denominator is the length
of the edge in the original 3D mesh.

Normalize the weights:

    lambda_ij = w_ij / sum_k(w_ik)

This normalization makes all normalized weights sum to 1.

Why are the weights positive?
For nondegenerate triangles, each angle is between 0 and pi.
Each half-angle is between 0 and pi/2, so its tangent is positive.
The edge length is positive too. Therefore w_ij > 0.
Dividing by the sum of positive weights preserves positivity.

So mean value weights meet the two weighting conditions:
- each weight is positive;
- the weights around each interior vertex sum to 1.

5. PRACTICAL EXAMPLE: FLATTENING A 3D TRIANGULATED BOWL PATCH

Imagine a shallow, curved piece of a surface shaped like a bowl,
with a circular rim. It is represented by a triangular mesh.
The patch has one boundary loop and no holes, so it is disk-like.

Step 1 — Original 3D shape
The boundary vertices lie around the rim. Interior vertices sit
at different heights, making the surface curved.

Step 2 — Fix the 2D boundary
Map the rim vertices, in the same order, around a convex 2D polygon.
For example, distribute them around a circle:
    u_k = (cos(theta_k), sin(theta_k))
where theta_k increases around the boundary.

This fixes the outer edge of the flattened patch.

Step 3 — Compute mean value weights
For every interior vertex, calculate the mean value weight to each
neighbor from the two adjacent triangle angles and edge length.
Normalize those weights so they sum to 1.

Step 4 — Solve all interior equations together
For every interior vertex i, impose:
    u_i = sum_j(lambda_ij * u_j)

The boundary positions are already known. The interior positions
are unknown. Collecting the equations for all interior vertices
gives a linear system. Solve it for the 2D coordinates.

Step 5 — Result
The 3D bowl-shaped patch becomes a 2D triangulated polygon.
The mesh connectivity remains the same: every triangle still
connects the same three vertices.

The flattened result is not a bowl any more. It is a planar patch.
Lengths, angles, and areas may change, but, under the theorem's
conditions, triangles do not flip or overlap.

This is the practical meaning of a valid parameterization.

6. WHY TUTTE'S THEOREM + MEAN VALUE WEIGHTS WORK

The reasoning is:

1. The boundary is mapped to a strictly convex polygon.
2. Mean value weights are positive.
3. Normalization makes the weights around each interior vertex
   sum to 1.
4. The interior vertices satisfy the weighted-average equations.
5. Tutte's theorem says that a mesh satisfying these conditions
   has a valid planar embedding.

Therefore, this combination gives a mathematically justified
construction, rather than a method that merely seems to work
on examples.

7. IMPORTANT LIMITATIONS

- The theorem requires suitable mesh connectivity and topology.
- The boundary must be mapped in order to a strictly convex polygon.
- The triangles should be nondegenerate.
(A nondegenerate triangle is a real, 
valid triangle that encloses a positive, 
non-zero area. Simply put, it is a normal 
triangle that you can actually draw, where 
the three corners do not all sit on the exact 
same straight line.)
- This is a guarantee about avoiding flips and overlaps, not about
  preserving all geometric measurements.
- Arbitrary positive-looking formulas are not enough: the actual
  weights and mesh must satisfy the theorem's assumptions.

KEY IDEA

Mean value weights provide suitable local averaging equations.
Tutte's theorem explains why, with the correct mesh and boundary
conditions, solving those equations gives a globally valid
2D parameterization.

"""