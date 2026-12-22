---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
part_of: "[[Theory 05a - Proofs for note 5]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 5a

From [[Theory 05a - Proofs for note 5]] (section: 0. Prerequisites (review))

- **Taylor with remainder** ([[Theory 01a - Proofs for note 1|1a Section 0]], full statement).
- **Rolle's theorem:** if a differentiable function $g$ has $g(a) = g(b)$, then
  $g'(\xi) = 0$ for some $\xi$ between $a$ and $b$. (A smooth curve that comes back to
  the same height has a flat point in between.)
- **Geometric series** ([[Theory 04a - Proofs for note 4|4a Section 0]]): $\sum_{i=0}^{M-1}r^i = \frac{1 - r^M}{1 - r}$ for $r \ne 1$, and
  its derivative form $\sum_{i=1}^{M-1}i\,r^{i-1} = \frac{d}{dr}\frac{1 - r^M}{1 - r}$.
- **Roots of unity:** $w = e^{j2\pi n/M}$ satisfies $w^M = e^{j2\pi n} = 1$. So
  $$\frac1M\sum_{r=0}^{M-1}e^{j2\pi rn/M} = \frac1M\sum_{r=0}^{M-1}w^r = \begin{cases}\frac1M\cdot M = 1 & \text{if } M \text{ divides } n \ (w = 1),\\[2pt] \frac1M\cdot\frac{1 - w^M}{1 - w} = \frac1M\cdot\frac{1 - 1}{1 - w} = 0 & \text{otherwise.}\end{cases}$$
  *Example:* $M = 3$, $n = 1$: $\frac13(1 + e^{j2\pi/3} + e^{j4\pi/3}) = \frac13\big(1 + (-\frac12 + j\frac{\sqrt3}{2}) + (-\frac12 - j\frac{\sqrt3}{2})\big) = 0$.
- **Uniform distribution:** if $U \sim \text{Uniform}[0, \Delta)$, $P(U < D) = D/\Delta$ for $0 \le D \le \Delta$.
- **Expectation** ([[Theory 01a - Proofs for note 1|1a Section 0]]): $\mathbb E[\sum X_i] = \sum\mathbb E[X_i]$, always. For independent
  $X, Y$: $\mathbb E[XY] = \mathbb E[X]\,\mathbb E[Y]$.
- **Turning-angle average:** for a turn distribution symmetric about 0,
  $\mathbb E[\sin\phi_{\text{turn}}] = 0$ (the contributions of $+\phi$ and $-\phi$ cancel), so
  $\mathbb E[e^{j\phi_{\text{turn}}}] = \mathbb E[\cos\phi_{\text{turn}}] + j\,\mathbb E[\sin\phi_{\text{turn}}] = \mathbb E[\cos\phi_{\text{turn}}] =: c$.
  For von Mises, $c = I_1(\kappa)/I_0(\kappa)$ (proved in [[Theory 07a - Proofs for note 7|7a Section 3]]).
