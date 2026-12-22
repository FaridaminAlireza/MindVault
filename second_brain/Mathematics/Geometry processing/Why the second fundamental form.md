---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_second_foundamental_form.py
part_of: "[[Second fundamental form]]"
tags: [math/geometry-processing, level/3-advanced]
---
# Why the second fundamental form

Part 3 of [[Second fundamental form]] · Map: [[Geometry processing (map)]]


*Why the second fundamental form gives the curvature of a specific intersection curve*

## 1. The original problem

Suppose we have a surface $S$ and a point $p$ on it. We choose a plane that contains:

- The normal vector $n$ of the surface at $p$.
- A chosen tangent direction $T$ at $p$.

The plane intersects the surface and produces a curve $C$. We want to calculate the normal curvature of this specific intersection curve at $p$. The direct formula is:

$$k_n = c''(0)\cdot n$$

where:

- $c(t)$ is the intersection curve, parameterized by arc length.
- $c''(0)$ is the acceleration (the rate of change in $c'(0)$) at $p$.
- $n$ is the unit normal of the surface at $p$.

The problem is that finding the intersection curve $c(t)$ explicitly may be difficult. The key idea is that we can calculate its normal curvature without finding the entire curve.

## 2. Express the curve using the surface parameters

Suppose the surface is parameterized by $r(u,v)$ where $u$ and $v$ are the two surface parameters. Any curve lying on this surface can be written as

$$c(t) = r(u(t), v(t))$$

This includes the specific curve produced by intersecting the surface with our chosen plane. Here:

- $r(u,v)$ describes the surface.
- $u(t)$ describes how the first surface parameter changes along the curve.
- $v(t)$ describes how the second surface parameter changes along the curve.
- $c(t)$ describes the resulting curve in 3D space.

> We do not need to find $u(t)$ and $v(t)$ for the entire intersection curve. We only need their first derivatives at the point of interest.

## 3. Derive the general formula

Starting from $c(t) = r(u(t), v(t))$, differentiate with respect to $t$ using the chain rule:

$$c' = r_u\,u' + r_v\,v'$$

Differentiate again:

$$c'' = r_{uu}(u')^2 + 2r_{uv}\,u'v' + r_{vv}(v')^2 + r_u\,u'' + r_v\,v''$$

The normal curvature is $k_n = c''\cdot n$. Substituting the expression for $c''$:

$$k_n = \left[r_{uu}(u')^2 + 2r_{uv}\,u'v' + r_{vv}(v')^2 + r_u\,u'' + r_v\,v''\right]\cdot n$$

Because $r_u$ and $r_v$ are tangent vectors to the surface, they are perpendicular to the surface normal $n$. Therefore, $r_u\cdot n = 0$ and $r_v\cdot n = 0$. Consequently, the last two terms disappear:

$$k_n = (r_{uu}\cdot n)(u')^2 + 2(r_{uv}\cdot n)\,u'v' + (r_{vv}\cdot n)(v')^2$$

Define the second fundamental form coefficients:

$$e = r_{uu}\cdot n, \qquad f = r_{uv}\cdot n, \qquad g = r_{vv}\cdot n$$

We obtain

$$k_n = e(u')^2 + 2f\,u'v' + g(v')^2$$

This formula gives the normal curvature for any unit-speed curve on the surface.

- The important point is that the formula does not require us to find the curve explicitly.
- We only need: the surface's second fundamental form coefficients $e$, $f$, and $g$; the values of $u'$ and $v'$ at the point.

## 4. Why can we use the tangent direction instead of finding the intersection curve?

At the point $p$, the curve's velocity is $c' = r_u\,u' + r_v\,v'$. Because the curve is parameterized by arc length, $c'$ is a unit tangent vector $T$. Therefore,

$$T = r_u\,u' + r_v\,v'$$

This equation tells us that $u'$ and $v'$ describe the chosen tangent direction in terms of the surface parameters. Once we know the tangent direction, we can determine $u'$ and $v'$ at $p$. We can then substitute them into the second fundamental form formula.

We do not need the entire intersection curve because its normal curvature at $p$ depends only on the surface and its tangent direction at that point.

## 5. Example: a cylinder

Consider a cylinder of radius $R$, parameterized by

$$r(u,v) = (R\cos u,\ R\sin u,\ v)$$

Here: $u$ determines the position around the cylinder; $v$ determines the height.

Suppose we choose the tangent direction that follows the circular cross-section of the cylinder. The corresponding normal plane intersects the cylinder in a circle of radius $R$. We know that the magnitude of this circle's curvature is $|k_n| = 1/R$.

Now we will obtain the same result using the second fundamental form, without explicitly finding the intersection circle.

### Step 1: Find the surface tangent vectors

Differentiate $r(u,v)$ with respect to $u$ and $v$:

$$r_u = (-R\sin u,\ R\cos u,\ 0), \qquad r_v = (0, 0, 1)$$

The vector $r_u$ points around the cylinder, while $r_v$ points vertically. Their lengths are $|r_u| = R$, $|r_v| = 1$. Therefore, $r_u$ is not a unit vector, but $r_v$ is a unit vector.

### Step 2: Understand the chosen curve's parameters

We want to follow the circular direction around the cylinder while remaining at the same height. Therefore, as we move along the curve: $u$ changes; $v$ remains constant. Since the height remains constant, $v(t) = v_0$, where $v_0$ is the fixed height of the circle. Differentiating with respect to $t$ gives $v'(t) = 0$. In particular, $v'(0) = 0$. Now we need to determine $u'(0)$.

### Step 3: Why is u' = 1/R?

The parameter $u$ measures the angle around the cylinder, in radians. An angular change of $du$ corresponds to a small distance $ds$ along the circular direction. For a circle of radius $R$, arc length satisfies

$$ds = R\,du$$

This is the usual arc-length formula for a circle. Rearranging, $du/ds = 1/R$. Our curve is parameterized by arc length, so we use $s$ itself as the parameter $t$. Thus,

$$u'(t) = \frac{du}{dt} = \frac{du}{ds} = \frac1R$$

Therefore, at the point of interest, $u'(0) = 1/R$.

**We can also verify this using the velocity vector.** The curve's velocity is $c' = r_u\,u' + r_v\,v'$. Since $v' = 0$, $c' = r_u\,u'$. The curve is parameterized by arc length, so its velocity must have unit length: $|c'| = 1$. Consequently, $|r_u\,u'| = 1$. Using $|r_u| = R$, $R|u'| = 1$. Therefore, $|u'| = 1/R$.

For motion in the direction of increasing $u$, we choose the positive sign: $u' = 1/R$. For motion in the opposite direction, $u' = -1/R$. Both directions give the same curvature magnitude.

We have now established $u' = 1/R$, $v' = 0$. These values describe the circular tangent direction using the cylinder's surface parameters.

### Step 4: Calculate the second fundamental form coefficients

The surface's second derivatives are

$$r_{uu} = (-R\cos u,\ -R\sin u,\ 0), \qquad r_{uv} = (0, 0, 0), \qquad r_{vv} = (0, 0, 0)$$

For the outward unit normal, $n = (\cos u, \sin u, 0)$. The first coefficient is

$$e = r_{uu}\cdot n = -R\cos^2 u - R\sin^2 u$$

Using $\cos^2 u + \sin^2 u = 1$, $e = -R$. The other coefficients are $f = r_{uv}\cdot n = 0$, $g = r_{vv}\cdot n = 0$. Therefore,

$$e = -R, \qquad f = 0, \qquad g = 0$$

### Step 5: Apply the second fundamental form

Recall the formula $k_n = e(u')^2 + 2f\,u'v' + g(v')^2$. Substitute the values $e = -R$, $f = 0$, $g = 0$, $u' = 1/R$, $v' = 0$. We obtain

$$k_n = (-R)(1/R)^2 + 2(0)(1/R)(0) + (0)(0)^2$$

The last two terms are zero, so

$$k_n = -R(1/R^2) = -\frac1R$$

The magnitude is $|k_n| = 1/R$. This is exactly the curvature of a circle of radius $R$. The negative sign results from our choice of outward normal and the convention used for normal curvature.

## 6. What did we accomplish?

We started with a specific curve: the intersection of a normal plane and the cylinder. We could have explicitly parameterized that circle and differentiated it twice.

Instead, we used the cylinder's surface parameterization and identified the tangent direction: $u' = 1/R$, $v' = 0$. Then we substituted those values into the second fundamental form. We obtained the same curvature without explicitly calculating the intersection curve.

The reason this works is that the second fundamental form captures the normal component of the surface's second derivatives. At a given point, that component determines the normal curvature once the tangent direction is specified.

The intersection plane determines the tangent direction of the curve at the point. The second fundamental form then gives the curve's normal curvature directly.

> **Main takeaway:** We do not need to find the whole intersection curve. We only need its tangent direction at the point, because the surface and that tangent direction uniquely determine its normal curvature.

← [[Second fundamental form - logical order]]

## Topics

[[Arc length (topic)]] · [[Circular statistics]] · [[Curvature]] · [[Derivative]] · [[Fundamental forms]]
