---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_polar_coordinates.py
part_of: "[[Polar coordinates]]"
tags: [math/trigonometry, level/2-core]
---
# Arc length in polar coordinates: parametric vs Cartesian

Part 2 of [[Polar coordinates]] · Map: [[Trigonometry (map)]]

> [!abstract] Overview *(added)*
> How long is a curved path? Cut it into tiny straight pieces: each has length $\sqrt{dx^2 + dy^2}$, and adding them up gives an integral. Written with a parameter $t$ this is $\int \sqrt{x'(t)^2 + y'(t)^2}\,dt$; the Cartesian formula $\int \sqrt{1 + y'(x)^2}\,dx$ is the special case $t = x$, and the polar formula $\int \sqrt{r^2 + (dr/d\theta)^2}\,d\theta$ follows the same way. See also [[Arc length of a parametric curve]], [[Polar coordinates]].

## Parametric vs Cartesian arc-length

**Reminder of the two formulas:**

- **Cartesian** (function $y = f(x)$, $x$ from $a$ to $b$):
  $$L = \int_a^b \sqrt{1 + (dy/dx)^2}\,dx$$
- **Parametric** ($x = x(t)$, $y = y(t)$, $t$ from $\alpha$ to $\beta$):
  $$L = \int_\alpha^\beta \sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$$

Why the parametric formula is the general one, and how the Cartesian version is a special case:

### 1. Intuition / derivation from small segments

- For a small change $\Delta t$, the point moves from $(x(t), y(t))$ to $(x(t+\Delta t), y(t+\Delta t))$.
- The straight-line distance of that small segment is $\sqrt{(\Delta x)^2 + (\Delta y)^2}$.
- Divide both $\Delta x$ and $\Delta y$ by $\Delta t$: $\sqrt{(\Delta x/\Delta t)^2 + (\Delta y/\Delta t)^2}\cdot\Delta t$.
- In the limit $\Delta t \to 0$ this becomes $\sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$.
- Integrate over $t$ from $\alpha$ to $\beta$ → parametric formula.

### 2. Cartesian formula as a special case of the parametric formula

- Suppose the curve is given by $y = f(x)$ and $x$ runs from $a$ to $b$.
- Use $x$ itself as the parameter: set $t = x$, so $x(t) = t$ and $y(t) = f(t)$.
- Then $dx/dt = 1$ and $dy/dt = dy/dx$ (since $dy/dt = (dy/dx)(dx/dt) = (dy/dx)\cdot 1$).
- Plug into the parametric integrand:
  $$\sqrt{(dx/dt)^2 + (dy/dt)^2} = \sqrt{1^2 + (dy/dx)^2} = \sqrt{1 + (dy/dx)^2}.$$
- The $dt$ variable is $dx$ because $t = x$, so the integral becomes
  $$L = \int_{x=a}^{b} \sqrt{1 + (dy/dx)^2}\,dx.$$
- Hence the Cartesian formula is exactly the parametric formula with parameter $t$ chosen as $x$.

### 3. Example to make it concrete

- Take $y = x^2$, $x$ from 0 to 1.
- Parametrically: $x(t)=t$, $y(t)=t^2$, $t$ from 0 to 1.
- $dx/dt = 1$, $dy/dt = 2t$.
- Parametric integrand: $\sqrt{1 + (2t)^2} = \sqrt{1 + 4t^2}$.
- Cartesian integrand: $dy/dx = 2x$, $\sqrt{1 + (2x)^2}$ → same integrand, with $x=t$.
- So same integral either way.

> **Conclusion:** the parametric formula is more general because many curves are naturally given as $x(t)$, $y(t)$. When a curve is given as $y(x)$, you can set $t = x$ and recover the Cartesian formula.

---

## Polar arc-length formula: detailed step-by-step proof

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

## Comments / remarks / checks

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

## Summary (very short)

- Parametric arc-length formula $L = \int \sqrt{(dx/dt)^2 + (dy/dt)^2}\,dt$ is the general rule; set $t = x$ to recover Cartesian $L = \int \sqrt{1 + (dy/dx)^2}\,dx$.
- For polar $r = r(\theta)$, write $x = r(\theta)\cos\theta$, $y = r(\theta)\sin\theta$, compute $dx/d\theta$ and $dy/d\theta$, then
  $$(dx/d\theta)^2 + (dy/d\theta)^2 = (dr/d\theta)^2 + r^2,$$
  so $L = \int_{\theta_1}^{\theta_2} \sqrt{r(\theta)^2 + (dr/d\theta)^2}\,d\theta$.

← [[Polar coordinates - introduction]] · [[Polar coordinates numerical example]] →

## Topics

[[Arc length (topic)]] · [[Integration]] · [[Parametric curves and surfaces]] · [[Polar coordinates (topic)]]
