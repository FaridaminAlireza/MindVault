---
type: concept
level: 2-core
subject: Linear algebra
source: mathematical_concepts/linalg_geometry_hyperplane.py
part_of: "[[Hyperplanes]]"
tags: [math/linear-algebra, level/2-core]
---
# Distance from a point to a hyperplane

Part 2 of [[Hyperplanes]] · Map: [[Linear algebra (map)]]

![[hyperplane_distance.png|560]]
*Figure: In 2D a hyperplane is a line w·x + b = 0 with normal vector w. The distance from x₀ = (3.5, 2.5) is |w·x₀ + b|/‖w‖ = 4.5/√5 ≈ 2.01, measured along the normal.*


*How to calculate the distance from a point to a hyperplane.*

## Problem Setup

We have:

- **Hyperplane:** $w \cdot x + b = 0$
  - $w$ is a vector normal to the hyperplane ($w = [w_1, w_2, \dots, w_n]$)
  - $b$ is the bias / intercept
- **Point:** $x_0 = [x_{01}, x_{02}, \dots, x_{0n}]$

We want: **distance $d$ from $x_0$ to the hyperplane**.

---

## Step 1: Vector Form of Distance

The distance from a point to a plane (or hyperplane) is along the direction of the normal vector $w$.

- Let $p$ be the projection of $x_0$ onto the hyperplane.
  - $x_0$ (your point)
  - $p$ (its projection on the plane)
  - The line connecting them — $(x_0 \to p)$ — is the shortest path to the plane.
- The vector from $x_0$ to the hyperplane is:
  $$v = x_0 - p$$
- This vector is parallel to $w$ (the normal vector). So, $v = \lambda w$ for some scalar $\lambda$.

The hyperplane's normal vector $w$ points perpendicular to the surface of the plane. So the shortest path (the perpendicular drop from $x_0$ to the plane) must go along the direction of $w$.

That means: $x_0 - p$ is parallel to $w$. And in vector math, "is parallel to" means:

$$x_0 - p = \lambda w \quad \text{(for some scalar } \lambda)$$

$\lambda$ can be positive or negative depending on which side of the plane $x_0$ lies.

---

## Step 2: Hyperplane Equation at the Projection

- Since $p$ lies on the hyperplane, it satisfies:
  $$w \cdot p + b = 0$$
- Substitute $p = x_0 - \lambda w$:
  $$w \cdot (x_0 - \lambda w) + b = 0$$
- Expand the dot product:
  $$w \cdot x_0 - \lambda (w \cdot w) + b = 0$$
- Solve for $\lambda$:
  $$\lambda = \frac{w \cdot x_0 + b}{w \cdot w}$$

---

## Step 3: Distance Formula

- The distance $d$ is the magnitude of $v = \lambda w$:
  $$d = \|v\| = \|\lambda w\| = |\lambda| \, \|w\|$$
- Substitute $\lambda$ from Step 2:
  $$d = \left| \frac{w \cdot x_0 + b}{w \cdot w} \right| \|w\|$$
- Note that $\|w\|^2 = w \cdot w$, so simplify:
  $$d = \frac{|w \cdot x_0 + b|}{\|w\|}$$

> **Final formula** — distance from point $x_0$ to hyperplane $w \cdot x + b = 0$:
> $$d = \frac{|w \cdot x_0 + b|}{\|w\|}$$

← [[Hyperplanes and the dot product]]

## Topics

[[Dot product]] · [[Hyperplane]]
