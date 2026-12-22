---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/2-core]
---
# Convolution associativity

From [[Theory 03a - Proofs for note 3]] (section: 2. Associativity: $(s*h_1)*h_2 = s*(h_1*h_2)$)

**Proof.**
1. Let $g = s*h_1$, so $g[m] = \sum_k s[k]\,h_1[m-k]$.
2. Then $((s*h_1)*h_2)[n] = (g*h_2)[n] = \sum_m g[m]\,h_2[n-m]$.
3. Substitute $g[m]$:
   $$= \sum_m\Big(\sum_k s[k]\,h_1[m-k]\Big)h_2[n-m] = \sum_m\sum_k s[k]\,h_1[m-k]\,h_2[n-m].$$
4. Swap the two sums: $= \sum_k\sum_m s[k]\,h_1[m-k]\,h_2[n-m]$.
5. $s[k]$ doesn't depend on $m$, so take it out of the inner sum:
   $= \sum_k s[k]\Big(\sum_m h_1[m-k]\,h_2[n-m]\Big)$.
6. In the inner sum, re-index with $l = m - k$ (so $m = l + k$, and $n - m = (n-k) - l$):
   $$\sum_m h_1[m-k]\,h_2[n-m] = \sum_l h_1[l]\,h_2[(n-k) - l] = (h_1*h_2)[n-k].$$
7. So $((s*h_1)*h_2)[n] = \sum_k s[k]\,(h_1*h_2)[n-k] = (s*(h_1*h_2))[n]$. ∎

**Check:** $h_1 = [0.5, 0.5]$ (2-point average), $h_2 = [1, -1]$ (difference).
$h_1*h_2 = [0.5, 0, -0.5]$. Both $(s*h_1)*h_2$ and $s*(h_1*h_2)$ give
$[1, 1.5, -0.5, -1.5, -0.5]$ ✓.
**Meaning:** two filters in series = one filter with kernel $h_1*h_2$. E.g.
two 3-point moving averages: $[\frac13,\frac13,\frac13]*[\frac13,\frac13,\frac13] = \frac19[1, 2, 3, 2, 1]$, a 5-point
triangular filter.

## Topics

[[Convolution]] · [[Moving average]]
