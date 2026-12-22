---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 3a

From [[Theory 03a - Proofs for note 3]] (section: 0. Prerequisites (review))

- **Convolution** ([[Theory 03 - Convolution and LTI systems|note 3]] Section 3): for sequences $s[n]$ and $h[n]$,
  $$(s*h)[n] = \sum_{k=-\infty}^{\infty} s[k]\,h[n-k].$$
  For each output index $n$: flip $h$, shift it by $n$, multiply with $s$
  sample by sample, add up. Sequences are 0 outside the samples listed.
- **Running example** ([[Theory 03 - Convolution and LTI systems|note 3]]): $s = [2, 3, 1]$ at $n = 0, 1, 2$; $h = [1, 0.5]$ at
  $n = 0, 1$; $y = s*h = [2, 4, 2.5, 0.5]$.
- **Re-indexing a sum:** if $k$ runs over all integers, so does $m = n - k$ (for
  fixed $n$), so $\sum_k g(k) = \sum_m g(n - m)$. Nothing is added or lost, the
  terms are just listed in another order.
- **Swapping sums:** $\sum_a\sum_b c_{ab} = \sum_b\sum_a c_{ab}$ (finite sums, or sums
  that converge absolutely).
- **Unit impulse:** $\delta[n] = 1$ if $n = 0$, else 0.
- **DTFT** of a sequence: $X(e^{j\omega}) = \sum_n x[n]e^{-j\omega n}$, and its inverse
  $x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi}X(e^{j\omega})e^{j\omega n}d\omega$. Exponents add:
  $e^{-j\omega(a+b)} = e^{-j\omega a}e^{-j\omega b}$ ([[Theory 01a - Proofs for note 1|1a Section 0]], Euler).
- **Expectation and independence** ([[Theory 01a - Proofs for note 1|1a Section 0]]): $\mathbb E$ is linear; for independent
  zero-mean variables $\mathbb E[X_iX_j] = 0$ when $i \ne j$, and $\mathbb E[X_i^2] = \operatorname{Var}(X_i)$.
- [[Theory 03 - Convolution and LTI systems|Note 3]] Section 1a (notation), Section 3 (derivation).

## Topics

[[Convolution]]
