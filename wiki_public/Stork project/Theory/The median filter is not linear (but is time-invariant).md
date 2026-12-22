---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/2-core]
---
# The median filter is not linear (but is time-invariant)

From [[Theory 02a - Proofs for note 2]] (section: 6. The median filter is not linear (but is time-invariant))

*Uses: P-d.*

**Not linear.** One counterexample ($k = 1$, window 3, centre value):
- $s_1 = (0, 0, 1)$ → median 0.
- $s_2 = (0, 1, 0)$ → median 0.
- $s_1 + s_2 = (0, 1, 1)$ → median 1.

$\operatorname{med}(s_1 + s_2) = 1 \ne 0 = \operatorname{med}(s_1) + \operatorname{med}(s_2)$. ∎

**Time-invariant.** The rule "median of the window centred at $n$" uses only
relative positions $n-k..n+k$. Shifting the input by $n_0$ shifts every window
by $n_0$, so the output shifts by $n_0$. ∎

**Consequence ([[Theory 03 - Convolution and LTI systems|note 3]]).** Time-invariant but nonlinear ⇒ **no impulse
response, no frequency response, no convolution form**. Its effect must be
analysed directly (as in Sections 2–5), not with Fourier tools. Its "impulse
response" is zero (Lemma 2: a single impulse is removed), yet it doesn't map
every signal to zero (Section 4).

## Topics

[[Convolution]] · [[Frequency-domain filtering]] · [[Median filter (topic)]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
