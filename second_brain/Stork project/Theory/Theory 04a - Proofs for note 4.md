---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/4a_proofs_smoothing.md
tags: [stork-project/theory, hub]
---
# Theory 04a - Proofs for note 4

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/4a_proofs_smoothing.md` · Main note: [[Theory 04 - Smoothing filters]]

**4a · Proofs for note 4 (moving average and Savitzky–Golay)**

Uses 3a (DC gain Section 5, noise variance Section 6, zero phase Section 8).
Every proof writes out each step, followed by a numeric check.

## Sections

- [[Prerequisites for proofs 4a]]
- [[Moving-average frequency response (Dirichlet kernel)]]
- [[Moving-average bias on a parabola]]
- [[Savitzky–Golay coefficients for k = 2, p = 2]]
- [[Savitzky–Golay is exact for polynomials of degree ≤ p]]
- [[Noise reduction of smoothing filters (proof)]]

## Exercises

1. Compute $H(e^{j\omega})$ for the SG kernel using [[Theory 03a - Proofs for note 3|3a Section 8]],
   $H = \frac{17}{35} + 2\big(\frac{12}{35}\cos\omega - \frac{3}{35}\cos2\omega\big)$, and plot it against the MA's.
2. Derive SG coefficients for $k = 3$, $p = 2$ (7 points): $\sum m^2 = 28$,
   $\sum m^4 = 196$.

## Topics

[[Frequency-domain filtering]] · [[Moving average]] · [[Variance and standard deviation (topic)]]
