---
type: concept
level: 1-foundation
subject: Calculus
source: mathematical_concepts/calc_geometry_circle_terms.py
tags: [math/calculus, level/1-foundation]
---
# Circle terms

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_geometry_circle_terms.py`


*Circle geometry*

## Definitions

| Term | Definition |
|---|---|
| **Circle** | All points in a plane that are the same distance from a fixed point (center). |
| **Center** | The single point inside the circle that is the same distance from every point on the circle. |
| **Arc** | A continuous part of the circle's circumference. |
| **Chord** | A line segment with both endpoints on the circle. |
| **Sector** | A region bounded by two radii (plural radius) and the connecting arc. |
| **Segment** | A region bounded by a chord and its arc. |
| **Radius (r)** | A line segment from the center to the circle. |
| **Diameter (d)** | A chord passing through the center ($d = 2r$). |
| **Circumference** | The total distance around the circle. |
| **Tangent** | A line touching the circle at exactly one point. |
| **Secant** | A line intersecting the circle at exactly two points. |
| **Minor Arc** | The shorter arc between two points. |
| **Major Arc** | The longer arc between the same two points. |
| **Central Angle** | An angle with its vertex at the center, intercepting an arc. |
| **Inscribed Angle** | An angle with its vertex on the circle, intercepting an arc. |
| **Intercepted Arc** | The arc lying between the sides of an angle. |
| **Concentric Circles** | Circles with the same center, different radii. |
| **Cyclic Quadrilateral** | A quadrilateral with all vertices on a circle. Opposite angles sum to 180°. |

**Segment** (has two meanings):

1. **Line Segment** (in general geometry) — A straight part of a line connecting two points. Example: a radius is a line segment from the center to the circle
2. **Circular Segment** (Circle Geometry) — A region/area inside a circle bounded by a chord and the arc above it

**Cyclic Quadrilateral** (a four-sided figure whose vertices all lie on a single circle.) The key property is that opposite angles are supplementary, meaning they add up to 180. All rectangles are cyclic quadrilaterals, but not all parallelograms are; a trapezoid is only cyclic if it is an isosceles trapezoid.

---

## Formulas

| Quantity | Formula |
|---|---|
| Arc Length (when angle is θ in degrees) | $\text{Arc Length} = \dfrac{\theta}{360} \times 2\pi r$ |
| Arc Length (when angle is θ in radians) | $\text{Arc Length} = \theta r$ |
| Area of Sector (degrees) | $\text{Sector Area} = \dfrac{\theta}{360} \times \pi r^2$ |
| Area of Sector (radians) | $\text{Sector Area} = \dfrac12 r^2\theta$ |
| Area of Segment | $\text{Segment Area} = \text{Sector Area} - \text{Triangle Area}$ (specific triangle formula depends on chord) |

**Power of a Point (Chord form):** Often known as the Intersecting Chords Theorem, states that if two chords $AB$ and $CD$ intersect at a point $P$ inside a circle, the product of the lengths of the segments of one chord equals the product of the lengths of the segments of the other.

$$PA \times PB = PC \times PD$$

**Power of a Point (Tangent–Secant):** If a tangent (touching the circle at point $T$) and a secant (with touching points $B$ and $A$) are drawn from a point $P$ outside a circle, the square of the tangent's length equals the product of the lengths of the secant's segments.

$$(\text{Tangent length})^2 = (\text{External secant part} \times \text{Entire secant}), \qquad PT^2 = PA \times PB$$

---

## Angle relationships

**Inscribed Angle Theorem:** Inscribed angle = ½ × intercepted arc. The measure of an angle inscribed in a circle is exactly half the measure of its intercepted arc. This means if an angle's vertex lies on the circle and its sides are chords, the angle is ½ the degree measure of the arc in its interior

**Central vs Inscribed:** Central angle = 2 × inscribed angle intercepting the same arc.

**Angles in the Same Segment:** Angles standing on the same arc are equal.

**Angle in a Semicircle:** Always 90°.

**Exterior Angle (formed by secants):** Exterior angle = ½ × (difference of intercepted arcs).

## Cyclic quadrilaterals

- Opposite angles sum to 180°.
- Exterior angle equals interior opposite angle.

## Tangents

- Tangent forms a 90° angle with the radius at point of contact.
- Two tangents from the same external point are equal in length. This is a fundamental circle theorem. If a point $P$ outside a circle connects to tangent points $A$ and $B$ on the circumference, the lengths $PA$ and $PB$ are identical

---

## Proof of area of a circle using integration

We want to find the area of a circle of radius $r$.

**Step 1: Consider the circle in polar coordinates**

- In polar coordinates, a point on the circle is given by $(r, \theta)$.
- Radius of circle $= r$ (fixed).
- $\theta$ varies from 0 to $2\pi$.

**Step 2: Concept of "infinitely small triangles"**

- Imagine slicing the circle into infinitely small sectors (like thin pizza slices).
- Each small sector has:
  - Radius $= r$
  - Angle $= d\theta$ (in radians)
  - Arc length of small sector $= r \times d\theta$
- If we approximate each small sector as a triangle:
  - Height $= r$ (radius)
  - Base $= r \times d\theta$ (arc length)

**Step 3: Area of a small triangle (sector approximation)**

$$dA = \frac12 \times \text{base} \times \text{height} = \frac12(r\,d\theta) \times r = \frac12 r^2\,d\theta$$

**Step 4: Sum up all triangles (integration)**

- $\theta$ goes from 0 to $2\pi$
- Total area $A = \displaystyle\int_{\theta=0}^{2\pi} \frac12 r^2\,d\theta$

**Step 5: Perform the integration**

$\frac12 r^2$ is constant, so:

$$
\begin{aligned}
A &= \frac12 r^2 \int_{\theta=0}^{2\pi} d\theta \\
&= \frac12 r^2 \left[\theta\right]_{0}^{2\pi} \\
&= \frac12 r^2 \times (2\pi - 0) \\
&= \pi r^2
\end{aligned}
$$

## Topics

[[Arc length (topic)]] · [[Integration]] · [[Numerical integration]] · [[Polar coordinates (topic)]]
