---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_first_fundamental_form.py
tags: [math/geometry-processing, level/2-core]
---
# First fundamental form

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_first_fundamental_form.py`


*First fundamental form of a surface: concepts and proof*

## 1. The first fundamental form describes distances, lengths, and angles on a surface

Imagine that you have a curved surface, such as a sphere. You want to measure how far you move when you travel along the surface.

The first fundamental form allows you to calculate the length of a small movement along the surface, even though the surface is curved. It also tells us the angle between two directions that lie in the tangent plane.

The important point is that we can calculate these quantities using the local geometry of the surface, without needing to know how the surface bends in the surrounding three-dimensional space.

To understand why, we first need to understand the

- parameterization of a surface,
- tangent vectors,
- the tangent plane,
- and the normal vector.

## 2. Parameterization of a surface

A surface can be described using two parameters, $u$ and $v$. We write:

$$\mathbf{x}(u,v) = \big(x(u,v),\, y(u,v),\, z(u,v)\big)$$

Here, $\mathbf{x}$ is a vector-valued function. It maps each pair of parameters $(u,v)$ to a point in three-dimensional space.

For example, changing $u$ while keeping $v$ fixed moves us along one family of curves on the surface. Changing $v$ while keeping $u$ fixed moves us along another family of curves.

The parameterization gives us a way to describe positions and movements on the surface.

## 3. What are $x_u$ and $x_v$?

We define the partial derivatives:

$$\mathbf{x}_u = \frac{\partial \mathbf{x}}{\partial u}, \qquad \mathbf{x}_v = \frac{\partial \mathbf{x}}{\partial v}$$

These are vectors in three-dimensional space. Their meanings are:

- $\mathbf{x}_u$ describes the instantaneous change in the position vector $\mathbf{x}$ when $u$ changes and $v$ stays fixed.
- $\mathbf{x}_v$ describes the instantaneous change in the position vector $\mathbf{x}$ when $v$ changes and $u$ stays fixed.

More precisely, for a small change $du$, while keeping $v$ fixed: $d\mathbf{x} \approx \mathbf{x}_u\,du$. Similarly, for a small change $dv$, while keeping $u$ fixed: $d\mathbf{x} \approx \mathbf{x}_v\,dv$.

> Notice that $\mathbf{x}_u$ and $\mathbf{x}_v$ are not necessarily the directions of steepest increase. They are the directions in which the position changes when we vary the corresponding parameter.

**Example.** Suppose $\mathbf{x}(u,v) = (u, v, u^2 + v^2)$. Then:

$$\mathbf{x}_u = (1, 0, 2u), \qquad \mathbf{x}_v = (0, 1, 2v)$$

At the point corresponding to $u = 1$ and $v = 1$: $\mathbf{x}_u = (1, 0, 2)$, $\mathbf{x}_v = (0, 1, 2)$.

These vectors describe two particular directions along the surface at that point. They are generally different at different points because the surface's local geometry changes.

## 4. Why are $x_u$ and $x_v$ tangent vectors?

To understand this, consider the curve obtained by keeping $v$ constant and changing $u$. We can write this curve as $c(u) = \mathbf{x}(u, v_0)$. The derivative of this curve is $c'(u) = \mathbf{x}_u(u, v_0)$. The derivative of a curve gives its instantaneous tangent vector. Therefore, $\mathbf{x}_u$ is tangent to the surface.

Similarly, if we keep $u$ constant and vary $v$: $c(v) = \mathbf{x}(u_0, v)$. Then $c'(v) = \mathbf{x}_v(u_0, v)$. Therefore, $\mathbf{x}_v$ is also tangent to the surface.

This explains why both vectors lie in the tangent plane.

For a **regular surface**, $\mathbf{x}_u$ and $\mathbf{x}_v$ must be linearly independent. In other words, neither vector can be a scalar multiple of the other. If they were parallel, they would not provide two independent directions for describing the local surface. Mathematically:

$$\mathbf{x}_u \times \mathbf{x}_v \neq 0$$

Here, $\times$ denotes the cross product.

## 5. What is the tangent direction vector?

A tangent direction vector is any vector that describes a possible instantaneous direction of movement along the surface at a particular point.

Since $\mathbf{x}_u$ and $\mathbf{x}_v$ are two independent tangent directions, we can combine them to obtain any tangent direction. Let the changes in the parameters be $du$ and $dv$. The corresponding infinitesimal displacement is:

$$d\mathbf{x} = \mathbf{x}_u\,du + \mathbf{x}_v\,dv$$

> **Example:** $\mathbf{x}(u,v) = (u, v, u^2 + v^2)$. Then $\mathbf{x}_u = (1, 0, 2u)$, $\mathbf{x}_v = (0, 1, 2v)$. Therefore $d\mathbf{x} = (1, 0, 2u)\,du + (0, 1, 2v)\,dv$. Expanding: $d\mathbf{x} = (du,\; dv,\; 2u\,du + 2v\,dv)$. Notice that $d\mathbf{x}$ itself is a 3D vector describing the infinitesimal movement, whereas $du$ and $dv$ are changes in the two surface parameters.

We can also write:

$$\mathbf{t} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$$

where $a$ and $b$ are arbitrary real numbers. This vector $\mathbf{t}$ lies in the tangent plane because it is a linear combination of two vectors in that plane.

If we choose $a = du$ and $b = dv$, then $\mathbf{t}$ represents the corresponding first-order displacement. For example, $\mathbf{t} = 2\mathbf{x}_u + 3\mathbf{x}_v$ describes a tangent direction that combines movement in both parameter directions. The coefficients determine how much each parameter direction contributes.

> **Important distinction:** $\mathbf{x}_u$ and $\mathbf{x}_v$ are particular tangent vectors determined by the parameterization. $\mathbf{t}$ is a general tangent vector formed by combining them. Also, a tangent vector does not have to be a unit vector. Its magnitude represents its length in the ambient three-dimensional space.

In other words, at a fixed point $(u_0,v_0)$, changing $u$ and $v$ in different combinations gives us all possible tangent directions, and these directions form the tangent plane.

## 6. What is the tangent plane?

At a regular point on a smooth surface, the tangent plane is the plane that contains all tangent directions at that point. It is the best linear approximation to the surface near that point.

> The tangent plane provides a locally accurate, flat approximation to the curved surface. The error becomes very small for sufficiently small parameter changes, but it is generally not exactly zero.

The two independent tangent vectors $\mathbf{x}_u$ and $\mathbf{x}_v$ span this plane. Therefore, the tangent plane consists of all points of the form:

$$\mathbf{p} + a\,\mathbf{x}_u + b\,\mathbf{x}_v, \qquad \text{where } \mathbf{p} = \mathbf{x}(u_0,v_0)$$

and $a$ and $b$ are arbitrary real numbers.

Notice the difference between a tangent vector and a point on the tangent plane. A tangent vector starts at the origin when represented as a free vector. To describe the tangent plane as a set of points, we place these vectors at the surface point $\mathbf{p}$.

The tangent plane is useful because it allows us to approximate small movements on a curved surface using ordinary vector geometry. Although the surface may curve away from the plane, the difference between the surface and its tangent-plane approximation becomes small compared with the size of the movement as we approach the point.

## 7. What is the normal vector?

A normal vector is perpendicular to a plane. Since $\mathbf{x}_u$ and $\mathbf{x}_v$ span the tangent plane, we can calculate a normal vector using their cross product:

$$\mathbf{n} = \mathbf{x}_u \times \mathbf{x}_v$$

The cross product produces a vector perpendicular to both $\mathbf{x}_u$ and $\mathbf{x}_v$. Therefore:

$$\mathbf{n} \cdot \mathbf{x}_u = 0, \qquad \mathbf{n} \cdot \mathbf{x}_v = 0$$

Here, $\cdot$ denotes the dot product. Because $\mathbf{x}_u$ and $\mathbf{x}_v$ span the tangent plane, a vector perpendicular to both is perpendicular to every vector in the tangent plane. Consequently, $\mathbf{n}$ is perpendicular to the tangent plane.

A unit normal vector is obtained by dividing by the vector's length:

$$\mathbf{N} = \frac{\mathbf{x}_u \times \mathbf{x}_v}{\lvert \mathbf{x}_u \times \mathbf{x}_v \rvert}$$

The unit normal has length 1.

**Why do we use a unit normal?** It gives us a normal direction without introducing an arbitrary magnitude. This is especially useful when calculating curvature and other geometric quantities.

There are two possible unit normal directions: $\mathbf{N}$ and $-\mathbf{N}$. Both are perpendicular to the tangent plane. The choice depends on the orientation of the surface.

## 8. What is the plane created by a tangent direction and the normal vector?

Let $\mathbf{t}$ be a nonzero tangent vector at a surface point $\mathbf{p}$. Let $\mathbf{N}$ be the unit normal vector at $\mathbf{p}$. Because $\mathbf{t}$ lies in the tangent plane and $\mathbf{N}$ is perpendicular to the tangent plane: $\mathbf{t} \cdot \mathbf{N} = 0$. Therefore, $\mathbf{t}$ and $\mathbf{N}$ are perpendicular.

These two vectors span a plane passing through $\mathbf{p}$. We call this the **normal plane** associated with the tangent direction $\mathbf{t}$. Its points can be written as:

$$\mathbf{q} = \mathbf{p} + a\,\mathbf{t} + b\,\mathbf{N}$$

where $a$ and $b$ are arbitrary real numbers. This plane contains:

1. The tangent direction $\mathbf{t}$.
2. The normal direction $\mathbf{N}$.
3. The surface point $\mathbf{p}$.

The normal plane is important because it allows us to study the curvature of the surface in a particular tangent direction.

Imagine intersecting the surface with this plane. The intersection generally creates a curve on the surface passing through $\mathbf{p}$, provided the intersection is locally a regular curve. The curvature of this intersection curve at $\mathbf{p}$, measured with respect to the surface normal, is called the **normal curvature** in the direction $\mathbf{t}$.

This is the central idea behind directional normal curvature. We choose a tangent direction, construct its normal plane, intersect the plane with the surface, and examine how the resulting curve bends.

- For a sphere, the normal curvature has the same magnitude in every tangent direction.
- For a general surface, the normal curvature can differ depending on the chosen tangent direction.

> **Important distinction:** The tangent plane contains all tangent directions. A normal plane contains one selected tangent direction and the surface normal. The normal plane is therefore useful for examining how the surface bends in a particular direction. It is not the same as the tangent plane.

## 9. What does the first fundamental form measure?

Now we can introduce the first fundamental form. Consider a small movement on the surface:

$$d\mathbf{x} = \mathbf{x}_u\,du + \mathbf{x}_v\,dv$$

This vector approximates the displacement caused by changing the surface parameters by $du$ and $dv$. The squared length of this displacement is $ds^2 = d\mathbf{x} \cdot d\mathbf{x}$. Since the dot product of a vector with itself equals its squared magnitude: $ds^2 = \lvert d\mathbf{x} \rvert^2$.

Substituting the expression for $d\mathbf{x}$ gives:

$$ds^2 = (\mathbf{x}_u\,du + \mathbf{x}_v\,dv) \cdot (\mathbf{x}_u\,du + \mathbf{x}_v\,dv)$$

Expanding the dot product:

$$ds^2 = (\mathbf{x}_u \cdot \mathbf{x}_u)\,du^2 + (\mathbf{x}_u \cdot \mathbf{x}_v)\,du\,dv + (\mathbf{x}_v \cdot \mathbf{x}_u)\,dv\,du + (\mathbf{x}_v \cdot \mathbf{x}_v)\,dv^2$$

The dot product is symmetric: $\mathbf{x}_u \cdot \mathbf{x}_v = \mathbf{x}_v \cdot \mathbf{x}_u$. Also: $du\,dv = dv\,du$. Therefore, the two mixed terms are equal. Combining them gives:

$$ds^2 = (\mathbf{x}_u \cdot \mathbf{x}_u)\,du^2 + 2(\mathbf{x}_u \cdot \mathbf{x}_v)\,du\,dv + (\mathbf{x}_v \cdot \mathbf{x}_v)\,dv^2$$

We define three coefficients:

$$E = \mathbf{x}_u \cdot \mathbf{x}_u = \lvert \mathbf{x}_u \rvert^2, \qquad F = \mathbf{x}_u \cdot \mathbf{x}_v, \qquad G = \mathbf{x}_v \cdot \mathbf{x}_v = \lvert \mathbf{x}_v \rvert^2$$

Therefore:

$$\boxed{ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2}$$

This expression is the first fundamental form of the surface.

## 10. Proof of the first fundamental form, step by step

We can now state the proof in a compact form. Assume the surface is parameterized by a differentiable function $\mathbf{x} = \mathbf{x}(u,v)$.

**Step 1: Write the displacement.** A small change in the parameters produces the differential $d\mathbf{x} = \mathbf{x}_u\,du + \mathbf{x}_v\,dv$. This follows from the total differential of the vector-valued function $\mathbf{x}(u,v)$.

**Step 2: Define the squared length.** The squared length of the displacement vector is $ds^2 = d\mathbf{x} \cdot d\mathbf{x}$.

**Step 3: Substitute the differential.**

$$ds^2 = (\mathbf{x}_u\,du + \mathbf{x}_v\,dv) \cdot (\mathbf{x}_u\,du + \mathbf{x}_v\,dv)$$

**Step 4: Apply distributivity of the dot product.**

$$ds^2 = (\mathbf{x}_u \cdot \mathbf{x}_u)\,du^2 + (\mathbf{x}_u \cdot \mathbf{x}_v)\,du\,dv + (\mathbf{x}_v \cdot \mathbf{x}_u)\,dv\,du + (\mathbf{x}_v \cdot \mathbf{x}_v)\,dv^2$$

**Step 5: Combine the mixed terms.** Because the dot product is symmetric, $\mathbf{x}_u \cdot \mathbf{x}_v = \mathbf{x}_v \cdot \mathbf{x}_u$. Therefore:

$$ds^2 = \lvert \mathbf{x}_u \rvert^2\,du^2 + 2(\mathbf{x}_u \cdot \mathbf{x}_v)\,du\,dv + \lvert \mathbf{x}_v \rvert^2\,dv^2$$

**Step 6: Introduce the coefficients.** Let $E = \lvert \mathbf{x}_u \rvert^2$, $F = \mathbf{x}_u \cdot \mathbf{x}_v$, $G = \lvert \mathbf{x}_v \rvert^2$. Then:

$$ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2$$

This proves the formula for the first fundamental form. ■

More precisely, the first fundamental form is the quadratic form that assigns a squared length to every tangent vector. For a finite movement along the surface, $ds$ represents an infinitesimal length. The total length of a curve is obtained by integrating $ds$ along that curve.

> 1. $ds$ is the infinitesimal length of a tiny piece of the curve.
> 2. To get the total length, we add all these tiny lengths.
> 3. The Riemann sum approximates this total: $L \approx \sum ds$.
> 4. As the pieces become infinitely small, the sum becomes an integral: $L = \int ds$.

## 11. What do E, F, and G mean geometrically?

**$E = \mathbf{x}_u \cdot \mathbf{x}_u = \lvert \mathbf{x}_u \rvert^2$.** $E$ measures the squared length of the tangent vector associated with changing $u$ at unit parameter rate. If $E$ is large, a given small change in $u$ produces a relatively large displacement, with $v$ fixed.

**$G = \mathbf{x}_v \cdot \mathbf{x}_v = \lvert \mathbf{x}_v \rvert^2$.** $G$ measures the squared length of the tangent vector associated with changing $v$ at unit parameter rate. If $G$ is large, a given small change in $v$ produces a relatively large displacement, with $u$ fixed.

**$F = \mathbf{x}_u \cdot \mathbf{x}_v$.** $F$ measures the relationship between the two parameter directions through their dot product. Using the dot-product formula $\mathbf{x}_u \cdot \mathbf{x}_v = \lvert \mathbf{x}_u \rvert\,\lvert \mathbf{x}_v \rvert \cos\theta$, where $\theta$ is the angle between $\mathbf{x}_u$ and $\mathbf{x}_v$. Therefore:

$$F = \lvert \mathbf{x}_u \rvert\,\lvert \mathbf{x}_v \rvert \cos\theta$$

| $F$ | Angle between parameter directions |
|---|---|
| $F = 0$ | perpendicular |
| $F > 0$ | acute |
| $F < 0$ | obtuse |

> Notice that $F = 0$ means the parameter directions are perpendicular. It does not mean that the surface is flat.

## 12. The matrix form of the first fundamental form

We can express the first fundamental form using a matrix:

$$I = \begin{bmatrix} E & F \\ F & G \end{bmatrix}$$

Let the parameter-change vector be $\mathbf{w} = \begin{bmatrix} du \\ dv \end{bmatrix}$. Then:

$$ds^2 = \mathbf{w}^\top I\,\mathbf{w}$$

Expanding the matrix multiplication gives $ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2$.

The matrix $I$ represents the **metric** of the surface in the chosen parameter coordinates. The metric tells us how parameter changes correspond to actual lengths and angles on the surface.

This is important because the coordinates $u$ and $v$ do not necessarily measure physical distances directly. For example, a change of 0.1 in $u$ may correspond to a different physical distance at different points on the surface. The coefficients $E$, $F$, and $G$ account for this.

## 13. How does the first fundamental form calculate angles?

Suppose we have two tangent vectors:

$$\mathbf{t}_1 = a_1\mathbf{x}_u + b_1\mathbf{x}_v, \qquad \mathbf{t}_2 = a_2\mathbf{x}_u + b_2\mathbf{x}_v$$

> The purpose of introducing $\mathbf{t}_1$ and $\mathbf{t}_2$ is therefore to make the first fundamental form applicable to arbitrary tangent directions, rather than only to the two parameter directions.

Their dot product is:

$$\mathbf{t}_1 \cdot \mathbf{t}_2 = E\,a_1a_2 + F(a_1b_2 + b_1a_2) + G\,b_1b_2$$

The angle $\varphi$ between them satisfies:

$$\cos\varphi = \frac{\mathbf{t}_1 \cdot \mathbf{t}_2}{\lvert \mathbf{t}_1 \rvert\,\lvert \mathbf{t}_2 \rvert}$$

The first fundamental form provides all the dot products needed to calculate this angle. Thus, the first fundamental form determines both lengths and angles on the surface.

It also allows us to calculate areas. The area element is:

$$dA = \lvert \mathbf{x}_u \times \mathbf{x}_v \rvert\,du\,dv$$

> The reason is that the cross product gives the area of a parallelogram, and $(du, dv)$ scales that area to the tiny piece of the surface we want to measure.

Using the cross-product identity $\lvert \mathbf{x}_u \times \mathbf{x}_v \rvert^2 = \lvert \mathbf{x}_u \rvert^2 \lvert \mathbf{x}_v \rvert^2 - (\mathbf{x}_u \cdot \mathbf{x}_v)^2$, we obtain:

$$\boxed{dA = \sqrt{EG - F^2}\;du\,dv}$$

Therefore, the first fundamental form also determines the local surface-area element.

### Why the area element works

1. **The cross product gives area.** For two vectors $\mathbf{a}$ and $\mathbf{b}$, the area of the parallelogram they form is: Area $= \lvert \mathbf{a} \times \mathbf{b} \rvert$.
2. **The parallelogram from small changes.** For a surface $\mathbf{x}(u,v)$, small parameter changes $du$ and $dv$ produce two displacement vectors: $d\mathbf{x}_1 = \mathbf{x}_u\,du$, $d\mathbf{x}_2 = \mathbf{x}_v\,dv$. These form a small parallelogram in the tangent plane, approximating a tiny patch of the surface.
3. **Apply the cross product.** The area of this parallelogram is approximately $dA = \lvert d\mathbf{x}_1 \times d\mathbf{x}_2 \rvert$. Substitute the displacement vectors: $dA = \lvert (\mathbf{x}_u\,du) \times (\mathbf{x}_v\,dv) \rvert$.
4. **Result.** Taking the scalar factors outside the cross product gives $dA = \lvert \mathbf{x}_u \times \mathbf{x}_v \rvert\,du\,dv$. This is the infinitesimal surface-area element.
5. **Riemann sums and integration.** To calculate the total surface area, divide the parameter domain into many small rectangles. Approximate each corresponding surface patch by a parallelogram and add their areas: $A \approx \sum \lvert \mathbf{x}_u \times \mathbf{x}_v \rvert\,\Delta u\,\Delta v$. As the rectangles become smaller, this Riemann sum approaches the exact surface area:

$$A = \iint \lvert \mathbf{x}_u \times \mathbf{x}_v \rvert\,du\,dv$$

The double integral adds the infinitesimal areas over the entire parameter domain.

## 14. Example: a sphere

Consider a sphere of radius $R$ parameterized by longitude $u$ and latitude-like angle $v$:

$$\mathbf{x}(u,v) = \big(R\cos v\cos u,\; R\cos v\sin u,\; R\sin v\big)$$

Calculate the partial derivatives:

$$\mathbf{x}_u = (-R\cos v\sin u,\; R\cos v\cos u,\; 0)$$

$$\mathbf{x}_v = (-R\sin v\cos u,\; -R\sin v\sin u,\; R\cos v)$$

Now calculate $E$:

$$E = \mathbf{x}_u \cdot \mathbf{x}_u = R^2\cos^2 v\,\sin^2 u + R^2\cos^2 v\,\cos^2 u$$

Using $\sin^2 u + \cos^2 u = 1$: $E = R^2\cos^2 v$.

Next, calculate $G$:

$$G = \mathbf{x}_v \cdot \mathbf{x}_v = R^2\sin^2 v\,\cos^2 u + R^2\sin^2 v\,\sin^2 u + R^2\cos^2 v$$

Using $\sin^2 u + \cos^2 u = 1$: $G = R^2\sin^2 v + R^2\cos^2 v$. Therefore $G = R^2$.

Finally, calculate $F = \mathbf{x}_u \cdot \mathbf{x}_v$. The terms involving $\sin u\cos u$ cancel, and the remaining terms are zero. Therefore $F = 0$.

The first fundamental form of the sphere is:

$$ds^2 = R^2\cos^2 v\;du^2 + R^2\,dv^2$$

This tells us the squared length of a small displacement along the sphere.

- **If we move only in the $u$ direction**, then $dv = 0$: $ds^2 = R^2\cos^2 v\,du^2$. Therefore $ds = R\lvert\cos v\rvert\,\lvert du\rvert$. The physical distance associated with a given longitude change depends on the latitude-like angle $v$. Near the equator, the circles of constant $v$ have large radii. Near the poles, these circles become smaller. At the poles, longitude is not a regular coordinate, which is why this parameterization becomes singular there.
- **If we move only in the $v$ direction**, then $du = 0$: $ds^2 = R^2\,dv^2$. Therefore $ds = R\lvert dv\rvert$. This shows that equal changes in $v$ correspond to equal distances along the meridians, away from the coordinate singularities.

## 15. What the first fundamental form does not tell us

The first fundamental form measures **intrinsic geometry**: lengths, angles, and areas on the surface. It does not, by itself, describe the complete way the surface bends in three-dimensional space.

For example, imagine wrapping a rectangular sheet around a cylinder:

- **Flat sheet:** Distances between nearby points are measured on the flat sheet.
- **Cylinder:** The same points are now on the curved surface, but their local distances remain unchanged.

For example, a tiny rectangle on the sheet becomes a tiny curved patch on the cylinder, but its lengths and angles remain the same.

> **The important distinction:** The sheet and cylinder have the same intrinsic geometry, but different shapes in 3D space. The sheet is flat, while the cylinder is curved in 3D. This is why the first fundamental form can describe both surfaces identically, even though they look different.
>
> (Important distinction: The angle measured on the surface stays the same. The angle that the lines make in 3D space relative to some external direction may change.)

Their first fundamental forms can be identical under suitable parameterizations, even though one surface is flat and the other bends in space. To describe normal curvature and other bending properties, we introduce the second fundamental form.

| The first fundamental form answers | The second fundamental form helps answer |
|---|---|
| How long is this tangent displacement? | How does the surface bend in a particular tangent direction? |
| What is the angle between these tangent directions? | |
| What is the area of this small surface patch? | |

These two forms describe different aspects of surface geometry. The first fundamental form measures the geometry within the surface. The second fundamental form describes how the surface bends relative to its normal direction.

## Topics

[[Cross product]] · [[Curvature]] · [[Derivative]] · [[Dot product]] · [[Fundamental forms]] · [[Integration]] · [[Span and rank (topic)]]
