---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_curvature.py
part_of: "[[Curvature and arc length]]"
tags: [math/geometry-processing, level/2-core]
---
# Proof that x''(s) = κ(s) n(s)

Part 2 of [[Curvature and arc length]] · Map: [[Geometry processing (map)]]

> [!abstract] Overview *(added)*
> A short proof of a key fact about curves: when a curve is parameterized by arc length, its second derivative points along the unit normal and its length is the curvature, $x''(s) = \kappa(s)\,n(s)$. The trick is to differentiate $\lVert x'(s) \rVert^2 = 1$, which shows that $x''$ is perpendicular to the tangent. Context: [[Curvature and arc-length parameterization]].

## 1. Arc-length parameterization

Let the curve be $x = x(s)$ where $s$ is arc length. Therefore,

$$|x'(s)| = 1$$

The derivative $x'(s)$ is the unit tangent: $T(s) = x'(s)$. Hence, $|T(s)| = 1$.

## 2. Differentiate the unit-length condition

Since $T(s)\cdot T(s) = 1$, differentiate with respect to $s$:

$$\frac{d}{ds}[T\cdot T] = \frac{d}{ds}[1]$$

The dot-product derivative rule is $\dfrac{d}{ds}(A\cdot B) = A'\cdot B + A\cdot B'$. Therefore, using the product rule:

$$T'\cdot T + T\cdot T' = 0$$

Since the dot product is symmetric: $2\,T'\cdot T = 0$. Therefore,

$$T'\cdot T = 0$$

Thus $T'$ is perpendicular to $T$. So $T'$ points in the normal direction.

## 3. Introduce the unit normal

The unit normal is defined as

$$n(s) = \frac{T'(s)}{|T'(s)|}$$

Therefore, $T'(s) = |T'(s)|\,n(s)$.

## 4. Use the definition of curvature

For an arc-length parameterization, curvature is defined by $\kappa(s) = |T'(s)|$. Therefore,

$$T'(s) = \kappa(s)\,n(s)$$

## 5. Relate T' to x''

Since $T(s) = x'(s)$, differentiate once more: $T'(s) = x''(s)$. Therefore,

$$\boxed{x''(s) = \kappa(s)\,n(s)}$$

**Meaning:**

| Symbol | Meaning |
|---|---|
| $x''(s)$ | bending vector |
| $\kappa(s)$ | magnitude of bending |
| $n(s)$ | direction of bending |

Thus the second derivative of an arc-length parameterized curve points in the normal direction, with magnitude equal to the curvature.

> "Note that in this definition curvature is signed and thus changes sign when the orientation of the normal is reversed."

← [[Curvature and arc-length parameterization]]

## Topics

[[Arc length (topic)]] · [[Curvature]] · [[Derivative]]
