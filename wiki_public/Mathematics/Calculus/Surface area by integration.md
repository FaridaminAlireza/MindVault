---
type: concept
subject: Calculus
---
# Surface area by integration

Index: [[Mathematics/Calculus/index|Calculus]]

![[surface_of_revolution.png|460]]
*Figure: Surface of revolution of y = √x on [0, 1] about the x-axis: each thin band has circumference 2πf(x) and slant width ds = √(1 + f′(x)²) dx, so A = 2π∫ f √(1 + f′²) dx = (π/6)(5√5 − 1) ≈ 5.330.*

## Key idea

### 1. RMS (Root Mean Square)

The Root Mean Square (RMS) is a way to measure the "effective magnitude" of a signal—especially when it varies over time (like AC voltage, sound waves, etc.).

**Definition:** The RMS of a function $x(t)$ over a period $T$ is:

$$x_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T x(t)^2\,dt}$$

**Example:** AC current $i(\theta) = I\sin\theta$, where $I$ is the peak current

1. Square the function: $i^2 = I^2\sin^2\theta$
2. Average over one period ($0$ to $2\pi$):
   $$\overline{i^2} = \frac{1}{2\pi}\int_0^{2\pi} I^2\sin^2\theta\,d\theta = \frac{I^2}{2}$$
3. Take the square root:
   $$i_{\text{rms}} = \frac{I}{\sqrt{2}}$$

> **Meaning:** RMS value is the effective current that would produce the same heating effect as the AC current.

### 2. Surface Area of Revolution

**Formula:** For $y = f(x)$ rotated about the x-axis from $x = a$ to $x = b$:

$$S = 2\pi\int_a^b y\sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx$$

**Explanation:**

- $ds = \sqrt{dx^2 + dy^2} = \sqrt{1 + (dy/dx)^2}\,dx$ is the slant length of a tiny segment
- $2\pi y$ is the circumference of the circle made by rotating that segment
- Multiplying circumference × slant length gives the area of the tiny ribbon: $dS = 2\pi y\,ds$
- Integrate all ribbons over the interval to get total surface area

**Example:** $y = \sqrt{x}$, $0 \le x \le 1$

1. Compute $\dfrac{dy}{dx} = \dfrac{1}{2\sqrt{x}}$
2. Compute $\sqrt{1 + (dy/dx)^2} = \sqrt{1 + \dfrac{1}{4x}} = \dfrac{\sqrt{4x + 1}}{2\sqrt{x}}$
3. Substitute into formula:
   $$S = 2\pi\int_0^1 \sqrt{x}\,\frac{\sqrt{4x + 1}}{2\sqrt{x}}\,dx = \pi\int_0^1 \sqrt{4x + 1}\,dx$$
4. Use substitution $u = 4x + 1$, $du = 4\,dx$, $dx = du/4$, limits $u = 1$ to $5$:
   $$S = \frac{\pi}{4}\int_1^5 u^{1/2}\,du = \frac{\pi}{4}\cdot\frac{2}{3}\left(5^{3/2} - 1\right) = \frac{\pi}{6}\left(5^{3/2} - 1\right)$$

> **Final Answer:** $S = \dfrac{\pi}{6}\left(5^{3/2} - 1\right)$

> [!abstract] ⁂
> Despite the title, this note covers two integral applications: the **root mean square (RMS)** value of a function over an interval, $\sqrt{\frac{1}{b-a}\int_a^b f(x)^2\,dx}$, and the **surface area of revolution**, $A = 2\pi\int_a^b f(x)\sqrt{1 + f'(x)^2}\,dx$ for the surface made by spinning $y = f(x)$ around the $x$-axis.
