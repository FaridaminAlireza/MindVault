---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/2-core]
---
# Why a median is robust - it minimises absolute deviation

From [[Theory 02a - Proofs for note 2]] (section: 1. Why a median is robust: it minimises absolute deviation)

*Uses: P-a, P-b.*

**Claim.** For values $x_1..x_m$ ($m$ odd), the function
$f(c) = \sum_i \lvert x_i - c\rvert$ is minimised at $c = \operatorname{median}$.
(The mean minimises $\sum_i (x_i - c)^2$ instead.)

**Proof.**
1. $f$ is continuous and piecewise linear; between data points its slope is
   $f'(c) = \#\{x_i < c\} - \#\{x_i > c\}$ (each term $\lvert x_i - c\rvert$
   has slope $+1$ if $x_i < c$, $-1$ if $x_i > c$).
2. For $c < x_{(k+1)}$: at most $k$ values are below $c$ and at least $k+1$
   above, so $f'(c) \le k - (k+1) < 0$: $f$ decreases.
3. For $c > x_{(k+1)}$: at least $k+1$ below, at most $k$ above, so $f'(c) > 0$:
   $f$ increases.
4. Hence the minimum is at $c = x_{(k+1)}$, the median. ∎

**Why this means robustness.** In $\sum (x_i - c)^2$ one huge $x_i$ dominates,
pulling the mean towards it. In $\sum \lvert x_i - c\rvert$ each point only
"votes" with slope ±1 regardless of how far away it is, so a single extreme
value can't move the minimiser past the middle of the data.

**Mean comparison.** Changing one value by $\Delta$ moves the mean of $m$ values
by exactly $\Delta / m$, without limit as $\Delta \to \infty$. The median moves at
most to a neighbouring order statistic (Lemma 2), however large $\Delta$ is.
