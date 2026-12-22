---
type: concept
level: 3-advanced
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_second_foundamental_form.py
part_of: "[[Second fundamental form]]"
tags: [math/geometry-processing, level/3-advanced]
---
# Second fundamental form: logical order

Part 2 of [[Second fundamental form]] · Map: [[Geometry processing (map)]]


*Complete logical order: second fundamental form*

## 1. The goal

We want to measure how a surface bends in a particular tangent direction at a point. We already know how to describe a direction using a tangent vector. The question is how to measure the surface's bending in that direction.

## 2. Describe the surface

Represent the surface using a parametrization $x(u,v)$. The tangent vectors are:

- $x_u$ = partial derivative of $x$ with respect to $u$
- $x_v$ = partial derivative of $x$ with respect to $v$

These vectors span the tangent plane at a regular point.

## 3. Calculate the second derivatives

Differentiate the tangent vectors again:

- $x_{uu}$ = partial derivative of $x_u$ with respect to $u$
- $x_{uv}$ = partial derivative of $x_u$ with respect to $v$
- $x_{vv}$ = partial derivative of $x_v$ with respect to $v$

These vectors describe how the tangent basis vectors change as the parameters change. However, their changes can have both tangential and normal components. We want the normal components because they describe the surface's normal bending.

## 4. Extract the normal components

Calculate the unit normal $n$ to the surface. Then define:

$$e = n\cdot x_{uu}, \qquad f = n\cdot x_{uv}, \qquad g = n\cdot x_{vv}$$

The dot product extracts the component along the normal direction. Therefore, $e$, $f$, and $g$ describe the normal components of the changes in the tangent basis vectors.

If one of these coefficients is zero, the corresponding second derivative has no normal component. This does not necessarily mean the surface has zero curvature in every direction.

## 5. We already know the direction we want

Suppose we choose a tangent vector:

$$T = a\,x_u + b\,x_v$$

The coefficients $a$ and $b$ describe the direction in the tangent basis. If $T$ is a unit vector, we want to calculate the normal curvature in this direction. We do not need to construct a curve explicitly just to perform this calculation.

## 6. How do we combine e, f, and g?

The second fundamental form combines them as:

$$\mathrm{II}(T,T) = e\,a^2 + 2f\,ab + g\,b^2$$

**Why this combination?** To understand its origin, consider an actual curve on the surface:

$$C(t) = x(u(t), v(t))$$

This curve describes a moving point on the surface. Its tangent vector is:

$$C' = x_u\,u' + x_v\,v'$$

Its second derivative is:

$$C'' = x_{uu}(u')^2 + 2x_{uv}\,u'v' + x_{vv}(v')^2 + x_u\,u'' + x_v\,v''$$

The second derivative describes how the tangent vector of the curve changes. Take the dot product with the surface normal $n$. Because $x_u$ and $x_v$ lie in the tangent plane:

$$n\cdot x_u = 0, \qquad n\cdot x_v = 0$$

Therefore, the last two terms disappear. Using the definitions of $e$, $f$, and $g$ gives:

$$n\cdot C'' = e(u')^2 + 2f\,u'v' + g(v')^2$$

This is where the combination comes from. It follows directly from differentiating the curve and extracting the normal component of its second derivative.

The factor 2 appears because the mixed derivative occurs twice when applying the product and chain rules.

## 7. Why introduce the curve if we already have the tangent vector?

The tangent vector already tells us the direction. The curve is introduced to explain why the second fundamental form measures normal curvature.

- $C'$ gives the direction of travel.
- $C''$ describes how that tangent vector changes along the curve.
- $n\cdot C''$ extracts the normal component of that change.

This connects the second fundamental form to the familiar geometric idea of curvature. The curve is useful for the derivation, but it is not necessary for every subsequent calculation.

## 8. How do we obtain normal curvature?

The expression $n\cdot C''$ depends on the curve's parameter speed. If the curve is a unit-speed normal section, then:

$$k_n = n\cdot C'' = \mathrm{II}(T,T)$$

Here, $T$ is a unit tangent vector. For a direction that is not unit length, normal curvature is calculated by dividing the second fundamental form by the squared length of the direction:

$$k_n = \frac{\mathrm{II}(T,T)}{\mathrm{I}(T,T)}$$

In parameter components:

$$k_n = \frac{e\,a^2 + 2f\,ab + g\,b^2}{E\,a^2 + 2F\,ab + G\,b^2}$$

where $E = x_u\cdot x_u$, $F = x_u\cdot x_v$, $G = x_v\cdot x_v$. The denominator accounts for the length of the direction.

For an arbitrary curve on the surface, its total curvature may also include bending within the tangent plane. Its total curvature is not necessarily equal to its normal curvature.

## 9. The complete reasoning in one chain

1. **Goal:** Measure surface bending in a chosen direction.
2. Choose a tangent direction $T$.
3. Calculate $x_{uu}$, $x_{uv}$, and $x_{vv}$.
4. Project these second derivatives onto the surface normal to obtain $e$, $f$, and $g$.
5. Combine these coefficients according to the chosen direction: $\mathrm{II}(T,T) = e\,a^2 + 2f\,ab + g\,b^2$. This gives the normal bending quantity for that direction.
6. Normalize by the squared direction length if $T$ is not a unit vector.
7. The result is the normal curvature.

The curve $C(t)$ is introduced to derive and explain why this formula measures normal curvature, not because we need a curve every time we calculate it.

> **The strength of the second fundamental form.**
>
> **Q:** Why can we calculate the curvature of a specific intersection curve without actually finding that curve?
>
> **A:** The answer is that the second fundamental form gives us the normal curvature of any curve on the surface, based only on its tangent direction at the point.

← [[Second fundamental form - concepts and proof]] · [[Why the second fundamental form]] →

## Topics

[[Change of basis (topic)]] · [[Curvature]] · [[Derivative]] · [[Dot product]] · [[Fundamental forms]]
