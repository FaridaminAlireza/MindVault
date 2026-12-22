---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/2-core]
---
# Zero phase for symmetric kernels

From [[Theory 03a - Proofs for note 3]] (section: 8. Zero phase for symmetric kernels)

**Claim.** If $h[m] = h[-m]$ for all $m$ (centred and symmetric), then $H(e^{j\omega})$ is
real: the filter adds no phase shift, so it doesn't move features in time.
**Proof.**
1. $H(e^{j\omega}) = \sum_m h[m]e^{-j\omega m}$. Split into $m = 0$, $m > 0$, $m < 0$:
   $= h[0] + \sum_{m\ge1}h[m]e^{-j\omega m} + \sum_{m\le-1}h[m]e^{-j\omega m}$.
2. In the last sum write $m = -m'$ with $m' \ge 1$, and use $h[-m'] = h[m']$:
   $\sum_{m'\ge1}h[m']e^{j\omega m'}$.
3. Rename $m'$ back to $m$ and combine the two sums:
   $H = h[0] + \sum_{m\ge1}h[m]\big(e^{-j\omega m} + e^{j\omega m}\big)$.
4. Euler ([[Theory 01a - Proofs for note 1|1a Section 0]]): $e^{-j\omega m} + e^{j\omega m} = 2\cos(\omega m)$. So
   $$H(e^{j\omega}) = h[0] + 2\sum_{m\ge1}h[m]\cos(\omega m),$$
   a sum of real numbers. ∎

**Check:** centred 3-point MA, $h[-1] = h[0] = h[1] = \frac13$:
$H = \frac13 + 2\cdot\frac13\cos\omega = \frac{1 + 2\cos\omega}{3}$. At $\omega = \pi/2$: $\frac13$; at $\omega = \pi$:
$-\frac13$ (real; the negative sign is a flip, not a time shift).
