---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_conformal_mapping_least_square.py
tags: [math/geometry-processing, level/3-advanced]
---
# Least squares conformal maps (LSCM)

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_conformal_mapping_least_square.py`


*Notes on: geometry, gradients, Jacobians, proofs, triangle meshes, practical example, and related questions*

---

## 0. Big picture

LSCM is a method for flattening a 3D triangular mesh into a 2D plane. The 2D coordinates are usually called **UV coordinates**. Each 3D vertex receives two new coordinates:

- $u$ = horizontal coordinate in the flat plane
- $v$ = vertical coordinate in the flat plane

The mapping is:

$$f(X,Y) = \big(u(X,Y),\; v(X,Y)\big)$$

Here, $X$ and $Y$ are local coordinates inside the plane of an original 3D triangle.

The goal is to preserve angles as much as possible. A mapping that preserves local angles is **conformal**. Conformal mapping allows lengths to change. However, the local stretching must be equal in every direction. For example: one direction may stretch by a factor of 2; another direction must also stretch by 2.

LSCM expresses conformality using gradients. The ideal condition is:

$$\nabla v = R\,\nabla u$$

where $R$ rotates a vector counterclockwise by 90 degrees.

For a general curved mesh, this condition usually cannot hold exactly on every triangle. LSCM therefore minimizes the total squared error:

$$E = \sum_{\text{triangles}} \text{triangle area} \times \text{conformality error}^2$$

The unknowns are all vertex UV coordinates. The method solves for them together, rather than flattening triangles one at a time.

The central chain of ideas is:

```
3D triangular mesh
    -> local 2D coordinates per triangle
    -> gradients of u and v
    -> conformality condition
    -> triangle-wise errors
    -> total least-squares energy
    -> fix two vertices
    -> solve for all UV coordinates
```

---

## 1. What does it mean to preserve angles?

Imagine two directions meeting at a point. Before mapping, their angle is 60 degrees. After mapping, we want their angle to remain 60 degrees.

Their lengths do not need to remain unchanged. For example:

| | Original length | Mapped length |
|---|---|---|
| direction 1 | 1 | 2 |
| direction 2 | 3 | 6 |

Both directions were stretched by factor 2. This is allowed by conformality.

**Conformality means:** local angles are preserved; local scale is the same in every direction.

**It does NOT mean:** all lengths remain unchanged; all areas remain unchanged; the whole surface can flatten without distortion.

A conformal map may change lengths and areas. The scale factor may also vary from point to point.

Within one piecewise-linear triangle, the mapping has a constant Jacobian. Therefore, its local scale is constant inside that individual triangle.

---

## 2. The two coordinate functions

The flat position of a surface point is $f(X,Y) = (u(X,Y), v(X,Y))$. The functions $u$ and $v$ are scalar functions. $u$ tells us the horizontal output coordinate. $v$ tells us the vertical output coordinate.

Their gradients (the mapping gradients) are:

$$\nabla u = (u_X, u_Y), \qquad \nabla v = (v_X, v_Y)$$

where $u_X$ = partial derivative of $u$ with respect to $X$, $u_Y$ = partial derivative of $u$ with respect to $Y$, and likewise for $v_X$, $v_Y$.

Both gradients are vectors in the original triangle's local plane, with coordinates $(X,Y)$.

> **Important:** $\nabla u$ is not the direction of an iso-$u$ line. It is perpendicular to iso-$u$ lines. It points toward the fastest increase of $u$.

An **iso-$u$ line** is a curve where $u$ stays constant. Moving along it produces no change in $u$. For a small movement $\mathbf{d} = (dX, dY)$: change in $u \approx \nabla u \cdot \mathbf{d}$. If $\mathbf{d}$ is tangent to an iso-$u$ line: $\nabla u \cdot \mathbf{d} = 0$. Therefore, the gradient is perpendicular to the direction of an iso-$u$ line. The same reasoning applies to $v$.

> *(remove me)* The gradient magnitude is the maximum rate of change per unit distance. For example: $u$ changes from 0 to 1 while $X$ changes from 0 to 1; change in $u$ / change in $X$ $= (1 - 0)/(1 - 0) = 1$. This is a rate of change, not merely the difference between two endpoint values. The denominator measures positional distance. It converts change in function value into change per unit distance.

---

## 3. Why does conformality use a 90-degree rotation?

The key LSCM condition is $\nabla v = R\,\nabla u$. The rotation matrix is:

$$R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$

Take a general gradient $\nabla u = \begin{bmatrix} a \\ b \end{bmatrix}$. Rotate it:

$$R\,\nabla u = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} a \\ b \end{bmatrix} = \begin{bmatrix} -b \\ a \end{bmatrix}$$

The new vector: has the same magnitude; is perpendicular to the original; is rotated counterclockwise by 90 degrees. Thus, the condition says:

- $\nabla v$ and $\nabla u$ are perpendicular
- $\nabla v$ and $\nabla u$ have equal magnitude

This is the geometric meaning of $\nabla v = R\,\nabla u$. In components:

$$v_X = -u_Y, \qquad v_Y = u_X$$

These are the **Cauchy–Riemann equations** for the chosen orientation convention.

**A simple example:** $u(X,Y) = 2X$, $v(X,Y) = 2Y$. Then $\nabla u = (2, 0)$ and $\nabla v = (0, 2)$. Rotating $\nabla u$ counterclockwise gives $\nabla v$. The map is $(X,Y) \to (2X,2Y)$. It doubles every length. It preserves every angle.

**Another example:** $u(X,Y) = X$, $v(X,Y) = Y$. This is the identity mapping. Both gradients have magnitude 1. They are perpendicular. The map is conformal.

---

## 4. Proof: the gradient condition preserves angles

The mapping is $f(X,Y) = (u(X,Y), v(X,Y))$. Its Jacobian is:

$$J = \begin{bmatrix} u_X & u_Y \\ v_X & v_Y \end{bmatrix}$$

The Jacobian describes how a small input displacement is transformed. From the conformality condition $v_X = -u_Y$, $v_Y = u_X$. Therefore:

$$J = \begin{bmatrix} u_X & u_Y \\ -u_Y & u_X \end{bmatrix}$$

For shorter notation, let $a = u_X$, $b = u_Y$. Then:

$$J = \begin{bmatrix} a & b \\ -b & a \end{bmatrix}, \qquad J^\top = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$$

Multiply:

$$J^\top J = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}\begin{bmatrix} a & b \\ -b & a \end{bmatrix} = \begin{bmatrix} a^2+b^2 & 0 \\ 0 & a^2+b^2 \end{bmatrix}$$

Define $\lambda = \sqrt{a^2 + b^2}$. Then:

$$J^\top J = \lambda^2 I$$

$I$ is the identity matrix. This equation is a mathematical test for local conformality.

**Equal stretching.** Now consider any input direction vector $\mathbf{d}$. After mapping, that direction becomes $J\mathbf{d}$. Its squared length is

$$\lVert J\mathbf{d} \rVert^2 = (J\mathbf{d})^\top(J\mathbf{d}) = \mathbf{d}^\top J^\top J\,\mathbf{d}$$

Substitute $J^\top J = \lambda^2 I$: $\lVert J\mathbf{d} \rVert^2 = \mathbf{d}^\top(\lambda^2 I)\mathbf{d}$. Therefore $\lVert J\mathbf{d} \rVert^2 = \lambda^2 \lVert \mathbf{d} \rVert^2$. Taking square roots:

$$\lVert J\mathbf{d} \rVert = \lambda\,\lVert \mathbf{d} \rVert$$

Every direction is stretched by the same factor $\lambda$.

**Angle preservation.** Take two input directions, $\mathbf{d}_1$ and $\mathbf{d}_2$. The cosine of their original angle is

$$\cos\theta = \frac{\mathbf{d}_1 \cdot \mathbf{d}_2}{\lVert \mathbf{d}_1 \rVert\,\lVert \mathbf{d}_2 \rVert}$$

After mapping, their dot product is $(J\mathbf{d}_1) \cdot (J\mathbf{d}_2) = \mathbf{d}_1^\top J^\top J\,\mathbf{d}_2 = \lambda^2(\mathbf{d}_1 \cdot \mathbf{d}_2)$. Their lengths become $\lVert J\mathbf{d}_1 \rVert = \lambda\lVert \mathbf{d}_1 \rVert$ and $\lVert J\mathbf{d}_2 \rVert = \lambda\lVert \mathbf{d}_2 \rVert$. So the mapped cosine is

$$\cos\theta_{\text{new}} = \frac{\lambda^2(\mathbf{d}_1 \cdot \mathbf{d}_2)}{\lambda\lVert \mathbf{d}_1 \rVert \cdot \lambda\lVert \mathbf{d}_2 \rVert} = \frac{\mathbf{d}_1 \cdot \mathbf{d}_2}{\lVert \mathbf{d}_1 \rVert\,\lVert \mathbf{d}_2 \rVert}$$

Thus $\cos\theta_{\text{new}} = \cos\theta$. Therefore $\theta_{\text{new}} = \theta$. The angles are preserved. ■

This proves that $\nabla v = R\,\nabla u$ implies local conformality, provided the mapping is not collapsed. A collapsed map has $\lambda = 0$. It maps every direction to zero, so it does not define meaningful angles.

---

## 5. What does $J\mathbf{d}$ mean? Is it a dot product?

No. $J\mathbf{d}$ is matrix-vector multiplication. Suppose

$$J = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}, \qquad \mathbf{d} = \begin{bmatrix} 1 \\ 3 \end{bmatrix}$$

Then:

$$J\mathbf{d} = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}\begin{bmatrix} 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 2 \\ 6 \end{bmatrix}$$

The input displacement $(1,3)$ becomes the output displacement $(2,6)$.

> Note that a displacement vector can be viewed as a point whose coordinates are measured from $(0,0)$.

$J$ does not represent one direction only. It describes how every small direction is transformed near that point. The columns of $J$ describe where the $X$-coordinate direction goes and where the $Y$-coordinate direction goes. The vector $\mathbf{d}$ selects a particular direction. Multiplying $J$ by $\mathbf{d}$ tells us how that direction is transformed.

| Operation | Produces |
|---|---|
| dot product | a scalar |
| $J\mathbf{d}$ | a vector |

The Jacobian is not necessarily the steepest direction of $u$. The gradient of $u$ is the steepest-increase direction of the scalar function $u$. The Jacobian describes the complete local transformation from input to output:

$$f(P + \mathbf{d}) - f(P) \approx J(P)\,\mathbf{d}$$

---

## 6. What does $J^\top J$ tell us?

$J^\top J$ is called the **metric distortion matrix** or the **right Cauchy–Green deformation tensor**. For a direction $\mathbf{d}$:

$$\lVert J\mathbf{d} \rVert^2 = \mathbf{d}^\top J^\top J\,\mathbf{d}$$

So $J^\top J$ tells us how squared lengths change. If $J^\top J = \lambda^2 I$, then $\lVert J\mathbf{d} \rVert = \lambda\lVert \mathbf{d} \rVert$ for every direction $\mathbf{d}$. That means equal stretching in every direction.

**Example 1: uniform scaling.**

$$J = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}, \qquad J^\top J = \begin{bmatrix} 4 & 0 \\ 0 & 4 \end{bmatrix}$$

Every direction stretches by 2. Angles are preserved.

**Example 2: unequal scaling.**

$$J = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}, \qquad J^\top J = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix}$$

The $X$ direction stretches by 2. The $Y$ direction stretches by 1. This is **anisotropic stretching**. Angles are generally changed. For example, an input direction at 45 degrees is mapped to a direction at about 26.6 degrees.

> So $J^\top J$ is not itself a magnitude. It is a matrix describing squared stretching. The expression $\mathbf{d}^\top J^\top J\,\mathbf{d}$ is a scalar.

---

## 7. From a 3D triangle to local $(X,Y)$ coordinates

A triangle in 3D does not generally lie in the global $XY$ plane. But every non-degenerate triangle lies in its own supporting plane.

We create an orthonormal basis for that triangle's plane. Call the local coordinates $X$ and $Y$. The basis consists of two perpendicular, unit-length tangent directions. Every point in the triangle can then be described using local coordinates $(X,Y)$. This lets us calculate gradients as ordinary two-dimensional vectors.

> **Important:**
> - Each triangle may have its own local basis.
> - Its gradient is expressed in that basis.
> - The method uses these local gradients to measure distortion on each triangle.

The original triangle geometry is fixed. The unknowns are the new UV coordinates.

---

## 8. Piecewise-linear functions on a triangle

LSCM assumes $u$ and $v$ are linear inside each individual triangle. For one triangle with vertices $i, j, k$:

$$u(X,Y) = c_0 + c_1X + c_2Y, \qquad v(X,Y) = d_0 + d_1X + d_2Y$$

Because these functions are linear:

$$\nabla u = (c_1, c_2), \qquad \nabla v = (d_1, d_2)$$

with $c_1 = \partial u/\partial X$, $c_2 = \partial u/\partial Y$, $d_1 = \partial v/\partial X$, $d_2 = \partial v/\partial Y$.

Their gradients are constant everywhere inside that triangle. This is important. The value of $u$ changes across the triangle. But its gradient does not change from one interior point to another. The same applies to $v$.

Different triangles can have different gradients. At a shared edge, the function values agree because the shared vertices have shared UV coordinates. However, the gradients on the two sides of an edge do not have to agree.

> This is piecewise-linear continuity, not necessarily derivative continuity.

---

## 9. The triangle gradient matrix

For a triangle with vertices $i, j, k$ and local coordinates $(X_i,Y_i)$, $(X_j,Y_j)$, $(X_k,Y_k)$, let $A_T$ be its positive area. The gradient matrix is:

$$M_T = \frac{1}{2A_T}\begin{bmatrix} Y_j-Y_k & Y_k-Y_i & Y_i-Y_j \\ X_k-X_j & X_i-X_k & X_j-X_i \end{bmatrix}$$

Then:

$$\nabla u = M_T\,[u_i, u_j, u_k]^\top, \qquad \nabla v = M_T\,[v_i, v_j, v_k]^\top$$

The superscript $\top$ means transpose. It turns a row of values into a column.

$M_T$ depends only on triangle geometry. The vertex values determine the function gradient.

Each column of $M_T$ is the gradient of one linear basis function. These basis functions are:

| Basis function | Value 1 at | Value 0 at |
|---|---|---|
| $\varphi_i$ | vertex $i$ | $j$ and $k$ |
| $\varphi_j$ | vertex $j$ | $i$ and $k$ |
| $\varphi_k$ | vertex $k$ | $i$ and $j$ |

The interpolated function is $u = u_i\varphi_i + u_j\varphi_j + u_k\varphi_k$. Taking the gradient:

$$\nabla u = u_i\,\nabla\varphi_i + u_j\,\nabla\varphi_j + u_k\,\nabla\varphi_k$$

Therefore, the columns of $M_T$ are the three basis-function gradients. This explains why $\nabla u = M_T\,[u_i,u_j,u_k]^\top$. The same matrix works for $v$, because the triangle geometry is unchanged.

### 9.2 A simple numerical triangle

Take a right triangle: $i = (0,0)$, $j = (1,0)$, $k = (0,1)$. Its area is $A_T = 1/2$. Substitute into the gradient matrix:

$$M_T = \begin{bmatrix} -1 & 1 & 0 \\ -1 & 0 & 1 \end{bmatrix}$$

Choose vertex values $u_i = 0$, $u_j = 1$, $u_k = 0$. Then:

$$\nabla u = \begin{bmatrix} -1 & 1 & 0 \\ -1 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$$

So $\nabla u = (1,0)$. This agrees with $u(X,Y) = X$.

Now choose $v_i = 0$, $v_j = 0$, $v_k = 1$. Then $\nabla v = (0,1)$. This agrees with $v(X,Y) = Y$.

The two gradients are perpendicular and have equal magnitude. This triangle is mapped by $(X,Y) \to (X,Y)$. It is perfectly conformal.

---

## 10. Apply the conformal condition to a triangle

The ideal condition is $\nabla v = R\,\nabla u$. The triangle-gradient formulas give $\nabla v = M_T\,[v_i,v_j,v_k]^\top$ and $\nabla u = M_T\,[u_i,u_j,u_k]^\top$. Substitute:

$$M_T\,[v_i,v_j,v_k]^\top = R\,M_T\,[u_i,u_j,u_k]^\top$$

Move the right side to the left:

$$M_T\,[v_i,v_j,v_k]^\top - R\,M_T\,[u_i,u_j,u_k]^\top = [0,0]^\top$$

This is the triangle's exact piecewise-linear conformality equation. It contains only the UV coordinates of that triangle's three vertices. The original triangle geometry is contained in $M_T$.

---

## 11. The conformality error

For one triangle, define:

$$\mathbf{e}_T = \nabla v - R\,\nabla u$$

This is a two-dimensional error vector. If the triangle is perfectly conformal: $\mathbf{e}_T = (0,0)$. If it is not conformal: $\mathbf{e}_T$ is nonzero. Its magnitude measures the discrepancy from the required gradient relationship.

The squared error is $\lVert \mathbf{e}_T \rVert^2 = \mathbf{e}_T \cdot \mathbf{e}_T$. If $\mathbf{e}_T = (e_1,e_2)$, then $\lVert \mathbf{e}_T \rVert^2 = e_1^2 + e_2^2$.

Squaring has useful properties:

- the error cannot become negative
- positive and negative components cannot cancel one another
- larger errors receive larger penalties

---

## 12. Why multiply the error by triangle area?

The contribution from one triangle is $A_T\lVert \mathbf{e}_T \rVert^2$. The area makes the energy represent an area-weighted measure of distortion. A large triangle with a given gradient error contributes more than a tiny triangle with the same gradient error.

The total LSCM energy is:

$$E_{\text{LSCM}} = \sum_T A_T\,\lVert \nabla v - R\,\nabla u \rVert^2$$

This is the conformal energy used in the passage. Substituting the triangle gradients:

$$\boxed{E_{\text{LSCM}} = \sum_{T=(i,j,k)} A_T\,\big\lVert M_T\,[v_i,v_j,v_k]^\top - R\,M_T\,[u_i,u_j,u_k]^\top \big\rVert^2}$$

This is the main formula.

The energy is always nonnegative: $E_{\text{LSCM}} \ge 0$. If every triangle is exactly conformal: $E_{\text{LSCM}} = 0$. For a general mesh, zero may be impossible. Then LSCM seeks the smallest possible energy.

---

## 13. Why is it a least-squares problem?

Every triangle contributes two residual values. (A **residual** is the error that remains after we try to satisfy a desired condition.) For a triangle $\mathbf{e}_T = (e_1,e_2)$, the energy contribution is $A_T(e_1^2 + e_2^2)$.

The square root of area can be included in each residual: residuals $= \sqrt{A_T}\,e_1$ and $\sqrt{A_T}\,e_2$.

Collect all residuals from all triangles into one long vector. Call that vector $\mathbf{r}$. Because each residual is linear in the unknown UV vertex coordinates, we can write:

$$\mathbf{r} = A\mathbf{x}$$

Here: $\mathbf{x}$ = all unknown $u$ and $v$ coordinates; $A$ = a matrix built from triangle geometry; $\mathbf{r}$ = all weighted conformality residuals. Then:

$$E_{\text{LSCM}} = \lVert A\mathbf{x} \rVert^2$$

With fixed vertex coordinates, some variables are known. The remaining variables are solved by: minimize $\lVert A\mathbf{x} \rVert^2$. This is a **linear least-squares problem**. The normal equations are

$$A^\top A\,\mathbf{x} = 0$$

for the free variables, after accounting for the fixed coordinates.

In practice, implementations use sparse linear algebra methods. **Why sparse?** Each triangle involves only three vertices. Most matrix entries are therefore zero.

> **Important:** LSCM does not flatten one triangle, then attach the next triangle, then continue progressively. Instead, it assembles equations from every triangle and solves for shared vertex UV coordinates across the entire mesh simultaneously.

---

## 14. A practical two-triangle square example

Consider a square in the 3D plane:

$$P_0 = (0,0,0), \quad P_1 = (1,0,0), \quad P_2 = (1,1,0), \quad P_3 = (0,1,0)$$

Split it into two triangles: $T_1 = (P_0,P_1,P_2)$ and $T_2 = (P_0,P_2,P_3)$. We want to map it to 2D.

Pin two vertices: $P_0 \to (u_0,v_0) = (0,0)$ and $P_1 \to (u_1,v_1) = (1,0)$. The other UV coordinates are unknown: $P_2 \to (u_2,v_2)$, $P_3 \to (u_3,v_3)$.

- For the first triangle, the original local coordinates are $P_0 = (0,0)$, $P_1 = (1,0)$, $P_2 = (1,1)$. The mapping we expect is the identity: $P_2 \to (1,1)$.
- For the second triangle: $P_0 = (0,0)$, $P_2 = (1,1)$, $P_3 = (0,1)$. The expected result is $P_3 \to (0,1)$.

The solution is therefore:

| Vertex | UV |
|---|---|
| $P_0$ | $(0,0)$ |
| $P_1$ | $(1,0)$ |
| $P_2$ | $(1,1)$ |
| $P_3$ | $(0,1)$ |

Both triangles are mapped without distortion. For both triangles: $\nabla u = (1,0)$, $\nabla v = (0,1)$. Then $R\,\nabla u = (0,1) = \nabla v$. So $\mathbf{e}_T = (0,0)$. The total energy is $E_{\text{LSCM}} = 0$. This is an exact conformal solution.

The example also shows why shared vertices matter. $P_2$ belongs to both triangles. It has one UV coordinate, not two separate ones. The two triangles are coupled through their shared vertices.

---

## 15. Are UV coordinates built progressively?

No. This is an important distinction. We do write one equation per triangle. But we do not solve triangles sequentially. For example:

- Triangle 1 uses vertices 0, 1, 2.
- Triangle 2 uses vertices 0, 2, 3.
- Triangle 3 uses vertices 2, 3, 4.

All these equations use shared unknowns. The UV coordinates of vertex 2 must be identical in every triangle that contains vertex 2.

The system is assembled globally. Then all unknown UV coordinates are solved together. This global solution is what makes the flattened mesh fit together.

---

## 16. Why can't every surface be exactly conformally flattened with this method?

There are two related but different facts.

1. Smooth differential geometry says a smooth surface admits local conformal coordinates under suitable regularity assumptions.
2. LSCM uses piecewise-linear maps on a fixed triangular mesh.

A piecewise-linear map is affine inside each triangle. For an affine map to be conformal, its Jacobian must be a rotation combined with uniform scaling. Thus, each triangle must be mapped by a **similarity transformation**. A similarity preserves the triangle's angles and scales all its edge lengths equally.

Now consider two adjacent triangles. They share an edge in the original mesh. They also share that edge in the UV mesh. The UV edge must have one common length. If each triangle is mapped by a similarity, the scale factors of adjacent triangles must agree along their shared edge. For a connected mesh, this propagates the same scale across all triangles. Consequently, all triangle edge lengths must be scaled by one common factor.

The intrinsic geometry must therefore be compatible with a flat planar layout. For a triangulated surface, this requires zero angle defect at interior vertices, with appropriate treatment of boundaries. This is the **discrete developability condition**.

A developable surface has zero Gaussian curvature. Examples: plane; cylinder; cone, away from its tip.

A sphere has positive Gaussian curvature. It cannot be flattened without distortion. Therefore, for general curved meshes, LSCM usually finds an approximate solution.

> **Important nuance:** The exact condition is about the piecewise-linear map on the given mesh. It is not a statement that smooth conformal coordinates do not exist on curved surfaces.

---

## 17. Why must we fix two vertices?

The energy depends on gradients. Gradients do not change when a constant is added to a function. For example, $u_{\text{new}} = u + 5$ gives $\nabla u_{\text{new}} = \nabla u$. Likewise, $v_{\text{new}} = v - 3$ gives $\nabla v_{\text{new}} = \nabla v$.

So translating every UV point does not change the energy. A translation has two degrees of freedom: horizontal translation and vertical translation.

Rotation also leaves the energy unchanged. If the whole UV mesh is rotated, the conformality error vector is rotated too. Its length remains the same. Thus, the energy does not determine the mesh's position or orientation.

There is also a scale issue. If all UV coordinates are multiplied by $s$ ($u_{\text{new}} = su$, $v_{\text{new}} = sv$), then

$$E_{\text{new}} = s^2 E$$

So the energy itself is not invariant under scaling. However, if the minimum energy is zero, every scale of that exact solution also has zero energy.

Also, without constraints, the collapsed mapping is a trivial solution: every vertex maps to $(0,0)$. Then all gradients are zero. The energy is zero, but the map is useless.

To prevent this and remove freedoms, we fix two distinct vertices. For example: vertex 0 $\to (0,0)$, vertex 1 $\to (1,0)$. This does several things:

- fixes the translation
- fixes the orientation
- fixes the scale of the solution
- prevents the completely collapsed map

The two pinned vertices must be distinct in the original mesh. Their prescribed UV positions must also be distinct. This is called **pinning**.

The exact choice of pins can affect the distribution of distortion, especially for a non-developable surface.

---

## 18. Why does rotation leave the energy unchanged?

Let $Q$ be a 2D rotation matrix:

$$Q = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

Rotate the UV mapping: $f_{\text{new}} = Qf$. The Jacobian becomes $J_{\text{new}} = QJ$. In 2D, rotations commute with the 90-degree rotation $R$:

$$QR = RQ$$

The conformality error is rotated by $Q$. A rotation preserves vector lengths: $\lVert Q\mathbf{e}_T \rVert = \lVert \mathbf{e}_T \rVert$. Therefore, every triangle energy remains unchanged.

Translation does not change gradients, so it also leaves the energy unchanged.

---

## 19. Conformal maps and harmonic maps

These concepts are related, but they are not identical.

A **harmonic** scalar function satisfies $\Delta u = 0$. For a 2D function: $\Delta u = u_{XX} + u_{YY}$. A harmonic map has harmonic coordinate functions: $\Delta u = 0$, $\Delta v = 0$.

Harmonic functions are connected to minimizing Dirichlet energy. The Dirichlet energy is:

$$E_D = \frac12\int \left(\lVert \nabla u \rVert^2 + \lVert \nabla v \rVert^2\right) dA$$

For a triangular mesh, a corresponding piecewise-linear energy is:

$$E_D = \frac12\sum_T A_T\left(\lVert \nabla u \rVert^2 + \lVert \nabla v \rVert^2\right)$$

Harmonic mapping and conformal mapping are different requirements. A harmonic map does not have to be conformal.

**Example:** $u(X,Y) = 2X$, $v(X,Y) = Y$. Both functions are harmonic because their second derivatives are zero. But $\nabla u = (2,0)$ and $\nabla v = (0,1)$. The gradients are perpendicular, but their magnitudes differ. The mapping stretches $X$ by 2 and $Y$ by 1. It is not conformal.

For a conformal map, the gradients must be perpendicular AND equally long. For a conformal map in 2D, the Cauchy–Riemann equations imply that $u$ and $v$ are harmonic. But the reverse is not generally true.

$$\text{Conformal} \Rightarrow \text{harmonic (locally)}, \qquad \text{Harmonic} \not\Rightarrow \text{conformal}$$

This is a key distinction.

---

## 20. Connection to Cauchy–Riemann equations

Complex analysis combines two coordinates into one complex-valued function:

$$F(z) = u(X,Y) + i\,v(X,Y), \qquad z = X + iY$$

For the chosen orientation, the Cauchy–Riemann equations are $u_X = v_Y$, $u_Y = -v_X$. Rearranging: $v_X = -u_Y$, $v_Y = u_X$. This is exactly $\nabla v = R\,\nabla u$.

Therefore, the geometric LSCM condition is the Cauchy–Riemann condition written using gradients. The complex analysis viewpoint and the gradient viewpoint describe the same local conformality condition.

The gradient viewpoint is often easier to connect to triangle meshes, because triangle gradients can be computed directly from vertex values.

---

## 21. Connection to iso-lines and directions

An iso-$u$ line is a line or curve where $u$ remains constant. Its tangent direction $\mathbf{d}$ satisfies $\nabla u \cdot \mathbf{d} = 0$. Therefore, $\nabla u$ is perpendicular to the iso-$u$ line. Likewise, $\nabla v$ is perpendicular to iso-$v$ lines.

Under conformality, $\nabla v = R\,\nabla u$, so the gradients are perpendicular. This means the iso-$u$ and iso-$v$ directions are also perpendicular to one another. The UV coordinate grid therefore meets at right angles locally.

Remember the distinction:

| Term | Meaning |
|---|---|
| Gradient | direction of fastest increase |
| Iso-line tangent | direction along which value is constant |
| Direction vector | a vector specifying a direction and possibly a displacement magnitude |

> A gradient is not generally tangent to its own iso-line. It is perpendicular to that iso-line.

---

## 22. The role of the Jacobian in LSCM

The Jacobian is

$$J = \begin{bmatrix} u_X & u_Y \\ v_X & v_Y \end{bmatrix}$$

The first row is $\nabla u$. The second row is $\nabla v$. The triangle-gradient matrix gives these four derivatives for each triangle. For one triangle: $\nabla u = M_T\,\mathbf{u}_T$, $\nabla v = M_T\,\mathbf{v}_T$, where $\mathbf{u}_T = [u_i,u_j,u_k]^\top$ and $\mathbf{v}_T = [v_i,v_j,v_k]^\top$. Then assemble:

$$J_T = \begin{bmatrix} (\nabla u)^\top \\ (\nabla v)^\top \end{bmatrix}$$

The conformality test can be written $J_T^\top J_T = \lambda^2 I$, or using the gradient rotation condition $\nabla v - R\,\nabla u = 0$. LSCM minimizes the failure of this condition across all triangles.

---

## 23. What exactly is constant?

For a piecewise-linear function inside one triangle, the gradient is constant everywhere inside that triangle.

For example, $u(X,Y) = 2X + 3Y + 5$ gives $\nabla u = (2,3)$. At every point inside that triangle, the gradient is still $(2,3)$. But another triangle may have $u(X,Y) = X - Y + 2$, so $\nabla u = (1,-1)$. So the gradient can differ from triangle to triangle.

Also, different basis functions on the same triangle have different gradients. For example, $\nabla\varphi_i$, $\nabla\varphi_j$, $\nabla\varphi_k$ are generally different vectors. But once the vertex values are combined to form one particular function $u$, that function has one constant gradient inside that triangle.

There is no contradiction.

---

## 24. What does the area-weighted energy measure?

The energy is $E = \sum_T A_T\lVert \mathbf{e}_T \rVert^2$. It measures the total squared conformality residual over the surface.

It is **not** directly: total angle error in degrees; total area distortion; total length distortion; maximum error of any one triangle. It is an area-weighted gradient error.

A low energy means that, overall, the gradient condition is well satisfied. It does not guarantee that every triangle has equally low distortion. Some triangles may carry more error than others.

The area weighting means large triangles matter more when their gradient residuals are equal.

---

## 25. Practical limitations and mesh cuts

A curved surface may not have a globally consistent flat parameterization without distortion. A closed surface, such as a sphere, also has a topological obstacle: it cannot be represented as one non-overlapping planar chart without cuts.

To create a usable UV map, a mesh is often cut along selected edges. The cut creates a boundary. The resulting surface can be flattened into one or more 2D charts.

LSCM does not automatically guarantee:

- no overlap in the UV plane
- no flipped triangles
- no severe local distortion
- a visually ideal seam placement

It minimizes its conformal energy subject to the chosen constraints and the mesh connectivity. Practical UV workflows may therefore need: suitable cuts · pin selection · overlap checks · triangle-flip checks · distortion visualization.

---

## 26. Common questions and short answers

**Q: Are $u$ and $v$ both functions on the surface?**
A: Yes. They assign two scalar coordinates to every point of the original surface.

**Q: Why are their gradients in the same plane?**
A: Each triangle is first represented in its own local orthonormal plane $(X,Y)$. Both gradients are computed there.

**Q: Why rotate $\nabla u$ by 90 degrees?**
A: The rotated vector is perpendicular and has the same magnitude. That is the required relation for conformality in this orientation.

**Q: Does conformality preserve lengths?**
A: Not necessarily. It preserves angles and local shape, allowing uniform local scaling.

**Q: Does $\nabla v = R\,\nabla u$ mean the gradients have equal magnitude?**
A: Yes. A rotation preserves vector length.

**Q: Is $J\mathbf{d}$ a dot product?**
A: No. It is matrix-vector multiplication. It transforms an input direction $\mathbf{d}$.

**Q: Does $J$ describe the steepest direction?**
A: No. $\nabla u$ gives the steepest increase of the scalar function $u$. $J$ describes the full local mapping.

**Q: What does $J^\top J$ represent?**
A: It describes squared length changes. The expression $\mathbf{d}^\top J^\top J\,\mathbf{d}$ gives the squared mapped length.

**Q: Why use a triangle-gradient matrix?**
A: It computes the constant gradient of a piecewise-linear function from the triangle's vertex values.

**Q: Why is the gradient constant in a triangle?**
A: A linear function has constant first derivatives throughout its domain.

**Q: Are gradients the same in all triangles?**
A: No. Each triangle may have a different constant gradient.

**Q: Do we flatten triangles one by one?**
A: No. We assemble all triangle equations and solve for shared vertex UV values in one global optimization problem.

**Q: Why do neighboring triangles fit together?**
A: They share the same vertex UV unknowns. A shared vertex has one UV coordinate throughout the mesh.

**Q: Why use least squares?**
A: Exact conformality is usually impossible for a general piecewise-linear mesh. Least squares finds the smallest total weighted residual.

**Q: Why multiply by triangle area?**
A: To weight the error by the area over which that triangle's gradient applies.

**Q: Why pin two vertices?**
A: To remove translation and rotation freedom, set the scale, and prevent collapse.

**Q: Does harmonic mean conformal?**
A: No. Harmonic functions need not have perpendicular gradients of equal magnitude.

**Q: Are conformal functions harmonic?**
A: Under the Cauchy–Riemann conditions, their coordinate functions are harmonic.

**Q: Does LSCM guarantee no UV overlap?**
A: No. Low conformal energy does not automatically prevent global overlap.

**Q: Does a sphere have a conformal map?**
A: It has local smooth conformal coordinates, but a single flat chart for the whole sphere requires singularities, cuts, or distortions. A piecewise-linear LSCM map also has its own discrete compatibility limits.

---

## 27. Final formula sheet

| Item | Formula |
|---|---|
| Mapping | $f(X,Y) = (u(X,Y), v(X,Y))$ |
| Gradients | $\nabla u = (u_X,u_Y)$, $\nabla v = (v_X,v_Y)$ |
| 90° counterclockwise rotation | $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ |
| Exact conformality | $\nabla v = R\,\nabla u$ |
| Component form | $v_X = -u_Y$, $v_Y = u_X$ |
| Jacobian | $J = \begin{bmatrix} u_X & u_Y \\ v_X & v_Y \end{bmatrix}$ |
| Conformality test | $J^\top J = \lambda^2 I$ |
| Triangle gradients | $\nabla u = M_T[u_i,u_j,u_k]^\top$, $\nabla v = M_T[v_i,v_j,v_k]^\top$ |
| Triangle residual | $\mathbf{e}_T = \nabla v - R\,\nabla u$ |
| Triangle energy | $E_T = A_T\lVert \mathbf{e}_T \rVert^2$ |
| Total LSCM energy | $E_{\text{LSCM}} = \sum_T A_T\lVert \nabla v - R\,\nabla u \rVert^2$ |
| Optimization | minimize $E_{\text{LSCM}}$ over all free vertex UV coordinates |
| Pinning example | vertex 0 $\to (0,0)$, vertex 1 $\to (1,0)$ |

Triangle gradient matrix:

$$M_T = \frac{1}{2A_T}\begin{bmatrix} Y_j-Y_k & Y_k-Y_i & Y_i-Y_j \\ X_k-X_j & X_i-X_k & X_j-X_i \end{bmatrix}$$

---

## 28. The whole method in one paragraph

LSCM maps a 3D triangular mesh to 2D by assigning each vertex UV coordinates. Inside each triangle, $u$ and $v$ are linear, so their gradients are constant. The triangle-gradient matrix computes those gradients from vertex values. Conformality requires $\nabla v$ to equal a 90-degree rotation of $\nabla u$. This makes the gradients perpendicular and equal in magnitude, which implies that the Jacobian stretches all directions by the same factor and preserves angles. For a general mesh, exact conformality is usually impossible with piecewise-linear maps. LSCM therefore sums the area-weighted squared gradient residuals over all triangles and minimizes that energy globally. Two distinct vertices are pinned to remove freedoms and prevent collapse. The result is a UV parameterization that approximately preserves angles.

---

*End of notes.*

## Topics

[[Conformal maps (topic)]] · [[Curvature]] · [[Derivative]] · [[Dot product]] · [[Fourier series]] · [[Gradient]] · [[Jacobian]] · [[Laplacian]] · [[Least squares]] · [[Normal distribution (topic)]] · [[Orthogonality]] · [[Polygon meshes]] · [[Rotation]]
