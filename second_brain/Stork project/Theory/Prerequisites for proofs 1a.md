---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
part_of: "[[Theory 01a - Proofs for note 1]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 1a

From [[Theory 01a - Proofs for note 1]] (section: 0. Prerequisites (review))

> **Purpose.** A reference list of the maths the proofs below rely on, so each
> proof can say "uses Section 0" instead of re-deriving basics. Skim it now and
> come back to an item when a proof points to it.

---

### 0.1 Vectors

**Terms.**
- A **vector** $\mathbf a = (a_x, a_y, a_z)$ is an arrow with a direction and a length.
- Its **length** (norm) is $\lVert\mathbf a\rVert = \sqrt{a_x^2 + a_y^2 + a_z^2}$.
- A **unit vector** has length 1; it only carries a direction.

**Dot product**, two equivalent definitions:

$$
\mathbf a\cdot\mathbf b = a_xb_x + a_yb_y + a_zb_z = \lVert\mathbf a\rVert\,\lVert\mathbf b\rVert\cos\theta ,
$$

where $\theta$ is the angle between the two arrows.

**Consequences used below.**
- $\mathbf a\cdot\mathbf a = \lVert\mathbf a\rVert^2$ (so $\mathbf u\cdot\mathbf u = 1$ for a unit vector).
- $\mathbf a\cdot\mathbf b = 0$ exactly when the two are **perpendicular** ($\cos 90° = 0$).
- For unit vectors, $\mathbf u_1\cdot\mathbf u_2 = \cos\theta$: the dot product *is* the cosine of the angle.

---

### 0.2 Spherical coordinates

Take Earth as a sphere of radius $R$ (centre O at
the origin; mean Earth radius $R \approx 6371$ km). A point at latitude
$\varphi_{\text{lat}}$ and longitude $\lambda_{\text{long}}$ is at

$$\mathbf p = R\,(\cos\varphi_{\text{lat}}\cos\lambda_{\text{long}},\ \cos\varphi_{\text{lat}}\sin\lambda_{\text{long}},\ \sin\varphi_{\text{lat}}) = R\,\mathbf u,$$

where $\mathbf u = \mathbf p / R$ is the **unit vector** in the same direction ($\lvert\mathbf u\rvert = 1$):
it holds the direction, $R$ holds the size.

**How the conversion works** (figure below):

1. Drop P straight down to Q on the equator plane. $\lvert OP\rvert = R$ and latitude
   is the angle QOP, so in the right triangle OQP:
   $$z = R\sin\varphi_{\text{lat}}, \qquad \lvert OQ\rvert = R\cos\varphi_{\text{lat}} .$$
2. Longitude is the angle from the x-axis (Greenwich meridian) to OQ, so
   $$x = \lvert OQ\rvert\cos\lambda_{\text{long}} = R\cos\varphi_{\text{lat}}\cos\lambda_{\text{long}}, \qquad
   y = \lvert OQ\rvert\sin\lambda_{\text{long}} = R\cos\varphi_{\text{lat}}\sin\lambda_{\text{long}} .$$
3. **Check** that P is on the sphere:
   $$x^2 + y^2 + z^2 = R^2\cos^2\varphi_{\text{lat}}(\cos^2\lambda_{\text{long}} + \sin^2\lambda_{\text{long}}) + R^2\sin^2\varphi_{\text{lat}} = R^2(\cos^2\varphi_{\text{lat}} + \sin^2\varphi_{\text{lat}}) = R^2 .$$

(This $R$ is Earth's radius; don't confuse it with the mean resultant length
$\bar R$ of Section 4.)

![[fig1a_latlong_to_xyz.png|620]]

*Figure 1a-1. Converting latitude and longitude to a point on a sphere of
radius R (illustrative point 45° N, 60° E, chosen large so the angles are
visible): u = (0.354, 0.612, 0.707); with R = 6371 km,
p = (2252, 3901, 4505) km.*

---

### 0.3 Trig identities

Angles in radians.

**Pythagoras.** $\sin^2x + \cos^2x = 1$.

**Sum and difference.**

$$
\begin{aligned}
\cos(a+b) &= \cos a\cos b - \sin a\sin b, & \cos(a-b) &= \cos a\cos b + \sin a\sin b,\\
\sin(a+b) &= \sin a\cos b + \cos a\sin b, & \sin(a-b) &= \sin a\cos b - \cos a\sin b.
\end{aligned}
$$

**Double angle** (set $b = a$ in the sum formulas; the last two forms use Pythagoras):

$$
\sin 2a = 2\sin a\cos a, \qquad \cos 2a = \cos^2a - \sin^2a = 2\cos^2a - 1 = 1 - 2\sin^2a .
$$

**Half angle** (put $a = x/2$ in the last two forms of $\cos 2a$):

$$
1 - \cos x = 2\sin^2(x/2), \qquad 1 + \cos x = 2\cos^2(x/2) .
$$

**Product to sum** (add or subtract the sum and difference formulas):

$$
\begin{aligned}
\cos a\cos b &= \tfrac12[\cos(a-b) + \cos(a+b)],\\
\sin a\sin b &= \tfrac12[\cos(a-b) - \cos(a+b)],\\
\sin a\cos b &= \tfrac12[\sin(a+b) + \sin(a-b)].
\end{aligned}
$$

**Euler.** $e^{jx} = \cos x + j\sin x$, with $j^2 = -1$. Think of $e^{jx}$ as the
point at angle $x$ on the unit circle: real part = $\cos x$ (east),
imaginary part = $\sin x$ (north).

**Negative angle.** Cosine is even and sine is odd
($\cos(-x) = \cos x$, $\sin(-x) = -\sin x$), so
$e^{-jx} = \cos x - j\sin x$: the mirror image of $e^{jx}$ across the real axis
(its **complex conjugate**). Adding and subtracting the two:
$e^{jx} + e^{-jx} = 2\cos x$ and $e^{jx} - e^{-jx} = 2j\sin x$, so
$\cos x = \frac{e^{jx} + e^{-jx}}{2}$, $\sin x = \frac{e^{jx} - e^{-jx}}{2j}$.
Also $e^{jx}e^{-jx} = e^0 = 1$, and multiplying out gives $\cos^2x + \sin^2x = 1$.

**Sum formulas from one multiplication.** Exponents add, so
$e^{j(a+b)} = e^{ja}e^{jb}$. Expand both sides:

- left: $e^{j(a+b)} = \cos(a+b) + j\sin(a+b)$;
- right: $(\cos a + j\sin a)(\cos b + j\sin b)
  = \cos a\cos b + j\cos a\sin b + j\sin a\cos b + j^2\sin a\sin b$
  $= (\cos a\cos b - \sin a\sin b) + j(\sin a\cos b + \cos a\sin b)$.

Two complex numbers are equal only if their real parts are equal and
their imaginary parts are equal. Real parts: $\cos(a+b) = \cos a\cos b - \sin a\sin b$.
Imaginary parts: $\sin(a+b) = \sin a\cos b + \cos a\sin b$. ∎

Using $e^{j(a-b)} = e^{ja}e^{-jb}$ (replace $\sin b$ by $-\sin b$) gives the
difference formulas the same way.

**Worked example:** $a = 30° = \pi/6$, $b = 60° = \pi/3$:
$e^{ja} = \frac{\sqrt3}{2} + j\frac12$, $e^{jb} = \frac12 + j\frac{\sqrt3}{2}$.
Product: real part $\frac{\sqrt3}{2}\cdot\frac12 - \frac12\cdot\frac{\sqrt3}{2} = 0$,
imaginary part $\frac{\sqrt3}{2}\cdot\frac{\sqrt3}{2} + \frac12\cdot\frac12 = \frac34 + \frac14 = 1$.
So $e^{ja}e^{jb} = 0 + j\cdot1$, which is $e^{j\pi/2}$: $\cos 90° = 0$, $\sin 90° = 1$ ✓.
With $e^{-jb} = \frac12 - j\frac{\sqrt3}{2}$ instead: real part $\frac{\sqrt3}{4} + \frac{\sqrt3}{4} = \frac{\sqrt3}{2}$,
imaginary part $\frac14 - \frac34 = -\frac12$, i.e. $\cos(-30°) = \frac{\sqrt3}{2}$,
$\sin(-30°) = -\frac12$ ✓.

**Why it matters here:** Multiplying by $e^{j\theta}$ **rotates** a point by $\theta$
(angles add), and $e^{-j\omega n}$ in the DTFT and DFT (3a, 6a) is this
rotation run backwards. Euler is how trig sums become simple products.

**Where they are used.** Haversine (Section 1) uses $\cos(a-b)$ and the half angle;
bearing (Section 2) uses $\sin(a-b)$; Fourier series ([[Theory 06 - Spectral analysis|note 6]] Section 6a, 6a) use
product to sum and Euler.

---

### 0.4 arctan vs atan2

Finding an angle from its two components.

**arctan** (inverse tangent) takes **one** number, the ratio $y/x$, and returns
an angle in $(-\pi/2, \pi/2)$, i.e. between −90° and +90°: only the right half
of the circle.

**atan2(y, x)** takes the **two** numbers separately and returns the angle $\alpha$
in $(-\pi, \pi]$ (−180° to +180°) with $\cos\alpha = \frac{x}{\sqrt{x^2 + y^2}}$, $\sin\alpha = \frac{y}{\sqrt{x^2 + y^2}}$: the
direction of the point $(x, y)$ seen from the origin, anywhere on the circle.

**How they relate.**

$$\operatorname{atan2}(y, x) = \begin{cases}\arctan(y/x) & x > 0\\ \arctan(y/x) + \pi & x < 0,\ y \ge 0\\ \arctan(y/x) - \pi & x < 0,\ y < 0\\ +\pi/2 & x = 0,\ y > 0\\ -\pi/2 & x = 0,\ y < 0\end{cases}$$

(undefined only at $x = y = 0$, where there is no direction).

**Why arctan alone fails.** The ratio $y/x$ forgets the signs. $(1, 1)$ and
$(-1, -1)$ both give $y/x = 1$ and $\arctan 1 = 45°$, but they point in
opposite directions: $\operatorname{atan2}(1, 1) = 45°$, $\operatorname{atan2}(-1, -1) = -135°$. And for
$x = 0$ the ratio is a division by zero, while $\operatorname{atan2}(1, 0) = 90°$ is fine.

**Advantages of atan2** (1) the full circle, with the correct quadrant from
the signs of both inputs; (2) no division, so no problem when $x = 0$ (due
north or due south) and no loss of accuracy when $x$ is tiny; (3) a common
positive factor doesn't change the result, $\operatorname{atan2}(ky, kx) = \operatorname{atan2}(y, x)$
for $k > 0$, so the components don't need to be normalised.

**Where it is used here.** Bearing (Section 2, $\beta = \operatorname{atan2}(\text{east}, \text{north})$),
wrapping turning angles (Section 3), the circular mean (Section 4).

**Bearing example.** A step 100 m west and 100 m south has east $= -100$,
north $= -100$: $\arctan(-100/-100) = 45°$ would say north-east, but
$\operatorname{atan2}(-100, -100) = -135°$, i.e. $225°$ on the compass: south-west ✓. Note the
argument order: for compass bearings the **east** component goes first
(it plays the role of $y$), because bearings are measured from north
towards east.

---

### 0.5 Taylor series

Approximating a smooth function near a point $x_0$.

**Full series.** If $f$ has derivatives of all orders near $x_0$,

$$f(x_0 + h) = \sum_{k=0}^{\infty}\frac{f^{(k)}(x_0)}{k!}h^k
= f(x_0) + f'(x_0)h + \frac{f''(x_0)}{2!}h^2 + \frac{f'''(x_0)}{3!}h^3 + \dots$$

where $f^{(k)}$ is the $k$-th derivative and $k! = 1\cdot2\cdots k$ ($0! = 1$).
Each term matches one more derivative of $f$ at $x_0$. With $x_0 = 0$ it is
called a **Maclaurin series**.

**Truncated with remainder** (Taylor's theorem, Lagrange form): stopping after
the $h^n$ term,

$$f(x_0 + h) = \sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}h^k + R_n,\qquad
R_n = \frac{f^{(n+1)}(\xi)}{(n+1)!}h^{n+1}$$

for some $\xi$ between $x_0$ and $x_0 + h$. So if $\lvert f^{(n+1)}\rvert \le M$ there,
$\lvert R_n\rvert \le \frac{M\lvert h\rvert^{n+1}}{(n+1)!}$: the error shrinks like $h^{n+1}$.

**Orders used in these notes.** First order
$f(x_0 + h) \approx f(x_0) + f'(x_0)h$ (error $O(h^2)$; Section 6 here);
second order adds $\tfrac12f''(x_0)h^2$ (error $O(h^3)$; interpolation error
in [[Theory 05a - Proofs for note 5|5a Section 1]], bias of smoothing filters in 4a).

**Standard series** (valid for all $x$ unless stated):

$$
\begin{aligned}
e^x &= 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots\\
\cos x &= 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots\\
\sin x &= x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots\\
\ln(1+x) &= x - \frac{x^2}{2} + \frac{x^3}{3} - \dots \quad (\lvert x\rvert < 1)\\
\frac{1}{1-x} &= 1 + x + x^2 + \dots \quad (\lvert x\rvert < 1)
\end{aligned}
$$

Small-angle forms follow: $\sin x \approx x$, $\cos x \approx 1 - x^2/2$, $\tan x \approx x$.

**Euler from the series.** Put $x \to jx$ in $e^x$ and use $j^2 = -1$, $j^3 = -j$, $j^4 = 1$:
$e^{jx} = \big(1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots\big) + j\big(x - \frac{x^3}{3!} + \dots\big) = \cos x + j\sin x$.

**Two variables** (first order): $f(x_0 + h, y_0 + k) \approx f + f_x h + f_y k$, with
partial derivatives at $(x_0, y_0)$; second order adds
$\tfrac12(f_{xx}h^2 + 2f_{xy}hk + f_{yy}k^2)$.

**Worked example** (Section 6 below): $f = \cos$, $x_0 = 45°$, $h = 2° = 0.03491$ rad.
True $\cos 47° = 0.681998$. First order: $\cos x_0 - \sin x_0\,h = 0.682424$, error
$-0.000426$; the remainder bound predicts about $\tfrac12\cos x_0\,h^2 = 0.000431$ ✓.
Second order (add $-\tfrac12\cos x_0\,h^2$): $0.681993$, error $5\times10^{-6}$, about 100× smaller.
Also $\sin 0.1 = 0.0998334$ vs $0.1 - 0.1^3/6 = 0.0998333$.

---

### 0.6 Random variables, mean and variance, and the normal distribution

**Random variable.** A number whose value depends on chance, e.g. the GPS
error $X$ (in metres, east–west) of one fix. Capital letters for the
variable, lower case ($x$) for a value it takes.

**Density and CDF.** A continuous random variable has a **probability
density** $f(x) \ge 0$ with $\int f(x)\,dx = 1$; probabilities are areas:
$P(a \le X \le b) = \int_a^b f(x)\,dx$. The **CDF** is $F(x) = P(X \le x)$.

**Mean (expected value)**, the long-run average:

$$
\mu = \mathbb E[X] = \int x\,f(x)\,dx .
$$

It is **linear** (always, independent or not): $\mathbb E[aX + bY + c] = a\,\mathbb E[X] + b\,\mathbb E[Y] + c$.

**Variance and standard deviation.** The variance is the average squared
distance from the mean; the **standard deviation** (SD) is its square root, in
the units of $X$ (metres here):

$$
\operatorname{Var}(X) = \mathbb E[(X - \mu)^2] = \mathbb E[X^2] - \mu^2, \qquad \sigma = \sqrt{\operatorname{Var}(X)} .
$$

Shifting changes nothing and scaling by $a$ scales the SD by $\lvert a\rvert$: $\operatorname{Var}(aX + c) = a^2\operatorname{Var}(X)$.

**Independence and covariance.**
- $X, Y$ are **independent** if knowing one tells nothing about the other: $f(x, y) = f_X(x)\,f_Y(y)$.
- **Covariance** measures how they vary together: $\operatorname{Cov}(X, Y) = \mathbb E[(X - \mu_X)(Y - \mu_Y)]$.
- Independent ⇒ $\operatorname{Cov}(X, Y) = 0$.

**Variance of a sum or difference.** Expanding the square:

$$
\operatorname{Var}(X \pm Y) = \operatorname{Var}X + \operatorname{Var}Y \pm 2\operatorname{Cov}(X, Y) .
$$

For independent variables the covariance is 0, so **variances add, even for a
difference** (subtracting noise never cancels it):

$$
\operatorname{Var}(X - Y) = \operatorname{Var}X + \operatorname{Var}Y .
$$

**Normal (Gaussian) distribution.** $X \sim \mathcal N(\mu, \sigma^2)$ (mean $\mu$, variance $\sigma^2$):

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\!\Big(-\frac{(x - \mu)^2}{2\sigma^2}\Big),$$

a symmetric bell centred at $\mu$ with width set by $\sigma$. About **68 %** of
values lie within $\mu \pm \sigma$, **95 %** within $\pm 1.96\sigma$, **99.7 %** within $\pm 3\sigma$.

**Standardising.** $Z = (X - \mu)/\sigma \sim \mathcal N(0, 1)$, the **standard normal**.

Why it's the default noise model: the **central limit theorem** says a sum
of many small independent errors is approximately normal.

**Sums and differences of independent normals are normal.** If $X \sim \mathcal N(\mu_1, \sigma^2)$
and $Y \sim \mathcal N(\mu_2, \tau^2)$ are independent, then
$X \pm Y \sim \mathcal N(\mu_1 \pm \mu_2,\ \sigma^2 + \tau^2)$. (The mean and variance follow from
the rules above; that the shape stays normal is a standard result,
provable by convolving the two densities, 3a.) In particular, with zero
means, $X - Y \sim \mathcal N(0, \sigma^2 + \tau^2)$.

**Two dimensions.** A GPS error has an east and a north part,
$\boldsymbol\varepsilon = (\varepsilon_E, \varepsilon_N)$. The model $\boldsymbol\varepsilon \sim \mathcal N(\mathbf 0, \sigma^2 I_2)$ means each part
is $\mathcal N(0, \sigma^2)$ and the two are independent ($I_2$ = 2×2 identity covariance
matrix: variances $\sigma^2$ on the diagonal, covariances 0 off it). Joint density
$f(x, y) = \frac{1}{2\pi\sigma^2}e^{-(x^2 + y^2)/(2\sigma^2)}$: it depends only on the distance
from the true position, so the error has no preferred direction.

**Example.** If each fix's error is $\mathcal N(0, 2.1^2)$ m per axis (Section 5.6),
the difference between two fixes of a still bird is $\mathcal N(0, 2\cdot2.1^2)$ per
axis, SD $2.1\sqrt2 \approx 3.0$ m (in Section 5: $\sigma_{\text{fix}} = 2.1$ m, $\sigma_{\text{step}} = 3.0$ m): two noisy fixes are noisier apart than one fix
is from the truth. This is Step 2 of Section 5.4.

---

### 0.7 Geometric series and the geometric distribution

Used for bout lengths ([[Theory 01 - Signals and variables|note 1]] Section 5.3).

**Geometric series.** For $\lvert q\rvert < 1$,

$$\sum_{\ell\ge0} q^\ell = 1 + q + q^2 + \dots = \frac{1}{1-q}.$$

Why: call the sum $S$; then $S - qS = 1$ (every other term cancels), so
$S = 1/(1-q)$. Differentiating both sides with respect to $q$:

$$\sum_{\ell\ge1} \ell\,q^{\ell-1} = \frac{1}{(1-q)^2}.$$

**Geometric distribution.** Repeat a yes/no trial with "continue" probability
$q$ and "stop" probability $1-q$, each trial independent. The number of trials
$L$ up to and including the first stop has

$$P(L = \ell) = q^{\ell-1}(1-q), \qquad \ell = 1, 2, 3, \dots$$

($\ell - 1$ continues, then one stop). For a behaviour bout: $q$ is the
probability of staying in the state for one more 5-min step, and $L$ is the
bout length in steps.

**Mean of the geometric distribution.**

$$\mathbb E[L] = \sum_{\ell\ge1}\ell\,q^{\ell-1}(1-q) = (1-q)\cdot\frac{1}{(1-q)^2} = \frac{1}{1-q}.$$

Intuition: if a bout ends with probability $1-q$ at each step, it takes on
average $1/(1-q)$ steps to end, just as a die (probability 1/6 per throw)
takes on average 6 throws to show a six.

**Variance** (stated): $\operatorname{Var}(L) = q/(1-q)^2$.

**Tail.** $P(L > \ell) = q^\ell$ (all of the first $\ell$ transitions are stays).

**Example (travelling, rule labels).** $q = 0.618$, so $\mathbb E[L] = 1/0.382 = 2.62$
steps ≈ 13 min; $P(L > 12) = 0.618^{12} \approx 0.003$, so a bout longer than
1 h (12 steps) should almost never happen if bouts were geometric. Full
proof and the consequence for long flights: 8a Sections 3–4.

## Topics

[[Angles and bearings]] · [[Circular statistics]] · [[Covariance]] · [[Derivative]] · [[Distance on a sphere]] · [[Dot product]] · [[Geometric distribution]] · [[Normal distribution (topic)]] · [[Taylor series]] · [[Variance and standard deviation (topic)]]
