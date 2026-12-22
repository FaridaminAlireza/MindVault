---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
part_of: "[[Theory 01a - Proofs for note 1]]"
tags: [stork-project/theory, level/1-foundation]
---
# Haversine distance

From [[Theory 01a - Proofs for note 1]] (section: 1. Haversine distance)

> **Purpose.** Every step length in the project, $d[n]$, is a distance between two
> consecutive fixes. Latitude and longitude are angles on a sphere, so the
> distance isn't $\sqrt{\Delta x^2 + \Delta y^2}$ on the raw numbers. This section derives the
> **haversine formula** the pipeline uses and shows (with numbers) why it beats
> the simpler alternatives.

#### Claim

The great-circle distance (shortest path along the sphere) between
point 1 and point 2 is

$$
d = 2R\arcsin\sqrt{\sin^2\frac{\Delta\varphi}{2} + \cos\varphi_1\cos\varphi_2\sin^2\frac{\Delta\lambda}{2}} .
$$

![[fig1a_haversine.png|492]]

*Figure 1a-2. Left: the great circle through both points and Earth's centre O.
The distance along the surface is the arc $d = R\theta$; the straight chord is
$c = 2R\sin(\theta/2)$, so the haversine $h = \sin^2(\theta/2) = (c/2R)^2$ is the squared half-chord in
units of $R$, a small number that a computer stores accurately even when
$\theta \approx 0$. Right: absolute error for steps due north at 47.9° N, from 1 cm to
10 km: haversine stays below $10^{-9}$ m; the arccos formula (float64) is off by
up to ~$10^{-2}$–$10^{-4}$ m and returns 0 for steps below ~0.1 m.*

#### Proof

**Step 1: distance = radius × angle.**

Let $\theta$ (radians) be the angle at the
centre O between $\mathbf p_1$ and $\mathbf p_2$. The shortest path along the sphere is an arc
of a circle of radius $R$, so its length is $d = R\,\theta$ (definition of the
radian: arc length / radius).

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

The bracket is $\cos(\lambda_2 - \lambda_1) = \cos\Delta\lambda$ (difference formula,
$\cos(a - b) = \cos a\cos b + \sin a\sin b$, with $a = \lambda_2$, $b = \lambda_1$). So

$$
\cos\theta = \cos\varphi_1\cos\varphi_2\cos\Delta\lambda + \sin\varphi_1\sin\varphi_2 . \tag{A}
$$

This is the **spherical law of cosines**.

**Step 4: remove $\sin\varphi_1\sin\varphi_2$.**

The same difference formula with
$a = \varphi_2$, $b = \varphi_1$ gives $\cos\Delta\varphi = \cos\varphi_1\cos\varphi_2 + \sin\varphi_1\sin\varphi_2$, so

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

Apply $1 - \cos x = 2\sin^2(x/2)$ (Section 0) to each
$1 - \cos(\cdot)$ in (B):

- $1 - \cos\theta = 2\sin^2(\theta/2)$,
- $1 - \cos\Delta\varphi = 2\sin^2(\Delta\varphi/2)$,
- $1 - \cos\Delta\lambda = 2\sin^2(\Delta\lambda/2)$.

So

$$
2\sin^2\frac{\theta}{2} = 2\sin^2\frac{\Delta\varphi}{2} + \cos\varphi_1\cos\varphi_2\cdot 2\sin^2\frac{\Delta\lambda}{2}.
$$

Divide both sides by 2. The right-hand side is called $h$ (the **haversine**,
"half versed sine", $\operatorname{hav}(x) = \sin^2(x/2)$):

$$
\sin^2\frac{\theta}{2} = \underbrace{\sin^2\frac{\Delta\varphi}{2} + \cos\varphi_1\cos\varphi_2\sin^2\frac{\Delta\lambda}{2}}_{h} .
$$

**Step 6: solve for $\theta$, then $d$.**

Since $0 \le \theta \le \pi$, we have $0 \le \theta/2 \le \pi/2$,
where $\sin$ is non-negative and increasing, so taking the positive square root
and then arcsin is valid:

$$
\sin\frac\theta2 = \sqrt h \ \Rightarrow\ \frac\theta2 = \arcsin\sqrt h \ \Rightarrow\ \theta = 2\arcsin\sqrt h \ \Rightarrow\ d = R\theta = 2R\arcsin\sqrt h . \qquad\blacksquare
$$

---

### Why haversine? Three alternatives compared on this study's data

All numbers below were computed for points near Oberschwaben (47.9° N, 9.6° E),
$R = 6371$ km.

#### 1. Treating degrees as flat x, y is wrong

One degree of latitude is
always ≈ 111.2 km, but one degree of longitude is $111.2\cos\varphi$ km, which is
only **74.5 km at 47.9° N** (meridians converge towards the poles). Example
step: 0.0005° north and 0.0010° east.

- Haversine: **93.0 m**.
- "Degrees as a flat grid × 111.2 km": $\sqrt{0.0005^2 + 0.0010^2}\times111.2\text{ km} = $ **124.3 m**, 34 % too long,
  because it counts 0.001° of longitude as 111 m instead of 74.5 m.

#### 2. The arccos form (A) is exact on paper but fragile in a computer

For
small steps $\cos\theta$ is extremely close to 1: for a 5 m step,
$\cos\theta = 0.99999999999969$. A computer stores about 16 significant
digits (float64) or 7 (float32), so the tiny difference from 1, which holds
all the information, is partly or wholly rounded away. Distances due north
from 47.9° N:

| True step | Haversine | arccos, float64 | arccos, float32 |
|---|---|---|---|
| 5 m | 5.000 m | 5.000126 m | 0 m |
| 1 m | 1.000 m | 1.000205 m | 0 m |
| 0.1 m | 0.100 m | **0 m** | 0 m |

Haversine works with $\sin^2(\theta/2) \approx (\theta/2)^2$, a small number stored with full
relative precision, so it is accurate at every distance. This matters most
for the 1 Hz bursts and for a still bird, where consecutive fixes are
centimetres to metres apart.

#### 3. A local flat projection is fine for short steps, risky for long ones

Equirectangular: $x = R\cos\varphi_0\,\Delta\lambda$, $y = R\,\Delta\varphi$, $d \approx \sqrt{x^2 + y^2}$. For a
migration leg Oberschwaben (47.9° N, 9.6° E) → NE Spain (41.7° N, 1.5° E):
haversine **939.0 km**; equirectangular with $\varphi_0$ = mean latitude **940.1 km**
(0.1 % off); with $\varphi_0$ = start latitude **916.5 km** (2.4 % short). The error
depends on the choice of $\varphi_0$ and grows with the latitude change
(Section 6). Haversine needs no such choice.

#### Summary

Haversine is exact on a sphere, numerically stable from
centimetres to thousands of kilometres, and cheap. (Earth is slightly
flattened; ellipsoid formulas such as Vincenty's differ by up to ~0.5 %,
negligible here.)

## Topics

[[Distance on a sphere]] · [[Dot product]]
