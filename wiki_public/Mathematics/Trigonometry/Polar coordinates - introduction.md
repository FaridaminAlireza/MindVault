---
type: concept
level: 1-foundation
subject: Trigonometry
source: mathematical_concepts/trig_polar_coordinates.py
part_of: "[[Polar coordinates]]"
tags: [math/trigonometry, level/1-foundation]
---
# Polar coordinates: introduction

Part 1 of [[Polar coordinates]] · Map: [[Trigonometry (map)]]

![[polar.png|560]]
*Figure: Polar coordinates describe a point by its distance r from the origin and its angle θ; curves become functions r(θ), such as a four-petal rose and a spiral.*


## Introduction to polar coordinates

Polar coordinates are an alternative way of describing the position of a point in the plane. Instead of using horizontal ($x$) and vertical ($y$) distances like in Cartesian coordinates, polar coordinates describe a point using:

1. $r$ = the distance of the point from the origin (radius)
2. $\theta$ (theta) = the angle measured counterclockwise from the positive x-axis

So any point in the plane can be represented as $(r, \theta)$. This system is especially useful when dealing with curves or motions that naturally involve rotation, distances from a center, or circular symmetry.

## Relationship between Cartesian (x, y) and polar (r, θ)

### 1. From polar to Cartesian

$$x = r\cos\theta, \qquad y = r\sin\theta$$

**Proof:** By definition, $r$ is the hypotenuse of a right triangle drawn from the origin to the point, and $\theta$ is the angle at the origin. Using basic trigonometry:

$$\cos\theta = x/r \;\rightarrow\; x = r\cos\theta, \qquad \sin\theta = y/r \;\rightarrow\; y = r\sin\theta$$

### 2. From Cartesian to polar

$$r = \sqrt{x^2 + y^2}, \qquad \theta = \arctan(y/x) \text{ (with quadrant adjustments)}$$

**Proof for $r$:** Using the Pythagorean theorem, if a point $(x, y)$ forms a right triangle with the axes, $r^2 = x^2 + y^2$. So $r = \sqrt{x^2 + y^2}$.

**Proof for $\theta$:** $\tan\theta = y/x$, so $\theta = \arctan(y/x)$. However, arctan only gives angles in specific ranges, so the angle must be adjusted depending on the sign of $x$ and $y$ to get the correct quadrant.

---

## Transformation from (x, y) to polar (r, θ)

Given a point $(x, y)$:

1. Compute the radius: $r = \sqrt{x^2 + y^2}$
2. Compute the angle: $\theta = \arctan(y/x)$

**Quadrant rules:**

| Condition | θ |
|---|---|
| $x > 0$ | $\arctan(y/x)$ |
| $x < 0$ and $y \ge 0$ | $\arctan(y/x) + \pi$ |
| $x < 0$ and $y < 0$ | $\arctan(y/x) - \pi$ |
| $x = 0$ and $y > 0$ | $\pi/2$ |
| $x = 0$ and $y < 0$ | $-\pi/2$ |

---

## Important formulas in polar coordinates

| | Formula |
|---|---|
| 1. Distance from origin | $r = \sqrt{x^2 + y^2}$ |
| 2. Angle | $\theta = \arctan(y/x)$ (with quadrant considerations) |
| 3. Conversion to Cartesian | $x = r\cos\theta$, $y = r\sin\theta$ |
| 4. Equation of a circle centered at the origin | $r$ = constant |
| 5. Equation of a line through the origin | $\theta$ = constant |

---

## Why are polar coordinates important?

Polar coordinates are important because they simplify many mathematical problems involving circular or rotational symmetry. Some common applications include:

1. **Physics:**
   - Describing circular motion (planets orbiting, rotating bodies)
   - Representing fields (electric fields, magnetic fields) naturally based on radius and angle
2. **Engineering:**
   - Antenna radiation patterns
   - Mechanical systems with rotating joints
3. **Mathematics:**
   - Simplifying integrals in multivariable calculus using polar double integrals
   - Representing curves like spirals, circles, cardioids, and rose curves
4. **Computer Graphics:**
   - Rotation transformations
   - Polar-based rendering of shapes and waveforms
5. **Navigation and Robotics:**
   - Radar systems use distance and angle directly
   - Robot arms that rotate and extend are naturally described in polar form

> Polar coordinates are important because they give a more natural representation for problems where circular geometry is present, making equations simpler and easier to work with.

[[Arc length in polar coordinates - parametric vs Cartesian]] →

## Topics

[[Circular statistics]] · [[Integration]] · [[Polar coordinates (topic)]] · [[Rotation]]
