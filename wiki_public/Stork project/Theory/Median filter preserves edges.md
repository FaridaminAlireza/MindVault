---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/2-core]
---
# Median filter preserves edges

From [[Theory 02a - Proofs for note 2]] (section: 5. Edges (steps) are preserved)

*Uses: P-c.*

**Claim.** Let $x[n] = a$ for $n < n_0$ and $x[n] = b$ for $n \ge n_0$ (a step,
e.g. a sudden change of position level). Then $\tilde x[n] = x[n]$ for all
interior $n$.

**Proof.**
1. Take $n < n_0$. The window $n-k..n+k$ contains $b$'s only at indices
   $n_0..n+k$: at most $(n+k) - n_0 + 1 \le k$ of them (since $n \le n_0 - 1$).
2. So at least $k+1$ values equal $a$. By P-c (both directions), the median
   is $\le a$ and $\ge a$, i.e. $= a = x[n]$.
3. Take $n \ge n_0$. Symmetrically at most $k$ values are $a$, at least $k+1$
   are $b$, so the median $= b$. ∎

(Compare the moving average, which turns the step into a ramp of length
$2k+1$: [[Theory 03 - Convolution and LTI systems|note 3]].)

## Topics

[[Convolution]] · [[Median filter (topic)]] · [[Moving average]]
