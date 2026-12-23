---
type: concept
subject: Trigonometry
---
# Arc length

Index: [[Mathematics/Trigonometry/index|Trigonometry]]

![[arc_length_circle.png|380]]
*Figure: Arc length on a circle: an arc that subtends θ radians at the centre has length s = rθ. One radian is the angle whose arc equals the radius.*

## Key idea

### Arc length in trigonometry and polar coordinates

> [!abstract] ⁂
> Arc length starts with the circle: an arc of angle $\theta$ (in radians) on a circle of radius $r$ has length $s = r\theta$ — this is what makes radians the natural angle unit. The note builds from there to the general arc-length integral and its polar form. Related: [[Arc length]], [[Polar coordinates]].

#### 1. Basic idea of arc length on a circle

An arc is simply a part of the circumference of a circle.

If a circle has radius $r$ and the central angle is $\theta$ (measured in radians), then the arc length $s$ is:

$$s = r\,\theta$$

This is the fundamental arc formula.

**Why it works (proof sketch):**

- The full circumference of a circle is $2\pi r$, corresponding to an angle of $2\pi$ radians.
- Proportion argument:
  $$\frac{\text{arc}}{\text{circumference}} = \frac{\text{angle}}{2\pi} \quad\Rightarrow\quad \frac{s}{2\pi r} = \frac{\theta}{2\pi}$$
  Multiply both sides by $2\pi r$: $s = r\,\theta$

> This formula only works if $\theta$ is in radians. If $\theta$ is in degrees, convert to radians: $\theta_{\text{rad}} = \theta_{\text{deg}} \cdot \pi/180$

Accordingly, the area of the sector is derived by the proportion argument:

$$\frac{x}{\pi r^2} = \frac{\theta}{2\pi} \quad\Rightarrow\quad x = \tfrac12\theta r^2$$

#### 2. Examples in basic trigonometry

**Example 1:** Find the arc length of a circle with radius $r = 5$ and angle $\theta = 60$ degrees.

- Convert angle: $60° = 60 \cdot \pi/180 = \pi/3$
- Arc: $s = r\,\theta = 5 \cdot (\pi/3) = 5\pi/3$

**Example 2:** Radius $r = 3$, angle $\theta = 2$ radians.

- Arc: $s = 3 \cdot 2 = 6$

---

#### 3. Relation to unit circle and trig functions

The arc formula is closely related to definitions of sine and cosine.

On the unit circle ($r = 1$): $s = \theta$. That means:

- the radian measure itself equals the arc length on the unit circle.

This is why radian measure makes trigonometric derivatives and integrals simple.

#### 4. Arc length of a curve (general formula)

In calculus, arc length is generalized from circles to any function. For $y = f(x)$, the arc length from $x = a$ to $x = b$ is:

$$L = \int_a^b \sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx$$

**Proof idea:**

- Break curve into small straight segments.
- A small segment has length $\sqrt{dx^2 + dy^2} = dx\sqrt{1 + (dy/dx)^2}$.
- Summing → integral.

#### 5. Arc length in polar coordinates

A curve in polar form is expressed as:

$$r = f(\theta)$$

**Arc length formula in polar coordinates:**

$$L = \int_{\theta_1}^{\theta_2} \sqrt{r(\theta)^2 + \left(\frac{dr}{d\theta}\right)^2}\,d\theta$$

This is the important polar arc rule.

**Why it works (proof sketch):**

- In Cartesian we use elements $dx$ and $dy$.
- In polar coordinates, an infinitesimal displacement satisfies:
  $$ds^2 = dr^2 + (r\,d\theta)^2$$
  because:
  - $dr$ is the radial component.
  - $r\,d\theta$ is the small arc swept in angular direction.
- Therefore: $ds = \sqrt{dr^2 + r^2\,d\theta^2}$
- Convert $dr = (dr/d\theta)\,d\theta$: $ds = \sqrt{(dr/d\theta)^2 + r^2}\,d\theta$
- Integrate: $L = \int \sqrt{r^2 + (dr/d\theta)^2}\,d\theta$

#### 6. Example using polar arc formula

**Example:** Find the arc length of the polar curve $r = 2\theta$ from $\theta = 0$ to $\theta = 1$.

**Step 1:** Compute $dr/d\theta$: $dr/d\theta = 2$

**Step 2:** Plug into polar arc formula:

$$
\begin{aligned}
L &= \int_0^1 \sqrt{r^2 + (dr/d\theta)^2}\,d\theta \\
&= \int_0^1 \sqrt{(2\theta)^2 + (2)^2}\,d\theta \\
&= \int_0^1 \sqrt{4\theta^2 + 4}\,d\theta \\
&= \int_0^1 2\sqrt{\theta^2 + 1}\,d\theta
\end{aligned}
$$

**Step 3:** Integrate:

$$\int \sqrt{\theta^2 + 1}\,d\theta = \frac12\left(\theta\sqrt{\theta^2+1} + \ln\left|\theta + \sqrt{\theta^2+1}\right|\right)$$

So:

$$L = 2\left[\frac12\left(\theta\sqrt{\theta^2+1} + \ln\left(\theta + \sqrt{\theta^2+1}\right)\right)\right]_0^1 = \left[\theta\sqrt{\theta^2+1} + \ln\left(\theta + \sqrt{\theta^2+1}\right)\right]_0^1$$

**Evaluate:**

- At $\theta = 1$: $1 \cdot \sqrt2 + \ln(1 + \sqrt2)$
- At $\theta = 0$: $0 + \ln(0 + 1) = 0$

> **Final answer:** $L = \sqrt2 + \ln(1 + \sqrt2)$

#### 7. Summary of important arc formulas

| # | Case | Formula |
|---|---|---|
| 1 | Circle arc length (angle in radians) | $s = r\theta$ |
| 2 | Convert degrees to radians | $\theta_{\text{rad}} = \theta_{\text{deg}} \cdot \pi/180$ |
| 3 | Cartesian arc for $y = f(x)$ | $L = \int \sqrt{1 + (dy/dx)^2}\,dx$ |
| 4 | Parametric arc | $L = \int \sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$ |
| 5 | Polar arc | $L = \int \sqrt{r(\theta)^2 + (dr/d\theta)^2}\,d\theta$ |

### Parametric vs Cartesian arc length

This part (parametric vs Cartesian arc length and the step-by-step proof of the polar formula) is in [[Polar coordinates#Arc length in polar coordinates - parametric vs Cartesian|Polar coordinates]]; the same text used to be in both notes.
