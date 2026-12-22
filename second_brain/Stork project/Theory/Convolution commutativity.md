---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/2-core]
---
# Convolution commutativity

From [[Theory 03a - Proofs for note 3]] (section: 1. Commutativity: $s * h = h * s$)

**Proof.**
1. Start from the definition: $(s*h)[n] = \sum_k s[k]\,h[n-k]$.
2. Re-index with $m = n - k$, so $k = n - m$. As $k$ runs over all integers, so
   does $m$:
   $$(s*h)[n] = \sum_m s[n-m]\,h[m].$$
3. Swap the order of the two factors in each term (multiplication of numbers
   commutes): $= \sum_m h[m]\,s[n-m]$.
4. This is the definition of $(h*s)[n]$, with $m$ as the summation index. ∎

**Check** with the running example at $n = 1$:
$(s*h)[1] = s[0]h[1] + s[1]h[0] = 2\cdot0.5 + 3\cdot1 = 4$;
$(h*s)[1] = h[0]s[1] + h[1]s[0] = 1\cdot3 + 0.5\cdot2 = 4$ ✓.
**Meaning:** "signal through filter" = "filter through signal"; which one you
call the kernel is a choice.

## Topics

[[Convolution]]
