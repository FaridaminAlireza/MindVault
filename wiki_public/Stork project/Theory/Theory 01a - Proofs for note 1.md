---
type: theory
subject: Stork project theory
---
# Theory 01a - Proofs for note 1

Project: [[White stork GPS project]] · Main note: [[Theory 01 - Signals and variables]]

**1a · Proofs for note 1 (signals, distances, angles, GPS noise)**

Derivations for the formulas in `1_signals_and_variables.md`.

**What this note is for.** Note 1 turns raw GPS fixes (latitude, longitude, time) into the movement signals that the whole project uses: step length, bearing, turning angle and an activity indicator. This note shows *why* each of those formulas is right, step by step, and what goes wrong with simpler shortcuts.

**Road map.**

- **Section 0** reviews the maths used: vectors, spherical coordinates, trigonometry, atan2, Taylor series, probability and the geometric distribution (0.1–0.7).
- **Sections 1–2** derive the distance and the direction between two fixes.
- **Section 3** turns directions into turning angles.
- **Section 4** shows how to average angles.
- **Section 5** explains what a still bird's "steps" look like (GPS noise), and (5.8) why the same Rayleigh model matters in signal and image processing.
- **Section 6** measures the error of the flat-map shortcut.

Each section opens with a short **Purpose** box, then the **Claim**, the **Proof** (in numbered steps) and worked **examples** with numbers.

---

## 0. Prerequisites (review)

> **Purpose.** A reference list of the maths the proofs below rely on, so each proof can say "uses Section 0" instead of re-deriving basics. Skim it now and come back to an item when a proof points to it.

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

Take Earth as a sphere of radius $R$ (centre O at the origin; mean Earth radius $R \approx 6371$ km). A point at latitude $\varphi_{\text{lat}}$ and longitude $\lambda_{\text{long}}$ is at

$$\mathbf p = R\,(\cos\varphi_{\text{lat}}\cos\lambda_{\text{long}},\ \cos\varphi_{\text{lat}}\sin\lambda_{\text{long}},\ \sin\varphi_{\text{lat}}) = R\,\mathbf u,$$

where $\mathbf u = \mathbf p / R$ is the **unit vector** in the same direction ($\lvert\mathbf u\rvert = 1$): it holds the direction, $R$ holds the size.

**How the conversion works** (figure below):

1. Drop P straight down to Q on the equator plane. $\lvert OP\rvert = R$ and latitude is the angle QOP, so in the right triangle OQP:

   $$z = R\sin\varphi_{\text{lat}}, \qquad \lvert OQ\rvert = R\cos\varphi_{\text{lat}} .$$

2. Longitude is the angle from the x-axis (Greenwich meridian) to OQ, so

   $$x = \lvert OQ\rvert\cos\lambda_{\text{long}} = R\cos\varphi_{\text{lat}}\cos\lambda_{\text{long}}, \qquad
   y = \lvert OQ\rvert\sin\lambda_{\text{long}} = R\cos\varphi_{\text{lat}}\sin\lambda_{\text{long}} .$$

3. **Check** that P is on the sphere:

   $$x^2 + y^2 + z^2 = R^2\cos^2\varphi_{\text{lat}}(\cos^2\lambda_{\text{long}} + \sin^2\lambda_{\text{long}}) + R^2\sin^2\varphi_{\text{lat}} = R^2(\cos^2\varphi_{\text{lat}} + \sin^2\varphi_{\text{lat}}) = R^2 .$$

(This $R$ is Earth's radius; don't confuse it with the mean resultant length $\bar R$ of Section 4.)

![[fig1a_latlong_to_xyz.png]]

*Figure 1a-1. Converting latitude and longitude to a point on a sphere of radius R (illustrative point 45° N, 60° E, chosen large so the angles are visible): u = (0.354, 0.612, 0.707); with R = 6371 km, p = (2252, 3901, 4505) km.*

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

**Euler.** $e^{jx} = \cos x + j\sin x$, with $j^2 = -1$. Think of $e^{jx}$ as the point at angle $x$ on the unit circle: real part = $\cos x$ (east), imaginary part = $\sin x$ (north).

**Negative angle.** Cosine is even and sine is odd ($\cos(-x) = \cos x$, $\sin(-x) = -\sin x$), so $e^{-jx} = \cos x - j\sin x$: the mirror image of $e^{jx}$ across the real axis (its **complex conjugate**). Adding and subtracting the two: $e^{jx} + e^{-jx} = 2\cos x$ and $e^{jx} - e^{-jx} = 2j\sin x$, so $\cos x = \frac{e^{jx} + e^{-jx}}{2}$, $\sin x = \frac{e^{jx} - e^{-jx}}{2j}$. Also $e^{jx}e^{-jx} = e^0 = 1$, and multiplying out gives $\cos^2x + \sin^2x = 1$.

**Sum formulas from one multiplication.** Exponents add, so $e^{j(a+b)} = e^{ja}e^{jb}$. Expand both sides:

- left: $e^{j(a+b)} = \cos(a+b) + j\sin(a+b)$;
- right: $(\cos a + j\sin a)(\cos b + j\sin b) = \cos a\cos b + j\cos a\sin b + j\sin a\cos b + j^2\sin a\sin b$ $= (\cos a\cos b - \sin a\sin b) + j(\sin a\cos b + \cos a\sin b)$.

Two complex numbers are equal only if their real parts are equal and their imaginary parts are equal. Real parts: $\cos(a+b) = \cos a\cos b - \sin a\sin b$. Imaginary parts: $\sin(a+b) = \sin a\cos b + \cos a\sin b$. ∎

Using $e^{j(a-b)} = e^{ja}e^{-jb}$ (replace $\sin b$ by $-\sin b$) gives the difference formulas the same way.

**Worked example:** $a = 30° = \pi/6$, $b = 60° = \pi/3$: $e^{ja} = \frac{\sqrt3}{2} + j\frac12$, $e^{jb} = \frac12 + j\frac{\sqrt3}{2}$. Product: real part $\frac{\sqrt3}{2}\cdot\frac12 - \frac12\cdot\frac{\sqrt3}{2} = 0$, imaginary part $\frac{\sqrt3}{2}\cdot\frac{\sqrt3}{2} + \frac12\cdot\frac12 = \frac34 + \frac14 = 1$. So $e^{ja}e^{jb} = 0 + j\cdot1$, which is $e^{j\pi/2}$: $\cos 90° = 0$, $\sin 90° = 1$ ✓. With $e^{-jb} = \frac12 - j\frac{\sqrt3}{2}$ instead: real part $\frac{\sqrt3}{4} + \frac{\sqrt3}{4} = \frac{\sqrt3}{2}$, imaginary part $\frac14 - \frac34 = -\frac12$, i.e. $\cos(-30°) = \frac{\sqrt3}{2}$, $\sin(-30°) = -\frac12$ ✓.

**Why it matters here:** Multiplying by $e^{j\theta}$ **rotates** a point by $\theta$ (angles add), and $e^{-j\omega n}$ in the DTFT and DFT (3a, 6a) is this rotation run backwards. Euler is how trig sums become simple products.

**Where they are used.** Haversine (Section 1) uses $\cos(a-b)$ and the half angle; bearing (Section 2) uses $\sin(a-b)$; Fourier series (note 6 Section 6a, 6a) use product to sum and Euler.

---

### 0.4 arctan vs atan2

Finding an angle from its two components.

**arctan** (inverse tangent) takes **one** number, the ratio $y/x$, and returns an angle in $(-\pi/2, \pi/2)$, i.e. between −90° and +90°: only the right half of the circle.

**atan2(y, x)** takes the **two** numbers separately and returns the angle $\alpha$ in $(-\pi, \pi]$ (−180° to +180°) with $\cos\alpha = \frac{x}{\sqrt{x^2 + y^2}}$, $\sin\alpha = \frac{y}{\sqrt{x^2 + y^2}}$: the direction of the point $(x, y)$ seen from the origin, anywhere on the circle.

**How they relate.**

$$\operatorname{atan2}(y, x) = \begin{cases}\arctan(y/x) & x > 0\\ \arctan(y/x) + \pi & x < 0,\ y \ge 0\\ \arctan(y/x) - \pi & x < 0,\ y < 0\\ +\pi/2 & x = 0,\ y > 0\\ -\pi/2 & x = 0,\ y < 0\end{cases}$$

(undefined only at $x = y = 0$, where there is no direction).

**Why arctan alone fails.** The ratio $y/x$ forgets the signs. $(1, 1)$ and $(-1, -1)$ both give $y/x = 1$ and $\arctan 1 = 45°$, but they point in opposite directions: $\operatorname{atan2}(1, 1) = 45°$, $\operatorname{atan2}(-1, -1) = -135°$. And for $x = 0$ the ratio is a division by zero, while $\operatorname{atan2}(1, 0) = 90°$ is fine.

**Advantages of atan2** (1) the full circle, with the correct quadrant from the signs of both inputs; (2) no division, so no problem when $x = 0$ (due north or due south) and no loss of accuracy when $x$ is tiny; (3) a common positive factor doesn't change the result, $\operatorname{atan2}(ky, kx) = \operatorname{atan2}(y, x)$ for $k > 0$, so the components don't need to be normalised.

**Where it is used here.** Bearing (Section 2, $\beta = \operatorname{atan2}(\text{east}, \text{north})$), wrapping turning angles (Section 3), the circular mean (Section 4).

**Bearing example.** A step 100 m west and 100 m south has east $= -100$, north $= -100$: $\arctan(-100/-100) = 45°$ would say north-east, but $\operatorname{atan2}(-100, -100) = -135°$, i.e. $225°$ on the compass: south-west ✓. Note the argument order: for compass bearings the **east** component goes first (it plays the role of $y$), because bearings are measured from north towards east.

---

### 0.5 Taylor series

Approximating a smooth function near a point $x_0$.

**Full series.** If $f$ has derivatives of all orders near $x_0$,

$$f(x_0 + h) = \sum_{k=0}^{\infty}\frac{f^{(k)}(x_0)}{k!}h^k
= f(x_0) + f'(x_0)h + \frac{f''(x_0)}{2!}h^2 + \frac{f'''(x_0)}{3!}h^3 + \dots$$

where $f^{(k)}$ is the $k$-th derivative and $k! = 1\cdot2\cdots k$ ($0! = 1$). Each term matches one more derivative of $f$ at $x_0$. With $x_0 = 0$ it is called a **Maclaurin series**.

**Truncated with remainder** (Taylor's theorem, Lagrange form): stopping after the $h^n$ term,

$$f(x_0 + h) = \sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}h^k + R_n,\qquad
R_n = \frac{f^{(n+1)}(\xi)}{(n+1)!}h^{n+1}$$

for some $\xi$ between $x_0$ and $x_0 + h$. So if $\lvert f^{(n+1)}\rvert \le M$ there, $\lvert R_n\rvert \le \frac{M\lvert h\rvert^{n+1}}{(n+1)!}$: the error shrinks like $h^{n+1}$.

**Orders used in these notes.** First order $f(x_0 + h) \approx f(x_0) + f'(x_0)h$ (error $O(h^2)$; Section 6 here); second order adds $\tfrac12f''(x_0)h^2$ (error $O(h^3)$; interpolation error in 5a Section 1, bias of smoothing filters in 4a).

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

**Euler from the series.** Put $x \to jx$ in $e^x$ and use $j^2 = -1$, $j^3 = -j$, $j^4 = 1$: $e^{jx} = \big(1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots\big) + j\big(x - \frac{x^3}{3!} + \dots\big) = \cos x + j\sin x$.

**Two variables** (first order): $f(x_0 + h, y_0 + k) \approx f + f_x h + f_y k$, with partial derivatives at $(x_0, y_0)$; second order adds $\tfrac12(f_{xx}h^2 + 2f_{xy}hk + f_{yy}k^2)$.

**Worked example** (Section 6 below): $f = \cos$, $x_0 = 45°$, $h = 2° = 0.03491$ rad. True $\cos 47° = 0.681998$. First order: $\cos x_0 - \sin x_0\,h = 0.682424$, error $-0.000426$; the remainder bound predicts about $\tfrac12\cos x_0\,h^2 = 0.000431$ ✓. Second order (add $-\tfrac12\cos x_0\,h^2$): $0.681993$, error $5\times10^{-6}$, about 100× smaller. Also $\sin 0.1 = 0.0998334$ vs $0.1 - 0.1^3/6 = 0.0998333$.

---

### 0.6 Random variables, mean and variance, and the normal distribution

**Random variable.** A number whose value depends on chance, e.g. the GPS error $X$ (in metres, east–west) of one fix. Capital letters for the variable, lower case ($x$) for a value it takes.

**Density and CDF.** A continuous random variable has a **probability density** $f(x) \ge 0$ with $\int f(x)\,dx = 1$; probabilities are areas: $P(a \le X \le b) = \int_a^b f(x)\,dx$. The **CDF** is $F(x) = P(X \le x)$.

**Mean (expected value)**, the long-run average:

$$
\mu = \mathbb E[X] = \int x\,f(x)\,dx .
$$

It is **linear** (always, independent or not): $\mathbb E[aX + bY + c] = a\,\mathbb E[X] + b\,\mathbb E[Y] + c$.

**Variance and standard deviation.** The variance is the average squared distance from the mean; the **standard deviation** (SD) is its square root, in the units of $X$ (metres here):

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

For independent variables the covariance is 0, so **variances add, even for a difference** (subtracting noise never cancels it):

$$
\operatorname{Var}(X - Y) = \operatorname{Var}X + \operatorname{Var}Y .
$$

**Normal (Gaussian) distribution.** $X \sim \mathcal N(\mu, \sigma^2)$ (mean $\mu$, variance $\sigma^2$):

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\!\Big(-\frac{(x - \mu)^2}{2\sigma^2}\Big),$$

a symmetric bell centred at $\mu$ with width set by $\sigma$. About **68 %** of values lie within $\mu \pm \sigma$, **95 %** within $\pm 1.96\sigma$, **99.7 %** within $\pm 3\sigma$.

**Standardising.** $Z = (X - \mu)/\sigma \sim \mathcal N(0, 1)$, the **standard normal**.

Why it's the default noise model: the **central limit theorem** says a sum of many small independent errors is approximately normal.

**Sums and differences of independent normals are normal.** If $X \sim \mathcal N(\mu_1, \sigma^2)$ and $Y \sim \mathcal N(\mu_2, \tau^2)$ are independent, then $X \pm Y \sim \mathcal N(\mu_1 \pm \mu_2,\ \sigma^2 + \tau^2)$. (The mean and variance follow from the rules above; that the shape stays normal is a standard result, provable by convolving the two densities, 3a.) In particular, with zero means, $X - Y \sim \mathcal N(0, \sigma^2 + \tau^2)$.

**Two dimensions.** A GPS error has an east and a north part, $\boldsymbol\varepsilon = (\varepsilon_E, \varepsilon_N)$. The model $\boldsymbol\varepsilon \sim \mathcal N(\mathbf 0, \sigma^2 I_2)$ means each part is $\mathcal N(0, \sigma^2)$ and the two are independent ($I_2$ = 2×2 identity covariance matrix: variances $\sigma^2$ on the diagonal, covariances 0 off it). Joint density $f(x, y) = \frac{1}{2\pi\sigma^2}e^{-(x^2 + y^2)/(2\sigma^2)}$: it depends only on the distance from the true position, so the error has no preferred direction.

**Example.** If each fix's error is $\mathcal N(0, 2.1^2)$ m per axis (Section 5.6), the difference between two fixes of a still bird is $\mathcal N(0, 2\cdot2.1^2)$ per axis, SD $2.1\sqrt2 \approx 3.0$ m (in Section 5: $\sigma_{\text{fix}} = 2.1$ m, $\sigma_{\text{step}} = 3.0$ m): two noisy fixes are noisier apart than one fix is from the truth. This is Step 2 of Section 5.4.

---

### 0.7 Geometric series and the geometric distribution

Used for bout lengths (note 1 Section 5.3).

**Geometric series.** For $\lvert q\rvert < 1$,

$$\sum_{\ell\ge0} q^\ell = 1 + q + q^2 + \dots = \frac{1}{1-q}.$$

Why: call the sum $S$; then $S - qS = 1$ (every other term cancels), so $S = 1/(1-q)$. Differentiating both sides with respect to $q$:

$$\sum_{\ell\ge1} \ell\,q^{\ell-1} = \frac{1}{(1-q)^2}.$$

**Geometric distribution.** Repeat a yes/no trial with "continue" probability $q$ and "stop" probability $1-q$, each trial independent. The number of trials $L$ up to and including the first stop has

$$P(L = \ell) = q^{\ell-1}(1-q), \qquad \ell = 1, 2, 3, \dots$$

($\ell - 1$ continues, then one stop). For a behaviour bout: $q$ is the probability of staying in the state for one more 5-min step, and $L$ is the bout length in steps.

**Mean of the geometric distribution.**

$$\mathbb E[L] = \sum_{\ell\ge1}\ell\,q^{\ell-1}(1-q) = (1-q)\cdot\frac{1}{(1-q)^2} = \frac{1}{1-q}.$$

Intuition: if a bout ends with probability $1-q$ at each step, it takes on average $1/(1-q)$ steps to end, just as a die (probability 1/6 per throw) takes on average 6 throws to show a six.

**Variance** (stated): $\operatorname{Var}(L) = q/(1-q)^2$.

**Tail.** $P(L > \ell) = q^\ell$ (all of the first $\ell$ transitions are stays).

**Example (travelling, rule labels).** $q = 0.618$, so $\mathbb E[L] = 1/0.382 = 2.62$ steps ≈ 13 min; $P(L > 12) = 0.618^{12} \approx 0.003$, so a bout longer than 1 h (12 steps) should almost never happen if bouts were geometric. Full proof and the consequence for long flights: 8a Sections 3–4.

---

## Notation for Sections 1–2

> **Purpose.** Sections 1 and 2 both compare two GPS fixes. Writing their coordinates and 3D unit vectors once, here, keeps the formulas below short.

To keep the lines readable, in Sections 1 and 2: $\varphi_1 = \varphi_{\text{lat},1}$, $\lambda_1 = \lambda_{\text{long},1}$ (point 1), $\varphi_2 = \varphi_{\text{lat},2}$, $\lambda_2 = \lambda_{\text{long},2}$ (point 2), $\Delta\varphi = \varphi_2 - \varphi_1$, $\Delta\lambda = \lambda_2 - \lambda_1$, all in radians. $R$ = Earth's radius.

From Section 0, the two unit vectors are

$$
\mathbf u_1 = \begin{pmatrix}\cos\varphi_1\cos\lambda_1\\ \cos\varphi_1\sin\lambda_1\\ \sin\varphi_1\end{pmatrix},\qquad
\mathbf u_2 = \begin{pmatrix}\cos\varphi_2\cos\lambda_2\\ \cos\varphi_2\sin\lambda_2\\ \sin\varphi_2\end{pmatrix},\qquad
\mathbf p_1 = R\,\mathbf u_1,\ \ \mathbf p_2 = R\,\mathbf u_2 .
$$

---

## 1. Haversine distance

> **Purpose.** Every step length in the project, $d[n]$, is a distance between two consecutive fixes. Latitude and longitude are angles on a sphere, so the distance isn't $\sqrt{\Delta x^2 + \Delta y^2}$ on the raw numbers. This section derives the **haversine formula** the pipeline uses and shows (with numbers) why it beats the simpler alternatives.

#### Claim

The great-circle distance (shortest path along the sphere) between point 1 and point 2 is

$$
d = 2R\arcsin\sqrt{\sin^2\frac{\Delta\varphi}{2} + \cos\varphi_1\cos\varphi_2\sin^2\frac{\Delta\lambda}{2}} .
$$

![[fig1a_haversine.png]]

*Figure 1a-2. Left: the great circle through both points and Earth's centre O. The distance along the surface is the arc $d = R\theta$; the straight chord is $c = 2R\sin(\theta/2)$, so the haversine $h = \sin^2(\theta/2) = (c/2R)^2$ is the squared half-chord in units of $R$, a small number that a computer stores accurately even when $\theta \approx 0$. Right: absolute error for steps due north at 47.9° N, from 1 cm to 10 km: haversine stays below $10^{-9}$ m; the arccos formula (float64) is off by up to ~$10^{-2}$–$10^{-4}$ m and returns 0 for steps below ~0.1 m.*

#### Proof

**Step 1: distance = radius × angle.**

Let $\theta$ (radians) be the angle at the centre O between $\mathbf p_1$ and $\mathbf p_2$. The shortest path along the sphere is an arc of a circle of radius $R$, so its length is $d = R\,\theta$ (definition of the radian: arc length / radius).

**Step 2: the angle from a dot product.**

Write the dot product $\mathbf p_1\cdot\mathbf p_2$ in two ways (Section 0.1):

$$
\mathbf p_1\cdot\mathbf p_2 = \lVert\mathbf p_1\rVert\,\lVert\mathbf p_2\rVert\cos\theta = R\cdot R\cos\theta ,
\qquad
\mathbf p_1\cdot\mathbf p_2 = (R\mathbf u_1)\cdot(R\mathbf u_2) = R^2\,\mathbf u_1\cdot\mathbf u_2 .
$$

Setting them equal and dividing by $R^2$:

$$
\cos\theta = \mathbf u_1\cdot\mathbf u_2 .
$$

$R$ has cancelled: the angle depends only on the two directions.

**Step 3: write out the dot product.**

, component by component (x·x + y·y + z·z):

$$
\mathbf u_1\cdot\mathbf u_2
= (\cos\varphi_1\cos\lambda_1)(\cos\varphi_2\cos\lambda_2) + (\cos\varphi_1\sin\lambda_1)(\cos\varphi_2\sin\lambda_2) + (\sin\varphi_1)(\sin\varphi_2).
$$

Take the common factor $\cos\varphi_1\cos\varphi_2$ out of the first two terms:

$$
= \cos\varphi_1\cos\varphi_2\,(\cos\lambda_1\cos\lambda_2 + \sin\lambda_1\sin\lambda_2) + \sin\varphi_1\sin\varphi_2 .
$$

The bracket is $\cos(\lambda_2 - \lambda_1) = \cos\Delta\lambda$ (difference formula, $\cos(a - b) = \cos a\cos b + \sin a\sin b$, with $a = \lambda_2$, $b = \lambda_1$). So

$$
\cos\theta = \cos\varphi_1\cos\varphi_2\cos\Delta\lambda + \sin\varphi_1\sin\varphi_2 . \tag{A}
$$

This is the **spherical law of cosines**.

**Step 4: remove $\sin\varphi_1\sin\varphi_2$.**

The same difference formula with $a = \varphi_2$, $b = \varphi_1$ gives $\cos\Delta\varphi = \cos\varphi_1\cos\varphi_2 + \sin\varphi_1\sin\varphi_2$, so

$$
\sin\varphi_1\sin\varphi_2 = \cos\Delta\varphi - \cos\varphi_1\cos\varphi_2 .
$$

Substitute into (A):

$$
\cos\theta = \cos\varphi_1\cos\varphi_2\cos\Delta\lambda + \cos\Delta\varphi - \cos\varphi_1\cos\varphi_2 .
$$

Group the two terms that contain $\cos\varphi_1\cos\varphi_2$:

$$
\cos\theta = \cos\Delta\varphi - \cos\varphi_1\cos\varphi_2\,(1 - \cos\Delta\lambda).
$$

Subtract both sides from 1:

$$
1 - \cos\theta = 1 - \cos\Delta\varphi + \cos\varphi_1\cos\varphi_2\,(1 - \cos\Delta\lambda). \tag{B}
$$

**Step 5: half-angle form.**

Apply $1 - \cos x = 2\sin^2(x/2)$ (Section 0) to each $1 - \cos(\cdot)$ in (B):

- $1 - \cos\theta = 2\sin^2(\theta/2)$,
- $1 - \cos\Delta\varphi = 2\sin^2(\Delta\varphi/2)$,
- $1 - \cos\Delta\lambda = 2\sin^2(\Delta\lambda/2)$.

So

$$
2\sin^2\frac{\theta}{2} = 2\sin^2\frac{\Delta\varphi}{2} + \cos\varphi_1\cos\varphi_2\cdot 2\sin^2\frac{\Delta\lambda}{2}.
$$

Divide both sides by 2. The right-hand side is called $h$ (the **haversine**, "half versed sine", $\operatorname{hav}(x) = \sin^2(x/2)$):

$$
\sin^2\frac{\theta}{2} = \underbrace{\sin^2\frac{\Delta\varphi}{2} + \cos\varphi_1\cos\varphi_2\sin^2\frac{\Delta\lambda}{2}}_{h} .
$$

**Step 6: solve for $\theta$, then $d$.**

Since $0 \le \theta \le \pi$, we have $0 \le \theta/2 \le \pi/2$, where $\sin$ is non-negative and increasing, so taking the positive square root and then arcsin is valid:

$$
\sin\frac\theta2 = \sqrt h \ \Rightarrow\ \frac\theta2 = \arcsin\sqrt h \ \Rightarrow\ \theta = 2\arcsin\sqrt h \ \Rightarrow\ d = R\theta = 2R\arcsin\sqrt h . \qquad\blacksquare
$$

---

### Why haversine? Three alternatives compared on this study's data

All numbers below were computed for points near Oberschwaben (47.9° N, 9.6° E), $R = 6371$ km.

#### 1. Treating degrees as flat x, y is wrong

One degree of latitude is always ≈ 111.2 km, but one degree of longitude is $111.2\cos\varphi$ km, which is only **74.5 km at 47.9° N** (meridians converge towards the poles). Example step: 0.0005° north and 0.0010° east.

- Haversine: **93.0 m**.
- "Degrees as a flat grid × 111.2 km": $\sqrt{0.0005^2 + 0.0010^2}\times111.2\text{ km} = $ **124.3 m**, 34 % too long, because it counts 0.001° of longitude as 111 m instead of 74.5 m.

#### 2. The arccos form (A) is exact on paper but fragile in a computer

For small steps $\cos\theta$ is extremely close to 1: for a 5 m step, $\cos\theta = 0.99999999999969$. A computer stores about 16 significant digits (float64) or 7 (float32), so the tiny difference from 1, which holds all the information, is partly or wholly rounded away. Distances due north from 47.9° N:

| True step | Haversine | arccos, float64 | arccos, float32 |
|---|---|---|---|
| 5 m | 5.000 m | 5.000126 m | 0 m |
| 1 m | 1.000 m | 1.000205 m | 0 m |
| 0.1 m | 0.100 m | **0 m** | 0 m |

Haversine works with $\sin^2(\theta/2) \approx (\theta/2)^2$, a small number stored with full relative precision, so it is accurate at every distance. This matters most for the 1 Hz bursts and for a still bird, where consecutive fixes are centimetres to metres apart.

#### 3. A local flat projection is fine for short steps, risky for long ones

Equirectangular: $x = R\cos\varphi_0\,\Delta\lambda$, $y = R\,\Delta\varphi$, $d \approx \sqrt{x^2 + y^2}$. For a migration leg Oberschwaben (47.9° N, 9.6° E) → NE Spain (41.7° N, 1.5° E): haversine **939.0 km**; equirectangular with $\varphi_0$ = mean latitude **940.1 km** (0.1 % off); with $\varphi_0$ = start latitude **916.5 km** (2.4 % short). The error depends on the choice of $\varphi_0$ and grows with the latitude change (Section 6). Haversine needs no such choice.

#### Summary

Haversine is exact on a sphere, numerically stable from centimetres to thousands of kilometres, and cheap. (Earth is slightly flattened; ellipsoid formulas such as Vincenty's differ by up to ~0.5 %, negligible here.)

---

## 2. Bearing (initial compass direction)

> **Purpose.** The bearing $\beta[n]$ is the compass direction of each step (0° = north, 90° = east). It is needed for the turning angle (Section 3), for directional persistence of flight, and for leader–follower analyses (note 12). This section derives the formula by laying a local flat map on the sphere at the first point and reading the direction to the second point off that map.

#### Claim

The compass bearing from point 1 towards point 2, clockwise from north, is

$$
\beta = \operatorname{atan2}\big(\sin\Delta\lambda\cos\varphi_2,\ \ \cos\varphi_1\sin\varphi_2 - \sin\varphi_1\cos\varphi_2\cos\Delta\lambda\big).
$$

#### The idea in one picture

Lay a flat sheet (the **tangent plane**) on the sphere at point 1: that is the local map a bird at point 1 "sees", with an east arrow $\mathbf e$ and a north arrow $\mathbf n$ on it. Split $\mathbf u_2$ into the part along $\mathbf u_1$ and the rest, $\mathbf t$; the rest lies flat on the sheet and points towards point 2. The bearing is the angle on the sheet from north to $\mathbf t$.

![[fig1a_bearing_tangent_plane.png]]

*Figure 1a-3. Bearing from point 1 (35° N, 30° E) to point 2 (60° N, 75° E), chosen far apart so the geometry is visible. Blue sheet: tangent plane at point 1, spanned by east $\mathbf e$ and north $\mathbf n$. $\mathbf u_1\cdot\mathbf u_2 = 0.786$; the dashed line is $\mathbf t = \mathbf u_2 - (\mathbf u_1\cdot\mathbf u_2)\mathbf u_1$, drawn again at point 1 where it lies in the sheet; east component 0.354, north 0.507, bearing 34.9°. Dotted: the great-circle path, whose starting direction is $\mathbf t$.*

#### Proof

**Step 1: local east and north directions at point 1.**

Moving east means increasing $\lambda$ with $\varphi$ fixed; moving north means increasing $\varphi$ with $\lambda$ fixed. So the directions are the derivatives of $\mathbf u_1$ (the derivative of a position gives the direction in which the point moves):

$$
\frac{\partial\mathbf u_1}{\partial\lambda_1} = \begin{pmatrix}-\cos\varphi_1\sin\lambda_1\\ \cos\varphi_1\cos\lambda_1\\ 0\end{pmatrix},\qquad
\frac{\partial\mathbf u_1}{\partial\varphi_1} = \begin{pmatrix}-\sin\varphi_1\cos\lambda_1\\ -\sin\varphi_1\sin\lambda_1\\ \cos\varphi_1\end{pmatrix}.
$$

Their lengths (square each component and add):

$$
\Big\lVert\frac{\partial\mathbf u_1}{\partial\lambda_1}\Big\rVert^2 = \cos^2\varphi_1(\sin^2\lambda_1 + \cos^2\lambda_1) = \cos^2\varphi_1
\quad\Rightarrow\quad \text{length } \cos\varphi_1 ,
$$

$$
\Big\lVert\frac{\partial\mathbf u_1}{\partial\varphi_1}\Big\rVert^2 = \sin^2\varphi_1(\cos^2\lambda_1 + \sin^2\lambda_1) + \cos^2\varphi_1 = 1
\quad\Rightarrow\quad \text{length } 1 .
$$

Dividing each by its length gives the unit vectors

$$
\mathbf e = \begin{pmatrix}-\sin\lambda_1\\ \cos\lambda_1\\ 0\end{pmatrix}\ (\text{east}),\qquad
\mathbf n = \begin{pmatrix}-\sin\varphi_1\cos\lambda_1\\ -\sin\varphi_1\sin\lambda_1\\ \cos\varphi_1\end{pmatrix}\ (\text{north}).
$$

Checks (all dot products written out):

- $\mathbf e\cdot\mathbf u_1 = -\sin\lambda_1\cos\varphi_1\cos\lambda_1 + \cos\lambda_1\cos\varphi_1\sin\lambda_1 + 0 = 0$;
- $\mathbf n\cdot\mathbf u_1 = -\sin\varphi_1\cos\varphi_1\cos^2\lambda_1 - \sin\varphi_1\cos\varphi_1\sin^2\lambda_1 + \cos\varphi_1\sin\varphi_1 = -\sin\varphi_1\cos\varphi_1 + \cos\varphi_1\sin\varphi_1 = 0$;
- $\mathbf e\cdot\mathbf n = \sin\lambda_1\sin\varphi_1\cos\lambda_1 - \cos\lambda_1\sin\varphi_1\sin\lambda_1 + 0 = 0$.

So $\mathbf e$ and $\mathbf n$ are perpendicular to each other and to $\mathbf u_1$: they span the **tangent plane** at point 1 (the local "map").

> **Geometric picture.** - The **tangent plane** at a point is the flat plane that touches the sphere at that point and has the same orientation as the surface there. - $\mathbf u_1$ points outward ("up") from the centre of the sphere. - **East** is tangent to the circle of constant latitude; **north** is tangent to the meridian (the circle from the North Pole to the South Pole). - These two directions meet at right angles, and both are perpendicular to "up".

**Step 2: the direction to point 2 in that plane.**

1. **Split $\mathbf u_2$ into two parts.** The part of $\mathbf u_2$ along the unit vector $\mathbf u_1$ is its projection $(\mathbf u_1\cdot\mathbf u_2)\,\mathbf u_1$: the dot product $\mathbf u_1\cdot\mathbf u_2 = \cos\theta$ says how far $\mathbf u_2$ reaches along $\mathbf u_1$ (Section 1, $\theta$ = angle at O), and multiplying by $\mathbf u_1$ turns that length into a vector. The rest is

   $$\mathbf t = \mathbf u_2 - (\mathbf u_1\cdot\mathbf u_2)\,\mathbf u_1, \qquad\text{so}\quad \mathbf u_2 = \underbrace{(\mathbf u_1\cdot\mathbf u_2)\,\mathbf u_1}_{\text{along } \mathbf u_1} + \underbrace{\mathbf t}_{\text{the rest}}.$$

2. **$\mathbf t$ is perpendicular to $\mathbf u_1$**, because its part along $\mathbf u_1$ has been removed. Check with the dot product (it is linear, and $\mathbf u_1\cdot\mathbf u_1 = \lVert\mathbf u_1\rVert^2 = 1$ for a unit vector):

   $$\mathbf t\cdot\mathbf u_1 = \mathbf u_2\cdot\mathbf u_1 - (\mathbf u_1\cdot\mathbf u_2)(\mathbf u_1\cdot\mathbf u_1) = \mathbf u_1\cdot\mathbf u_2 - (\mathbf u_1\cdot\mathbf u_2)\cdot1 = 0.$$

3. **So $\mathbf t$ lies in the tangent plane.** The tangent plane at point 1 is exactly the set of directions perpendicular to $\mathbf u_1$ (Step 1 showed $\mathbf e$ and $\mathbf n$ are such directions, and together they span all of them). $\mathbf t$ is the direction on the local map that points from point 1 towards point 2 (the starting direction of the great-circle path).
4. **Its length:** $\lVert\mathbf t\rVert^2 = \lVert\mathbf u_2\rVert^2 - (\mathbf u_1\cdot\mathbf u_2)^2 = 1 - \cos^2\theta = \sin^2\theta$ (Pythagoras: the two parts are perpendicular), so $\lVert\mathbf t\rVert = \sin\theta$. The length doesn't matter for the bearing, only the direction.
5. **East and north components of $\mathbf t$.** Dot with $\mathbf e$ and $\mathbf n$; the $\mathbf u_1$ part drops out because $\mathbf u_1\cdot\mathbf e = 0$ and $\mathbf u_1\cdot\mathbf n = 0$ (Step 1): $\mathbf t\cdot\mathbf e = \mathbf u_2\cdot\mathbf e - (\mathbf u_1\cdot\mathbf u_2)(\mathbf u_1\cdot\mathbf e) = \mathbf u_2\cdot\mathbf e - 0 = \mathbf u_2\cdot\mathbf e$, and likewise $\mathbf t\cdot\mathbf n = \mathbf u_2\cdot\mathbf n$. So we can work with $\mathbf u_2$ directly in Steps 3–4.

**Numbers for Figure 1a-3.**

(35° N 30° E → 60° N 75° E): $\mathbf u_1 = (0.709, 0.410, 0.574)$, $\mathbf u_2 = (0.129, 0.483, 0.866)$, $\mathbf u_1\cdot\mathbf u_2 = 0.709(0.129) + 0.410(0.483) + 0.574(0.866) = 0.786$ ($\theta = 38.2°$); $\mathbf t = \mathbf u_2 - 0.786\,\mathbf u_1 = (-0.428, 0.161, 0.415)$, $\lVert\mathbf t\rVert = 0.618 = \sin38.2°$ ✓, $\mathbf t\cdot\mathbf u_1 = 0$ ✓; east $= 0.354$, north $= 0.507$, $\beta = \operatorname{atan2}(0.354, 0.507) = 34.9°$, the same as the formula in the claim ✓.

**Step 3: east component.**

$$
\mathbf u_2\cdot\mathbf e = (\cos\varphi_2\cos\lambda_2)(-\sin\lambda_1) + (\cos\varphi_2\sin\lambda_2)(\cos\lambda_1) + (\sin\varphi_2)(0)
= \cos\varphi_2\,(\sin\lambda_2\cos\lambda_1 - \cos\lambda_2\sin\lambda_1).
$$

The bracket is $\sin(\lambda_2 - \lambda_1) = \sin\Delta\lambda$ (difference formula $\sin(a - b) = \sin a\cos b - \cos a\sin b$, $a = \lambda_2$, $b = \lambda_1$). So

$$
\text{east} = \cos\varphi_2\sin\Delta\lambda .
$$

**Step 4: north component.**

$$
\mathbf u_2\cdot\mathbf n = (\cos\varphi_2\cos\lambda_2)(-\sin\varphi_1\cos\lambda_1) + (\cos\varphi_2\sin\lambda_2)(-\sin\varphi_1\sin\lambda_1) + (\sin\varphi_2)(\cos\varphi_1).
$$

Take $-\sin\varphi_1\cos\varphi_2$ out of the first two terms:

$$
= -\sin\varphi_1\cos\varphi_2\,(\cos\lambda_2\cos\lambda_1 + \sin\lambda_2\sin\lambda_1) + \cos\varphi_1\sin\varphi_2 .
$$

The bracket is $\cos(\lambda_2 - \lambda_1) = \cos\Delta\lambda$. So

$$
\text{north} = \cos\varphi_1\sin\varphi_2 - \sin\varphi_1\cos\varphi_2\cos\Delta\lambda .
$$

**Step 5: angle from the components.**

A compass bearing starts at north and turns towards east, so $\beta$ is the angle whose cosine is proportional to the north component and whose sine is proportional to the east component: $\beta = \operatorname{atan2}(\text{east}, \text{north})$ (Section 0; atan2 uses both signs to get the right quadrant, and a common positive factor such as the length of $\mathbf t$ doesn't change it). Substituting Steps 3–4 gives the claim. $\blacksquare$

**Example.**

The foraging step of Section 1, from (47.9° N, 9.6° E) to (47.9005° N, 9.6010° E). Multiplying the components by $R$ to get metres: east $= R\cos\varphi_2\sin\Delta\lambda = 74.5$ m, north $= R(\cos\varphi_1\sin\varphi_2 - \sin\varphi_1\cos\varphi_2\cos\Delta\lambda) = 55.6$ m. $\beta = \operatorname{atan2}(74.5, 55.6) = 53.3°$ (north-east). Check: $\sqrt{74.5^2 + 55.6^2} = 93.0$ m, the haversine distance of Section 1 ✓.

> **How a bearing is read.** Start at north (0°), rotate clockwise, and measure the angle until you reach the direction of travel: east = 90°, south = 180°, west = 270°.

---

## 3. Turning angle: wrapping and sign

> **Purpose.** The turning angle $\phi_{\text{turn}}[n]$ measures how sharply the bird changes direction between two steps: near 0 for straight flight, large for tortuous foraging. It is one of the key features for classifying behaviour (note 7). Two details must be right: the angle must go the **short way round** (wrapping), and left and right turns must get consistent **signs**.

#### Why wrapping is needed

Bearings live on a circle: 350° and 10° are only 20° apart (through north), but subtracting the numbers gives 340°. A turning angle must be the **short way round**, a value between −180° and +180°.

![[fig1a_turning_angle_wrap.png]]

*Figure 1a-4. Left: previous heading 350°, new heading 10°. The raw difference $\beta[n-1] - \beta[n] = 340°$ goes the long way round (dashed); wrapping gives −20°, the short way: a 20° right turn. Right: sign convention, flying east (90°) and turning to 45° is a left turn (+45°); turning to 135° is a right turn (−45°).*

#### Wrap

$\operatorname{wrap}(x) = \operatorname{atan2}(\sin x, \cos x)$. Since $\sin$ and $\cos$ repeat every $2\pi$, $\sin(x + 2\pi k) = \sin x$ and $\cos(x + 2\pi k) = \cos x$ for any whole number $k$, so atan2 returns the one angle in $(-\pi, \pi]$ that differs from $x$ by a multiple of $2\pi$. $\blacksquare$

**Example.**

Bearings $\beta[n-1] = 350°$, $\beta[n] = 10°$. Raw difference $\beta[n-1] - \beta[n] = 350° - 10° = 340°$. $\sin 340° = -\sin 20° = -0.342$, $\cos 340° = \cos 20° = 0.940$, so $\operatorname{atan2}(-0.342, 0.940) = -20°$. The bird turned 20° **right** (clockwise from 350° through north to 10°), which the sign convention below gives as $-20°$. ✓

#### Alternative: the modulo formula (in degrees)

$$\operatorname{wrap}(\Delta\beta) = \big((\Delta\beta + 180°) \bmod 360°\big) - 180°,\qquad \Delta\beta = \beta[n-1] - \beta[n].$$

**How it works, step by step:**

1. **Shift up by 180°.** The target interval $[-180°, 180°)$ becomes $[0°, 360°)$.
2. **Reduce modulo 360°.** $a \bmod 360°$ is the remainder after removing whole turns: $a - 360°\cdot\lfloor a/360°\rfloor$, always in $[0°, 360°)$. Removing whole turns doesn't change a direction.
3. **Shift back down by 180°.** The result is in $[-180°, 180°)$ and differs from $\Delta\beta$ by a whole number of turns: it is the same turn, the short way. ∎

**Examples.**

- $\Delta\beta = 340°$: $340 + 180 = 520$; $520 \bmod 360 = 160$; $160 - 180 = -20°$ ✓ (same as atan2).
- $\Delta\beta = -340°$ (from 10° to 350°): $-340 + 180 = -160$; $-160 \bmod 360 = 200$ (add one turn); $200 - 180 = +20°$: a 20° left turn ✓.
- $\Delta\beta = 45°$: $225 \bmod 360 = 225$; $225 - 180 = 45°$ (already in range, unchanged) ✓.

**Comparison with atan2.**

| | $\operatorname{atan2}(\sin\Delta\beta, \cos\Delta\beta)$ | $((\Delta\beta + 180°) \bmod 360°) - 180°$ |
|---|---|---|
| Output range | $(-180°, 180°]$ | $[-180°, 180°)$ |
| Exactly 180° (U-turn) | $+180°$ | $-180°$ (same direction, other label) |
| Cost | two trig functions + atan2 | one addition, one modulo |
| Units | radians in the trig functions | works directly in degrees (or radians with $\pi$, $2\pi$) |
| Rounding | tiny trig rounding (e.g. 359.999…) | exact for exact inputs |

Both give the same answer except at exactly ±180°, where the two labels describe the same reversal.

#### Pitfall

The modulo must be the **floor** version, whose result has the sign of the divisor (Python `%`, NumPy `np.mod`). C's `fmod`, JavaScript `%` and Java `%` keep the sign of the dividend, so for $\Delta\beta = -340°$ they return $-160$ in step 2 and the formula gives $-340°$, not $+20°$ (checked numerically). In those languages use atan2, or add 360° when the remainder is negative.

#### Sign convention

Compass bearings increase **clockwise**. A **left** turn is counter-clockwise, so the bearing **decreases**: $\beta[n] < \beta[n-1]$, which makes $\beta[n-1] - \beta[n] > 0$. Hence $\phi_{\text{turn}}[n] = \operatorname{wrap}(\beta[n-1] - \beta[n]) > 0$ for a left turn. $\blacksquare$

**Example.** Heading east ($\beta = 90°$) then north-east ($\beta = 45°$) is a left turn: $\operatorname{wrap}(90° - 45°) = +45°$ ✓.

#### Why NaN for a still bird

If the true position doesn't change, the step is the difference of two noise vectors (Section 5.4), whose direction is uniform on the circle, so the "turn" is pure noise.

---

## 4. Circular mean and mean resultant length

> **Purpose.** To summarise many turning angles (e.g. "how straight is travelling?") we need their average and their spread. Angles wrap around, so the ordinary average of the numbers can point the wrong way. This section defines the **circular mean** and the **mean resultant length** $\bar R$, which are also what the von Mises fits of note 7 are built on.

#### Definitions

For angles $\phi_1, \dots, \phi_N$ (here $\phi_i = \phi_{\text{turn},i}$) make unit vectors $\mathbf v_i = (\cos\phi_i, \sin\phi_i)$ and average them:

$$
\bar{\mathbf u} = \frac1N\sum_i\mathbf v_i = \Big(\frac1N\sum_i\cos\phi_i,\ \frac1N\sum_i\sin\phi_i\Big) = (\bar u_x, \bar u_y).
$$

- **Mean resultant length:** $\bar R = \lVert\bar{\mathbf u}\rVert = \sqrt{\bar u_x^2 + \bar u_y^2}$ (how concentrated the angles are).
- **Mean direction:** $\bar\phi = \operatorname{atan2}(\bar u_y, \bar u_x)$.

![[fig1a_circular_mean.png]]

*Figure 1a-5. Left: 179° and −179°; averaging the numbers gives 0° (east, wrong); averaging the unit vectors gives 180° (west) with $\bar R = 0.99985$. Centre and right: 12 illustrative angles each (von Mises, κ = 5 and 0.7): the mean vector (blue) is long when angles agree ($\bar R = 0.922$) and short when they are spread ($\bar R = 0.223$).*

#### Claim 1: $\bar R$ lies between 0 and 1

$$
0 \le \bar R \le 1, \qquad \bar R = 1 \iff \text{all angles are equal.}
$$

**Proof.**

1. $\bar R \ge 0$ because it is a length.
2. **Triangle inequality** (the length of a sum is at most the sum of the lengths), and each $\lVert\mathbf v_i\rVert = 1$:

   $$\bar R = \frac1N\Big\lVert\sum_i\mathbf v_i\Big\rVert \le \frac1N\sum_i\lVert\mathbf v_i\rVert = \frac1N\cdot N\cdot 1 = 1 .$$

3. Equality in the triangle inequality holds only if all vectors point the same way, i.e. all $\phi_i$ are equal (mod $2\pi$). $\blacksquare$

#### Claim 2: the arithmetic mean of angles is wrong

Take 179° and −179°: they are 2° apart, both near 180° (pointing west).

**Arithmetic mean:**

$$
\frac{179° + (-179°)}{2} = 0° \quad\text{(pointing east: wrong).}
$$

**Vector mean:**

$$
\begin{aligned}
\mathbf v_1 &= (\cos179°, \sin179°) = (-0.99985,\ 0.01745),\\
\mathbf v_2 &= (\cos(-179°), \sin(-179°)) = (-0.99985,\ -0.01745),\\
\bar{\mathbf u} &= \Big(\frac{-0.99985 - 0.99985}{2},\ \frac{0.01745 - 0.01745}{2}\Big) = (-0.99985,\ 0),\\
\bar\phi &= \operatorname{atan2}(0, -0.99985) = 180° \ \text{(west) ✓}, \qquad \bar R = 0.99985 \ \text{(tightly clustered).}
\end{aligned}
$$

$\blacksquare$

---

## 5. A still bird's step is GPS noise: the ~3 m mode

> **Purpose.** Even a bird standing still produces non-zero "steps", because each GPS fix has a few metres of error. This section works out what those noise steps look like: they follow a **Rayleigh distribution**. That explains the ~3 m peak in the real step-length histogram, shows that the 15 m resting threshold is safe, and shows why the direction of a tiny step is meaningless. Along the way it reviews three ways of describing a "typical" value: the **mode**, the **median** and the **mean**.

---

### 5.1 The situation in plain words

> **Notation in this section: two standard deviations.** - $\sigma_{\text{fix}}$: the GPS error of **one fix**, per axis (east or north). Here $\sigma_{\text{fix}} \approx 2.10$ m. - $\sigma_{\text{step}}$: the noise of a **step** (the difference of two fixes), per axis. It is also the scale and the most common value of the Rayleigh distribution of the step length. Here $\sigma_{\text{step}} \approx 2.97$ m. - They are linked by $\sigma_{\text{step}}^2 = \sigma_{\text{fix}}^2 + \sigma_{\text{fix}}^2$, i.e. $\sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2$ (Section 5.4, Step 2, explains why it is a **plus**).

A bird standing still doesn't move, but its recorded position does: every GPS fix is off from the true position by a few metres, in a random direction, and the error is different at each fix. The pipeline's "step" is the distance between two consecutive fixes (Section 1). For a still bird that is the distance between two noisy points: never exactly 0, usually a few metres. This section answers three questions:

1. **What values do these noise steps take** (their distribution)? A Rayleigh distribution (Sections 5.3–5.4).
2. **What is a typical noise step?** Most common ≈ 3.0 m, median ≈ 3.5 m, mean ≈ 3.7 m (Sections 5.5–5.6). The most common value is the ~3 m peak of the real step-length histogram (note 1 Section 4).
3. **How often does noise alone exceed the 15 m resting threshold?** About 3 times in a million steps (Section 5.6).

---

### 5.2 Three ways to say "typical": mode, median, mean

A random quantity, such as the noise step $D$ (in metres), doesn't have one value but a whole distribution, described by its density $f(d)$ and its CDF $F(d) = P(D \le d) = \int_0^d f(t)\,dt$ (Section 0). Three numbers summarise where the values sit:

| Summary | Definition | How to find it | In words |
|---|---|---|---|
| **Mode** | the $d$ where $f(d)$ is largest | solve $f'(d) = 0$, check it's a maximum | the most common value: the peak of the histogram |
| **Median** | the $d$ with $F(d) = \tfrac12$ | solve $F(d) = \tfrac12$ | half of the values are smaller, half larger |
| **Mean** | $\mathbb E[D] = \int_0^\infty t\,f(t)\,dt$ | integrate | the average: the balance point of the histogram |

The **spread** is summarised by the standard deviation $\sqrt{\operatorname{Var}(D)}$, with $\operatorname{Var}(D) = \mathbb E[D^2] - (\mathbb E[D])^2$, and the **tail** by percentiles: the $p$-th percentile $q_p$ solves $F(q_p) = p$ (the median is the 50th percentile).

**Example with five numbers.**

Noise steps of 2, 3, 3, 4 and 10 m.

- Mode: 3 m (it appears most often).
- Median: sorted, 2, 3, **3**, 4, 10; the middle value is 3 m.
- Mean: $(2 + 3 + 3 + 4 + 10)/5 = 22/5 = 4.4$ m.

The single large value (10 m) pulls the mean up but leaves the mode and the median alone. For a **symmetric** distribution (like the normal bell) the three coincide. For a distribution with a **long right tail**, typically $\text{mode} < \text{median} < \text{mean}$. Step lengths can't be negative but are occasionally large, so they have such a tail.

---

### 5.3 The Rayleigh distribution

#### Where it comes from

Take a 2D vector $(X, Y)$ whose two components are independent and normal with mean 0 and the same standard deviation $\sigma_{\text{step}}$: $X, Y \sim \mathcal N(0, \sigma_{\text{step}}^2)$. Such a vector has no preferred direction (Section 0, "Two dimensions"). Its **length** $D = \sqrt{X^2 + Y^2}$ follows the **Rayleigh distribution** with scale $\sigma_{\text{step}}$ (named after the physicist Lord Rayleigh):

$$
f(d) = \frac{d}{\sigma_{\text{step}}^2}\,e^{-d^2/(2\sigma_{\text{step}}^2)}\ \ (d \ge 0),\qquad
F(d) = P(D \le d) = 1 - e^{-d^2/(2\sigma_{\text{step}}^2)},\qquad
P(D > a) = e^{-a^2/(2\sigma_{\text{step}}^2)} .
$$

(Derived in Section 5.4.) The single parameter $\sigma_{\text{step}}$ sets the size: doubling $\sigma_{\text{step}}$ stretches the whole distribution by 2.

#### Why the peak is not at 0

The single most likely error vector is $(0, 0)$: the 2D bell is highest at its centre. Yet a length close to 0 is rare. To have a length between $d$ and $d + \Delta d$, the vector must land in a thin **ring** of radius $d$, and the ring's area, about $2\pi d\,\Delta d$, grows with $d$. So

$$
P(d < D < d + \Delta d) \approx \underbrace{\frac{1}{2\pi \sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}}_{\text{height of the bell at distance } d}\times\underbrace{2\pi d\,\Delta d}_{\text{area of the ring}} = \frac{d}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\,\Delta d = f(d)\,\Delta d .
$$

Near the centre the bell is high but the ring is tiny; far out the ring is large but the bell is low; the product peaks in between, at $d = \sigma_{\text{step}}$. This "height × ring" argument is the whole Rayleigh formula.

![[fig1a_rayleigh_intuition.png]]

*Figure 1a-6. Why the most common noise step is about 3 m, not 0 (the model with $\sigma_{\text{step}} = 2.97$ m, not data). Left: the 2D bell of step vectors is densest at the centre, but a 0.5 m wide ring around 0.5 m holds only 2.8 % of the steps; the ring around 3 m holds 10.2 %, the ring around 7 m 2.5 %. Right: the bell height falls with distance $d$, the ring size grows with $d$, and their product, the Rayleigh shape, peaks at $d = \sigma_{\text{step}}$.*

#### Key numbers (derived in Section 5.5)

| Quantity | Formula | As a multiple of $\sigma_{\text{step}}$ |
|---|---|---|
| Mode (most common value) | $\sigma_{\text{step}}$ | 1 |
| Median | $\sigma_{\text{step}}\sqrt{2\ln2}$ | 1.1774 |
| Mean | $\sigma_{\text{step}}\sqrt{\pi/2}$ | 1.2533 |
| Standard deviation | $\sigma_{\text{step}}\sqrt{2 - \pi/2}$ | 0.6551 |
| 95th percentile | $\sigma_{\text{step}}\sqrt{2\ln20}$ | 2.4477 |
| 99th percentile | $\sigma_{\text{step}}\sqrt{2\ln100}$ | 3.0349 |
| Chance of exceeding $a$ | $e^{-a^2/(2\sigma_{\text{step}}^2)}$ | — |

Mode < median < mean: the long right tail of Section 5.2.

#### Its family

The length of a random vector with independent $\mathcal N(0, \sigma_{\text{step}}^2)$ components is: in 1D, $\lvert X\rvert$ (the **half-normal** distribution); in 2D, the **Rayleigh**; in 3D, the **Maxwell–Boltzmann** distribution (speeds of gas molecules). All three are **chi distributions** (1, 2 and 3 degrees of freedom). The Rayleigh is also the **Weibull** distribution (note 7) with shape $k = 2$ and scale $\lambda_{\text{scale}} = \sigma_{\text{step}}\sqrt2$, since $F(d) = 1 - e^{-(d/(\sigma_{\text{step}}\sqrt2))^2}$.

#### Where it is used

Whenever a size or distance comes from two independent, equally noisy, zero-mean components:

- **GPS and navigation:** the horizontal distance between a fix and the true position. The **circular error probable (CEP)**, the radius containing half of all fixes, is the Rayleigh median, $1.1774\,\sigma_{\text{fix}}$ ($\sigma_{\text{fix}}$ = error per axis).
- **Target shooting:** how far shots land from the bullseye when horizontal and vertical errors are independent and equal.
- **Wind:** if the east and north wind components are independent zero-mean normals, the wind speed is Rayleigh (the Weibull-with-$k = 2$ model of wind speed).
- **Signals and radio:** the amplitude (envelope) of narrow-band noise; "Rayleigh fading" of mobile-phone signals; the noise in the magnitude of MRI images.
- **Ocean waves:** wave heights in a narrow-band sea are approximately Rayleigh.
- **This project:** the step length of a still bird (this section) and the apparent distance between two birds standing at the same spot (12a Section 2).

---

### 5.4 The still-bird model: why its steps are Rayleigh

#### Model

**Terms.**

- $\mathbf p^{\text{true}}$: the bird's true, fixed position (a still bird).
- $\mathbf p_n$: the position recorded by fix $n$.
- $\boldsymbol\varepsilon_n = (\varepsilon_{E,n}, \varepsilon_{N,n})$: the GPS error of fix $n$, east and north parts.
- $\sigma_{\text{fix}}$: the GPS error per axis (standard deviation).
- $D$: the observed step length between two consecutive fixes.

**Assumptions.**

$$
\mathbf p_n = \mathbf p^{\text{true}} + \boldsymbol\varepsilon_n, \qquad
\varepsilon_{E,n},\ \varepsilon_{N,n} \sim \mathcal N(0, \sigma_{\text{fix}}^2),
$$

with the east and north parts independent, and the errors of different fixes independent.

#### Claim

The observed step $D = \lVert\mathbf p_{n+1} - \mathbf p_n\rVert$ is Rayleigh with scale $\sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2$.

#### Proof

**Step 1: the true position cancels.**

$$
\mathbf p_{n+1} - \mathbf p_n = (\mathbf p^{\text{true}} + \boldsymbol\varepsilon_{n+1}) - (\mathbf p^{\text{true}} + \boldsymbol\varepsilon_n) = \boldsymbol\varepsilon_{n+1} - \boldsymbol\varepsilon_n .
$$

The step of a still bird is just the difference of two errors.

**Step 2: its components.**

Call the east and north parts of the step $X$ and $Y$:

$$
X = \varepsilon_{E,n+1} - \varepsilon_{E,n}, \qquad Y = \varepsilon_{N,n+1} - \varepsilon_{N,n} .
$$

Each is a difference of two independent $\mathcal N(0, \sigma_{\text{fix}}^2)$ variables, and for independent variables variances add even for a difference (Section 0.6):

$$
X \sim \mathcal N(0, 2\sigma_{\text{fix}}^2), \qquad Y \sim \mathcal N(0, 2\sigma_{\text{fix}}^2) .
$$

$X$ and $Y$ are independent (built from different, independent parts). Write

$$
\sigma_{\text{step}}^2 = 2\sigma_{\text{fix}}^2 \quad\Leftrightarrow\quad \sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2 , \qquad D = \sqrt{X^2 + Y^2} :
$$

exactly the set-up of Section 5.3. (A step is noisier than a single fix, by a factor $\sqrt2$: two independent errors don't cancel.)

#### Why $\sigma_{\text{step}}^2 = \sigma_{\text{fix}}^2 + \sigma_{\text{fix}}^2$ and not $\sigma_{\text{fix}}^2 - \sigma_{\text{fix}}^2$

The step subtracts two errors, $X = \varepsilon_2 - \varepsilon_1$ (one axis), so it is tempting to subtract the variances too. That would give $\sigma_{\text{fix}}^2 - \sigma_{\text{fix}}^2 = 0$: a still bird would always show a step of exactly 0, which is not what the data show (~3 m). The variances **add**, for three reasons that say the same thing:

1. **The formula.** For any two variables,

   $$\operatorname{Var}(\varepsilon_2 - \varepsilon_1) = \operatorname{Var}(\varepsilon_2) + \operatorname{Var}(\varepsilon_1) - 2\operatorname{Cov}(\varepsilon_1, \varepsilon_2) .$$

   The minus sign of the difference only appears in the **covariance** term. The errors of two fixes are independent, so $\operatorname{Cov} = 0$, and what is left is $\sigma_{\text{fix}}^2 + \sigma_{\text{fix}}^2 = 2\sigma_{\text{fix}}^2$.

2. **Variance squares the sign away.** Subtracting $\varepsilon_1$ is adding $(-1)\cdot\varepsilon_1$, and $\operatorname{Var}(aX) = a^2\operatorname{Var}(X)$ (Section 0.6). With $a = -1$, $a^2 = +1$: the variable $-\varepsilon_1$ is just as spread out as $\varepsilon_1$ (an error of $-2$ m is as large as $+2$ m). So subtracting an independent noise adds the same amount of spread as adding it.
3. **Intuition with numbers.** Let each fix be off by $+2$ m or $-2$ m (east), each with probability ½, independently ($\sigma_{\text{fix}}^2 = 4$ m²). The difference $\varepsilon_2 - \varepsilon_1$ is:

   | $\varepsilon_1$ | $\varepsilon_2$ | $\varepsilon_2 - \varepsilon_1$ |
   |---|---|---|
   | +2 | +2 | 0 |
   | −2 | −2 | 0 |
   | −2 | +2 | +4 |
   | +2 | −2 | −4 |

   Half the time the errors cancel (0), half the time they **pile up** (±4). Variance $= \frac14(0 + 0 + 16 + 16) = 8$ m² $= 4 + 4$ ✓, not $4 - 4 = 0$. The errors cancel only when they happen to point the same way; because they are independent, that is not more likely than pointing opposite ways.

When would the minus help? Only if the two errors were **positively correlated** ($\operatorname{Cov} > 0$): then $\operatorname{Var} = 2\sigma_{\text{fix}}^2(1 - \rho)$ with correlation $\rho$, smaller than $2\sigma_{\text{fix}}^2$, and 0 only if the errors were identical ($\rho = 1$). Real GPS errors drift slowly, so fixes 5 min apart are somewhat correlated; that is why the effective $\sigma_{\text{fix}}$ estimated from steps (2.1 m) is smaller than the tag's own accuracy figure (Section 5.6, point 4).

**Step 3: joint density.**

Independence ⇒ multiply the two normal densities:

$$
f(x, y) = \frac{1}{\sigma_{\text{step}}\sqrt{2\pi}}e^{-x^2/(2\sigma_{\text{step}}^2)}\cdot\frac{1}{\sigma_{\text{step}}\sqrt{2\pi}}e^{-y^2/(2\sigma_{\text{step}}^2)} = \frac{1}{2\pi \sigma_{\text{step}}^2}\,e^{-(x^2 + y^2)/(2\sigma_{\text{step}}^2)} .
$$

**Step 4: change to polar coordinates.**

Write the step in terms of its length $d \ge 0$ and direction $0 \le \alpha < 2\pi$:

$$
x = d\cos\alpha, \qquad y = d\sin\alpha, \qquad x^2 + y^2 = d^2(\cos^2\alpha + \sin^2\alpha) = d^2 .
$$

Small areas change by the Jacobian determinant:

$$
\left|\det\begin{pmatrix}\partial x/\partial d & \partial x/\partial\alpha\\ \partial y/\partial d & \partial y/\partial\alpha\end{pmatrix}\right|
= \left|\det\begin{pmatrix}\cos\alpha & -d\sin\alpha\\ \sin\alpha & d\cos\alpha\end{pmatrix}\right|
= \lvert d\cos^2\alpha + d\sin^2\alpha\rvert = d
$$

(this factor $d$ is the "ring grows with $d$" of Section 5.3). So the density of $(d, \alpha)$ is

$$
f(d, \alpha) = \frac{1}{2\pi \sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\cdot d .
$$

**Step 5: integrate out the direction.**

Nothing depends on $\alpha$, so $\int_0^{2\pi}d\alpha = 2\pi$ and

$$
f(d) = 2\pi\cdot\frac{d}{2\pi \sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)} = \frac{d}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)} .
$$

Also $f(d, \alpha) = f(d)\cdot\frac{1}{2\pi}$: the direction $\alpha$ is **uniform** and independent of the length, which proves Section 3's "the direction of a noise step is noise".

**Step 6: CDF.**

Integrate the density, substituting $w = \frac{t^2}{2\sigma_{\text{step}}^2}$, so $dw = \frac{t}{\sigma_{\text{step}}^2}\,dt$:

$$
\begin{aligned}
F(d) &= \int_0^d\frac{t}{\sigma_{\text{step}}^2}e^{-t^2/(2\sigma_{\text{step}}^2)}\,dt
      = \int_0^{d^2/(2\sigma_{\text{step}}^2)}e^{-w}\,dw
      = \big[-e^{-w}\big]_0^{d^2/(2\sigma_{\text{step}}^2)}
      = 1 - e^{-d^2/(2\sigma_{\text{step}}^2)},\\[4pt]
P(D > a) &= 1 - F(a) = e^{-a^2/(2\sigma_{\text{step}}^2)} . \qquad\blacksquare
\end{aligned}
$$

#### My own understanding of the derivation (checked)

> 1. We start from the **joint density** of the two error components, $f(x, y) = \frac{1}{2\pi \sigma_{\text{step}}^2}e^{-(x^2 + y^2)/(2\sigma_{\text{step}}^2)}$, where $x$ and $y$ are the components along the east and north directions. 2. The density depends on $x$ and $y$ only through $x^2 + y^2 = r^2$, the squared length of the vector $(x, y)$. So it has the **same value everywhere on a circle of radius $r$** around the origin. 3. Because $x$ and $y$ can be negative as well as positive, the vector can point in **any direction** $\theta$ around that circle, from $0$ to $2\pi$. So it is natural to describe it by its length $r \ge 0$ and its direction $\theta$ (polar coordinates) instead of by $x$ and $y$. 4. Changing variables, a small area becomes $dx\,dy = r\,dr\,d\theta$ (the Jacobian is $r$): the thin ring at radius $r$ has circumference $2\pi r$, so larger circles hold more area. 5. To get the distribution of the **length** alone, I **integrate over $\theta$** (all directions on the circle). The density does not depend on $\theta$, so this just multiplies by $2\pi$: $$f(r) = \int_0^{2\pi}\frac{1}{2\pi \sigma_{\text{step}}^2}e^{-r^2/(2\sigma_{\text{step}}^2)}\,r\,d\theta = \frac{r}{\sigma_{\text{step}}^2}e^{-r^2/(2\sigma_{\text{step}}^2)} .$$ This is the Rayleigh density. 6. **Integrating over $r$** then answers questions about the length: from 0 to $d$ it gives the CDF $F(d) = P(D \le d) = 1 - e^{-d^2/(2\sigma_{\text{step}}^2)}$; from 0 to $\infty$ it gives 1 (a check that $f$ is a proper density).  **Notes from the check.** - The two integrals do different jobs: the integral over $\theta$ *produces* the density of the length; the integral over $r$ turns that density into probabilities (the CDF). The density $f(r)$ itself is not an integral over $r$. - The factor $r$ from step 4 is the key: without it the most likely length would be 0. With it, tiny rings have tiny area, which is why the peak is at $r = \sigma_{\text{step}}$ (Section 5.3, "Why the peak is not at 0"). - Here the length is called $r$ (or $d$ in the rest of this section), not $R$, because $R$ is Earth's radius and $\bar R$ the mean resultant length.

---

### 5.5 Mode, median, mean and spread, step by step

Apply the recipes of Section 5.2 to $f$ and $F$ of Section 5.4.

#### Mode (largest $f$)

Product rule on $f(d) = \frac{d}{\sigma_{\text{step}}^2}\cdot e^{-d^2/(2\sigma_{\text{step}}^2)}$:

$$
f'(d) = \frac{1}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)} + \frac{d}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\cdot\Big(-\frac{d}{\sigma_{\text{step}}^2}\Big) = \frac{1}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\Big(1 - \frac{d^2}{\sigma_{\text{step}}^2}\Big).
$$

The exponential is never 0, so $f'(d) = 0 \Leftrightarrow d^2 = \sigma_{\text{step}}^2 \Leftrightarrow d = \sigma_{\text{step}}$. For $d < \sigma_{\text{step}}$ the bracket is positive (rising), for $d > \sigma_{\text{step}}$ negative (falling): a maximum.

> **Result:** mode $= \sigma_{\text{step}}$.

#### Median ($F = \frac12$)

Set $F(d) = \tfrac12$ and solve step by step:

$$
\begin{aligned}
1 - e^{-d^2/(2\sigma_{\text{step}}^2)} &= \tfrac12\\
e^{-d^2/(2\sigma_{\text{step}}^2)} &= \tfrac12\\
-\frac{d^2}{2\sigma_{\text{step}}^2} &= \ln\tfrac12 = -\ln2\\
d^2 &= 2\sigma_{\text{step}}^2\ln2 .
\end{aligned}
$$

> **Result:** median $= \sigma_{\text{step}}\sqrt{2\ln2} = 1.1774\,\sigma_{\text{step}}$.

#### Mean

By definition (Section 5.2):

$$
\mathbb E[D] = \int_0^\infty t\cdot\frac{t}{\sigma_{\text{step}}^2}e^{-t^2/(2\sigma_{\text{step}}^2)}\,dt .
$$

Integrate by parts, $\int u\,dv = [uv] - \int v\,du$, with

- $u = t$, so $du = dt$;
- $dv = \frac{t}{\sigma_{\text{step}}^2}e^{-t^2/(2\sigma_{\text{step}}^2)}\,dt$, so $v = -e^{-t^2/(2\sigma_{\text{step}}^2)}$ (check: differentiating $v$ gives back $\frac{t}{\sigma_{\text{step}}^2}e^{-t^2/(2\sigma_{\text{step}}^2)}$).

Then

$$
\mathbb E[D] = \Big[-t\,e^{-t^2/(2\sigma_{\text{step}}^2)}\Big]_0^\infty + \int_0^\infty e^{-t^2/(2\sigma_{\text{step}}^2)}dt = 0 + \frac{\sigma_{\text{step}}\sqrt{2\pi}}{2}.
$$

The boundary term is 0 at both ends ($t = 0$, and $t\,e^{-t^2/(2\sigma_{\text{step}}^2)} \to 0$ as $t \to \infty$). The remaining integral is half of $\int_{-\infty}^{\infty}e^{-t^2/(2\sigma_{\text{step}}^2)}dt = \sigma_{\text{step}}\sqrt{2\pi}$ (the normal density $\frac{1}{\sigma_{\text{step}}\sqrt{2\pi}}e^{-t^2/(2\sigma_{\text{step}}^2)}$ integrates to 1, and the integrand is symmetric).
> **Result:** mean $= \frac{\sigma_{\text{step}}\sqrt{2\pi}}{2} = \sigma_{\text{step}}\sqrt{\pi/2} = 1.2533\,\sigma_{\text{step}}$.

#### Spread

No integral is needed for $\mathbb E[D^2]$: $D^2 = X^2 + Y^2$, and since $X$ and $Y$ have mean 0, $\mathbb E[X^2] = \operatorname{Var}(X) = \sigma_{\text{step}}^2$ (likewise for $Y$). So

$$
\begin{aligned}
\mathbb E[D^2] &= \sigma_{\text{step}}^2 + \sigma_{\text{step}}^2 = 2\sigma_{\text{step}}^2,\\
\operatorname{Var}(D) &= \mathbb E[D^2] - (\mathbb E[D])^2 = 2\sigma_{\text{step}}^2 - \frac{\pi}{2}\sigma_{\text{step}}^2 = \Big(2 - \frac{\pi}{2}\Big)\sigma_{\text{step}}^2 = 0.4292\,\sigma_{\text{step}}^2 .
\end{aligned}
$$

> **Result:** standard deviation $= \sigma_{\text{step}}\sqrt{2 - \pi/2} = 0.6551\,\sigma_{\text{step}}$.

#### Percentiles

The $p$-th percentile $q_p$ solves $F(q_p) = p$:

$$
F(q_p) = p \;\Leftrightarrow\; e^{-q_p^2/(2\sigma_{\text{step}}^2)} = 1 - p \;\Leftrightarrow\; q_p = \sigma_{\text{step}}\sqrt{-2\ln(1-p)} .
$$

- $p = 0.95$: $-\ln 0.05 = \ln 20$, so $q_{0.95} = \sigma_{\text{step}}\sqrt{2\ln20} = 2.4477\,\sigma_{\text{step}}$.
- $p = 0.99$: $-\ln 0.01 = \ln 100$, so $q_{0.99} = \sigma_{\text{step}}\sqrt{2\ln100} = 3.0349\,\sigma_{\text{step}}$. $\blacksquare$

---

### 5.6 What this tells us about the real data

1. **Estimate $\sigma_{\text{step}}$ from the data.** The median step of a still bird is ≈ 3.5 m (PROJECT_LOG Day 4, raw data). Since median $= 1.1774\,\sigma_{\text{step}}$: $\sigma_{\text{step}} = 3.5 / 1.1774 = 2.97$ m.
2. **Predicted typical values** (table of Section 5.3 with $\sigma_{\text{step}} = 2.97$ m):
   - **mode 2.97 m ≈ 3 m**: the ~3 m peak of the real step-length histogram;
   - median 3.50 m (by construction), mean 3.72 m, standard deviation 1.95 m;
   - 95 % of still steps are below 7.27 m, 99 % below 9.01 m.
3. **The 15 m resting threshold** is $15/2.97 \approx 5$ times $\sigma_{\text{step}}$: $P(D > 15) = e^{-15^2/(2\cdot2.97^2)} = e^{-225/17.64} = e^{-12.75} \approx 2.9\times10^{-6}$, about 3 in a million still steps (with $\sigma_{\text{step}}$ rounded to 3 m: $e^{-12.5} = 3.7\times10^{-6}$). Noise alone practically never crosses 15 m, so a step ≥ 15 m means real movement.
4. **Per-axis GPS noise.** $\sigma_{\text{fix}} = \sigma_{\text{step}}/\sqrt2 = 2.97/1.414 = 2.10$ m. The tag's own accuracy estimates are larger (median 5.1 m over all fixes, PROJECT_LOG Day 3). They needn't match: the tag's figure is a quality indicator whose exact definition isn't documented here, and errors of fixes 5 min apart are partly correlated (GPS errors drift slowly), which makes their difference smaller than the independent model assumes: per-axis step SD $\sigma_{\text{fix}}\sqrt{2(1-\rho)}$ instead of $\sigma_{\text{fix}}\sqrt2$ for correlation $\rho$. So read 2.1 m as the *effective* noise of a 5-min step, not the accuracy of a single fix.
5. **Directions of short steps.** Step 5 of Section 5.4 showed that a pure noise step has a completely random direction. For a real step of length $L$ plus noise, the sideways part of the noise (SD $\sigma_{\text{step}}$) tilts the direction by about $\arctan(\text{sideways}/L) \approx \text{sideways}/L$ (first-order Taylor, Section 0), an error with SD about $\sigma_{\text{step}}/L$ radians: about **11°** for $L = 15$ m and **3.4°** for $L = 50$ m (both checked by simulation). That's why turning angles are only computed for steps that are long enough (note 1 Section 2).

![[fig1a_rayleigh_noise.png]]

*Figure 1a-7. Simulated still bird, GPS error $\sigma_{\text{fix}} = 2.1$ m per axis (not real data). Left: 2,000 step vectors (difference of two fix errors) scatter round the origin, all well inside the 15 m circle. Right: 200,000 step lengths match the Rayleigh density with $\sigma_{\text{step}} = 2.97$ m: mode 2.97 m, median 3.50 m, mean 3.72 m. The 15 m threshold is far in the tail ($P(D > 15) \approx 3\times10^{-6}$).*

---

### 5.7 Limits of the model

The model is an idealised baseline: it explains the peak, the typical size and the tail of still steps, but real GPS noise differs in a few ways:

- **Heavier tails:** occasional jumps of tens of metres (e.g. from reflected signals) are more common than a normal model predicts; the cleaning step removes the worst (note 2).
- **Correlation in time** between consecutive fixes (point 4 of Section 5.6).
- **Unequal east and north errors** (they depend on the satellite geometry); the length is then no longer exactly Rayleigh (it follows a Hoyt distribution), though the shape is similar.
- **A "still" bird isn't perfectly still:** preening or shuffling adds real movement of centimetres to a metre or so.

---

### 5.8 Why the Rayleigh distribution matters in signal and image processing

The GPS case is one instance of a very general situation: a quantity with **two independent zero-mean Gaussian parts** (east and north here; real and imaginary parts, or $x$ and $y$ gradients elsewhere) of which we only look at the **magnitude** $\sqrt{X^2 + Y^2}$. Whenever that happens, the magnitude of pure noise is Rayleigh, and the same three uses appear as in this project: explaining what noise alone looks like, estimating the noise level, and setting a threshold above it.

#### Signal processing

- **Envelope of narrow-band noise.** A band-pass signal is written as $I(t)\cos\omega t - Q(t)\sin\omega t$, or as the complex baseband signal $I + jQ$. When only noise is present, $I$ and $Q$ are independent $\mathcal N(0, \sigma^2)$, so the envelope $\sqrt{I^2 + Q^2}$ (what an envelope detector or `abs()` of an analytic signal gives) is Rayleigh.
- **Radar and sonar detection.** A target is declared when the envelope exceeds a threshold $T$. With noise only, $P(\text{false alarm}) = P(D > T) = e^{-T^2/(2\sigma^2)}$, so for a chosen false-alarm rate $p$:

  $$T = \sigma\sqrt{-2\ln p}, \qquad\text{e.g. } p = 10^{-6} \Rightarrow T = 5.26\,\sigma .$$

  This is exactly how the 15 m threshold of this project works (≈ 5 × the noise scale, false-alarm rate ≈ 3 in a million, Section 5.6). Adaptive versions estimate $\sigma$ from neighbouring cells (constant false-alarm rate, CFAR, detectors).

- **Fading in wireless channels.** Without a direct line of sight, a radio signal arrives along many scattered paths; their sum is approximately a complex Gaussian (central limit theorem), so the received amplitude is Rayleigh ("Rayleigh fading"). Deep fades (amplitude near 0) are what diversity and error-correcting codes protect against. With a strong direct path the amplitude becomes **Rician** instead.
- **Spectra of noise.** For white Gaussian noise, each DFT coefficient $X[k]$ has independent Gaussian real and imaginary parts, so $\lvert X[k]\rvert$ is Rayleigh and the power $\lvert X[k]\rvert^2$ is exponential. This gives the null distribution of periodogram peaks: how high a peak noise alone produces (note 6).

#### Image processing

- **MRI magnitude images.** The scanner measures a complex image with Gaussian noise in both the real and imaginary parts; the displayed image is the magnitude. In the background (no tissue) the pixel values are therefore Rayleigh, and the noise level can be read from them: $\sigma = \text{mean of background} / \sqrt{\pi/2}$ (Section 5.5). In tissue the values are Rician, and at low signal-to-noise the magnitude is biased upwards, which denoising and quantitative MRI have to correct.
- **Speckle in ultrasound and radar images (SAR).** Coherent imaging adds many random scatterers per pixel, so fully developed speckle has Rayleigh amplitude (exponential intensity). A known check follows from Section 5.5: the ratio mean / SD of a Rayleigh variable is $\sqrt{\pi/2}\,/\sqrt{2 - \pi/2} = 1.91$, so regions where this ratio is near 1.91 are pure speckle. Speckle filters (and multi-look averaging, which turns the exponential intensity into a gamma distribution) are built on this model.
- **Edge detection.** An edge detector computes the image gradient $(g_x, g_y)$ and its magnitude $\sqrt{g_x^2 + g_y^2}$. In a flat, noisy region $g_x$ and $g_y$ are approximately independent zero-mean Gaussians, so the gradient magnitude is Rayleigh; an edge threshold (e.g. Canny's) is set above it, as $T = \sigma_g\sqrt{-2\ln p}$, for a chosen rate $p$ of false edge pixels.

#### The common recipe

| Step | GPS (this project) | Radar / MRI / edges |
|---|---|---|
| Two Gaussian parts | east and north error of a step | I and Q, real and imaginary, $g_x$ and $g_y$ |
| Magnitude of noise only | still-bird step length, Rayleigh with $\sigma_{\text{step}} = 2.97$ m | envelope, background pixel, gradient magnitude |
| Estimate the scale | $\sigma_{\text{step}} = \text{median}/1.1774$ | $\sigma = \text{mean}/1.2533$ or $\text{median}/1.1774$ |
| Threshold | 15 m ≈ 5 $\sigma_{\text{step}}$ → $P \approx 3\times10^{-6}$ | $T = \sigma\sqrt{-2\ln p}$ for false-alarm rate $p$ |
| When it stops being Rayleigh | real movement adds a mean → Rician | a target, tissue or edge adds a mean → Rician |

The last row is worth remembering: once a **true signal** is added to the noise (a real step, a radar target, tissue), the two parts no longer have mean 0 and the magnitude follows the **Rice (Rician)** distribution, which reduces to Rayleigh when the signal is 0.

---

## 6. Equirectangular projection error (the Day 4 correction)

> **Purpose.** A tempting shortcut is to convert latitude/longitude to flat x, y metres with one fixed scale factor (the equirectangular projection). On Day 4 this projection was first claimed to be accurate to ~0.1 % over a 400 km day, which turned out to be wrong (PROJECT_LOG Day 4). This section measures how large the error really is and how it grows with latitude distance: that is why the pipeline uses the projection only for smoothing, and the features use the exact spherical formulas of Sections 1–2.

#### Set-up

A local flat map around a reference latitude $\varphi_0$ uses $x = R\cos\varphi_0\,\Delta\lambda$ for east–west distance. The true east–west distance along the parallel at latitude $\varphi$ is $R\cos\varphi\,\Delta\lambda$.

![[fig1a_equirect_error.png]]

*Figure 1a-8. Left: the true east–west length of 1° of longitude, $\frac{\pi}{180}R\cos\varphi$, shrinks towards the poles; a flat map fixed at $\varphi_0 = 45°$ uses one value everywhere. Right: relative error of that flat map at latitude $\varphi_0 + \delta$: exact (blue) and the first-order approximation $\tan\varphi_0\cdot\delta$ (dashed); at $\delta = 2°$, 3.7 % exact vs 3.5 % approximate.*

#### Claim

The relative error is $\approx \tan\varphi_0\cdot\delta$, where $\delta = \varphi - \varphi_0$ (radians).

#### Proof

**Step 1: ratio of projected to true distance** ($R$ and $\Delta\lambda$ cancel):

$$
\text{ratio} = \frac{R\cos\varphi_0\,\Delta\lambda}{R\cos\varphi\,\Delta\lambda} = \frac{\cos\varphi_0}{\cos(\varphi_0 + \delta)} .
$$

**Step 2: first-order Taylor** (Section 0.5) for the denominator, with $f = \cos$, $f' = -\sin$:

$$
\cos(\varphi_0 + \delta) \approx \cos\varphi_0 - \sin\varphi_0\,\delta = \cos\varphi_0\,(1 - \tan\varphi_0\,\delta)
$$

(factoring out $\cos\varphi_0$ and using $\sin/\cos = \tan$).

**Step 3: simplify the ratio.**

$$
\text{ratio} \approx \frac{\cos\varphi_0}{\cos\varphi_0\,(1 - \tan\varphi_0\,\delta)} = \frac{1}{1 - \tan\varphi_0\,\delta} .
$$

**Step 4: geometric series** (Section 0.7): for small $\varepsilon$, $\frac{1}{1 - \varepsilon} = 1 + \varepsilon + \varepsilon^2 + \dots \approx 1 + \varepsilon$. With $\varepsilon = \tan\varphi_0\,\delta$:

$$
\text{ratio} \approx 1 + \tan\varphi_0\,\delta
\qquad\Rightarrow\qquad
\text{relative error} = \text{ratio} - 1 \approx \tan\varphi_0\,\delta . \qquad\blacksquare
$$

**Example.**

$\varphi_0 = 45°$, $\delta = 2° = 0.0349$ rad: $\tan45° = 1$, so the first-order error is $1 \times 0.0349 = 3.5$ %. The exact ratio $\cos45°/\cos47° - 1 = 3.7$ % (the dropped second-order terms make up the difference). A positive error means the flat map **overstates** east–west distances north of $\varphi_0$. That's why the features use the exact spherical formulas (Sections 1–2).

---

## Exercises

1. Verify $\mathbf e$ and $\mathbf n$ in Section 2 are unit vectors perpendicular to $\mathbf u_1$.
2. Compute the mean of 350°, 10°, 30° both ways (Section 4).
3. Simulate Section 5.4: draw two noise positions with $\sigma = 2$ m many times and compare the step histogram with the Rayleigh density.

## See also (other sources)

- [[Principal curvatures]]
- [[Span and rank#Orthonormal sets, subspaces and bases|Orthonormal sets, subspaces and bases]]
- [[Normal distribution (notebook)]]
- [[Gaussian integral#Normal distribution and the Gaussian integral derivation|Normal distribution and the Gaussian integral derivation]]
- [[Normal distribution]]
