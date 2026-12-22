---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/4a_proofs_smoothing.md
part_of: "[[Theory 04a - Proofs for note 4]]"
tags: [stork-project/theory, level/2-core]
---
# Moving-average bias on a parabola

From [[Theory 04a - Proofs for note 4]] (section: 2. Moving-average bias on a parabola)

**Claim.** A 5-point MA applied to $x[n] = a n^2$ gives $a n^2 + 2a$: it adds a
constant bias $2a$ to a parabola.
**Proof.**
1. Output: $y[n] = \frac15\sum_{m=-2}^{2}x[n+m] = \frac15\sum_{m=-2}^{2}a(n+m)^2$.
2. Expand the square: $(n+m)^2 = n^2 + 2nm + m^2$.
3. Split the sum into three sums (constants out):
   $$y[n] = \frac{a}{5}\Big(n^2\sum_m 1 + 2n\sum_m m + \sum_m m^2\Big).$$
4. Use the sums from Section 0: $\sum 1 = 5$, $\sum m = 0$, $\sum m^2 = 10$:
   $$y[n] = \frac{a}{5}\big(5n^2 + 0 + 10\big) = a n^2 + 2a. \qquad\blacksquare$$

**Check:** at $n = 0$ with $a = 0.5$: data $x = [2, 0.5, 0, 0.5, 2]$ for
$m = -2..2$. MA $= \frac{2 + 0.5 + 0 + 0.5 + 2}{5} = 1$, true value 0: bias **+1** $= 2a$, as
measured on Day 4 ✓.
**General $k$:** $\sum_{m=-k}^{k}m^2 = 2\cdot\frac{k(k+1)(2k+1)}{6} = \frac{k(k+1)(2k+1)}{3}$, so the bias is
$\frac{a}{2k+1}\cdot\frac{k(k+1)(2k+1)}{3} = a\,\frac{k(k+1)}{3}$ (grows with the window).
