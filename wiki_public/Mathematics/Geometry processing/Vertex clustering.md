---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_vertext_clustering.py
tags: [math/geometry-processing, level/3-advanced]
---
# Vertex clustering

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_vertext_clustering.py`

> [!warning] Check *(added)*
> Section 6 says the PSD quadric is "guaranteed" a single minimum; that holds only when $A$ is positive **definite** — section 8 itself describes the singular case with infinitely many minima. Section 2 calls $d_i$ an "absolute" distance, though it is signed (as the note then explains).

*Mathematical foundations of the Quadric Error Metric (QEM) — a comprehensive guide to surface simplification, geometric error formulation, and linear matrix optimization*

This document synthesizes the geometric intuition, mathematical derivation, algebraic proofs, and optimization algorithms behind the Quadric Error Metric (QEM), a cornerstone concept in 3D computer graphics and mesh simplification.

**Contents**

1. Geometric Background & The Surface Assumption
2. The Supporting Plane: Geometry and the Offset Scalar ($d_i$)
3. Measuring Distance to a Supporting Plane
4. The Homogeneous Coordinate Trick & Matrix Derivation
5. Grouping Geometry: The Distributive Property and Matrix Factoring
6. Understanding the Quadratic Form
7. The Optimization Algorithm: Solving for the Minimum Error Vertex
8. Edge Cases and Fallback Strategies

---

## 1. Geometric background & the surface assumption

When reducing the complexity of a 3D mesh (vertex clustering or edge collapse), an algorithm groups several adjacent triangles inside a local spatial cell (an epsilon-cell) and merges them into a single representative vertex. To prevent sharp structural features (like crisp edges or sharp corners) from melting or blunting during this process, mesh processing frameworks rely on a crucial topological assumption:

> "Either the associated normal cone has a small opening angle (totally flat) or the patch can be split into a small number of sectors for which the normal cone has a small opening angle."

Breaking down this concept:

- **Normal Cone:** Take all the normal vectors (perpendicular arrows) of the triangles in a cluster, align their tails at the origin (0,0,0), and find the tightest enclosing cone. The width of this cone is its opening angle.
- **Flat Surface (Case 1):** If the opening angle is small, all triangles face nearly the exact same direction. The patch is smooth or completely flat.
- **Sharp Feature (Case 2):** If the opening angle is wide, the surface bends sharply. However, if the patch can be split into a small number of distinct sectors (each with a small internal opening angle), it indicates a clean, piecewise-flat feature:
  - **2 Sectors:** A sharp crease or ridge line (e.g., a roof ridge).
  - **3+ Sectors:** A sharp corner or apex (e.g., the corner of a cube).

By analyzing these configurations, the algorithm can calculate exactly where flat surfaces intersect in space (Tangent Plane Intersection), placing the newly simplified vertex precisely on the crisp edge or corner.

---

## 2. The supporting plane: geometry and the offset scalar (dᵢ)

Let a single triangle inside a cell be denoted by $t_i$. Every triangle sits on an infinite, flat, invisible geometric sheet known as its **supporting plane** ($P_i$). To mathematically define this infinite plane, we use two parameters:

- $x_i$: An arbitrary vertex belonging to the triangle (acting as a point on the plane).
- $n_i$: The unit normal vector of the triangle (a vector of length 1 pointing perfectly perpendicular to the triangle surface).

The text defines a scalar parameter $d_i$ as:

$$d_i = n_i^Tx_i \quad (\text{which is the vector dot product } n_i\cdot x_i)$$

### Proof / geometric explanation: why dᵢ is the origin offset distance

The shortest, most direct distance from the absolute origin of our world (0,0,0) to any infinite plane is always a straight line that strikes the plane at a perfect 90-degree right angle. Because the unit normal vector $n_i$ is already defined as perpendicular to the plane, this path of shortest distance runs perfectly parallel to the direction of $n_i$.

Now, imagine drawing a vector arrow $x_i$ from the origin (0,0,0) directly to our triangle vertex on the plane. This vector $x_i$ can point at any arbitrary, skewed diagonal angle.

By applying a standard vector projection, taking the dot product of any vector with a unit normal vector calculates the scalar projection. This extracts how far that vector extends exclusively along the normal's direction. Geometrically, this forms a right-angled triangle where:

- The hypotenuse is the length of the diagonal vector $\|x_i\|$.
- The angle between $x_i$ and $n_i$ is $\theta$.
- The adjacent side is the perpendicular path running directly to the plane.

Using basic trigonometry:

$$\text{Shortest Perpendicular Distance} = \|x_i\|\cos\theta$$

By the algebraic definition of the dot product:

$$n_i^Tx_i = \|n_i\|\,\|x_i\|\cos\theta$$

Because $n_i$ is a unit vector, its magnitude is exactly 1 ($\|n_i\| = 1$). Substituting this value yields:

$$n_i^Tx_i = (1)\,\|x_i\|\cos\theta = \|x_i\|\cos\theta$$

Therefore, $d_i = n_i^Tx_i$ represents the absolute perpendicular distance from the origin (0,0,0) to the infinite plane $P_i$.

> **Note on directionality:** If $d_i$ is positive, the plane is located in the direction $n_i$ points; if negative, it lies in the opposite direction. Thus, $d_i$ serves as the signed coordinate offset of the plane relative to the origin.

---

## 3. Measuring distance to a supporting plane

Now, let us introduce a completely random test point $x$ floating anywhere in 3D space. We want to measure the perpendicular distance from this point $x$ to our infinite plane $P_i$. We can think of this by breaking down coordinates into a shared directional axis ($n_i$):

1. The term $n_i^Tx$ projects the test point $x$ onto the normal axis, calculating how far $x$ is from the origin (0,0,0) in that perpendicular direction.
2. The term $d_i$ tells us how far the plane itself is from the origin along that axis.

Subtracting these two values yields the net perpendicular distance between the point $x$ and the plane $P_i$:

$$\text{dist}(x, P_i) = n_i^Tx - d_i$$

To compute the squared distance (ensuring the error metric is always positive, whether the point hovers above or below the plane), we square the entire expression:

$$\text{dist}^2(x, P_i) = (n_i^Tx - d_i)^2$$

---

## 4. The homogeneous coordinate trick & matrix derivation

Evaluating the expression $(n_i^Tx - d_i)^2$ directly across millions of triangles is highly inefficient because it requires separate vector multiplication, scalar subtraction, and squaring operations for every point evaluated.

To compress this into a single, highly optimized matrix operation, the QEM algorithm deploys homogeneous coordinates, transforming standard 3D spatial problems into 4D projective space vector math. We define two 4-dimensional vectors (indicated by the bars over the variables):

- $\bar x = (x, 1)$ → The 3D point vector with a trailing 1 appended: $(x, y, z, 1)$
- $\bar n_i = (n_i, -d_i)$ → The 3D unit normal with the negative plane offset appended: $(n_x, n_y, n_z, -d_i)$

Let us compute the 4D vector dot product $\bar n_i^T\bar x$:

$$\bar n_i^T\bar x = n_xx + n_yy + n_zz + (-d_i\cdot1) = n_i^Tx - d_i$$

The subtraction is automatically handled inside the dot product structure. Consequently, the squared distance can be elegantly rewritten as:

$$\text{dist}^2(x, P_i) = (\bar n_i^T\bar x)^2$$

### Proof: converting the squared vector to a quadratic matrix sandwich

By linear algebra matrix distribution laws, squaring a scalar dot product vector is identical to multiplying the vector transpose sequence. We can re-associate the terms as follows:

$$(\bar n_i^T\bar x)^2 = (\bar n_i^T\bar x)(\bar n_i^T\bar x)$$

Since the dot product of two vectors commutes and can be re-ordered via transpose manipulation (knowing that a scalar transposed is just itself, so $\bar n_i^T\bar x$ is equal to $\bar x^T\bar n_i$):

$$(\bar n_i^T\bar x)(\bar n_i^T\bar x) = (\bar x^T\bar n_i)(\bar n_i^T\bar x)$$

By applying associative groupings, we pull the $\bar x$ vectors to the outer boundaries:

$$= \bar x^T(\bar n_i\bar n_i^T)\bar x$$

Look closely at the inner term: $\bar n_i\bar n_i^T$. Multiplying a 4×1 column vector by a 1×4 row vector results in a symmetric, 4×4 matrix grid. We define this matrix as $Q_i$:

$$Q_i = \bar n_i\bar n_i^T$$

This 4×4 matrix $Q_i$ represents the complete, immutable geometric signature of that specific triangle plane. The final squared distance formula becomes:

$$\text{dist}^2(x, P_i) = \bar x^TQ_i\bar x$$

---

## 5. Grouping geometry: the distributive property and matrix factoring

When collapsing a local mesh region containing several triangles, our goal is to find a singular vertex location $x$ that minimizes the total squared distance to ALL triangles within that cluster simultaneously. Let a cluster contain $k$ triangles. The Total Error is the sum of squared distances:

$$\text{Total Error} = \text{dist}^2(x, P_1) + \text{dist}^2(x, P_2) + \dots + \text{dist}^2(x, P_k)$$

Substituting our matrix sandwich derivation into each individual term:

$$\text{Total Error} = \bar x^TQ_1\bar x + \bar x^TQ_2\bar x + \dots + \bar x^TQ_k\bar x$$

Notice that every single expression is bound by the exact same test point vectors: $\bar x^T$ on the left and $\bar x$ on the right. Because matrix multiplication distributes cleanly over addition, we can factor out $\bar x^T$ and $\bar x$ to the outer boundaries:

$$\text{Total Error} = \bar x^T(Q_1 + Q_2 + \dots + Q_k)\bar x$$

By pre-calculating the sum of all individual 4×4 matrices inside the cell and storing them in a single aggregated 4×4 matrix, $Q_{\text{total}} = Q_1 + Q_2 + \dots + Q_k$, the entire multi-plane error assessment condenses into a single operation:

$$\text{Total Error} = \bar x^TQ_{\text{total}}\bar x$$

> This is the core computational efficiency of QEM: whether a spatial cell contains 3 triangles or 3,000 triangles, their geometric profiles merge into one fixed-size 4×4 matrix. Candidate vertex locations can be evaluated instantly without re-looping through individual triangles.

---

## 6. Understanding the quadratic form

An equation structured as $x^TAx$ is called a **Quadratic Form**. It dictates an algebraic expression where every term has a combined degree of exactly two (e.g., $x^2$, $y^2$, or $xy$), containing no isolated linear variables or independent constants.

The total error matrix $Q_{\text{total}}$ forms a positive semi-definite quadratic form. Geometrically, plotting this multi-dimensional equation generates a continuous, smooth 3D bowl shape (an elliptic paraboloid) floating in space.

The height of this bowl at any given coordinate represents the total geometric distortion (error) introduced if the new vertex is placed there. Because the quadratic form represents an upward-curving bowl, it is mathematically guaranteed to possess a single, distinct global minimum point—the absolute lowest bottom of the bowl, which represents our optimal feature-preserving vertex position.

---

## 7. The optimization algorithm: solving for the minimum error vertex

To find the absolute best coordinate $x^* = (x, y, z)$ that minimizes the Total Error, we use calculus: take the derivative (gradient), set it to zero, and isolate $x$.

First, let's unpack the combined 4×4 $Q_{\text{total}}$ matrix into distinct structural blocks, separating the 3D spatial properties from the 1D scaling factors:

$$Q_{\text{total}} = \begin{bmatrix} A_{3\times3} & b_{3\times1} \\ b^T_{1\times3} & c_{1\times1} \end{bmatrix}$$

Where:

- $A$: A 3×3 symmetric matrix summarizing face orientations.
- $b$: A 3×1 column vector tracking shifted plane offsets.
- $c$: A 1×1 scalar tracking the combined squared distances to the origin.

Expanding the homogeneous matrix sandwich $\bar x^TQ_{\text{total}}\bar x$ using these fractional blocks (recalling that $\bar x = (x, 1)$) transforms the 4D matrix multiplication back into a standard 3D vector-quadratic polynomial equation:

$$\text{Total Error}(x) = x^TAx + 2b^Tx + c$$

Now, we execute the optimization tracking steps:

**Step 1: Compute the gradient.** Take the partial derivatives of the error function with respect to the spatial coordinates $x$, $y$, and $z$. The gradient vector of a quadratic form is:

$$\nabla(\text{Total Error}) = 2Ax + 2b$$

**Step 2: Set the gradient to zero.** To locate the absolute minimum point (the bottom of the error bowl), set the directional derivative to zero:

$$2Ax + 2b = 0 \;\Rightarrow\; Ax + b = 0 \;\Rightarrow\; Ax = -b$$

**Step 3: Solve the linear system.** This results in a fundamental system of 3 linear equations with 3 variables $(x, y, z)$. To isolate the optimal position $x^*$, we compute the inverse of matrix $A$:

$$x^* = -A^{-1}b$$

By running a fast matrix inversion or using Cramer's Rule / Gaussian Elimination on the 3×3 matrix $A$, the algorithm calculates the exact 3D coordinates where the new vertex should be placed to minimize geometric error.

---

## 8. Edge cases and fallback strategies

In practical mesh processing, the matrix $A$ is not always invertible. The 3×3 matrix $A$ lacks a valid inverse if its determinant equals zero ($\det(A) = 0$), indicating a singular matrix.

**When does this happen geometrically?** If all the original triangles clustered inside the cell are perfectly parallel or completely co-planar (flat), there isn't a single, unique intersection point that minimizes error. Instead, there is an entire infinite plane of optimal solutions, causing the matrix inversion step to fail due to division by zero.

**Fallback strategies.** If matrix $A$ is found to be non-invertible or numerically unstable (low determinant):

1. **Boundary Evaluation:** The algorithm abandons the gradient calculation and evaluates the Total Error equation ($\bar x^TQ_{\text{total}}\bar x$) directly at the original endpoints of the edge being collapsed ($v_1$, $v_2$) and its midpoint ($(v_1 + v_2)/2$).
2. **Optimal Selection:** It explicitly compares these three discrete error values and snaps the final vertex position to whichever coordinate yields the lowest geometric distortion.

> This dual-path optimization architecture ensures that QEM remains perfectly robust, reconstructing crisp, sharp corners when tangent surfaces intersect, while falling back safely to midpoint snapping across uniform flat regions.

## Topics

[[Derivative]] · [[Determinant]] · [[Dot product]] · [[Gradient]] · [[Polygon meshes]] · [[Quadratic form]]
