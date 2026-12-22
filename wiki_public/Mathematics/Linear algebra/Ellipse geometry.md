---
type: concept
subject: Linear algebra
---
# Ellipse geometry

Index: [[Mathematics/Linear algebra/index|Linear algebra]]

*Ellipses and ellipsoids — definitions, formulas, and proofs*

![[ellipse_geometry.png|520]]
*Figure: Ellipse x²/a² + y²/b² = 1 with a = 3, b = 2: the foci sit at ±c with c² = a² − b² (c = 2.24), and every point P satisfies PF₁ + PF₂ = 2a. An ellipsoid adds a third semi-axis c along z.*

## Key idea

### 1. What is an ellipsoid?

An ellipsoid is the 3-dimensional analogue of an ellipse. It is a "stretched sphere" whose semi-axes lengths may differ in three perpendicular directions.

#### Standard Equation (Axis-Aligned Ellipsoid)

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$$

Where:

- $a$ = semi-axis along the x-axis
- $b$ = semi-axis along the y-axis
- $c$ = semi-axis along the z-axis

If $a = b = c$, the ellipsoid becomes a sphere.

#### Example (Ellipsoid)

$$\frac{x^2}{4} + \frac{y^2}{9} + \frac{z^2}{16} = 1$$

Here $a = 2$, $b = 3$, $c = 4$.

#### General Quadratic Form (General Ellipsoid)

$$Ax^2 + By^2 + Cz^2 + Dxy + Eyz + Fzx + Gx + Hy + Iz + J = 0$$

When the quadratic part is positive definite, this describes an ellipsoid.

#### Proof: Ellipsoid = Linear Transformation of a Sphere

Start from the unit sphere:

$$x'^2 + y'^2 + z'^2 = 1$$

> The equation provided, $x'^2 + y'^2 + z'^2 = 1$, is indeed the standard formula for a unit sphere centered at the origin $(0, 0, 0)$ in a three-dimensional Cartesian coordinate system. In general, the formula for any sphere with center $(h,k,l)$ and radius $r$ is:
> $$(x-h)^2 + (y-k)^2 + (z-l)^2 = r^2$$
> For a unit sphere, the center is the origin ($h=0, k=0, l=0$) and the radius is one ($r=1$), which simplifies the general formula to the equation you provided.

Apply scaling:

$$x = a x', \quad y = b y', \quad z = c z'$$

Substitute:

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$$

> Thus: every axis-aligned ellipsoid is a stretched sphere.

#### Volume of an Ellipsoid (Proof)

Unit sphere volume: $V = \frac{4}{3}\pi$

> (The formula for the volume of a sphere is given by: $V = \frac{4}{3}\pi r^3$)
>
> Scaling factors: $a, b, c$. Volume scales by determinant $abc$.
>
> (When you scale 3D space by factors $a, b, c$ in the x-, y-, and z-directions, the linear transformation is represented by the diagonal matrix:
> $$A = \begin{bmatrix} a & 0 & 0 \\ 0 & b & 0 \\ 0 & 0 & c \end{bmatrix}$$
> The determinant of this matrix is: $\det(A) = abc$. The determinant tells you exactly how much all volumes scale under the transformation.
>
> Therefore: **New Volume = $(abc)$ × Original Volume**
>
> **Why this is true (Explanation).** Consider a unit cube: it has volume 1. After scaling by $a, b, c$:
> - the unit edge in the x-direction becomes length $a$
> - the unit edge in the y-direction becomes length $b$
> - the unit edge in the z-direction becomes length $c$
>
> So the new box's volume is: Volume $= a \times b \times c = abc$
>
> The determinant measures how a linear transformation changes the volume of the unit cube. Since the scaling matrix stretches dimensions independently, its determinant is simply the product of the stretch factors.
>
> **Example.** Original volume: 10. Scaling: $a = 2$, $b = 3$, $c = 1/2$.
> $\det(A) = 2 \times 3 \times (1/2) = 3$. New volume $= 3 \times 10 = 30$
>
> - A diagonal scaling matrix $\operatorname{diag}(a, b, c)$ scales volume by $abc$.
> - determinant = product of scaling factors = volume multiplier.)

Therefore:

$$V = \frac{4}{3}\pi abc$$

#### Cross-Sections Are Ellipses (Proof)

At fixed $z = z_0$:

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 - \frac{z_0^2}{c^2}$$

Right-hand side positive for $|z_0| < c$. Thus each horizontal slice is an ellipse.

---

### 2. What is an ellipse?

An ellipse is the set of all points in the plane whose sum of distances to two fixed points (the foci) is constant.

#### Standard Equation

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, \quad \text{with } a \ge b > 0.$$

If $a = b$, we get a circle.

#### Major and Minor Axes

- Major axis $= 2a$
- Minor axis $= 2b$

#### Foci of an Ellipse

Located on the major axis at:

$$F_1 = (-c, 0), \qquad F_2 = (c, 0)$$

where:

$$c = \sqrt{a^2 - b^2}$$

Thus $0 \le c < a$.

---

### 7. Center and foci — clarification

#### Center of the ellipse

Only one center: $(0, 0)$ in standard position. More generally: $(h, k)$.

#### The two "centers" some people refer to

These are the two foci: $(h - c, k)$ and $(h + c, k)$, or vertical equivalents.

---

### 8. Parametric form of an ellipse

$$x = a\cos t, \quad y = b\sin t, \quad \text{with } 0 \le t < 2\pi.$$

Useful in geometry, physics, and computer graphics.

---

### 10. Relation between ellipse and ellipsoid

- Slice an ellipsoid by any plane parallel to coordinate axes → ellipse.
- Ellipsoid is the 3D extension of ellipse.
- Both arise from linear transformations of sphere / circle.

## Proof / derivation

### 3. Proof: why the foci satisfy the constant-sum property

#### Definition of an ellipse

For any point $P = (x, y)$ on the ellipse:

$$\operatorname{distance}(P, F_1) + \operatorname{distance}(P, F_2) = 2a = \text{constant}.$$

---

### 4. Proof that the Cartesian equation implies the focal property

#### Parametric form (clean proof)

Ellipse parametric equations:

$$x = a\cos t, \quad y = b\sin t, \quad \text{with } b^2 = a^2 - c^2.$$

Let $P = (a\cos t, b\sin t)$. Foci: $(-c, 0)$ and $(c, 0)$.

**Distance to right focus:**

$$d_2 = \sqrt{(a\cos t - c)^2 + b^2\sin^2 t}$$

Simplify using $b^2 = a^2 - c^2$:

$$d_2 = a - c\cos t$$

**Distance to left focus:**

$$d_1 = \sqrt{(a\cos t + c)^2 + b^2\sin^2 t} = a + c\cos t$$

**Sum:**

$$d_1 + d_2 = (a + c\cos t) + (a - c\cos t) = 2a$$

A constant. Thus the ellipse satisfies the focal definition.

---

### 5. Proof that the focal definition implies the Cartesian equation

Start with foci $\pm c$ and the defining property:

$$\sqrt{(x - c)^2 + y^2} + \sqrt{(x + c)^2 + y^2} = 2a$$

Let these square roots be $R_1$ and $R_2$.

$$R_1 + R_2 = 2a \;\rightarrow\; R_1 = 2a - R_2$$

Square both sides:

$$R_1^2 = 4a^2 - 4aR_2 + R_2^2$$

Substitute $R_1^2 = (x - c)^2 + y^2$ and $R_2^2 = (x + c)^2 + y^2$. Simplify to get:

$$R_2 = a + \frac{c}{a}x$$

Square again. Using $R_2^2 = (x + c)^2 + y^2$:

$$(x + c)^2 + y^2 = a^2 + 2cx + \frac{c^2}{a^2}x^2$$

Expand, simplify, use $b^2 = a^2 - c^2$. After rearranging and dividing:

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$$

This proves the equivalence.

---

### 6. Proof of the relation c² = a² − b²

Use the top point of the ellipse $Q = (0, b)$. Distances to foci:

$$QF_1 = \sqrt{c^2 + b^2}, \qquad QF_2 = \sqrt{c^2 + b^2}$$

Sum $= 2\sqrt{c^2 + b^2}$

Definition says the sum must equal $2a$:

$$
\begin{aligned}
2\sqrt{c^2 + b^2} &= 2a \\
\sqrt{c^2 + b^2} &= a \\
c^2 + b^2 &= a^2 \\
c^2 &= a^2 - b^2
\end{aligned}
$$

---

### 9. Area of an ellipse (proof)

Area of circle $r = 1$: $A = \pi$

Ellipse is circle stretched by factors $a$ horizontally, $b$ vertically. Area scaling $= a \times b$. Therefore:

$$A = \pi ab$$

---
