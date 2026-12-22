---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_second_foundamental_form.py
part_of: "[[Second fundamental form]]"
tags: [math/geometry-processing, level/3-advanced]
---
# Second fundamental form: concepts and proof

Part 1 of [[Second fundamental form]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> The [[First fundamental form]] measures lengths and angles *within* a surface but cannot tell a flat sheet from a cylinder. The **second fundamental form** measures how the surface **bends** in 3D: how fast it curves away from its tangent plane, in the direction of the normal. This note builds it from the normal vector and normal curvature and proves the formula $\kappa_n = \frac{L\,du^2 + 2M\,du\,dv + N\,dv^2}{E\,du^2 + 2F\,du\,dv + G\,dv^2}$. Next: [[Principal curvatures]], [[Curvature tensor]].

## 1. Starting point: the first fundamental form

A surface can be described by a parametrization:

$$x(u,v) = \big(x(u,v),\ y(u,v),\ z(u,v)\big)$$

Here, $u$ and $v$ are parameters that identify a point on the surface. The two tangent vectors are:

- $x_u$ = partial derivative of $x$ with respect to $u$
- $x_v$ = partial derivative of $x$ with respect to $v$

They describe the directions in which the surface changes when we vary $u$ or $v$. Any tangent vector can be written as:

$$t = a\,x_u + b\,x_v$$

where $a$ and $b$ describe how much we move in each parameter direction.

The first fundamental form measures lengths and angles on the surface. For a small movement $(du,dv)$, the squared distance is:

$$ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2$$

where $E = x_u\cdot x_u$, $F = x_u\cdot x_v$, $G = x_v\cdot x_v$. The dot product measures the lengths of the tangent vectors and the angle between them.

Therefore, the first fundamental form tells us how distances and angles behave on the surface. But it does not tell us how the surface bends in 3D space. For example, a flat sheet and a cylinder can have the same local distances and angles when the sheet is wrapped around the cylinder without stretching.

To describe bending, we need the second fundamental form.

## 2. The normal vector: the direction perpendicular to the surface

At a point on a regular surface, $x_u$ and $x_v$ span the tangent plane. A normal vector is perpendicular to both tangent vectors. We can calculate it using the cross product: $N = x_u \times x_v$. To obtain a unit normal vector, we divide by its length:

$$n = \frac{x_u \times x_v}{|x_u \times x_v|}$$

The unit normal has length 1. It describes the direction perpendicular to the surface at each point.

As we move along a curved surface, the normal vector may change direction. This change is important because it helps us measure how the surface bends.

- For a plane, the unit normal is constant.
- For a sphere, the unit normal changes as we move across the surface.
- For a cylinder, the unit normal changes around the cylinder but remains unchanged when moving along its axis.

## 3. How can we measure the bending of a surface?

Consider moving along a curve drawn on a surface. As we move, two things can change:

1. Our position on the surface changes.
2. The direction of the surface's normal vector may change.

The second point tells us something about the surface's bending.

To understand this, imagine walking along a circle. The tangent direction changes continuously as you move around the circle. The circle's curvature measures how quickly its tangent direction changes with distance travelled.

For a surface, we can study bending by examining how its normal vector changes as we move in a particular tangent direction. However, we must distinguish between two concepts:

- **Curve curvature:** Measures how quickly the direction of a curve changes.
- **Surface curvature:** Describes how the surface bends, which we can investigate by examining curves lying on the surface.

A curve on a surface may bend in different ways depending on the direction in which we travel. This is why surface curvature depends on the chosen tangent direction.

## 4. Normal curvature: the curvature of a surface in a particular direction

Choose a point $p$ on a surface and a unit tangent direction $t$. Imagine a plane passing through $p$ that contains both:

- The tangent direction $t$.
- The surface normal $n$.

This is called the **normal section plane**. The plane intersects the surface, producing a curve through $p$. The curvature of this curve at $p$ is called the **normal curvature** in direction $t$. We denote it by $k_n(t)$.

The sign of normal curvature depends on the chosen orientation of the normal vector and the convention being used. Intuitively:

- Positive normal curvature means the surface bends toward one side of the chosen normal convention.
- Negative normal curvature means it bends toward the opposite side.
- Zero normal curvature means there is no normal bending in that direction at that point.

For example:

- On a sphere, normal curvature is nonzero in every tangent direction.
- On a cylinder, normal curvature is nonzero around the circular direction but zero along the straight axis direction.
- On a plane, normal curvature is zero in every direction.

The second fundamental form gives us a mathematical way to calculate this normal curvature.

## 5. The key idea behind the second fundamental form

The first fundamental form measures lengths and angles using the tangent vectors. The second fundamental form measures bending using the surface's second derivatives and its normal vector.

The second derivatives describe how the tangent vectors change as we move along the surface. For example:

- $x_{uu}$ = partial derivative of $x_u$ with respect to $u$
- $x_{uv}$ = partial derivative of $x_u$ with respect to $v$
- $x_{vv}$ = partial derivative of $x_v$ with respect to $v$

These derivatives describe changes in the surface's tangent directions. But not all these changes represent bending perpendicular to the surface. Some changes may simply describe how the tangent vectors change within the tangent plane because of the parametrization.

> Geometrically, it means the tangent vector changes, but the surface does not bend away from its tangent plane because of that change.

> The second fundamental form measures the surface's bending perpendicular to its tangent plane, not the bending of every curve that lies on the surface.

> When we increase $u$ or $v$, we move to a new point on the surface, where the tangent plane may be different. The second derivatives ($x_{uu}$, $x_{uv}$, $x_{vv}$) measure how the tangent vectors change as we move in specific parameter directions. These changes can have two components:
>
> - **Within the original tangent plane:** does not contribute to the second fundamental form.
> - **Perpendicular to the original tangent plane:** captures the surface's normal bending.
>
> We isolate the perpendicular component by taking the dot product with the unit normal $n$: $e = n\cdot x_{uu}$, $f = n\cdot x_{uv}$, $g = n\cdot x_{vv}$.
>
> **Example:** A flat plane can have changing tangent vectors. For example, the surface is flat, but the path you follow on it is curved. On a cylinder, the tangent vectors change direction as we move around it, producing a nonzero normal component and therefore nonzero normal curvature.

To isolate the part associated with bending, we take the dot product of each second derivative with the unit normal vector. Define:

$$e = n\cdot x_{uu}, \qquad f = n\cdot x_{uv}, \qquad g = n\cdot x_{vv}$$

These three coefficients describe the surface's normal bending in the parameter directions and their mixed direction. The second fundamental form is:

$$\mathrm{II} = e\,du^2 + 2f\,du\,dv + g\,dv^2$$

(We can calculate normal curvature directly from the tangent vector and the second fundamental form, without explicitly constructing a curve.)

For a tangent vector $t = a\,x_u + b\,x_v$, its corresponding quadratic form is:

$$\mathrm{II}(t,t) = e\,a^2 + 2f\,ab + g\,b^2$$

If $t$ is a unit tangent vector, its normal curvature is $k_n(t) = \mathrm{II}(t,t)$. If $t$ is not a unit vector, we must divide by its squared length:

$$k_n(t) = \frac{\mathrm{II}(t,t)}{\mathrm{I}(t,t)}$$

where $\mathrm{I}(t,t)$ is the first fundamental form evaluated on $t$. More generally, if $t = a\,x_u + b\,x_v$, then $\mathrm{I}(t,t) = E\,a^2 + 2F\,ab + G\,b^2$. Therefore:

$$k_n(t) = \frac{e\,a^2 + 2f\,ab + g\,b^2}{E\,a^2 + 2F\,ab + G\,b^2}$$

This is the relationship between the first and second fundamental forms. The first fundamental form gives the squared length of the direction. The second fundamental form gives the normal bending associated with that direction.

## 6. Proof of the second fundamental form

We will derive the formula step by step.

### Step 1: Describe a curve on the surface

(We want to study the curve created by intersecting the surface with the plane containing the surface normal and a chosen tangent direction.) Let a curve on the surface be:

$$c(s) = x(u(s), v(s))$$

Here, $s$ is the curve parameter.

> **Example of finding the curve:**
>
> 1. **Surface:** $z = x^2 + y^2$. Parametrization: $X(u,v) = (u, v, u^2 + v^2)$
> 2. **Choose the cutting plane:** We want the normal section at the origin in the x-direction. The tangent direction is along x, and the normal is along z. Therefore, the plane is $y = 0$.
> 3. **Find the intersection:** Substitute $y = 0$ into the surface equation: $z = x^2$
> 4. **Parametrize the curve:** Let $x = s$. Then $y = 0$ and $z = s^2$. Therefore, $c(s) = (s, 0, s^2)$.
> 5. **General idea:** The curve formula comes from intersecting the surface with the chosen plane, then parametrizing the resulting curve.

We assume $s$ is arc length, so the curve has unit speed: $|c'(s)| = 1$.

> **How to reparametrize a curve using arc length.** Example: $c(t) = (t, 0, t^2)$.
>
> 1. Differentiate the curve: $c'(t) = (1, 0, 2t)$
> 2. Calculate the speed: $|c'(t)| = \sqrt{1 + 4t^2}$. Since the speed is not constant, $t$ is not arc length.
> 3. Calculate the arc length from $t = 0$: $s(t) = \int_0^t \sqrt{1 + 4r^2}\,dr$. Here, $r$ is a dummy integration variable.
> 4. Invert the relationship to obtain $t = t(s)$.
> 5. Replace $t$ with $t(s)$ in the original curve: $c(s) = (t(s), 0, t(s)^2)$. Now, $|dc/ds| = 1$, meaning $s$ is the arc length parameter and the curve has unit speed.
>
> **Key idea:** We replace the original parameter with the distance travelled along the curve.

At a particular point, its tangent vector is:

$$c'(s) = x_u\,u' + x_v\,v'$$

The quantities $u'$ and $v'$ tell us how quickly the surface parameters change along the curve.

### Step 2: Differentiate the curve again

Differentiate $c'(s)$ with respect to $s$. Using the product rule and chain rule, we obtain:

$$c''(s) = x_{uu}(u')^2 + 2x_{uv}\,u'v' + x_{vv}(v')^2 + x_u\,u'' + x_v\,v''$$

Summary of the chain:

$$c(s) = x(u(s), v(s)), \qquad c'(s) = x_u\,u' + x_v\,v', \qquad c''(s) = x_{uu}(u')^2 + 2x_{uv}\,u'v' + x_{vv}(v')^2 + x_u\,u'' + x_v\,v''$$

**Why do we obtain these terms?** The first three terms come from changes in the tangent vectors as the point moves across the surface. The last two terms come from changes in the parameter velocities $u'$ and $v'$.

The vector $c''(s)$ is the acceleration of the curve with respect to arc length. For a unit-speed curve, its magnitude is the curve's curvature.

### Step 3: Take the dot product with the surface normal

We want to isolate the part of $c''(s)$ perpendicular to the surface. Therefore, calculate $n\cdot c''(s)$. Substituting the expression from Step 2 gives:

$$n\cdot c''(s) = (n\cdot x_{uu})(u')^2 + 2(n\cdot x_{uv})\,u'v' + (n\cdot x_{vv})(v')^2 + (n\cdot x_u)\,u'' + (n\cdot x_v)\,v''$$

But the normal vector is perpendicular to both tangent vectors: $n\cdot x_u = 0$, $n\cdot x_v = 0$. Therefore, the final two terms vanish. We obtain:

$$n\cdot c''(s) = (n\cdot x_{uu})(u')^2 + 2(n\cdot x_{uv})\,u'v' + (n\cdot x_{vv})(v')^2$$

Using the definitions $e = n\cdot x_{uu}$, $f = n\cdot x_{uv}$, $g = n\cdot x_{vv}$, we get:

$$n\cdot c''(s) = e(u')^2 + 2f\,u'v' + g(v')^2$$

This is the second fundamental form evaluated along the curve's parameter velocity.

### Step 4: Connect this result to normal curvature

For a unit-speed curve, $c''(s)$ describes how its tangent direction changes. Its normal component, $n\cdot c''(s)$, describes the component of that change perpendicular to the surface. For the normal section curve, this component equals its signed curvature, using the chosen normal convention. Therefore:

$$k_n(t) = e(u')^2 + 2f\,u'v' + g(v')^2$$

Here, $t = c'(s)$ is a unit tangent vector. Consequently:

$$\mathrm{II}(t,t) = e(u')^2 + 2f\,u'v' + g(v')^2$$

and, because the curve has unit speed: $k_n(t) = \mathrm{II}(t,t)$. This proves the second fundamental form's relationship with normal curvature. ■

### Step 5: Express the result for any tangent vector

If the tangent vector is not a unit vector, its squared length is:

$$|t|^2 = E\,a^2 + 2F\,ab + G\,b^2$$

Normal curvature is measured per unit squared tangent length. Thus $k_n(t) = \mathrm{II}(t,t)/\mathrm{I}(t,t)$, or, explicitly:

$$k_n(t) = \frac{e\,a^2 + 2f\,ab + g\,b^2}{E\,a^2 + 2F\,ab + G\,b^2}$$

This is the general formula for normal curvature.

## 7. Example: a cylinder

Consider a cylinder of radius $R$. A parametrization is:

$$x(u,v) = (R\cos u,\ R\sin u,\ v)$$

Here: $u$ describes movement around the cylinder; $v$ describes movement along its axis.

First, calculate the tangent vectors:

$$x_u = (-R\sin u,\ R\cos u,\ 0), \qquad x_v = (0, 0, 1)$$

The first fundamental form coefficients are:

$$E = x_u\cdot x_u = R^2, \qquad F = x_u\cdot x_v = 0, \qquad G = x_v\cdot x_v = 1$$

Therefore: $\mathrm{I} = R^2\,du^2 + dv^2$. These coefficients describe distances on the cylinder.

Now calculate the second derivatives:

$$x_{uu} = (-R\cos u,\ -R\sin u,\ 0), \qquad x_{uv} = (0, 0, 0), \qquad x_{vv} = (0, 0, 0)$$

The outward unit normal is $n = (\cos u, \sin u, 0)$. Calculate the second fundamental form coefficients:

$$e = n\cdot x_{uu} = -R, \qquad f = n\cdot x_{uv} = 0, \qquad g = n\cdot x_{vv} = 0$$

Therefore: $\mathrm{II} = -R\,du^2$. The negative sign comes from our choice of outward normal and the convention $k_n = n\cdot c''$.

For movement around the cylinder, choose a unit tangent vector in the circular direction. Its parameter velocity satisfies $u' = 1/R$, $v' = 0$. Therefore:

$$k_n = e(u')^2 = -R(1/R)^2 = -\frac1R$$

The magnitude of the normal curvature is $|k_n| = 1/R$.

> **In more detail:** For a cylinder of radius $R$, we use the parametrization $X(u,v) = (R\cos u, R\sin u, v)$. Here: $u$ is the angle around the cylinder, measured in radians; $v$ is the height. To move around the circular cross-section, we keep $v$ constant and change $u$.
>
> **Why is $du/ds = 1/R$?** The arc length of a circle is $s = Ru$. Therefore $u = s/R$. Differentiating with respect to $s$ gives $du/ds = 1/R$. This means that moving one unit of distance along the circle changes the angle by $1/R$ radians.
>
> **Now calculate the normal curvature.** The second fundamental form coefficient is $e = n\cdot X_{uu} = -R$. Since we move around the circle, $v$ remains constant, so $v' = 0$. The normal curvature is $k_n = e(du/ds)^2$. Substituting $e = -R$ and $du/ds = 1/R$: $k_n = (-R)(1/R)^2 = -1/R$. Therefore, the magnitude of the normal curvature is $|k_n| = 1/R$.
>
> The negative sign comes from choosing the outward-pointing normal. The curvature magnitude is $1/R$, as expected for a circle of radius $R$.

This agrees with the curvature of a circle of radius $R$.

Now consider movement along the cylinder's axis: $u' = 0$, $v' = 1$. Then:

$$k_n = e(u')^2 + 2f\,u'v' + g(v')^2 = 0$$

> Thus, the cylinder bends around its circular direction but has zero normal curvature along its straight axis.

[[Second fundamental form - logical order]] →

## Topics

[[Arc length (topic)]] · [[Circular statistics]] · [[Curvature]] · [[Derivative]] · [[Dot product]] · [[Fundamental forms]] · [[Integration]] · [[Parametric curves and surfaces]]
