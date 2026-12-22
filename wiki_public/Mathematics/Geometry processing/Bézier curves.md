---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_bezier_curve.py
tags: [math/geometry-processing, level/2-core]
---
# Bézier curves

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_bezier_curve.py`

![[bezier.png|560]]
*Figure: A cubic Bézier curve starts at P₀ and ends at P₃, tangent to the control polygon there. De Casteljau's algorithm finds the point at t = 0.4 by repeatedly interpolating 40 % along each segment (green, then red).*


*Cubic Bézier curve*

## 1. Basic idea

A cubic Bézier curve is a parametric polynomial curve controlled by four control points: $P_0, P_1, P_2, P_3$. The curve starts at $P_0$ and ends at $P_3$. The middle points $P_1$ and $P_2$ generally do not lie on the curve. Instead, they control its shape and tangent directions.

The cubic Bézier curve is

$$B(t) = (1 - t)^3P_0 + 3(1 - t)^2t\,P_1 + 3(1 - t)t^2P_2 + t^3P_3, \qquad 0 \le t \le 1.$$

The curve is called cubic because the highest power of $t$ is 3.

## 2. Why use a parameter t?

A Bézier curve is parametric. Instead of describing the curve as $y = f(x)$, we describe both coordinates as functions of $t$: $B(t) = (x(t), y(t))$. As $t$ moves from 0 to 1, we move along the curve.

- $t = 0$ gives the beginning of the curve.
- $t = 1$ gives the end of the curve.
- Values between 0 and 1 give points between the endpoints.

## 3. The Bernstein basis functions

The cubic Bézier equation can be written as

$$B(t) = b_0(t)P_0 + b_1(t)P_1 + b_2(t)P_2 + b_3(t)P_3,$$

where

$$b_0(t) = (1 - t)^3, \quad b_1(t) = 3(1 - t)^2t, \quad b_2(t) = 3(1 - t)t^2, \quad b_3(t) = t^3.$$

These are called the **cubic Bernstein basis polynomials**. Each basis function determines how strongly its corresponding control point influences the curve at a particular value of $t$.

## 4. The basis functions add to 1

An important property is $b_0(t) + b_1(t) + b_2(t) + b_3(t) = 1$. To prove this, add the four functions:

$$(1 - t)^3 + 3(1 - t)^2t + 3(1 - t)t^2 + t^3.$$

This is exactly the binomial expansion $[(1 - t) + t]^3$. Since $(1 - t) + t = 1$, we obtain $[(1 - t) + t]^3 = 1$. Therefore,

$$b_0(t) + b_1(t) + b_2(t) + b_3(t) = 1.$$

This property is called **partition of unity**.

## 5. Why partition of unity matters

The Bézier curve is $B(t) = b_0P_0 + b_1P_1 + b_2P_2 + b_3P_3$. The coefficients satisfy $b_0 + b_1 + b_2 + b_3 = 1$. Also, for $0 \le t \le 1$, $b_0, b_1, b_2, b_3 \ge 0$.

Therefore, $B(t)$ is a convex combination of the four control points. This means that the entire Bézier curve lies inside the convex hull of the control points.

> Geometrically, imagine stretching a rubber band around the four control points. The Bézier curve cannot leave the region enclosed by that rubber band.

This property is very useful in geometric modeling and CAD.

## 6. Proof that the curve starts at P₀

Set $t = 0$:

$$B(0) = (1 - 0)^3P_0 + 3(1 - 0)^2(0)P_1 + 3(1 - 0)(0)^2P_2 + (0)^3P_3.$$

All terms except the first become zero: $B(0) = P_0$. So the curve starts exactly at $P_0$.

## 7. Proof that the curve ends at P₃

Set $t = 1$:

$$B(1) = (1 - 1)^3P_0 + 3(1 - 1)^2(1)P_1 + 3(1 - 1)(1)^2P_2 + (1)^3P_3.$$

All terms except the last become zero: $B(1) = P_3$. So the curve ends exactly at $P_3$.

## 8. The endpoint tangents

The control points $P_1$ and $P_2$ have an especially important role. Differentiate the Bézier equation:

$$B'(t) = -3(1 - t)^2P_0 + 3\left[(1 - t)^2 - 2t(1 - t)\right]P_1 + 3\left[2t(1 - t) - t^2\right]P_2 + 3t^2P_3.$$

Now evaluate at $t = 0$: $B'(0) = -3P_0 + 3P_1$. Therefore,

$$B'(0) = 3(P_1 - P_0).$$

Thus, the initial tangent direction is determined by the vector $P_1 - P_0$. In other words, the first segment of the control polygon determines the tangent direction at the beginning of the curve.

## 9. The final tangent

Now evaluate the derivative at $t = 1$:

$$B'(1) = 3(P_3 - P_2).$$

The final tangent direction is therefore determined by $P_3 - P_2$. So we have:

- $P_0 \to P_1$ controls the initial tangent.
- $P_2 \to P_3$ controls the final tangent.

This is one of the most important geometric interpretations of a cubic Bézier curve.

## 10. Why the factor 3 appears

The factor 3 comes from the fact that the curve has degree 3. For a Bézier curve of general degree $n$,

$$B'(0) = n(P_1 - P_0), \qquad B'(1) = n(P_n - P_{n-1}).$$

The factor affects the speed at which the curve is traversed as $t$ changes. The direction of the tangent is determined by the corresponding control-point difference.

## 11. Deriving the Bézier curve using linear interpolation

The cubic Bézier curve has a particularly beautiful geometric construction. Start with four control points: $P_0, P_1, P_2, P_3$. First, linearly interpolate between neighboring points. Define

$$Q_0 = (1 - t)P_0 + tP_1, \qquad Q_1 = (1 - t)P_1 + tP_2, \qquad Q_2 = (1 - t)P_2 + tP_3.$$

These three points lie on the three control-polygon edges. As $t$ changes, $Q_0$, $Q_1$, and $Q_2$ move along those edges.

## 12. Second interpolation level

Now interpolate between the Q points:

$$R_0 = (1 - t)Q_0 + tQ_1, \qquad R_1 = (1 - t)Q_1 + tQ_2.$$

There are now only two points. Again, these points move as $t$ changes.

## 13. Third interpolation level

Finally, interpolate between $R_0$ and $R_1$:

$$B(t) = (1 - t)R_0 + tR_1.$$

There is now one point. That point is the Bézier curve point corresponding to parameter $t$. This construction is called **de Casteljau's algorithm**.

## 14. Deriving the cubic formula

Start with $Q_0$, $Q_1$, $Q_2$ as above. Now calculate $R_0 = (1 - t)Q_0 + tQ_1$. Substitute $Q_0$ and $Q_1$:

$$R_0 = (1 - t)\left[(1 - t)P_0 + tP_1\right] + t\left[(1 - t)P_1 + tP_2\right].$$

Expanding gives

$$R_0 = (1 - t)^2P_0 + 2t(1 - t)P_1 + t^2P_2.$$

Similarly,

$$R_1 = (1 - t)^2P_1 + 2t(1 - t)P_2 + t^2P_3.$$

Now perform the final interpolation, $B(t) = (1 - t)R_0 + tR_1$. Substituting $R_0$ and $R_1$ gives

$$B(t) = (1 - t)\left[(1 - t)^2P_0 + 2t(1 - t)P_1 + t^2P_2\right] + t\left[(1 - t)^2P_1 + 2t(1 - t)P_2 + t^2P_3\right].$$

| Collecting | Result |
|---|---|
| $P_0$ terms | $(1 - t)^3P_0$ |
| $P_1$ terms | $2t(1 - t)^2P_1 + t(1 - t)^2P_1 = 3t(1 - t)^2P_1$ |
| $P_2$ terms | $t^2(1 - t)P_2 + 2t^2(1 - t)P_2 = 3t^2(1 - t)P_2$ |
| $P_3$ terms | $t^3P_3$ |

Therefore,

$$B(t) = (1 - t)^3P_0 + 3(1 - t)^2t\,P_1 + 3(1 - t)t^2P_2 + t^3P_3.$$

This proves the cubic Bézier equation directly from repeated linear interpolation.

## 15. A concrete example

Suppose $P_0 = (0, 0)$, $P_1 = (1, 2)$, $P_2 = (3, 2)$, $P_3 = (4, 0)$. The curve is

$$B(t) = (1 - t)^3(0,0) + 3(1 - t)^2t(1,2) + 3(1 - t)t^2(3,2) + t^3(4,0).$$

At $t = 0$, $B(0) = (0,0)$. At $t = 1$, $B(1) = (4,0)$.

Now consider $t = 0.5$. The four basis functions become $b_0 = 0.125$, $b_1 = 0.375$, $b_2 = 0.375$, $b_3 = 0.125$. Therefore,

$$B(0.5) = 0.125P_0 + 0.375P_1 + 0.375P_2 + 0.125P_3.$$

Substituting the points gives $B(0.5) = (2, 1.5)$. Notice that the curve point is produced as a weighted combination of all four control points.

## 16. The geometric meaning of the control points

| Control point | Role |
|---|---|
| $P_0$ | determines the starting position |
| $P_3$ | determines the ending position |
| $P_1$ | strongly controls the initial direction |
| $P_2$ | strongly controls the final direction |

The positions of $P_1$ and $P_2$ also influence the curvature and overall shape of the curve. Importantly, $P_1$ and $P_2$ usually do not lie on the curve. They are control points rather than interpolation points.

## 17. Why is the curve called "cubic"?

The equation contains powers up to $t^3$. Therefore, it is a polynomial of degree 3. The general cubic polynomial has the form $a + bt + ct^2 + dt^3$.

The Bézier representation is another way of expressing a cubic polynomial, but instead of using coefficients $a, b, c, d$ directly, it uses four geometric control points and Bernstein basis functions.

## 18. Bézier form versus ordinary polynomial form

An ordinary cubic polynomial can be written as $f(t) = a + bt + ct^2 + dt^3$. A cubic Bézier curve is written as $B(t) = b_0(t)P_0 + b_1(t)P_1 + b_2(t)P_2 + b_3(t)P_3$.

The important difference is that the Bézier representation has a direct geometric interpretation. The four control points tell us how the curve should behave. This makes Bézier curves particularly convenient for geometric design.

## 19. The convex-hull property

Because $b_0 + b_1 + b_2 + b_3 = 1$ and $b_i \ge 0$, the Bézier curve is a convex combination of its control points. Therefore, $B(t)$ must lie inside the convex hull of $P_0, P_1, P_2, P_3$.

This gives us a powerful geometric guarantee: the curve cannot suddenly move far outside the region determined by its control points. This is one reason Bézier curves are convenient for interactive design.

## 20. The control polygon

The polygon formed by connecting $P_0 \to P_1 \to P_2 \to P_3$ is called the **control polygon**. The Bézier curve is influenced by this polygon.

- The first edge $P_0 \to P_1$ controls the starting tangent.
- The last edge $P_2 \to P_3$ controls the ending tangent.
- The middle portion $P_1 \to P_2$ strongly affects the middle shape of the curve.

## 21. Bézier curves and smoothness

Suppose two Bézier curves are joined.

- **$C^0$ continuity:** they must meet at the same point. For example, if the first curve ends at $P_3$ and the second begins at $Q_0$, then $P_3 = Q_0$.
- **$C^1$ continuity:** their tangent directions must also agree. The first curve has final tangent $3(P_3 - P_2)$. The second curve has initial tangent $3(Q_1 - Q_0)$. Therefore, $C^1$ continuity requires these tangent vectors to be equal: $3(P_3 - P_2) = 3(Q_1 - Q_0)$. Equivalently, $P_3 - P_2 = Q_1 - Q_0$.

Thus, Bézier control points provide a direct way of constructing smooth joins between curve segments.

## 22. Bézier curve versus cubic spline

A cubic Bézier curve uses four control points to define one cubic segment. A cubic spline consists of multiple polynomial pieces joined together with continuity conditions.

A cubic spline is usually designed to interpolate specified data points. A Bézier curve is usually designed using control points that influence the shape. Therefore:

- Cubic spline → interpolation-oriented.
- Bézier curve → control-point-oriented.

Bézier curves are especially convenient for interactive geometric design.

## 23. The key conceptual difference

- For interpolation, we might say: "Pass through these points."
- For Bézier control, we instead say: "Shape the curve using these control points."

This distinction is fundamental.

## 24. The deeper mathematical idea

A cubic Bézier curve combines three important ideas:

1. **Polynomial representation.** The curve is a degree-3 polynomial.
2. **Basis functions.** The Bernstein polynomials determine the influence of each control point.
3. **Geometric control.** The control points determine position, tangent directions, and overall shape.

Therefore, the Bézier representation connects algebra and geometry very naturally.

## 25. Connection to CAD and geometric modeling

Bézier curves are important in CAD, computer graphics, typography, and geometric modeling. They are useful because they provide:

- local geometric control,
- smooth curves,
- simple evaluation,
- clear endpoint behavior,
- convex-hull containment,
- and intuitive control-point manipulation.

However, a single cubic Bézier segment can only represent a limited range of shapes. More complicated curves are therefore often constructed from several Bézier segments or by using B-splines and NURBS.

## Topics

[[Derivative]] · [[Interpolation]] · [[Parametric curves and surfaces]] · [[Splines and Bézier curves]]
