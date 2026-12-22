---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/12a_proofs_social_interaction.md
part_of: "[[Theory 12a - Proofs for note 12]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 12a

From [[Theory 12a - Proofs for note 12]] (section: 0. Prerequisites (review))

- **The measures ([[Theory 12 - Social interaction and proximity|note 12]] Section 3)**, for birds a and b with simultaneous
  positions $\mathbf p_a(t)$, $\mathbf p_b(t)$ and distance $D_{ab}(t) = \lVert\mathbf p_a(t) - \mathbf p_b(t)\rVert$:
  - Proximity: $\text{Prox}_{ab}(\delta) = \frac1n\sum_t\mathbb 1\big(D_{ab}(t) < \delta\big)$ ($\mathbb 1(\cdot)$ = 1 if true, else 0).
  - Coefficient of sociality: $C_s = \frac{D_E - D_O}{D_E + D_O}$, with $D_O$ = mean observed
    distance, $D_E$ = mean distance over all pairs of times $(t, t')$.
  - Dynamic interaction: $\text{DI}_\theta(t) = \cos(\beta_a(t) - \beta_b(t))$, $\text{DI}_d(t) = 1 - \frac{\lvert d_a(t) - d_b(t)\rvert}{d_a(t) + d_b(t)}$,
    $\text{DI} = \frac1n\sum_t\text{DI}_\theta(t)\,\text{DI}_d(t)$ ($\beta$ = bearings, $d$ = step lengths).
  - Synchrony: $S_{ab} = \frac{P(z_a = T,\ z_b = T)}{P(z_a = T)\,P(z_b = T)}$ (T = travelling).
- **Cauchy–Schwarz:** $\lvert\mathbf a\cdot\mathbf b\rvert \le \lVert\mathbf a\rVert\,\lVert\mathbf b\rVert$, with equality iff $\mathbf a$ and $\mathbf b$ are parallel. For
  unit vectors: $\mathbf a\cdot\mathbf b = \cos(\text{angle}) \le 1$, equal to 1 iff they point the same way.
- **Independence:** $P(A\cap B) = P(A)\,P(B)$; and $\mathbb E[XY] = \mathbb E[X]\,\mathbb E[Y]$ for independent $X, Y$.
- **Rayleigh distribution** ([[Theory 01a - Proofs for note 1|1a Section 5.3]]): $P(d > a) = e^{-a^2/(2s^2)}$.
