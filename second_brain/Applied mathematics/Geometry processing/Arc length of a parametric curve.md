---
type: concept
subject: Geometry processing
---
# Arc length of a parametric curve

Index: [[Applied mathematics/Geometry processing/index|Geometry processing]]

*Arc length derivation and vector analysis*

![[parametric_arc_length.png|560]]
*Figure: Arc length as the limit of polygon lengths for r(t) = (t, sin t), 0 ≤ t ≤ 2π: inscribed polygons with 4 and 8 segments are always shorter than the curve and approach its length L = ∫ |r′(t)| dt = 7.640.*

## Key idea

### 1. Introduction to arc length

The arc length of a curve is the total distance along the path of the curve. To find it, we divide the curve into tiny straight line segments, find the length of each segment using the Pythagorean theorem, and add them all up. Taking the limit as the segments become infinitely small turns this sum into a definite integral.

### 3. The vector form (why the "+1" disappears)

In vector calculus, a curve is represented by a position vector $r(x)$. The "+1" in the formula above is not actually missing in the vector form; it is hidden inside the vector norm (magnitude) notation.

If we write a standard function $y = f(x)$ as a 2D vector path where the input variable is $x$, the position vector is:

$$r(x) = \langle x, f(x)\rangle$$

**Step 1: Take the derivative.** Take the derivative of each component with respect to $x$:

- The derivative of $x$ is 1.
- The derivative of $f(x)$ is $f'(x)$.

$$r'(x) = \langle 1, f'(x)\rangle$$

**Step 2: Find the magnitude (norm).** The double bars $\|r'(x)\|$ mean the magnitude of the vector, which is found using the Pythagorean theorem:

$$\|r'(x)\| = \sqrt{(1)^2 + (f'(x))^2} = \sqrt{1 + (f'(x))^2}$$

**Conclusion:** The two notations mean exactly the same thing:

- **Vector notation:** $\displaystyle\int_a^b \|r'(x)\|\,dx$
- **Expanded notation:** $\displaystyle\int_a^b \sqrt{1 + (f'(x))^2}\,dx$

---

### 4. Expanding to 3D space

In three-dimensional space, a curve is traced by a vector $r(t)$ changing over a parameter or time $t$:

$$r(t) = \langle x(t), y(t), z(t)\rangle$$

To find its arc length from $t = a$ to $t = b$:

**Step 1: Find the velocity vector $r'(t)$.** Take the derivative of each component:

$$r'(t) = \langle x'(t), y'(t), z'(t)\rangle$$

**Step 2: Find the speed (the norm).** Calculate the magnitude of the velocity vector using the 3D Pythagorean theorem:

$$\|r'(t)\| = \sqrt{(x'(t))^2 + (y'(t))^2 + (z'(t))^2}$$

**Step 3: Set up the integral.** Integrate the speed over time to find the total distance:

$$L = \int_a^b \|r'(t)\|\,dt = \int_a^b \sqrt{(x'(t))^2 + (y'(t))^2 + (z'(t))^2}\,dt$$

---

## Example

### 5. Example calculation: the 3D circular helix

Let's find the length of one full turn of a helix described by:

$$r(t) = \langle\cos t, \sin t, t\rangle \quad\text{from } t = 0 \text{ to } t = 2\pi$$

**Step 1: Find $r'(t)$.** Take the derivative of each component:

- $\frac{d}{dt}(\cos t) = -\sin t$
- $\frac{d}{dt}(\sin t) = \cos t$
- $\frac{d}{dt}(t) = 1$

$$r'(t) = \langle -\sin t, \cos t, 1\rangle$$

**Step 2: Compute the norm $\|r'(t)\|$.** Square the components, add them, and take the square root:

$$\|r'(t)\| = \sqrt{(-\sin t)^2 + (\cos t)^2 + (1)^2} = \sqrt{\sin^2 t + \cos^2 t + 1}$$

Using the basic trigonometric identity ($\sin^2 t + \cos^2 t = 1$):

$$\|r'(t)\| = \sqrt{1 + 1} = \sqrt2$$

This means the speed along the helix is a constant $\sqrt2$.

**Step 3: Integrate to find length.** Integrate this constant speed from 0 to $2\pi$:

$$L = \int_0^{2\pi} \sqrt2\,dt = \left[\sqrt2\,t\right]_0^{2\pi} = \sqrt2(2\pi) - \sqrt2(0) = 2\pi\sqrt2$$

## Proof / derivation

### 2. The standard 2D derivation (for y = f(x))

To find the length of a smooth curve $y = f(x)$ from $x = a$ to $x = b$:

**Step 1: Divide the curve.** Split the interval $[a, b]$ into $n$ small subintervals. Each small piece has a width (change in $x$, written as $dx$) and a height (change in $y$, written as $dy$).

**Step 2: Approximate the segment length.** Connect the endpoints of each tiny piece with a straight line. By the Pythagorean theorem, the length of this small segment ($ds$) is:

$$ds = \sqrt{(dx)^2 + (dy)^2}$$

**Step 3: Factor out dx.** To set this up for integration, we factor out $(dx)^2$ from inside the square root:

$$ds = \sqrt{(dx)^2\left(1 + (dy/dx)^2\right)} = \sqrt{1 + (dy/dx)^2}\,dx$$

**Step 4: The integral formula.** Since $dy/dx$ is the derivative $f'(x)$, adding up all the tiny $ds$ segments from $a$ to $b$ gives the classic arc length formula:

$$L = \int_a^b \sqrt{1 + (f'(x))^2}\,dx$$

---

## Related

- [[Theory 07a - Proofs for note 7#0. Prerequisites (review)|Prerequisites for proofs 7a]]
