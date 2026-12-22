---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/2-core]
---
# Convolution distributivity and identity

From [[Theory 03a - Proofs for note 3]] (section: 3. Distributivity and identity)

**Distributivity: $s*(h_1+h_2) = s*h_1 + s*h_2$.**
1. $(s*(h_1+h_2))[n] = \sum_k s[k]\,(h_1[n-k] + h_2[n-k])$.
2. Multiply out each term: $= \sum_k\big(s[k]h_1[n-k] + s[k]h_2[n-k]\big)$.
3. Split the sum into two sums: $= \sum_k s[k]h_1[n-k] + \sum_k s[k]h_2[n-k] = (s*h_1)[n] + (s*h_2)[n]$. ∎

**Identity: $s*\delta = s$.**
1. $(s*\delta)[n] = \sum_k s[k]\,\delta[n-k]$.
2. $\delta[n-k] = 1$ only when $n - k = 0$, i.e. $k = n$; every other term is 0.
3. So the sum has one surviving term: $s[n]\cdot1 = s[n]$. ∎

## Topics

[[Convolution]]
