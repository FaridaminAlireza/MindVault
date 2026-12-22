---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
part_of: "[[Theory 05a - Proofs for note 5]]"
tags: [stork-project/theory, level/1-foundation]
---
# Linear interpolation

From [[Theory 05a - Proofs for note 5]] (section: 1. Linear interpolation)

**Formula.** The straight line through $(t_a, \mathbf p_a)$ and $(t_b, \mathbf p_b)$:
$$\hat{\mathbf p}(\tau) = \mathbf p_a + \frac{\tau - t_a}{t_b - t_a}\,(\mathbf p_b - \mathbf p_a).$$
Checks: at $\tau = t_a$ the fraction is 0, so $\hat{\mathbf p} = \mathbf p_a$; at $\tau = t_b$ it is 1, so
$\hat{\mathbf p} = \mathbf p_a + \mathbf p_b - \mathbf p_a = \mathbf p_b$; in between it changes linearly with $\tau$. ∎
*Example:* fixes at 10:03 (x = 100 m) and 10:08 (x = 160 m); grid time 10:05:
$\hat x = 100 + \frac{2}{5}(160 - 100) = 124$ m.

**Error bound (where it is wrong).** Let $p(t)$ be one coordinate of the true
path, with $\lvert p''(t)\rvert \le K$ on $[t_a, t_b]$ (bounded acceleration) and gap $h = t_b - t_a$.
Then for every $\tau$ in the gap
$$\lvert p(\tau) - \hat p(\tau)\rvert \le \frac{K h^2}{8}.$$
*Proof.*
1. Fix a time $\tau$ strictly inside the gap. Define, for all $t$,
   $g(t) = p(t) - \hat p(t) - C\,(t - t_a)(t - t_b)$, with the constant $C$ chosen so that
   $g(\tau) = 0$, i.e. $C = \frac{p(\tau) - \hat p(\tau)}{(\tau - t_a)(\tau - t_b)}$.
2. $g$ has three zeros: $g(t_a) = 0$ (because $p(t_a) = \hat p(t_a)$ and the product is 0),
   $g(\tau) = 0$ (by the choice of $C$), $g(t_b) = 0$ (same as $t_a$).
3. Rolle on $[t_a, \tau]$ and on $[\tau, t_b]$: $g'$ has a zero in each, so two zeros.
   Rolle again between those two: $g''(\xi) = 0$ for some $\xi$ in the gap.
4. Compute $g''$: $\hat p$ is a straight line, so $\hat p'' = 0$; $(t - t_a)(t - t_b) = t^2 - (t_a + t_b)t + t_at_b$
   has second derivative 2. So $g''(t) = p''(t) - 2C$, and $g''(\xi) = 0$ gives
   $C = p''(\xi)/2$.
5. Put this $C$ back into Step 1's definition:
   $p(\tau) - \hat p(\tau) = C(\tau - t_a)(\tau - t_b) = \frac{p''(\xi)}{2}(\tau - t_a)(\tau - t_b)$.
6. Bound each factor: $\lvert p''(\xi)\rvert \le K$. The product $q(\tau) = (\tau - t_a)(t_b - \tau)$ is a
   downward parabola, zero at both ends; $q'(\tau) = t_a + t_b - 2\tau = 0$ at the
   midpoint $\tau = \frac{t_a + t_b}{2}$, where $q = \frac h2\cdot\frac h2 = \frac{h^2}{4}$. So
   $\lvert p(\tau) - \hat p(\tau)\rvert \le \frac K2\cdot\frac{h^2}{4} = \frac{Kh^2}{8}$. ∎

**Meaning:** the error grows with the **square** of the gap and with the path's
**acceleration** (curvature). Ingo's 20-min winter gaps have a bound
$(20/5)^2 = 16\times$ that of 5-min gaps; straight flight ($K \approx 0$) interpolates
almost perfectly, tortuous foraging does not.

**As a filter.** For 3× upsampling, insert two zeros between samples,
$[x_0, 0, 0, x_1, 0, 0, \dots]$, and convolve with the triangle $(\frac13, \frac23, 1, \frac23, \frac13)$
(centred on the middle 1). At the position one step after $x_0$ the kernel
overlaps $x_0$ with weight $\frac23$ and $x_1$ with weight $\frac13$:
output $\frac23x_0 + \frac13x_1$, exactly the linear interpolation one third of the way.
At $x_0$'s own position the weight is 1 and the zeros contribute nothing: $x_0$
is kept. So linear interpolation = a **first-order hold**, a mild low-pass
filter (the triangle is MA ∗ MA, [[Theory 03a - Proofs for note 3|3a Section 2]], so its frequency response is a
squared Dirichlet kernel, [[Theory 04a - Proofs for note 4|4a Section 1]]).

## Topics

[[Frequency-domain filtering]] · [[Interpolation]]
