---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
tags: [stork-project/theory, hub]
---
# Theory 03a - Proofs for note 3

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/3a_proofs_convolution.md` · Main note: [[Theory 03 - Convolution and LTI systems]]

**3a · Proofs for note 3 (convolution properties and the convolution theorem)**

[[Theory 03 - Convolution and LTI systems|Note 3]] Section 3 already derives $y = s * h$ for LTI systems step by step. This note
proves the **properties** and the **convolution theorem** that [[Theory 03 - Convolution and LTI systems|note 3]] states.
Every proof writes out each step, followed by a small numeric check.

## Sections

- [[Prerequisites for proofs 3a]]
- [[Convolution commutativity]]
- [[Convolution associativity]]
- [[Convolution distributivity and identity]]
- [[Convolution output length]]
- [[DC gain of a filter]]
- [[Noise variance through an FIR filter]]
- [[The convolution theorem]]
- [[Zero phase for symmetric kernels]]
- [[Cross-correlation is a convolution (used in note 12)]]

## Exercises

1. Show two 3-point moving averages in series equal the kernel
   $\frac19(1,2,3,2,1)$ (Section 2): write out the 5 output samples of the
   convolution by hand.
2. Verify Section 6 numerically: filter white noise with the SG kernel and compare
   the output variance with $0.486\,\sigma^2$.

## Topics

[[Convolution]] · [[Variance and standard deviation (topic)]]
