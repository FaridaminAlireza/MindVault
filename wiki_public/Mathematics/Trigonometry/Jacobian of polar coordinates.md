---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_jacobian_polar_coords.py
tags: [math/trigonometry, level/2-core]
---
# Jacobian of polar coordinates

Map: [[Trigonometry (map)]] · Source: `mathematical_concepts/trig_jacobian_polar_coords.py`


*Jacobian and the differential area element*

Consider the transformation from polar coordinates $(r, \theta)$ to Cartesian coordinates $(x, y)$:

$$x = r\cos\theta, \qquad y = r\sin\theta$$

where $r \ge 0$ and $\theta \in [0, 2\pi)$.

The differential area element $dx\,dy$ transforms according to the Jacobian determinant:

$$dx\,dy = \left|\frac{\partial(x, y)}{\partial(r, \theta)}\right| dr\,d\theta$$

The Jacobian matrix is:

$$J = \begin{bmatrix} \partial x/\partial r & \partial x/\partial\theta \\ \partial y/\partial r & \partial y/\partial\theta \end{bmatrix} = \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix}$$

Its determinant is:

$$\det(J) = (\cos\theta)(r\cos\theta) - (-r\sin\theta)(\sin\theta) = r(\cos^2\theta + \sin^2\theta) = r$$

Thus the differential area element becomes:

$$\boxed{dx\,dy = r\,dr\,d\theta}$$

---

## Geometric interpretation

1. A small change $dr$ in the radial direction corresponds to a vector in Cartesian coordinates:
   $$v_r = [\cos\theta, \sin\theta]\,dr$$
2. A small change $d\theta$ in the angular direction corresponds to a vector:
   $$v_\theta = [-r\sin\theta, r\cos\theta]\,d\theta$$

These vectors form the sides of a tiny parallelogram. The area of this parallelogram is:

$$\text{Area} = |v_{r,x}\,v_{\theta,y} - v_{r,y}\,v_{\theta,x}| = r\,dr\,d\theta$$

This matches the determinant formula exactly, because in 2D, the determinant of the Jacobian is algebraically equivalent to the parallelogram area.

## What the determinant of the Jacobian means

- The Jacobian matrix describes how small changes in the new coordinates $(r, \theta)$ map to changes in $(x, y)$.
- The columns of $J$ are vectors corresponding to steps along each coordinate:
  $$v_r = \frac{\partial(x, y)}{\partial r}, \qquad v_\theta = \frac{\partial(x, y)}{\partial\theta}$$
- The determinant of $J$ measures the area scaling factor produced by the transformation.
- **Important:** You cannot just multiply the individual derivatives separately because the area depends on both directions and their relative orientation, which is captured by the determinant formula:
  $$\det(J) = \frac{\partial x}{\partial r}\frac{\partial y}{\partial\theta} - \frac{\partial x}{\partial\theta}\frac{\partial y}{\partial r}$$

This ensures the calculation accounts for rotation and stretching of the coordinate system.

---

## Distinction from steepest slope / gradient

- **Jacobian columns:** indicate how Cartesian coordinates move when stepping along $r$ or $\theta$. These are displacement vectors, not gradients of a scalar function.
- **Gradient of a scalar function $f(x, y)$:** points in the direction of steepest increase of $f$. Its magnitude is the rate of increase along that direction.
- **Example:** If $f(x, y) = x^2 + y^2$, then $\nabla f = (2x, 2y)$. At $(1, 0)$, $\nabla f = (2, 0)$, pointing along the x-axis. This has nothing to do with the area element—derivatives are being used in a different sense (function slope rather than coordinate mapping).

---

## Example tying it together

Let's compute the vectors and area for $r = 2$, $\theta = \pi/4$, $dr = 0.1$, $d\theta = 0.05$:

- $v_r = (\cos(\pi/4) \cdot 0.1,\ \sin(\pi/4) \cdot 0.1) \approx (0.0707, 0.0707)$
- $v_\theta = (-2\sin(\pi/4) \cdot 0.05,\ 2\cos(\pi/4) \cdot 0.05) \approx (-0.0707, 0.0707)$

**Area via parallelogram:**

$$|0.0707 \cdot 0.0707 - 0.0707 \cdot (-0.0707)| = |0.005 + 0.005| = 0.01$$

**Area via Jacobian determinant result:**

$$dx\,dy = r\,dr\,d\theta = 2 \cdot 0.1 \cdot 0.05 = 0.01$$

> Perfect match.

---

## Important subtlety: product of norms

- $\|v_r\| = dr$, $\|v_\theta\| = r\,d\theta$
- If the vectors are perpendicular, then $\|v_r\| \cdot \|v_\theta\| = r\,dr\,d\theta$, matching the determinant.
- If they are not perpendicular, the simple norm product overestimates the area. The determinant (or 2D cross product) is the correct general formula.

---

## Key takeaways

1. Jacobian determinant measures area (or volume) scaling under a coordinate transformation.
2. Columns of $J$ are vectors of displacement in Cartesian coordinates due to unit changes in the new coordinates.
3. Determinant = parallelogram area formed by those vectors.
4. Gradient (steepest slope) is different: it is for scalar functions and points in the direction of fastest increase, not for coordinate mapping.
5. In polar coordinates, $dx\,dy = r\,dr\,d\theta$ naturally arises from the Jacobian determinant or the parallelogram formed by the vectors $v_r$ and $v_\theta$.

---

## Applications of the Jacobian transformation

The Jacobian transformation is widely used in mathematics, physics, and engineering whenever we change variables in integrals or coordinate systems. Its main purpose is to correctly account for how areas, volumes, or higher-dimensional measures scale under a transformation.

**1. Changing variables in multiple integrals**

- When evaluating double or triple integrals, changing from one coordinate system to another (e.g., Cartesian to polar, cylindrical, or spherical) requires adjusting the differential area or volume.
- **Example:** Converting a double integral from Cartesian $(x, y)$ to polar $(r, \theta)$:
  $$\iint_D f(x, y)\,dx\,dy \;\to\; \iint_D f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta$$
- Here, $r = \det(J)$ accounts for the stretching of area elements in the new coordinates.

**2. Geometric interpretation**

- The Jacobian determinant gives the scaling factor for infinitesimal shapes under the transformation.
- In 2D, it represents the area of a parallelogram spanned by the transformed basis vectors.
- In 3D, it gives the volume scaling factor for the parallelepiped formed by three vectors.

**3. Physics applications**

- **Electromagnetism and fluid dynamics:** Changing variables to cylindrical or spherical coordinates simplifies integrals when there is symmetry. The Jacobian ensures that quantities like charge, mass, or flux are correctly calculated.
- **Mechanics:** When computing moments of inertia or mass distributions in non-Cartesian coordinates, the Jacobian accounts for volume changes.

**4. Probability and statistics**

- When transforming random variables, the Jacobian is used to adjust the probability density function (PDF) under a change of variables.
- **Example:** If $(X, Y) \to (R, \Theta)$, the joint PDF transforms as:
  $$f_{R,\Theta}(r, \theta) = f_{X,Y}\big(x(r, \theta), y(r, \theta)\big) \cdot |\det(J)|$$

**5. Computer graphics and engineering**

- In finite element analysis or computer simulations, mapping elements from a reference shape to a physical domain requires the Jacobian to compute correct areas, volumes, and derivatives.

**6. General principle**

- The key idea: whenever you map one coordinate system to another, the Jacobian determinant ensures that integrals, areas, volumes, or probabilities remain consistent under the transformation.

> In short, the Jacobian transformation is essential whenever a change of variables is performed, ensuring that all measures (area, volume, density) are correctly scaled.

## Topics

[[Derivative]] · [[Determinant]] · [[Distance on a sphere]] · [[Gradient]] · [[Integration]] · [[Jacobian]] · [[Polar coordinates (topic)]] · [[Probability density]]
