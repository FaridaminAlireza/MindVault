---
type: concept
subject: Trigonometry
---
# Polar coordinates

Index: [[Mathematics/Trigonometry/index|Trigonometry index]]

## Key idea

### Polar coordinates - introduction

![[polar.png|560]]
*Figure: Polar coordinates describe a point by its distance r from the origin and its angle θ; curves become functions r(θ), such as a four-petal rose and a spiral.*


#### Introduction to polar coordinates

Polar coordinates are an alternative way of describing the position of a point in the plane. Instead of using horizontal ($x$) and vertical ($y$) distances like in Cartesian coordinates, polar coordinates describe a point using:

1. $r$ = the distance of the point from the origin (radius)
2. $\theta$ (theta) = the angle measured counterclockwise from the positive x-axis

So any point in the plane can be represented as $(r, \theta)$. This system is especially useful when dealing with curves or motions that naturally involve rotation, distances from a center, or circular symmetry.

#### Relationship between Cartesian (x, y) and polar (r, θ)

##### 1. From polar to Cartesian

$$x = r\cos\theta, \qquad y = r\sin\theta$$

**Proof:** By definition, $r$ is the hypotenuse of a right triangle drawn from the origin to the point, and $\theta$ is the angle at the origin. Using basic trigonometry:

$$\cos\theta = x/r \;\rightarrow\; x = r\cos\theta, \qquad \sin\theta = y/r \;\rightarrow\; y = r\sin\theta$$

##### 2. From Cartesian to polar

$$r = \sqrt{x^2 + y^2}, \qquad \theta = \arctan(y/x) \text{ (with quadrant adjustments)}$$

**Proof for $r$:** Using the Pythagorean theorem, if a point $(x, y)$ forms a right triangle with the axes, $r^2 = x^2 + y^2$. So $r = \sqrt{x^2 + y^2}$.

**Proof for $\theta$:** $\tan\theta = y/x$, so $\theta = \arctan(y/x)$. However, arctan only gives angles in specific ranges, so the angle must be adjusted depending on the sign of $x$ and $y$ to get the correct quadrant.

---

#### Transformation from (x, y) to polar (r, θ)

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

#### Important formulas in polar coordinates

| | Formula |
|---|---|
| 1. Distance from origin | $r = \sqrt{x^2 + y^2}$ |
| 2. Angle | $\theta = \arctan(y/x)$ (with quadrant considerations) |
| 3. Conversion to Cartesian | $x = r\cos\theta$, $y = r\sin\theta$ |
| 4. Equation of a circle centered at the origin | $r$ = constant |
| 5. Equation of a line through the origin | $\theta$ = constant |

---

#### Why are polar coordinates important?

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

### Arc length in polar coordinates - parametric vs Cartesian

> [!abstract] ⁂
> How long is a curved path? Cut it into tiny straight pieces: each has length $\sqrt{dx^2 + dy^2}$, and adding them up gives an integral. Written with a parameter $t$ this is $\int \sqrt{x'(t)^2 + y'(t)^2}\,dt$; the Cartesian formula $\int \sqrt{1 + y'(x)^2}\,dx$ is the special case $t = x$, and the polar formula $\int \sqrt{r^2 + (dr/d\theta)^2}\,d\theta$ follows the same way. See also [[Arc length of a parametric curve]], [[Polar coordinates]].

#### Parametric vs Cartesian arc-length

**Reminder of the two formulas:**

- **Cartesian** (function $y = f(x)$, $x$ from $a$ to $b$):
  $$L = \int_a^b \sqrt{1 + (dy/dx)^2}\,dx$$
- **Parametric** ($x = x(t)$, $y = y(t)$, $t$ from $\alpha$ to $\beta$):
  $$L = \int_\alpha^\beta \sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$$

Why the parametric formula is the general one, and how the Cartesian version is a special case:

##### 1. Intuition / derivation from small segments

- For a small change $\Delta t$, the point moves from $(x(t), y(t))$ to $(x(t+\Delta t), y(t+\Delta t))$.
- The straight-line distance of that small segment is $\sqrt{(\Delta x)^2 + (\Delta y)^2}$.
- Divide both $\Delta x$ and $\Delta y$ by $\Delta t$: $\sqrt{(\Delta x/\Delta t)^2 + (\Delta y/\Delta t)^2}\cdot\Delta t$.
- In the limit $\Delta t \to 0$ this becomes $\sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$.
- Integrate over $t$ from $\alpha$ to $\beta$ → parametric formula.

##### 2. Cartesian formula as a special case of the parametric formula

- Suppose the curve is given by $y = f(x)$ and $x$ runs from $a$ to $b$.
- Use $x$ itself as the parameter: set $t = x$, so $x(t) = t$ and $y(t) = f(t)$.
- Then $dx/dt = 1$ and $dy/dt = dy/dx$ (since $dy/dt = (dy/dx)(dx/dt) = (dy/dx)\cdot 1$).
- Plug into the parametric integrand:
  $$\sqrt{(dx/dt)^2 + (dy/dt)^2} = \sqrt{1^2 + (dy/dx)^2} = \sqrt{1 + (dy/dx)^2}.$$
- The $dt$ variable is $dx$ because $t = x$, so the integral becomes
  $$L = \int_{x=a}^{b} \sqrt{1 + (dy/dx)^2}\,dx.$$
- Hence the Cartesian formula is exactly the parametric formula with parameter $t$ chosen as $x$.

##### 3. Example to make it concrete

- Take $y = x^2$, $x$ from 0 to 1.
- Parametrically: $x(t)=t$, $y(t)=t^2$, $t$ from 0 to 1.
- $dx/dt = 1$, $dy/dt = 2t$.
- Parametric integrand: $\sqrt{1 + (2t)^2} = \sqrt{1 + 4t^2}$.
- Cartesian integrand: $dy/dx = 2x$, $\sqrt{1 + (2x)^2}$ → same integrand, with $x=t$.
- So same integral either way.

> **Conclusion:** the parametric formula is more general because many curves are naturally given as $x(t)$, $y(t)$. When a curve is given as $y(x)$, you can set $t = x$ and recover the Cartesian formula.

---

#### Polar arc-length formula: detailed step-by-step proof

**Goal:** derive the polar formula for a curve given by $r = r(\theta)$ ($\theta$ from $\theta_1$ to $\theta_2$):

$$L = \int_{\theta_1}^{\theta_2} \sqrt{r(\theta)^2 + (dr/d\theta)^2}\,d\theta$$

**Step 0 — set-up: express curve in Cartesian parametric form using θ.** In polar coordinates a point is $(r, \theta)$ which corresponds to Cartesian

$$x = r(\theta)\cos\theta, \qquad y = r(\theta)\sin\theta$$

We treat $\theta$ as the parameter (so this is a parametric curve with parameter $t = \theta$).

**Step 1 — compute derivatives $dx/d\theta$ and $dy/d\theta$.**

$x(\theta) = r(\theta)\cos\theta$. Use product rule:

$$\frac{d}{d\theta}[r(\theta)\cos\theta] = \frac{dr}{d\theta}\cos\theta + r(\theta)\frac{d}{d\theta}[\cos\theta], \qquad \frac{d}{d\theta}[\cos\theta] = -\sin\theta.$$

So

$$\frac{dx}{d\theta} = \frac{dr}{d\theta}\cos\theta - r(\theta)\sin\theta.$$

$y(\theta) = r(\theta)\sin\theta$. Product rule:

$$\frac{d}{d\theta}[r(\theta)\sin\theta] = \frac{dr}{d\theta}\sin\theta + r(\theta)\cos\theta.$$

So

$$\frac{dy}{d\theta} = \frac{dr}{d\theta}\sin\theta + r(\theta)\cos\theta.$$

**Step 2 — form the integrand $\sqrt{(dx/d\theta)^2 + (dy/d\theta)^2}$.** Compute $(dx/d\theta)^2 + (dy/d\theta)^2$. Substitute the expressions:

$$
\begin{aligned}
(dx/d\theta)^2 &= \left[\frac{dr}{d\theta}\cos\theta - r\sin\theta\right]^2 = \left(\frac{dr}{d\theta}\right)^2\cos^2\theta - 2\frac{dr}{d\theta}r\cos\theta\sin\theta + r^2\sin^2\theta \\
(dy/d\theta)^2 &= \left[\frac{dr}{d\theta}\sin\theta + r\cos\theta\right]^2 = \left(\frac{dr}{d\theta}\right)^2\sin^2\theta + 2\frac{dr}{d\theta}r\sin\theta\cos\theta + r^2\cos^2\theta
\end{aligned}
$$

Now add them:

$$(dx/d\theta)^2 + (dy/d\theta)^2 = \left[\left(\frac{dr}{d\theta}\right)^2\cos^2\theta + \left(\frac{dr}{d\theta}\right)^2\sin^2\theta\right] + \left[r^2\sin^2\theta + r^2\cos^2\theta\right] + \left[-2\frac{dr}{d\theta}r\cos\theta\sin\theta + 2\frac{dr}{d\theta}r\sin\theta\cos\theta\right]$$

Simplify term by term:

- Combine the $(dr/d\theta)^2$ terms: $(dr/d\theta)^2(\cos^2\theta + \sin^2\theta) = (dr/d\theta)^2 \cdot 1 = (dr/d\theta)^2$.
- Combine the $r^2$ terms: $r^2(\sin^2\theta + \cos^2\theta) = r^2 \cdot 1 = r^2$.
- Combine the cross terms: $-2(dr/d\theta)r\cos\theta\sin\theta + 2(dr/d\theta)r\sin\theta\cos\theta = 0$ (they cancel exactly).

So the sum simplifies perfectly to:

$$(dx/d\theta)^2 + (dy/d\theta)^2 = (dr/d\theta)^2 + r^2.$$

**Step 3 — take the square root to get $ds/d\theta$.** The infinitesimal arc-length element $ds$ for parameter $\theta$ is

$$ds = \sqrt{(dx/d\theta)^2 + (dy/d\theta)^2}\,d\theta = \sqrt{(dr/d\theta)^2 + r^2}\,d\theta.$$

This is the differential form. Written more suggestively:

$$ds = \sqrt{r(\theta)^2 + (dr/d\theta)^2}\cdot d\theta.$$

**Step 4 — integrate over $\theta_1$ to $\theta_2$** to get total arc length:

$$L = \int_{\theta_1}^{\theta_2} ds = \int_{\theta_1}^{\theta_2} \sqrt{r(\theta)^2 + (dr/d\theta)^2}\,d\theta.$$

This completes the algebraic derivation.

---

#### Comments / remarks / checks

**1. Special case: circle of constant radius $r = a$**

- $r(\theta) = a$, so $dr/d\theta = 0$.
- Formula gives $L = \int_{\theta_1}^{\theta_2} \sqrt{a^2 + 0}\,d\theta = \int_{\theta_1}^{\theta_2} a\,d\theta = a(\theta_2 - \theta_1)$.
- That is the familiar arc length $s = r\cdot\theta$ ($\theta$ measured in radians).
- Good sanity check: polar formula reduces to circle arc formula.

**2. Another quick example: the spiral $r = c\theta$ ($c$ constant), from $\theta=0$ to $\theta=T$**

- $r(\theta) = c\theta$, $dr/d\theta = c$.
- Integrand: $\sqrt{r^2 + (dr/d\theta)^2} = \sqrt{(c\theta)^2 + c^2} = c\sqrt{\theta^2 + 1}$.
- $L = \int_0^T c\sqrt{\theta^2 + 1}\,d\theta$.
- This matches the earlier worked example in your previous message when $c = 2$.

**3. Why the cross terms cancel (intuitive note)**

- $dx/d\theta$ and $dy/d\theta$ each have a part proportional to $dr/d\theta$ and a part proportional to $r$.
- When you square and add, the mixed terms are equal in magnitude and opposite in sign, coming from sin·cos patterns, so they cancel.
- Algebraically this is the same reason we used $\cos^2 + \sin^2 = 1$ for the pure squared parts.

**4. Relation to parametric formula**

- We treated $\theta$ as the parameter $t$ and applied the parametric arc formula $L = \int \sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$.
- The algebra above shows that when $x$ and $y$ are given by $r(\theta)\cos\theta$ and $r(\theta)\sin\theta$, the parametric integrand simplifies to $\sqrt{r^2 + (dr/d\theta)^2}$.
- So polar formula is just the parametric formula specialized to the polar-to-cartesian coordinate transformation.

---

#### Summary (very short)

- Parametric arc-length formula $L = \int \sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$ is the general rule; set $t = x$ to recover Cartesian $L = \int \sqrt{1 + (dy/dx)^2}\,dx$.
- For polar $r = r(\theta)$, write $x = r(\theta)\cos\theta$, $y = r(\theta)\sin\theta$, compute $dx/d\theta$ and $dy/d\theta$, then
  $$(dx/d\theta)^2 + (dy/d\theta)^2 = (dr/d\theta)^2 + r^2,$$
  so $L = \int_{\theta_1}^{\theta_2} \sqrt{r(\theta)^2 + (dr/d\theta)^2}\,d\theta$.

## Example

### Polar coordinates numerical example

> [!abstract] ⁂
> A fully worked example of the polar arc-length formula $L = \int_\alpha^\beta \sqrt{r^2 + (dr/d\theta)^2}\,d\theta$ for the spiral $r = 2\theta$. Background: [[Polar coordinates]], [[Arc length#Arc length in trigonometry and polar coordinates|Arc length in trigonometry and polar coordinates]].

#### Fully worked numerical example

Using polar curve $r(\theta) = 2\theta$ from $\theta=0$ to $\theta=1$.

**Step A: formula**

$$ds = \sqrt{r(\theta)^2 + \left(\frac{dr}{d\theta}\right)^2}\,d\theta$$

**Step B: compute $r$ and derivative**

$$r(\theta) = 2\theta, \qquad \frac{dr}{d\theta} = 2$$

**Step C: plug into integrand**

$$\sqrt{r^2 + (dr/d\theta)^2} = \sqrt{(2\theta)^2 + 2^2} = \sqrt{4\theta^2 + 4} = 2\sqrt{\theta^2 + 1}$$

**Step D: arc length integral**

$$L = \int_0^1 2\sqrt{\theta^2 + 1}\,d\theta$$

**Step E: antiderivative**

Let $I(\theta) = \int \sqrt{\theta^2 + 1}\,d\theta$. A standard primitive is

$$I(\theta) = \frac12\left[\theta\sqrt{\theta^2+1} + \ln\left(\theta + \sqrt{\theta^2+1}\right)\right]$$

Therefore

$$\int 2\sqrt{\theta^2+1}\,d\theta = 2I(\theta) = \theta\sqrt{\theta^2+1} + \ln\left(\theta + \sqrt{\theta^2+1}\right)$$

**Step F: evaluate between 0 and 1**

At $\theta = 1$:

- term1 $= 1 \cdot \sqrt{1^2+1} = \sqrt2$
- term2 $= \ln(1 + \sqrt2)$
- value_at_1 $= \sqrt2 + \ln(1+\sqrt2)$

At $\theta = 0$:

- term1 $= 0$
- term2 $= \ln(0 + \sqrt{0+1}) = \ln(1) = 0$
- value_at_0 $= 0$

So

$$L = \text{value\_at\_1} - \text{value\_at\_0} = \sqrt2 + \ln(1+\sqrt2)$$

**Step G: numeric evaluation (digits)**

| | |
|---|---|
| $\sqrt2$ | ≈ 1.4142135623730951 |
| $1 + \sqrt2$ | ≈ 2.414213562373095 |
| $\ln(1+\sqrt2)$ | ≈ 0.8813735870195429 |
| Sum | ≈ 2.295587149392638 |

> **Final numeric result:** $L \approx 2.295587149392638$

---

#### Small diagram to visualize

$$ds^2 = dr^2 + (r\,d\theta)^2$$

(short, narrow lines)

```
center O
|
|
· P   <- point at (r,θ)
|
short radial segment
dr  points outward

tiny angular move dθ
sweeps arc ≈ r·dθ
(tangent direction)
```

**Vector components of ds:**

- radial: $dr$
- tangential: $r\,d\theta$

Right triangle of infinitesimal motion:

```
radial
|\
| \   tangent ≈ r·dθ
dr |  \
|   \
|____\  (hypotenuse ds)
 r·dθ
```

therefore

$$ds^2 = (dr)^2 + (r\,d\theta)^2$$
