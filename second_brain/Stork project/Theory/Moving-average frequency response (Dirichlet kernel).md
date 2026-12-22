---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/4a_proofs_smoothing.md
part_of: "[[Theory 04a - Proofs for note 4]]"
tags: [stork-project/theory, level/3-advanced]
---
# Moving-average frequency response (Dirichlet kernel)

From [[Theory 04a - Proofs for note 4]] (section: 1. Moving-average frequency response (Dirichlet kernel))

![[ma_vs_sg_response.png|560]]
*Figure: Frequency responses of the 5-point moving average (zero at ω = 2π/5, a 25-min period, with side lobes) and the 5-point Savitzky–Golay filter h = (−3, 12, 17, 12, −3)/35, which passes a wider band.*

**Claim.**
$$H(e^{j\omega}) = \frac{1}{2k+1}\sum_{m=-k}^{k}e^{-j\omega m} = \frac{1}{2k+1}\,\frac{\sin\big((2k+1)\omega/2\big)}{\sin(\omega/2)}.$$
**Proof.** Write $M = 2k+1$ (number of points).
1. Shift the index so it starts at 0: put $r = m + k$, so $m = r - k$ and $r$ runs
   $0, \dots, 2k$:
   $$\sum_{m=-k}^{k}e^{-j\omega m} = \sum_{r=0}^{2k}e^{-j\omega(r-k)} = e^{j\omega k}\sum_{r=0}^{M-1}\big(e^{-j\omega}\big)^r.$$
2. Geometric series with ratio $e^{-j\omega}$ ($\ne 1$ for $\omega \ne 0$):
   $$= e^{j\omega k}\,\frac{1 - e^{-j\omega M}}{1 - e^{-j\omega}}.$$
3. Numerator: take out $e^{-j\omega M/2}$:
   $1 - e^{-j\omega M} = e^{-j\omega M/2}\big(e^{j\omega M/2} - e^{-j\omega M/2}\big) = e^{-j\omega M/2}\cdot 2j\sin(\omega M/2)$.
4. Denominator: take out $e^{-j\omega/2}$:
   $1 - e^{-j\omega} = e^{-j\omega/2}\big(e^{j\omega/2} - e^{-j\omega/2}\big) = e^{-j\omega/2}\cdot 2j\sin(\omega/2)$.
5. Put Steps 3 and 4 into Step 2; the $2j$ cancels:
   $$e^{j\omega k}\cdot\frac{e^{-j\omega M/2}}{e^{-j\omega/2}}\cdot\frac{\sin(\omega M/2)}{\sin(\omega/2)}.$$
6. Collect the exponents: $j\omega k - j\omega M/2 + j\omega/2 = j\omega\big(k - \frac{2k+1}{2} + \frac12\big) = j\omega\cdot0 = 0$.
   So all exponentials cancel ($e^0 = 1$) and
   $\sum_m e^{-j\omega m} = \frac{\sin(M\omega/2)}{\sin(\omega/2)}$. Multiply by $\frac{1}{M}$. ∎

The result is real, as [[Theory 03a - Proofs for note 3|3a Section 8]] predicts for a symmetric kernel.

**Checks.**
- $\omega \to 0$: $\sin(M\omega/2)/\sin(\omega/2) \to (M\omega/2)/(\omega/2) = M$ (small-angle $\sin x \approx x$,
  [[Theory 01a - Proofs for note 1|1a Section 0]]), so $H \to 1$: DC gain 1 ✓.
- **First zero:** the numerator is 0 when $M\omega/2 = \pi$, i.e. $\omega = \frac{2\pi}{M}$: a sinusoid
  with a period of exactly $M$ samples. For $k = 2$ ($M = 5$) and 5-min samples:
  a **25-min** cycle is removed completely (a full period sums to 0).
- **Side lobes:** between zeros $\lvert H\rvert$ rises again (and $H$ is negative there:
  a sign flip), so the MA is not a clean low-pass filter.

## Topics

[[Frequency-domain filtering]]
