---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/3-advanced]
---
# The convolution theorem

From [[Theory 03a - Proofs for note 3]] (section: 7. The convolution theorem)

**Claim.** If $y = s*h$, then $Y(e^{j\omega}) = S(e^{j\omega})\,H(e^{j\omega})$.

**Proof.**
1. Definition of the DTFT of $y$, then substitute the convolution:
   $$Y(e^{j\omega}) = \sum_n y[n]e^{-j\omega n} = \sum_n\Big(\sum_k s[k]h[n-k]\Big)e^{-j\omega n}.$$
2. Split the exponential, since $n = k + (n - k)$:
   $e^{-j\omega n} = e^{-j\omega k}\,e^{-j\omega(n-k)}$. So
   $$Y = \sum_n\sum_k s[k]e^{-j\omega k}\;h[n-k]e^{-j\omega(n-k)}.$$
3. Swap the sums: $Y = \sum_k\sum_n s[k]e^{-j\omega k}\;h[n-k]e^{-j\omega(n-k)}$.
4. Take $s[k]e^{-j\omega k}$ out of the inner sum (it doesn't depend on $n$):
   $Y = \sum_k s[k]e^{-j\omega k}\Big(\sum_n h[n-k]e^{-j\omega(n-k)}\Big)$.
5. In the inner sum, re-index with $m = n - k$: $\sum_m h[m]e^{-j\omega m} = H(e^{j\omega})$, the
   same for every $k$.
6. So $Y = H(e^{j\omega})\sum_k s[k]e^{-j\omega k} = H(e^{j\omega})\,S(e^{j\omega})$. ∎

**Check** at $\omega = 0.7$ with the running example: computing $Y$ directly
from $y = [2, 4, 2.5, 0.5]$ and computing $S\cdot H$ from $s$ and $h$ both give
$5.2319 - 5.4721j$ ✓.

**Eigenfunction view** ([[Theory 03 - Convolution and LTI systems|note 3]] Section 5) is the special case $s[n] = e^{j\omega_0n}$:
1. $y[n] = \sum_m h[m]\,e^{j\omega_0(n-m)}$.
2. Split the exponential: $= \sum_m h[m]\,e^{j\omega_0n}e^{-j\omega_0m}$.
3. $e^{j\omega_0n}$ doesn't depend on $m$: $= e^{j\omega_0n}\sum_m h[m]e^{-j\omega_0m} = H(e^{j\omega_0})\,e^{j\omega_0n}$.

So a complex sinusoid comes out as the **same** sinusoid times the complex
number $H(e^{j\omega_0})$: scaled by $\lvert H\rvert$ and phase-shifted by $\arg H$.

**Dual (used for leakage, [[Theory 06 - Spectral analysis|note 6]]).** Multiplication in time is (periodic)
convolution in frequency:
$x[n]w[n] \;\leftrightarrow\; \frac{1}{2\pi}\int_{-\pi}^{\pi}X(e^{j\theta})\,W(e^{j(\omega-\theta)})\,d\theta$.
*Proof.*
1. DTFT of the product: $\sum_n x[n]w[n]e^{-j\omega n}$.
2. Replace $x[n]$ by its inverse DTFT: $x[n] = \frac{1}{2\pi}\int X(e^{j\theta})e^{j\theta n}d\theta$:
   $$\sum_n\Big(\frac{1}{2\pi}\int X(e^{j\theta})e^{j\theta n}d\theta\Big)w[n]e^{-j\omega n}.$$
3. Swap sum and integral: $\frac{1}{2\pi}\int X(e^{j\theta})\Big(\sum_n w[n]e^{j\theta n}e^{-j\omega n}\Big)d\theta$.
4. Combine exponents: $e^{j\theta n}e^{-j\omega n} = e^{-j(\omega-\theta)n}$, so the inner sum is
   $\sum_n w[n]e^{-j(\omega-\theta)n} = W(e^{j(\omega-\theta)})$. ∎

## Topics

[[Convolution]]
