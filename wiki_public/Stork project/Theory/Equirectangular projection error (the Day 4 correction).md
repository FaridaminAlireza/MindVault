---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
part_of: "[[Theory 01a - Proofs for note 1]]"
tags: [stork-project/theory, level/2-core]
---
# Equirectangular projection error (the Day 4 correction)

From [[Theory 01a - Proofs for note 1]] (section: 6. Equirectangular projection error (the Day 4 correction))

> **Purpose.** A tempting shortcut is to convert latitude/longitude to flat x, y
> metres with one fixed scale factor (the equirectangular projection). On Day 4
> this projection was first claimed to be accurate to ~0.1 % over a 400 km day,
> which turned out to be wrong (PROJECT_LOG Day 4). This section measures how
> large the error really is and how it grows with latitude distance: that is
> why the pipeline uses the projection only for smoothing, and the features
> use the exact spherical formulas of Sections 1–2.

#### Set-up

A local flat map around a reference latitude $\varphi_0$ uses
$x = R\cos\varphi_0\,\Delta\lambda$ for east–west distance. The true east–west distance
along the parallel at latitude $\varphi$ is $R\cos\varphi\,\Delta\lambda$.

![[fig1a_equirect_error.png|551]]

*Figure 1a-8. Left: the true east–west length of 1° of longitude,
$\frac{\pi}{180}R\cos\varphi$, shrinks towards the poles; a flat map fixed at $\varphi_0 = 45°$ uses
one value everywhere. Right: relative error of that flat map at latitude
$\varphi_0 + \delta$: exact (blue) and the first-order approximation $\tan\varphi_0\cdot\delta$ (dashed);
at $\delta = 2°$, 3.7 % exact vs 3.5 % approximate.*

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

**Step 4: geometric series** (Section 0.7): for small $\varepsilon$, $\frac{1}{1 - \varepsilon} = 1 + \varepsilon + \varepsilon^2 + \dots \approx 1 + \varepsilon$.
With $\varepsilon = \tan\varphi_0\,\delta$:

$$
\text{ratio} \approx 1 + \tan\varphi_0\,\delta
\qquad\Rightarrow\qquad
\text{relative error} = \text{ratio} - 1 \approx \tan\varphi_0\,\delta . \qquad\blacksquare
$$

**Example.**

$\varphi_0 = 45°$, $\delta = 2° = 0.0349$ rad: $\tan45° = 1$, so the first-order
error is $1 \times 0.0349 = 3.5$ %. The exact ratio $\cos45°/\cos47° - 1 = 3.7$ % (the
dropped second-order terms make up the difference). A positive error means
the flat map **overstates** east–west distances north of $\varphi_0$. That's why the
features use the exact spherical formulas (Sections 1–2).

## Topics

[[Distance on a sphere]]
