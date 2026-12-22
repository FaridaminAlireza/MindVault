---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_spline.py
tags: [math/geometry-processing, level/2-core]
---
# Splines

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_spline.py`


*Tensor-product spline surfaces*

The main idea of a parametric spline surface is actually quite intuitive once we separate the terminology. A spline surface is a way of describing a 3D surface using a collection of control points. Imagine a grid of points:

```
•--------•--------•
|        |        |
|        |        |
•--------•--------•
|        |        |
|        |        |
•--------•--------•
```

These points are called **control points**. The surface is generated mathematically from these control points.

> **The important idea is:** Instead of specifying every point of the surface directly, we specify a relatively small number of control points and use mathematical basis functions to generate the surface between them.

This is why spline surfaces are useful in CAD.

## What is a spline?

A spline is essentially a smooth function constructed from several simpler polynomial pieces. For a curve, imagine:

```
 /        \__
```

Instead of using one enormous polynomial to describe the entire curve, we use several smaller polynomial pieces. For example,

$$f(u) = \begin{cases} p_1(u), & u \in [u_0,u_1] \\ p_2(u), & u \in [u_1,u_2] \\ p_3(u), & u \in [u_2,u_3] \end{cases}$$

where each $p_i(u)$ is a polynomial. The pieces are joined smoothly. This is the basic idea behind splines.

## From spline curves to spline surfaces

A spline surface does essentially the same thing in two dimensions. Instead of one parameter $u$, we have two parameters $(u,v)$. So instead of $f(u)$, we have $f(u,v)$. The surface is therefore represented as

$$f : \Omega \subset \mathbb{R}^2 \to \mathbb{R}^3.$$

The parameter domain is typically rectangular:

```
v
↑
|
+----------------+
|                |
|                |
|                |
+----------------+ → u
```

The surface in 3D is generated from this rectangle.

## What does "tensor-product spline" mean?

"Tensor product" sounds complicated, but the basic idea is simple. A tensor-product spline surface is constructed by combining one spline basis in the $u$ direction with another spline basis in the $v$ direction. Imagine a rectangular grid:

```
  u direction →
•-----•-----•-----•
|     |     |     |
•-----•-----•-----•
|     |     |     |
•-----•-----•-----•
|     |     |     |
•-----•-----•-----•
      ↑
    v direction
```

There are basis functions in the $u$ direction and basis functions in the $v$ direction. Their product creates a 2D basis function. This is the meaning of "tensor product" in this context.

## B-spline basis functions

The book writes $N_i^n(u)$. This is a B-spline basis function. For now, think of it as a function that tells us: *How strongly does control point $i$ influence the surface at parameter $u$?*

A basis function has local support. Conceptually: outside a certain parameter interval, $N_i(u) = 0$. Therefore, the corresponding control point has no influence there.

For a surface, we need basis functions in both directions: $N_i^n(u)$ and $N_j^n(v)$. We multiply them: $N_i^n(u)N_j^n(v)$. This gives a 2D basis function. Conceptually:

> influence in $u$ × influence in $v$ = influence over a surface region.

## The control points

The book writes $c_{ij} \in \mathbb{R}^3$. Each $c_{ij}$ is a 3D control point. For example, $c_{ij} = (2,4,1)$. The control points form the control mesh. For example:

```
c₀₀ ---- c₁₀ ---- c₂₀ ---- c₃₀
|        |        |        |
|        |        |        |
c₀₁ ---- c₁₁ ---- c₂₁ ---- c₃₁
|        |        |        |
|        |        |        |
c₀₂ ---- c₁₂ ---- c₂₂ ---- c₃₂
```

This is called the **control mesh**.

> **Important:** The control mesh is generally NOT the actual surface. Instead, it controls the surface.

## Equation (1.2)

The book gives

$$f(u,v) = \sum_i\sum_j c_{ij}\,N_i^n(u)\,N_j^n(v).$$

This looks complicated, but it can be read very simply.

- $c_{ij}$ is a control point.
- $N_i^n(u)$ is the influence in the $u$ direction.
- $N_j^n(v)$ is the influence in the $v$ direction.
- Their product $N_i^n(u)N_j^n(v)$ is the weight of control point $c_{ij}$.

Therefore:

> $f(u,v)$ = weighted combination of control points.

This is the key idea behind the equation.

## Numerical example

Suppose at a particular location $(u,v)$, only four control points matter. Suppose their weights are 0.1, 0.2, 0.3, 0.4. Then

$$f(u,v) = 0.1c_{00} + 0.2c_{10} + 0.3c_{01} + 0.4c_{11}$$

Suppose $c_{00} = (0,0,0)$, $c_{10} = (1,0,0)$, $c_{01} = (0,1,0)$, $c_{11} = (1,1,0)$. Then

$$f(u,v) = 0.1(0,0,0) + 0.2(1,0,0) + 0.3(0,1,0) + 0.4(1,1,0) = (0.6, 0.7, 0).$$

So the surface point is literally constructed from the control points.

---

## Why does the book say "convex combination"?

The book states that $N_i^n(u) \ge 0$ and $\sum_i N_i^n(u) = 1$. The same idea applies in the $v$ direction. Therefore the weights $w_{ij} = N_i^n(u)N_j^n(v)$ are nonnegative and satisfy $w_{ij} \ge 0$ and $\sum_i\sum_j w_{ij} = 1$. Thus,

$$f(u,v) = \sum_i\sum_j w_{ij}\,c_{ij}$$

is a convex combination of the control points.

## What is a convex combination?

Suppose we have three points:

```
   c₁
 /   \
c₂-----c₃
```

A point such as $p = 0.2c_1 + 0.3c_2 + 0.5c_3$ is inside the triangle formed by the three points because $0.2 + 0.3 + 0.5 = 1$ and all weights are nonnegative. Therefore, the point is inside the convex hull of the control points.

For a spline surface, the same principle works in 3D. Therefore: $f(u,v)$ lies inside the convex hull of the control mesh. This explains the book's statement: *"the surface lies within the convex hull of the control mesh."*

## What is the convex hull?

The convex hull is essentially the smallest convex "container" around the control points. In 2D:

```
    •
  /   \
 /     \
•-------•
```

The triangle is the convex hull. In 3D, the same idea gives a volume surrounding the control points.

The important consequence is: The spline surface cannot suddenly jump outside the convex hull of its control points. This makes editing predictable.

## Local influence

The book next says: *"Due to the minimal support of the basis functions, each control point has local influence only."* This means that a basis function is nonzero only over a limited parameter interval. Outside that region, $N_i^n(u) = 0$. Therefore, the corresponding control point has no influence there.

For a surface, the same thing happens in both $u$ and $v$. Thus, a control point affects only a local region of the surface.

### Example of local influence

Imagine:

```
•---•---•---•
|   |   |   |
•---X---•---•
|   |   |   |
•---•---•---•
```

Suppose we move X. Because its basis function has local support, only the nearby surface region changes significantly. The far-away surface remains essentially unchanged. This is very useful for CAD modeling. You can move one control point without completely changing the entire surface.

## Why does the surface follow the control mesh?

Two important properties work together:

1. The surface lies inside the convex hull of the control mesh.
2. Each control point has local influence.

Therefore, moving the control mesh causes predictable local changes in the surface. This gives the designer an intuitive metaphor:

> The control mesh acts like a flexible framework that controls the surface shape.

You don't directly manipulate every surface point. Instead, you manipulate the control points.

## Bi-degree n

The book says: *"A tensor-product spline surface f of bi-degree n..."* "Bi-degree" means that there is a polynomial degree associated with each parameter direction. For example, $(n,n)$. If $n = 3$, then the surface has degree 3 in $u$ and degree 3 in $v$. This is called a **bicubic** surface.

More generally, one could have different degrees: $(n_u,n_v)$. But the book uses the same $n$ for both directions.

## Polynomial patches

The spline surface is divided into rectangular regions in parameter space. For example:

```
+-------+-------+
|       |       |
|   P₁  |   P₂  |
|       |       |
+-------+-------+
|       |       |
|   P₃  |   P₄  |
|       |       |
+-------+-------+
```

Each rectangle corresponds to a polynomial patch. Therefore:

> spline surface = many polynomial patches joined together smoothly.

## Cⁿ⁻¹ smoothness

The book says the polynomial patches are connected in a smooth $C^{n-1}$ manner. This is a smoothness condition. Roughly:

- $C^0$ means the surface is continuous. There are no gaps.
- $C^1$ means the first derivatives are continuous. Therefore, tangent directions change continuously.
- $C^2$ means the first and second derivatives are continuous.
- And so on.

Therefore: $C^{n-1}$ means derivatives up to order $n-1$ are continuous across the patch boundaries. For example, if $n = 3$, then $C^{n-1} = C^2$. So neighboring cubic patches can have continuous first and second derivatives. This produces a very smooth surface.

---

## Knot vectors

The book introduces two knot vectors:

$$\{u_0,\dots,u_{m+n}\} \quad\text{and}\quad \{v_0,\dots,v_{k+n}\}.$$

These are called **knot vectors**. A knot is simply a parameter value that helps determine where the polynomial pieces begin and end. For example:

```
u₀   u₁   u₂   u₃   u₄
|----|----|----|----|
```

These values divide the $u$ parameter axis into intervals. Similarly:

```
v₀   v₁   v₂   v₃
|----|----|----|
```

divide the $v$ parameter axis. Together, the two knot vectors determine the rectangular patch structure in parameter space.

### Why are there two knot vectors?

Because the surface has two parameters: $u$ and $v$. The $u$ knot vector controls the subdivision in the $u$ direction. The $v$ knot vector controls the subdivision in the $v$ direction. Together they define the rectangular regions of the parameter domain.

## The parameter domain

The book writes

$$f : [u_n,u_m] \times [v_n,v_k] \to \mathbb{R}^3.$$

This simply means that the valid parameter domain is $\Omega = [u_n,u_m] \times [v_n,v_k]$. So $\Omega$ is a rectangle in parameter space.

Don't let the notation make this look more complicated than it is. It is simply saying: $(u,v)$ belongs to a rectangular domain, and $f$ maps that domain into 3D.

---

## NURBS

The book says: *"Tensor-product spline surfaces—often called NURBS—are the standard surface representation in today's CAD systems."*

NURBS stands for **Non-Uniform Rational B-Splines**. The important idea is that NURBS are a powerful spline-based representation for smooth 3D surfaces. The three words mean:

- **B-spline:** the surface is constructed from B-spline basis functions.
- **Non-uniform:** the knot spacing does not have to be uniform.
- **Rational:** weights can be incorporated into the representation.

For your current understanding, the most important point is: NURBS are powerful spline-based surface representations used heavily in CAD.

## Why CAD uses spline surfaces

Imagine designing a car body. You want a surface like `__/          \__` rather than a rough surface such as `//////////`.

Spline surfaces are designed to provide very smooth, controllable geometry. This is what the book means by high-quality or "Class A" surfaces.

---

## The topology problem

Now connect this section to the previous section. A tensor-product surface has a rectangular parameter domain: $\Omega = [u_n,u_m] \times [v_n,v_k]$. Therefore, one tensor-product patch represents essentially one rectangular surface patch.

This is a limitation. A complicated object may have a topology that cannot be represented conveniently by one rectangular patch. Therefore, we divide the model into multiple patches.

---

## Multiple patches

Instead of having one parameterization $f : \Omega \to S$, we may have

$$f_1 : \Omega_1 \to S_1, \qquad f_2 : \Omega_2 \to S_2, \qquad f_3 : \Omega_3 \to S_3, \qquad \dots$$

Then $S = S_1 \cup S_2 \cup S_3 \cup \dots$ So a complicated CAD model can consist of many spline surface patches.

---

## Why many patches are a problem

Suppose $S = S_1 \cup S_2$. The two patches share a boundary. We don't want:

```
patch 1        patch 2
      \ /
       X
      / \
```

We want them to meet smoothly. Therefore, neighboring patches must satisfy continuity conditions along their shared boundaries. For example, we might require $C^0$ continuity (the patches meet), or $C^1$ continuity (the tangent directions match), or higher-order continuity for even smoother behavior.

## Why this complicates CAD models

Suppose a CAD model contains hundreds or thousands of patches. Then many patch boundaries must satisfy geometric constraints. We have to ensure:

- patches meet correctly,
- tangent directions match,
- curvature behaves properly,
- modifications do not destroy neighboring patches.

Therefore:

> many patches → many constraints → more difficult surface construction → more difficult surface editing.

This is what the book means when it says that the large number of surface patches and their topological and geometric constraints complicate surface construction and modeling.

---

## Refinement

The final problem concerns refinement. Suppose we have a control mesh:

```
•---•---•---•
|   |   |   |
•---•---•---•
|   |   |   |
•---•---•---•
```

We want more control points because we want to modify a small region more precisely. It might seem that we could simply add one control point:

```
•---•---•---•
|   | X |   |
•---•---•---•
|   |   |   |
•---•---•---•
```

But classical tensor-product splines do not allow arbitrary local refinement like this. Why? Because the basis functions are organized according to the tensor-product structure in the $u$ and $v$ directions.

The book says refinement is possible by splitting parameter intervals $[u_i,u_{i+1}]$ or $[v_j,v_{j+1}]$. If we refine in the $u$ direction, the refinement affects the corresponding row/column structure across the surface. Similarly, refinement in the $v$ direction affects the corresponding structure in the other direction. So a local refinement request can produce a much larger refinement:

> local refinement request → whole row or column affected.

### Why is this a problem?

Suppose we only need extra detail here:

```
+-------------------+
|                   |
|          +---+    |
|          | X |    |
|          +---+    |
|                   |
+-------------------+
```

We want more control points only around X. But classical tensor-product refinement may force us to introduce additional control structure across an entire row or column. This creates unnecessary control points.

---

## T-splines

The book finally introduces T-splines. The important advantage is: **local refinement**.

- Classical tensor-product spline: local refinement → potentially whole row/column.
- T-spline: local refinement → local region.

Therefore, T-splines can provide a more flexible control mesh when different regions require different levels of detail.

---

## The whole section as one logical chain

The entire section can be understood as:

> control points → B-spline basis functions → weighted combination → smooth polynomial patches → tensor-product spline surface → useful CAD representation.

Mathematically:

$$f(u,v) = \sum_i\sum_j c_{ij}\,N_i^n(u)\,N_j^n(v).$$

Here:

| Symbol | Meaning |
|---|---|
| $c_{ij}$ | 3D control point |
| $N_i^n(u)$ | basis function in the $u$ direction |
| $N_j^n(v)$ | basis function in the $v$ direction |
| $N_i^n(u)N_j^n(v)$ | weight of control point $c_{ij}$ |

Therefore: surface point = weighted combination of control points.

- Because the weights are nonnegative and sum to one: $S$ lies inside the convex hull of the control mesh.
- Because the basis functions have local support: moving one control point → mainly changes a local surface region.

These two properties make spline surfaces intuitive to edit.

## The three main limitations

1. **Topological limitation.** One tensor-product patch comes from a rectangular parameter domain. Therefore: one patch ≈ rectangular surface region. Complex topology requires multiple patches.
2. **Patch-continuity problem.** Multiple patches must connect smoothly. Therefore: many patches → many continuity constraints → more complicated modeling.
3. **Refinement problem.** Classical tensor-product splines do not provide completely local refinement. Adding refinement in one parameter direction can affect an entire row or column. T-splines improve this by allowing more local refinement.

## Topics

[[Derivative]] · [[Polygon meshes]] · [[Splines and Bézier curves]]
