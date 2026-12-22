---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_spline_curves.py
tags: [math/geometry-processing, level/2-core]
---
# Spline curves

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_spline_curves.py`

> [!abstract] Overview *(added)*
> A **spline** joins several low-degree polynomial pieces so that the whole curve passes through given data points and is smooth where the pieces meet. For a **cubic spline**, position, slope and second derivative all match at each joint ($C^2$). This note derives the equations for the unknown second derivatives $M_i$ and solves a small example. Related: [[Splines]], [[B-splines]] (a control-point version that does not interpolate), [[Lagrange interpolation]] (one high-degree polynomial instead).

> [!warning] Check *(added)*
> Section 15 says "four unknown second derivatives: $M_0, M_1, M_2$" — that lists three. A typo in section 5 ("$a_i + {} + \dots + (x - x_i)^3$", missing $d_i$) was fixed during formatting. The note ends mid-word in Step 5; the source file is cut off there.

## 1. What is a spline?

A spline is a smooth curve constructed from several polynomial pieces. Suppose we have data points $(x_0, y_0), (x_1, y_1), \dots, (x_n, y_n)$ with $x_0 < x_1 < \dots < x_n$. Instead of fitting one large polynomial through all points, we construct a separate polynomial on each interval:

$$[x_0, x_1],\ [x_1, x_2],\ \dots,\ [x_{n-1}, x_n].$$

For a cubic spline, each piece is a cubic polynomial:

$$S_i(x) = a_i + b_i(x - x_i) + c_i(x - x_i)^2 + d_i(x - x_i)^3, \qquad x_i \le x \le x_{i+1}.$$

> **The important idea is:** A spline is not one polynomial. It is a collection of polynomial pieces that are connected smoothly.

## 2. Why use several polynomial pieces?

Suppose we have many points. We could use one polynomial passing through every point. For $n + 1$ points, this polynomial has degree $n$. For example:

| Points | Degree |
|---|---|
| 2 | 1 |
| 3 | 2 |
| 4 | 3 |
| 10 | 9 |

- High-degree polynomials can behave badly.
- They may oscillate strongly between points.
- They are also difficult to control locally.

A spline solves this problem. Each interval gets a low-degree polynomial. For a cubic spline: every interval uses degree 3. Changing one point generally affects only nearby pieces much more directly than changing one point in a single high-degree polynomial.

## 3. What does "smooth" mean?

Simply passing through the points is not enough. Suppose two polynomial pieces meet at $x_i$. We want them to connect smoothly. For a cubic spline, we normally require:

1. **Function continuity** ($C^0$: position matches. Visually: no gap.)

   $$S_i(x_{i+1}) = S_{i+1}(x_{i+1})$$

2. **First-derivative continuity** ($C^1$: slope matches. The two pieces have the same tangent direction. Visually: no sharp corner.)

   $$S_i'(x_{i+1}) = S_{i+1}'(x_{i+1})$$

3. **Second-derivative continuity** ($C^2$: curvature behavior matches. Visually: no sudden change in bending.)

   $$S_i''(x_{i+1}) = S_{i+1}''(x_{i+1})$$

Therefore the complete cubic spline is usually a $C^2$-continuous curve. $C^2$ means: the function is continuous, the first derivative is continuous, and the second derivative is continuous.

## 4. Physical intuition

- Imagine bending a thin flexible ruler through the data points.
- The ruler does not suddenly change its direction at each point.
- It also does not suddenly change its curvature.
- A cubic spline mathematically models this type of smooth bending.

This is one reason splines are useful in CAD, computer graphics, geometry processing, interpolation, and numerical computation.

## 5. Cubic spline on one interval

Consider the interval $[x_i, x_{i+1}]$. Define $h_i = x_{i+1} - x_i$. We write the cubic polynomial as

$$S_i(x) = a_i + b_i(x - x_i) + c_i(x - x_i)^2 + d_i(x - x_i)^3$$

This form is convenient because $x - x_i = 0$ at the left endpoint. Therefore $S_i(x_i) = a_i$. Since the spline must pass through the data point, $S_i(x_i) = y_i$. Therefore $a_i = y_i$. So we can write

$$S_i(x) = y_i + b_i(x - x_i) + c_i(x - x_i)^2 + d_i(x - x_i)^3.$$

## 6. Derivatives

$$S_i'(x) = b_i + 2c_i(x - x_i) + 3d_i(x - x_i)^2$$

$$S_i''(x) = 2c_i + 6d_i(x - x_i)$$

$$S_i'''(x) = 6d_i$$

The second derivative is especially useful because cubic splines are constructed by controlling the curvature. Define $M_i = S_i''(x_i)$. Then $M_i = 2c_i$. Therefore, $c_i = M_i/2$.

## 7. Deriving the cubic spline formula

We now derive a particularly useful representation of the cubic spline. On interval $[x_i, x_{i+1}]$, define $h_i = x_{i+1} - x_i$. We know $S_i''(x_i) = M_i$ and $S_i''(x_{i+1}) = M_{i+1}$.

Because $S_i''(x)$ is linear, it must interpolate between $M_i$ and $M_{i+1}$. Let $t = (x - x_i)/h_i$. Then $t = 0$ at $x = x_i$, and $t = 1$ at $x = x_{i+1}$. Therefore:

$$S_i''(x) = (1 - t)M_i + tM_{i+1}$$

Substituting $t$:

$$S_i''(x) = M_i + (M_{i+1} - M_i)\,\frac{x - x_i}{h_i}$$

This is already an important result. The second derivative of a cubic is linear.

## 8. Integrating to obtain the spline

We now integrate twice. Start with $S_i''(x) = M_i + (M_{i+1} - M_i)(x - x_i)/h_i$. Integrating once gives

$$S_i'(x) = M_i(x - x_i) + (M_{i+1} - M_i)\,\frac{(x - x_i)^2}{2h_i} + C$$

Integrating again gives

$$S_i(x) = M_i\,\frac{(x - x_i)^2}{2} + (M_{i+1} - M_i)\,\frac{(x - x_i)^3}{6h_i} + C(x - x_i) + D$$

The constants $C$ and $D$ are determined by requiring $S_i(x_i) = y_i$ and $S_i(x_{i+1}) = y_{i+1}$. A more convenient final expression is

$$S_i(x) = M_i\,\frac{(x_{i+1} - x)^3}{6h_i} + M_{i+1}\,\frac{(x - x_i)^3}{6h_i} + \left[y_i - \frac{M_ih_i^2}{6}\right]\frac{x_{i+1} - x}{h_i} + \left[y_{i+1} - \frac{M_{i+1}h_i^2}{6}\right]\frac{x - x_i}{h_i}$$

This is the standard cubic spline interpolation formula in terms of the second derivatives $M_i$.

## 9. Why does this formula pass through the two endpoints?

Check $x = x_i$. Then $x - x_i = 0$ and $x_{i+1} - x = h_i$. The formula becomes

$$S_i(x_i) = \frac{M_ih_i^3}{6h_i} + \left[y_i - \frac{M_ih_i^2}{6}\right]\frac{h_i}{h_i}$$

Therefore:

$$S_i(x_i) = \frac{M_ih_i^2}{6} + y_i - \frac{M_ih_i^2}{6}$$

so $S_i(x_i) = y_i$. Similarly, at $x = x_{i+1}$: $S_i(x_{i+1}) = y_{i+1}$. Thus every spline piece passes through its two data points.

## 10. How do we determine Mᵢ?

The data points give us $y_0, y_1, \dots, y_n$. But the spline formula also contains $M_0, M_1, \dots, M_n$. These are unknown. We need equations that determine them. The key requirement is:

$$S_i'(x_{i+1}) = S_{i+1}'(x_{i+1}).$$

This means the first derivative must be continuous at every interior point.

## 11. Deriving the equation for Mᵢ

For interval $i$, the derivative at the right endpoint is

$$S_i'(x_{i+1}) = \frac{y_{i+1} - y_i}{h_i} + \frac{h_i(2M_i + M_{i+1})}{6}.$$

For the next interval, the derivative at its left endpoint is

$$S_{i+1}'(x_{i+1}) = \frac{y_{i+2} - y_{i+1}}{h_{i+1}} + \frac{h_{i+1}(M_{i+1} + 2M_{i+2})}{6}.$$

Set them equal:

$$\frac{y_{i+1} - y_i}{h_i} + \frac{h_i(2M_i + M_{i+1})}{6} = \frac{y_{i+2} - y_{i+1}}{h_{i+1}} + \frac{h_{i+1}(M_{i+1} + 2M_{i+2})}{6}.$$

Rearranging gives

$$\boxed{h_iM_i + 2(h_i + h_{i+1})M_{i+1} + h_{i+1}M_{i+2} = 6\left[\frac{y_{i+2} - y_{i+1}}{h_{i+1}} - \frac{y_{i+1} - y_i}{h_i}\right]}$$

This is the central equation of the cubic-spline system. It relates three consecutive second derivatives: $M_i$, $M_{i+1}$, and $M_{i+2}$.

Repeating this equation for every interior knot produces a tridiagonal linear system for the unknown values $M_i$. It is obtained from first-derivative continuity.

## 12. Why is the system tridiagonal?

For each interior point, the equation contains only three neighboring second derivatives: $M_i$, $M_{i+1}$, $M_{i+2}$. Therefore the system has a diagonal structure in the unknowns $M_0, M_1, M_2, M_3, \dots$, with each equation involving only neighboring unknowns. The resulting matrix is tridiagonal.

This is computationally important because a tridiagonal system can be solved very efficiently.

## 13. Boundary conditions

The interior equations are not enough. There are $n + 1$ unknowns: $M_0, M_1, \dots, M_n$. The continuity equations give only $n - 1$ equations. We therefore need two additional boundary conditions.

A common choice is the natural spline.

## 14. Natural cubic spline

For a natural spline we impose

$$M_0 = 0 \quad\text{and}\quad M_n = 0.$$

Since $M_i = S_i''(x_i)$, this means $S''(x_0) = 0$ and $S''(x_n) = 0$. In other words, the curvature is zero at the two endpoints.

## 15. Example: three points

Suppose we have $(x_0, y_0)$, $(x_1, y_1)$, $(x_2, y_2)$. There are two intervals: $[x_0, x_1]$ and $[x_1, x_2]$. There are therefore two cubic pieces: $S_0(x)$ and $S_1(x)$. We have four unknown second derivatives: $M_0$, $M_1$, $M_2$.

For a natural spline: $M_0 = 0$ and $M_2 = 0$. Only $M_1$ remains unknown. The continuity equation becomes

$$h_0M_0 + 2(h_0 + h_1)M_1 + h_1M_2 = 6\left[\frac{y_2 - y_1}{h_1} - \frac{y_1 - y_0}{h_0}\right].$$

Since $M_0 = M_2 = 0$, we get

$$2(h_0 + h_1)M_1 = 6\left[\frac{y_2 - y_1}{h_1} - \frac{y_1 - y_0}{h_0}\right].$$

Therefore

$$M_1 = \frac{3}{h_0 + h_1}\left[\frac{y_2 - y_1}{h_1} - \frac{y_1 - y_0}{h_0}\right]$$

## 16. Special case: equally spaced points

Suppose $x_0 = 0$, $x_1 = 1$, $x_2 = 2$. Then $h_0 = h_1 = 1$. The formula becomes

$$4M_1 = 6[(y_2 - y_1) - (y_1 - y_0)].$$

Therefore

$$M_1 = \tfrac32(y_2 - 2y_1 + y_0).$$

Notice that $y_2 - 2y_1 + y_0$ is a second finite difference. This is not accidental. The spline's second derivative is closely related to the discrete curvature of the data.

## 17. Cubic spline in coefficient form

Another common representation is

$$S_i(x) = a_i + b_i(x - x_i) + c_i(x - x_i)^2 + d_i(x - x_i)^3.$$

Here, $a_i = y_i$ and $c_i = M_i/2$. From the second-derivative conditions, we obtain

$$d_i = \frac{M_{i+1} - M_i}{6h_i}.$$

The coefficient $b_i$ is

$$b_i = \frac{y_{i+1} - y_i}{h_i} - \frac{h_i(2M_i + M_{i+1})}{6}.$$

Therefore, the complete cubic polynomial on interval $i$ is

$$S_i(x) = y_i + \left[\frac{y_{i+1} - y_i}{h_i} - \frac{h_i(2M_i + M_{i+1})}{6}\right](x - x_i) + \frac{M_i}{2}(x - x_i)^2 + \frac{M_{i+1} - M_i}{6h_i}(x - x_i)^3.$$

## 18. What the coefficients mean

In $S_i(x) = a_i + b_i(x - x_i) + c_i(x - x_i)^2 + d_i(x - x_i)^3$, the coefficients control different properties of the curve:

| Coefficient | Controls |
|---|---|
| $a_i$ | the value at $x_i$ |
| $b_i$ | the slope at $x_i$ |
| $c_i$ | the second derivative, and therefore the local curvature |
| $d_i$ | how the curvature changes across the interval |

This is one reason cubic polynomials are particularly useful for splines.

## 19. Why cubic?

A polynomial of degree 3 has four coefficients: $a, b, c, d$. At each interval, we need enough freedom to satisfy smoothness conditions. For two neighboring cubic pieces, we want to control the value, first derivative, and second derivative at their common endpoint. A cubic provides sufficient flexibility while remaining computationally simple.

A linear spline provides only $C^0$ continuity. A quadratic spline can provide higher smoothness, but cubic splines are the standard choice when we want $C^2$ continuity while keeping the polynomial degree relatively low. Thus, cubic splines provide $C^2$ continuity with a relatively low polynomial degree.

## 20. Spline versus polynomial interpolation

Polynomial interpolation uses one polynomial that passes through all data points. Cubic spline interpolation uses many cubic polynomials that are connected smoothly. For example, with five data points:

- **Polynomial interpolation:** one degree-4 polynomial.
- **Cubic spline interpolation:** four cubic polynomials.

The spline is more local because changing one part of the data generally affects nearby spline pieces rather than requiring one high-degree polynomial to change everywhere.

## 21. Spline versus piecewise linear interpolation

Piecewise linear interpolation consists of straight line + straight line + straight line + … It is continuous, so it has $C^0$ continuity. However, the derivative normally jumps at the data points.

A cubic spline consists of curved piece + curved piece + curved piece + … with $C^2$ continuity. Therefore, the spline has continuous slope and continuous second derivative across the interior knots.

## 23. The geometric interpretation

Think of each interval as a small flexible cubic segment. At every interior data point, two segments meet.

- The condition $S_i(x_{i+1}) = S_{i+1}(x_{i+1})$ makes the two pieces meet at the same position.
- The condition $S_i'(x_{i+1}) = S_{i+1}'(x_{i+1})$ makes their tangent directions agree.
- The condition $S_i''(x_{i+1}) = S_{i+1}''(x_{i+1})$ makes their second derivatives agree.

Therefore:

| | |
|---|---|
| $C^0$ | no gap |
| $C^1$ | no sharp corner |
| $C^2$ | no sudden change in second derivative |

## 24. The complete construction process

Given the points $(x_0, y_0), \dots, (x_n, y_n)$:

1. **Step 1:** Compute the interval widths $h_i = x_{i+1} - x_i$.
2. **Step 2:** Introduce the unknown second derivatives $M_0, \dots, M_n$, where $M_i = S''(x_i)$.
3. **Step 3:** Use first-derivative continuity at every interior point. This gives

   $$h_iM_i + 2(h_i + h_{i+1})M_{i+1} + h_{i+1}M_{i+2} = 6\left[\frac{y_{i+2} - y_{i+1}}{h_{i+1}} - \frac{y_{i+1} - y_i}{h_i}\right].$$

4. **Step 4:** Add two boundary conditions. For a natural spline: $M_0 = 0$, $M_n = 0$.
5. **Step 5:** Solve the resulting tr…

## Topics

[[Curvature]] · [[Derivative]] · [[Interpolation]] · [[Splines and Bézier curves]]
