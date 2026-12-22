---
type: concept
subject: Geometry processing
---
# Tutte's embedding theorem

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]


*Tutte's theorem and mean value weights*

![[tutte_embedding.png|640]]
*Figure: Tutte's embedding on a small triangulated disc: the boundary vertices (red) are pinned to a convex polygon, and every interior vertex (blue) is moved to the average of its neighbours, a linear system. Tutte's theorem guarantees the result has no flipped or overlapping triangles; mean value weights replace the plain average for better shapes.*

## 1. The problem: flattening a 3D mesh

A 3D surface mesh is made of vertices, edges, and triangles. A parameterization assigns each 3D vertex a 2D position $(u, v)$.

The goal is to flatten the surface while preserving which vertices are connected. Each original triangle becomes a 2D triangle.

A good parameterization should not have flipped triangles or overlapping triangles. It will usually distort lengths and angles: flattening a curved surface cannot generally preserve everything.

## 2. What Tutte's theorem says

In the setting used here, Tutte's theorem gives a guarantee for a suitable triangulated disk-like mesh. The main conditions are:

| Condition | Applies to |
|---|---|
| The mesh has one boundary loop and no holes. | the original mesh |
| The mesh graph satisfies the theorem's connectivity assumptions. | the original mesh connectivity |
| Boundary vertices are placed, in their original order, on a strictly convex polygon. | the 2D transformed mesh |
| Each interior vertex is placed at a weighted average of its neighboring vertices. | the transformed 2D positions |
| Every weight is strictly positive, and the weights at each interior vertex sum to 1. | the equations used to calculate the 2D positions |

The key distinction is that the mesh's connectivity stays the same during parameterization, but its vertex coordinates change from 3D to 2D.

Under these conditions, the resulting straight-line drawing is a valid planar embedding: triangles do not flip or overlap, and they fill the polygon.

> The theorem gives a global guarantee for the whole mesh. It is stronger than saying that each vertex lies near its neighbors.

## 3. What does a weighted average mean?

For an interior vertex $i$:

$$u_i = \sum_j \lambda_{ij}\,u_j$$

Here:

- $u_i$ is the 2D position of vertex $i$.
- $j$ ranges over vertices directly connected to $i$.
- $\lambda_{ij}$ is the weight assigned to neighbor $j$.

The weights satisfy:

$$\lambda_{ij} > 0, \qquad \sum_j \lambda_{ij} = 1$$

Because the weights are positive and sum to 1, the result is a convex combination: the new point lies inside the convex hull of the neighboring points.

**Simple example:** Suppose three neighbors have 2D positions $u_1 = (0, 0)$, $u_2 = (2, 0)$, $u_3 = (0, 2)$ and all weights are 1/3. Then:

$$u_i = \frac{u_1 + u_2 + u_3}{3} = \left(\tfrac23, \tfrac23\right)$$

This explains the local averaging rule. By itself, however, this local fact does not prove that the entire mesh is overlap-free. Tutte's theorem supplies that global guarantee under its assumptions.

## 4. What mean value weights are

Mean value weights are one way to choose the positive weights. For an interior vertex $i$ and neighboring vertex $j$, the unnormalized mean value weight is:

$$w_{ij} = \frac{\tan(\alpha_{ij}/2) + \tan(\beta_{ij}/2)}{\|v_j - v_i\|}$$

$\alpha_{ij}$ and $\beta_{ij}$ are the two angles opposite edge $ij$ in the two triangles sharing that edge. The denominator is the length of the edge in the original 3D mesh.

Normalize the weights:

$$\lambda_{ij} = \frac{w_{ij}}{\sum_k w_{ik}}$$

This normalization makes all normalized weights sum to 1.

**Why are the weights positive?** For nondegenerate triangles, each angle is between 0 and $\pi$. Each half-angle is between 0 and $\pi/2$, so its tangent is positive. The edge length is positive too. Therefore $w_{ij} > 0$. Dividing by the sum of positive weights preserves positivity.

So mean value weights meet the two weighting conditions:

- each weight is positive;
- the weights around each interior vertex sum to 1.

## 5. Practical example: flattening a 3D triangulated bowl patch

Imagine a shallow, curved piece of a surface shaped like a bowl, with a circular rim. It is represented by a triangular mesh. The patch has one boundary loop and no holes, so it is disk-like.

1. **Original 3D shape.** The boundary vertices lie around the rim. Interior vertices sit at different heights, making the surface curved.
2. **Fix the 2D boundary.** Map the rim vertices, in the same order, around a convex 2D polygon. For example, distribute them around a circle: $u_k = (\cos\theta_k, \sin\theta_k)$, where $\theta_k$ increases around the boundary. This fixes the outer edge of the flattened patch.
3. **Compute mean value weights.** For every interior vertex, calculate the mean value weight to each neighbor from the two adjacent triangle angles and edge length. Normalize those weights so they sum to 1.
4. **Solve all interior equations together.** For every interior vertex $i$, impose $u_i = \sum_j \lambda_{ij}\,u_j$. The boundary positions are already known. The interior positions are unknown. Collecting the equations for all interior vertices gives a linear system. Solve it for the 2D coordinates.
5. **Result.** The 3D bowl-shaped patch becomes a 2D triangulated polygon. The mesh connectivity remains the same: every triangle still connects the same three vertices.

The flattened result is not a bowl any more. It is a planar patch. Lengths, angles, and areas may change, but, under the theorem's conditions, triangles do not flip or overlap. This is the practical meaning of a valid parameterization.

## 6. Why Tutte's theorem + mean value weights work

The reasoning is:

1. The boundary is mapped to a strictly convex polygon.
2. Mean value weights are positive.
3. Normalization makes the weights around each interior vertex sum to 1.
4. The interior vertices satisfy the weighted-average equations.
5. Tutte's theorem says that a mesh satisfying these conditions has a valid planar embedding.

Therefore, this combination gives a mathematically justified construction, rather than a method that merely seems to work on examples.

## 7. Important limitations

- The theorem requires suitable mesh connectivity and topology.
- The boundary must be mapped in order to a strictly convex polygon.
- The triangles should be nondegenerate. (A nondegenerate triangle is a real, valid triangle that encloses a positive, non-zero area. Simply put, it is a normal triangle that you can actually draw, where the three corners do not all sit on the exact same straight line.)
- This is a guarantee about avoiding flips and overlaps, not about preserving all geometric measurements.
- Arbitrary positive-looking formulas are not enough: the actual weights and mesh must satisfy the theorem's assumptions.

## Key idea

> Mean value weights provide suitable local averaging equations. Tutte's theorem explains why, with the correct mesh and boundary conditions, solving those equations gives a globally valid 2D parameterization.

