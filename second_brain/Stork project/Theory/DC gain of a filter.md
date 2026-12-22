---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/2-core]
---
# DC gain of a filter

From [[Theory 03a - Proofs for note 3]] (section: 5. DC gain = $\sum_m h[m]$)

**Proof.**
1. Constant input $s[n] = 1$ for all $n$ ("DC", zero frequency).
2. Use the commuted form (Section 1): $y[n] = \sum_m h[m]\,s[n-m] = \sum_m h[m]\cdot1 = \sum_m h[m]$.
3. So a constant $c$ comes out as $c\sum_m h[m]$. A smoother must have $\sum_m h[m] = 1$
   so constants pass unchanged. ∎

**Check:** 5-point MA: $5 \times \frac15 = 1$; Savitzky–Golay:
$\frac{-3 + 12 + 17 + 12 - 3}{35} = \frac{35}{35} = 1$ ✓.

## Topics

[[Convolution]]
