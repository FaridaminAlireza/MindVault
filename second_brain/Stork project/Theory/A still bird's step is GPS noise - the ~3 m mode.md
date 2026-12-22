---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
part_of: "[[Theory 01a - Proofs for note 1]]"
tags: [stork-project/theory, level/2-core]
---
# A still bird's step is GPS noise - the ~3 m mode

From [[Theory 01a - Proofs for note 1]] (section: 5. A still bird's step is GPS noise: the ~3 m mode)

> **Purpose.** Even a bird standing still produces non-zero "steps", because each
> GPS fix has a few metres of error. This section works out what those noise
> steps look like: they follow a **Rayleigh distribution**. That explains the
> ~3 m peak in the real step-length histogram, shows that the 15 m resting
> threshold is safe, and shows why the direction of a tiny step is meaningless.
> Along the way it reviews three ways of describing a "typical" value: the
> **mode**, the **median** and the **mean**.

---

### 5.1 The situation in plain words

> **Notation in this section: two standard deviations.**
> - $\sigma_{\text{fix}}$: the GPS error of **one fix**, per axis (east or north). Here $\sigma_{\text{fix}} \approx 2.10$ m.
> - $\sigma_{\text{step}}$: the noise of a **step** (the difference of two fixes), per axis. It is also the
>   scale and the most common value of the Rayleigh distribution of the step
>   length. Here $\sigma_{\text{step}} \approx 2.97$ m.
> - They are linked by $\sigma_{\text{step}}^2 = \sigma_{\text{fix}}^2 + \sigma_{\text{fix}}^2$, i.e. $\sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2$ (Section 5.4, Step 2, explains why it is a **plus**).

A bird standing still doesn't move, but its recorded position does: every GPS
fix is off from the true position by a few metres, in a random direction, and
the error is different at each fix. The pipeline's "step" is the distance
between two consecutive fixes (Section 1). For a still bird that is the
distance between two noisy points: never exactly 0, usually a few metres.
This section answers three questions:

1. **What values do these noise steps take** (their distribution)? A
   Rayleigh distribution (Sections 5.3–5.4).
2. **What is a typical noise step?** Most common ≈ 3.0 m, median ≈ 3.5 m,
   mean ≈ 3.7 m (Sections 5.5–5.6). The most common value is the ~3 m peak of
   the real step-length histogram ([[Theory 01 - Signals and variables|note 1]] Section 4).
3. **How often does noise alone exceed the 15 m resting threshold?** About 3
   times in a million steps (Section 5.6).

---

### 5.2 Three ways to say "typical": mode, median, mean

A random quantity, such as the noise step $D$ (in metres), doesn't have one
value but a whole distribution, described by its density $f(d)$ and its CDF
$F(d) = P(D \le d) = \int_0^d f(t)\,dt$ (Section 0). Three numbers summarise where the
values sit:

| Summary | Definition | How to find it | In words |
|---|---|---|---|
| **Mode** | the $d$ where $f(d)$ is largest | solve $f'(d) = 0$, check it's a maximum | the most common value: the peak of the histogram |
| **Median** | the $d$ with $F(d) = \tfrac12$ | solve $F(d) = \tfrac12$ | half of the values are smaller, half larger |
| **Mean** | $\mathbb E[D] = \int_0^\infty t\,f(t)\,dt$ | integrate | the average: the balance point of the histogram |

The **spread** is summarised by the standard deviation $\sqrt{\operatorname{Var}(D)}$, with
$\operatorname{Var}(D) = \mathbb E[D^2] - (\mathbb E[D])^2$, and the **tail** by percentiles: the $p$-th percentile $q_p$
solves $F(q_p) = p$ (the median is the 50th percentile).

**Example with five numbers.**

Noise steps of 2, 3, 3, 4 and 10 m.

- Mode: 3 m (it appears most often).
- Median: sorted, 2, 3, **3**, 4, 10; the middle value is 3 m.
- Mean: $(2 + 3 + 3 + 4 + 10)/5 = 22/5 = 4.4$ m.

The single large value (10 m) pulls the mean up but leaves the mode and the
median alone. For a **symmetric** distribution (like the normal bell) the three
coincide. For a distribution with a **long right tail**, typically
$\text{mode} < \text{median} < \text{mean}$. Step lengths can't be negative but are occasionally
large, so they have such a tail.

---

### 5.3 The Rayleigh distribution

#### Where it comes from

Take a 2D vector $(X, Y)$ whose two components are
independent and normal with mean 0 and the same standard deviation $\sigma_{\text{step}}$:
$X, Y \sim \mathcal N(0, \sigma_{\text{step}}^2)$. Such a vector has no preferred direction (Section 0, "Two
dimensions"). Its **length** $D = \sqrt{X^2 + Y^2}$ follows the **Rayleigh distribution**
with scale $\sigma_{\text{step}}$ (named after the physicist Lord Rayleigh):

$$
f(d) = \frac{d}{\sigma_{\text{step}}^2}\,e^{-d^2/(2\sigma_{\text{step}}^2)}\ \ (d \ge 0),\qquad
F(d) = P(D \le d) = 1 - e^{-d^2/(2\sigma_{\text{step}}^2)},\qquad
P(D > a) = e^{-a^2/(2\sigma_{\text{step}}^2)} .
$$

(Derived in Section 5.4.) The single parameter $\sigma_{\text{step}}$ sets the size: doubling $\sigma_{\text{step}}$
stretches the whole distribution by 2.

#### Why the peak is not at 0

The single most likely error vector is $(0, 0)$:
the 2D bell is highest at its centre. Yet a length close to 0 is rare. To
have a length between $d$ and $d + \Delta d$, the vector must land in a thin **ring**
of radius $d$, and the ring's area, about $2\pi d\,\Delta d$, grows with $d$. So

$$
P(d < D < d + \Delta d) \approx \underbrace{\frac{1}{2\pi \sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}}_{\text{height of the bell at distance } d}\times\underbrace{2\pi d\,\Delta d}_{\text{area of the ring}} = \frac{d}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\,\Delta d = f(d)\,\Delta d .
$$

Near the centre the bell is high but the ring is tiny; far out the ring is
large but the bell is low; the product peaks in between, at $d = \sigma_{\text{step}}$. This
"height × ring" argument is the whole Rayleigh formula.

![[fig1a_rayleigh_intuition.png|545]]

*Figure 1a-6. Why the most common noise step is about 3 m, not 0 (the model
with $\sigma_{\text{step}} = 2.97$ m, not data). Left: the 2D bell of step vectors is densest at the
centre, but a 0.5 m wide ring around 0.5 m holds only 2.8 % of the steps; the
ring around 3 m holds 10.2 %, the ring around 7 m 2.5 %. Right: the bell
height falls with distance $d$, the ring size grows with $d$, and their product,
the Rayleigh shape, peaks at $d = \sigma_{\text{step}}$.*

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

The length of a random vector with independent $\mathcal N(0, \sigma_{\text{step}}^2)$
components is: in 1D, $\lvert X\rvert$ (the **half-normal** distribution); in 2D, the
**Rayleigh**; in 3D, the **Maxwell–Boltzmann** distribution (speeds of gas
molecules). All three are **chi distributions** (1, 2 and 3 degrees of
freedom). The Rayleigh is also the **Weibull** distribution ([[Theory 07 - Statistical classification|note 7]]) with shape
$k = 2$ and scale $\lambda_{\text{scale}} = \sigma_{\text{step}}\sqrt2$, since $F(d) = 1 - e^{-(d/(\sigma_{\text{step}}\sqrt2))^2}$.

#### Where it is used

Whenever a size or distance comes from two independent,
equally noisy, zero-mean components:

- **GPS and navigation:** the horizontal distance between a fix and the true
  position. The **circular error probable (CEP)**, the radius containing half
  of all fixes, is the Rayleigh median, $1.1774\,\sigma_{\text{fix}}$ ($\sigma_{\text{fix}}$ = error per axis).
- **Target shooting:** how far shots land from the bullseye when horizontal and
  vertical errors are independent and equal.
- **Wind:** if the east and north wind components are independent zero-mean
  normals, the wind speed is Rayleigh (the Weibull-with-$k = 2$ model of wind
  speed).
- **Signals and radio:** the amplitude (envelope) of narrow-band noise;
  "Rayleigh fading" of mobile-phone signals; the noise in the magnitude of MRI
  images.
- **Ocean waves:** wave heights in a narrow-band sea are approximately
  Rayleigh.
- **This project:** the step length of a still bird (this section) and the
  apparent distance between two birds standing at the same spot ([[Theory 12a - Proofs for note 12|12a Section 2]]).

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

with the east and north parts independent, and the errors of different fixes
independent.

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

Each is a difference of two independent $\mathcal N(0, \sigma_{\text{fix}}^2)$ variables, and for
independent variables variances add even for a difference (Section 0.6):

$$
X \sim \mathcal N(0, 2\sigma_{\text{fix}}^2), \qquad Y \sim \mathcal N(0, 2\sigma_{\text{fix}}^2) .
$$

$X$ and $Y$ are independent (built from different, independent parts). Write

$$
\sigma_{\text{step}}^2 = 2\sigma_{\text{fix}}^2 \quad\Leftrightarrow\quad \sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2 , \qquad D = \sqrt{X^2 + Y^2} :
$$

exactly the set-up of Section 5.3. (A step is noisier than a single fix, by a
factor $\sqrt2$: two independent errors don't cancel.)

#### Why $\sigma_{\text{step}}^2 = \sigma_{\text{fix}}^2 + \sigma_{\text{fix}}^2$ and not $\sigma_{\text{fix}}^2 - \sigma_{\text{fix}}^2$

The step subtracts two errors, $X = \varepsilon_2 - \varepsilon_1$ (one axis), so it is tempting to
subtract the variances too. That would give $\sigma_{\text{fix}}^2 - \sigma_{\text{fix}}^2 = 0$: a still bird would
always show a step of exactly 0, which is not what the data show (~3 m). The
variances **add**, for three reasons that say the same thing:

1. **The formula.** For any two variables,
   $$\operatorname{Var}(\varepsilon_2 - \varepsilon_1) = \operatorname{Var}(\varepsilon_2) + \operatorname{Var}(\varepsilon_1) - 2\operatorname{Cov}(\varepsilon_1, \varepsilon_2) .$$
   The minus sign of the difference only appears in the **covariance** term.
   The errors of two fixes are independent, so $\operatorname{Cov} = 0$, and what is left is
   $\sigma_{\text{fix}}^2 + \sigma_{\text{fix}}^2 = 2\sigma_{\text{fix}}^2$.
2. **Variance squares the sign away.** Subtracting $\varepsilon_1$ is adding $(-1)\cdot\varepsilon_1$,
   and $\operatorname{Var}(aX) = a^2\operatorname{Var}(X)$ (Section 0.6). With $a = -1$, $a^2 = +1$: the variable
   $-\varepsilon_1$ is just as spread out as $\varepsilon_1$ (an error of $-2$ m is as large as $+2$ m).
   So subtracting an independent noise adds the same amount of spread as
   adding it.
3. **Intuition with numbers.** Let each fix be off by $+2$ m or $-2$ m (east),
   each with probability ½, independently ($\sigma_{\text{fix}}^2 = 4$ m²). The difference
   $\varepsilon_2 - \varepsilon_1$ is:

   | $\varepsilon_1$ | $\varepsilon_2$ | $\varepsilon_2 - \varepsilon_1$ |
   |---|---|---|
   | +2 | +2 | 0 |
   | −2 | −2 | 0 |
   | −2 | +2 | +4 |
   | +2 | −2 | −4 |

   Half the time the errors cancel (0), half the time they **pile up** (±4).
   Variance $= \frac14(0 + 0 + 16 + 16) = 8$ m² $= 4 + 4$ ✓, not $4 - 4 = 0$. The errors
   cancel only when they happen to point the same way; because they are
   independent, that is not more likely than pointing opposite ways.

When would the minus help? Only if the two errors were **positively
correlated** ($\operatorname{Cov} > 0$): then $\operatorname{Var} = 2\sigma_{\text{fix}}^2(1 - \rho)$ with correlation $\rho$, smaller than
$2\sigma_{\text{fix}}^2$, and 0 only if the errors were identical ($\rho = 1$). Real GPS errors drift
slowly, so fixes 5 min apart are somewhat correlated; that is why the
effective $\sigma_{\text{fix}}$ estimated from steps (2.1 m) is smaller than the tag's own
accuracy figure (Section 5.6, point 4).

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

(this factor $d$ is the "ring grows with $d$" of Section 5.3). So the density of
$(d, \alpha)$ is

$$
f(d, \alpha) = \frac{1}{2\pi \sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\cdot d .
$$

**Step 5: integrate out the direction.**

Nothing depends on $\alpha$, so
$\int_0^{2\pi}d\alpha = 2\pi$ and

$$
f(d) = 2\pi\cdot\frac{d}{2\pi \sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)} = \frac{d}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)} .
$$

Also $f(d, \alpha) = f(d)\cdot\frac{1}{2\pi}$: the direction $\alpha$ is **uniform** and independent of
the length, which proves Section 3's "the direction of a noise step is noise".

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

> 1. We start from the **joint density** of the two error components,
>    $f(x, y) = \frac{1}{2\pi \sigma_{\text{step}}^2}e^{-(x^2 + y^2)/(2\sigma_{\text{step}}^2)}$, where $x$ and $y$ are the
>    components along the east and north directions.
> 2. The density depends on $x$ and $y$ only through $x^2 + y^2 = r^2$, the
>    squared length of the vector $(x, y)$. So it has the **same value everywhere
>    on a circle of radius $r$** around the origin.
> 3. Because $x$ and $y$ can be negative as well as positive, the vector can
>    point in **any direction** $\theta$ around that circle, from $0$ to $2\pi$. So it is
>    natural to describe it by its length $r \ge 0$ and its direction $\theta$
>    (polar coordinates) instead of by $x$ and $y$.
> 4. Changing variables, a small area becomes $dx\,dy = r\,dr\,d\theta$ (the
>    Jacobian is $r$): the thin ring at radius $r$ has circumference $2\pi r$, so
>    larger circles hold more area.
> 5. To get the distribution of the **length** alone, I **integrate over $\theta$**
>    (all directions on the circle). The density does not depend on $\theta$, so
>    this just multiplies by $2\pi$:
>    $$f(r) = \int_0^{2\pi}\frac{1}{2\pi \sigma_{\text{step}}^2}e^{-r^2/(2\sigma_{\text{step}}^2)}\,r\,d\theta = \frac{r}{\sigma_{\text{step}}^2}e^{-r^2/(2\sigma_{\text{step}}^2)} .$$
>    This is the Rayleigh density.
> 6. **Integrating over $r$** then answers questions about the length: from 0
>    to $d$ it gives the CDF $F(d) = P(D \le d) = 1 - e^{-d^2/(2\sigma_{\text{step}}^2)}$; from 0 to
>    $\infty$ it gives 1 (a check that $f$ is a proper density).
>
> **Notes from the check.**
> - The two integrals do different jobs: the integral over $\theta$ *produces*
>   the density of the length; the integral over $r$ turns that density into
>   probabilities (the CDF). The density $f(r)$ itself is not an integral over $r$.
> - The factor $r$ from step 4 is the key: without it the most likely length
>   would be 0. With it, tiny rings have tiny area, which is why the peak is at
>   $r = \sigma_{\text{step}}$ (Section 5.3, "Why the peak is not at 0").
> - Here the length is called $r$ (or $d$ in the rest of this section), not
>   $R$, because $R$ is Earth's radius and $\bar R$ the mean resultant length.

---

### 5.5 Mode, median, mean and spread, step by step

Apply the recipes of Section 5.2 to $f$ and $F$ of Section 5.4.

#### Mode (largest $f$)

Product rule on $f(d) = \frac{d}{\sigma_{\text{step}}^2}\cdot e^{-d^2/(2\sigma_{\text{step}}^2)}$:

$$
f'(d) = \frac{1}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)} + \frac{d}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\cdot\Big(-\frac{d}{\sigma_{\text{step}}^2}\Big) = \frac{1}{\sigma_{\text{step}}^2}e^{-d^2/(2\sigma_{\text{step}}^2)}\Big(1 - \frac{d^2}{\sigma_{\text{step}}^2}\Big).
$$

The exponential is never 0, so $f'(d) = 0 \Leftrightarrow d^2 = \sigma_{\text{step}}^2 \Leftrightarrow d = \sigma_{\text{step}}$. For $d < \sigma_{\text{step}}$ the bracket is
positive (rising), for $d > \sigma_{\text{step}}$ negative (falling): a maximum.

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

The boundary term is 0 at both ends ($t = 0$, and $t\,e^{-t^2/(2\sigma_{\text{step}}^2)} \to 0$ as $t \to \infty$). The
remaining integral is half of $\int_{-\infty}^{\infty}e^{-t^2/(2\sigma_{\text{step}}^2)}dt = \sigma_{\text{step}}\sqrt{2\pi}$ (the normal density
$\frac{1}{\sigma_{\text{step}}\sqrt{2\pi}}e^{-t^2/(2\sigma_{\text{step}}^2)}$ integrates to 1, and the integrand is symmetric).
> **Result:** mean $= \frac{\sigma_{\text{step}}\sqrt{2\pi}}{2} = \sigma_{\text{step}}\sqrt{\pi/2} = 1.2533\,\sigma_{\text{step}}$.

#### Spread

No integral is needed for $\mathbb E[D^2]$: $D^2 = X^2 + Y^2$, and since $X$ and $Y$
have mean 0, $\mathbb E[X^2] = \operatorname{Var}(X) = \sigma_{\text{step}}^2$ (likewise for $Y$). So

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

1. **Estimate $\sigma_{\text{step}}$ from the data.** The median step of a still bird is ≈ 3.5 m
   (PROJECT_LOG Day 4, raw data). Since median $= 1.1774\,\sigma_{\text{step}}$:
   $\sigma_{\text{step}} = 3.5 / 1.1774 = 2.97$ m.
2. **Predicted typical values** (table of Section 5.3 with $\sigma_{\text{step}} = 2.97$ m):
   - **mode 2.97 m ≈ 3 m**: the ~3 m peak of the real step-length histogram;
   - median 3.50 m (by construction), mean 3.72 m, standard deviation 1.95 m;
   - 95 % of still steps are below 7.27 m, 99 % below 9.01 m.
3. **The 15 m resting threshold** is $15/2.97 \approx 5$ times $\sigma_{\text{step}}$:
   $P(D > 15) = e^{-15^2/(2\cdot2.97^2)} = e^{-225/17.64} = e^{-12.75} \approx 2.9\times10^{-6}$, about 3 in a million
   still steps (with $\sigma_{\text{step}}$ rounded to 3 m: $e^{-12.5} = 3.7\times10^{-6}$). Noise alone
   practically never crosses 15 m, so a step ≥ 15 m means real movement.
4. **Per-axis GPS noise.** $\sigma_{\text{fix}} = \sigma_{\text{step}}/\sqrt2 = 2.97/1.414 = 2.10$ m. The tag's own accuracy
   estimates are larger (median 5.1 m over all fixes, PROJECT_LOG Day 3). They
   needn't match: the tag's figure is a quality indicator whose exact
   definition isn't documented here, and errors of fixes 5 min apart are
   partly correlated (GPS errors drift slowly), which makes their difference
   smaller than the independent model assumes: per-axis step SD
   $\sigma_{\text{fix}}\sqrt{2(1-\rho)}$ instead of $\sigma_{\text{fix}}\sqrt2$ for correlation $\rho$. So read 2.1 m as the
   *effective* noise of a 5-min step, not the accuracy of a single fix.
5. **Directions of short steps.** Step 5 of Section 5.4 showed that a pure noise
   step has a completely random direction. For a real step of length $L$ plus
   noise, the sideways part of the noise (SD $\sigma_{\text{step}}$) tilts the direction by about
   $\arctan(\text{sideways}/L) \approx \text{sideways}/L$ (first-order Taylor, Section 0), an error with SD
   about $\sigma_{\text{step}}/L$ radians: about **11°** for $L = 15$ m and **3.4°** for $L = 50$ m (both
   checked by simulation). That's why turning angles are only computed for
   steps that are long enough ([[Theory 01 - Signals and variables|note 1]] Section 2).

![[fig1a_rayleigh_noise.png|537]]

*Figure 1a-7. Simulated still bird, GPS error $\sigma_{\text{fix}} = 2.1$ m per axis (not real
data). Left: 2,000 step vectors (difference of two fix errors) scatter round
the origin, all well inside the 15 m circle. Right: 200,000 step lengths
match the Rayleigh density with $\sigma_{\text{step}} = 2.97$ m: mode 2.97 m, median 3.50 m, mean
3.72 m. The 15 m threshold is far in the tail ($P(D > 15) \approx 3\times10^{-6}$).*

---

### 5.7 Limits of the model

The model is an idealised baseline: it explains the peak, the typical size
and the tail of still steps, but real GPS noise differs in a few ways:

- **Heavier tails:** occasional jumps of tens of metres (e.g. from reflected
  signals) are more common than a normal model predicts; the cleaning step
  removes the worst ([[Theory 02 - Median filter and outliers|note 2]]).
- **Correlation in time** between consecutive fixes (point 4 of Section 5.6).
- **Unequal east and north errors** (they depend on the satellite geometry);
  the length is then no longer exactly Rayleigh (it follows a Hoyt
  distribution), though the shape is similar.
- **A "still" bird isn't perfectly still:** preening or shuffling adds real
  movement of centimetres to a metre or so.


---

### 5.8 Why the Rayleigh distribution matters in signal and image processing

The GPS case is one instance of a very general situation: a quantity with
**two independent zero-mean Gaussian parts** (east and north here; real and
imaginary parts, or $x$ and $y$ gradients elsewhere) of which we only look at
the **magnitude** $\sqrt{X^2 + Y^2}$. Whenever that happens, the magnitude of
pure noise is Rayleigh, and the same three uses appear as in this project:
explaining what noise alone looks like, estimating the noise level, and
setting a threshold above it.

#### Signal processing

- **Envelope of narrow-band noise.** A band-pass signal is written as
  $I(t)\cos\omega t - Q(t)\sin\omega t$, or as the complex baseband signal
  $I + jQ$. When only noise is present, $I$ and $Q$ are independent
  $\mathcal N(0, \sigma^2)$, so the envelope $\sqrt{I^2 + Q^2}$ (what an envelope detector
  or `abs()` of an analytic signal gives) is Rayleigh.
- **Radar and sonar detection.** A target is declared when the envelope
  exceeds a threshold $T$. With noise only, $P(\text{false alarm}) = P(D > T) = e^{-T^2/(2\sigma^2)}$,
  so for a chosen false-alarm rate $p$:
  $$T = \sigma\sqrt{-2\ln p}, \qquad\text{e.g. } p = 10^{-6} \Rightarrow T = 5.26\,\sigma .$$
  This is exactly how the 15 m threshold of this project works (≈ 5 × the
  noise scale, false-alarm rate ≈ 3 in a million, Section 5.6). Adaptive
  versions estimate $\sigma$ from neighbouring cells (constant false-alarm rate,
  CFAR, detectors).
- **Fading in wireless channels.** Without a direct line of sight, a radio
  signal arrives along many scattered paths; their sum is approximately a
  complex Gaussian (central limit theorem), so the received amplitude is
  Rayleigh ("Rayleigh fading"). Deep fades (amplitude near 0) are what
  diversity and error-correcting codes protect against. With a strong
  direct path the amplitude becomes **Rician** instead.
- **Spectra of noise.** For white Gaussian noise, each DFT coefficient
  $X[k]$ has independent Gaussian real and imaginary parts, so $\lvert X[k]\rvert$ is Rayleigh
  and the power $\lvert X[k]\rvert^2$ is exponential. This gives the null distribution of
  periodogram peaks: how high a peak noise alone produces ([[Theory 06 - Spectral analysis|note 6]]).

#### Image processing

- **MRI magnitude images.** The scanner measures a complex image with
  Gaussian noise in both the real and imaginary parts; the displayed image
  is the magnitude. In the background (no tissue) the pixel values are
  therefore Rayleigh, and the noise level can be read from them:
  $\sigma = \text{mean of background} / \sqrt{\pi/2}$ (Section 5.5). In tissue the values are
  Rician, and at low signal-to-noise the magnitude is biased upwards, which
  denoising and quantitative MRI have to correct.
- **Speckle in ultrasound and radar images (SAR).** Coherent imaging adds
  many random scatterers per pixel, so fully developed speckle has Rayleigh
  amplitude (exponential intensity). A known check follows from Section 5.5:
  the ratio mean / SD of a Rayleigh variable is
  $\sqrt{\pi/2}\,/\sqrt{2 - \pi/2} = 1.91$, so regions where this ratio is near 1.91 are pure
  speckle. Speckle filters (and multi-look averaging, which turns the
  exponential intensity into a gamma distribution) are built on this model.
- **Edge detection.** An edge detector computes the image gradient
  $(g_x, g_y)$ and its magnitude $\sqrt{g_x^2 + g_y^2}$. In a flat, noisy region $g_x$ and
  $g_y$ are approximately independent zero-mean Gaussians, so the gradient
  magnitude is Rayleigh; an edge threshold (e.g. Canny's) is set above it,
  as $T = \sigma_g\sqrt{-2\ln p}$, for a chosen rate $p$ of false edge pixels.

#### The common recipe

| Step | GPS (this project) | Radar / MRI / edges |
|---|---|---|
| Two Gaussian parts | east and north error of a step | I and Q, real and imaginary, $g_x$ and $g_y$ |
| Magnitude of noise only | still-bird step length, Rayleigh with $\sigma_{\text{step}} = 2.97$ m | envelope, background pixel, gradient magnitude |
| Estimate the scale | $\sigma_{\text{step}} = \text{median}/1.1774$ | $\sigma = \text{mean}/1.2533$ or $\text{median}/1.1774$ |
| Threshold | 15 m ≈ 5 $\sigma_{\text{step}}$ → $P \approx 3\times10^{-6}$ | $T = \sigma\sqrt{-2\ln p}$ for false-alarm rate $p$ |
| When it stops being Rayleigh | real movement adds a mean → Rician | a target, tissue or edge adds a mean → Rician |

The last row is worth remembering: once a **true signal** is added to the
noise (a real step, a radar target, tissue), the two parts no longer have
mean 0 and the magnitude follows the **Rice (Rician)** distribution, which
reduces to Rayleigh when the signal is 0.

## Topics

[[Circular statistics]] · [[GPS noise]] · [[Gradient]] · [[Histogram]] · [[Integration]] · [[Jacobian]] · [[Normal distribution (topic)]] · [[Periodogram and spectrum]] · [[Polar coordinates (topic)]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[Normal distribution (notebook)]]
- [[Normal distribution and the Gaussian integral derivation]]
- [[Normal distribution]]
