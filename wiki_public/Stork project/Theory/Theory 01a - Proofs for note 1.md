---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
tags: [stork-project/theory, hub]
---
# Theory 01a - Proofs for note 1

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md` · Main note: [[Theory 01 - Signals and variables]]

**1a · Proofs for note 1 (signals, distances, angles, GPS noise)**

Derivations for the formulas in `1_signals_and_variables.md`.

**What this note is for.** [[Theory 01 - Signals and variables|Note 1]] turns raw GPS fixes (latitude, longitude,
time) into the movement signals that the whole project uses: step length, bearing,
turning angle and an activity indicator. This note shows *why* each of those
formulas is right, step by step, and what goes wrong with simpler shortcuts.

**Road map.**

- **Section 0** reviews the maths used: vectors, spherical coordinates,
  trigonometry, atan2, Taylor series, probability and the geometric
  distribution (0.1–0.7).
- **Sections 1–2** derive the distance and the direction between two fixes.
- **Section 3** turns directions into turning angles.
- **Section 4** shows how to average angles.
- **Section 5** explains what a still bird's "steps" look like (GPS noise),
  and (5.8) why the same Rayleigh model matters in signal and image processing.
- **Section 6** measures the error of the flat-map shortcut.

Each section opens with a short **Purpose** box, then the **Claim**, the
**Proof** (in numbered steps) and worked **examples** with numbers.

## Sections

- [[Prerequisites for proofs 1a]]
- [[Haversine distance]]
- [[Bearing (initial compass direction)]]
- [[Turning angle - wrapping and sign]]
- [[Circular mean and mean resultant length]]
- [[A still bird's step is GPS noise - the ~3 m mode]]
- [[Equirectangular projection error (the Day 4 correction)]]

## Notation for Sections 1–2

> **Purpose.** Sections 1 and 2 both compare two GPS fixes. Writing their
> coordinates and 3D unit vectors once, here, keeps the formulas below short.

To keep the lines readable, in Sections 1 and 2:
$\varphi_1 = \varphi_{\text{lat},1}$, $\lambda_1 = \lambda_{\text{long},1}$ (point 1), $\varphi_2 = \varphi_{\text{lat},2}$, $\lambda_2 = \lambda_{\text{long},2}$ (point 2),
$\Delta\varphi = \varphi_2 - \varphi_1$, $\Delta\lambda = \lambda_2 - \lambda_1$, all in radians. $R$ = Earth's radius.

From Section 0, the two unit vectors are

$$
\mathbf u_1 = \begin{pmatrix}\cos\varphi_1\cos\lambda_1\\ \cos\varphi_1\sin\lambda_1\\ \sin\varphi_1\end{pmatrix},\qquad
\mathbf u_2 = \begin{pmatrix}\cos\varphi_2\cos\lambda_2\\ \cos\varphi_2\sin\lambda_2\\ \sin\varphi_2\end{pmatrix},\qquad
\mathbf p_1 = R\,\mathbf u_1,\ \ \mathbf p_2 = R\,\mathbf u_2 .
$$

## Exercises

1. Verify $\mathbf e$ and $\mathbf n$ in Section 2 are unit vectors perpendicular to $\mathbf u_1$.
2. Compute the mean of 350°, 10°, 30° both ways (Section 4).
3. Simulate Section 5.4: draw two noise positions with $\sigma = 2$ m many times and
   compare the step histogram with the Rayleigh density.

## Topics

[[Angles and bearings]] · [[Circular statistics]] · [[Distance on a sphere]] · [[GPS noise]]

## See also (other sources)

- [[Principal curvatures]]
