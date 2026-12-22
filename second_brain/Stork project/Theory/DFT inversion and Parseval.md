---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
part_of: "[[Theory 06a - Proofs for note 6]]"
tags: [stork-project/theory, level/3-advanced]
---
# DFT inversion and Parseval

From [[Theory 06a - Proofs for note 6]] (section: 1. DFT inversion and Parseval)

**Inversion.** $y[n] = \frac1N\sum_{k=0}^{N-1}Y[k]\,e^{j2\pi kn/N}$.
*Proof.*
1. Substitute the definition of $Y[k]$ (with summation index $m$ to keep it
   apart from $n$):
   $$\frac1N\sum_k Y[k]e^{j2\pi kn/N} = \frac1N\sum_k\Big(\sum_m y[m]e^{-j2\pi km/N}\Big)e^{j2\pi kn/N}.$$
2. Combine the exponentials: $e^{-j2\pi km/N}e^{j2\pi kn/N} = e^{j2\pi k(n-m)/N}$.
3. Swap the sums and take $y[m]$ out of the $k$-sum:
   $= \frac1N\sum_m y[m]\Big(\sum_k e^{j2\pi k(n-m)/N}\Big)$.
4. Orthogonality (Section 0, with the roles of $k$ and $n$ swapped): the inner sum is
   $N$ if $m = n$ and 0 otherwise. So only $m = n$ survives: $\frac1N\cdot y[n]\cdot N = y[n]$. ∎

**Parseval.** $\sum_n\lvert y[n]\rvert^2 = \frac1N\sum_k\lvert Y[k]\rvert^2$.
*Proof.*
1. $\lvert Y[k]\rvert^2 = Y[k]\,\overline{Y[k]} = \Big(\sum_n y[n]e^{-j2\pi kn/N}\Big)\Big(\sum_m\overline{y[m]}e^{j2\pi km/N}\Big)$.
2. Multiply out: $= \sum_n\sum_m y[n]\overline{y[m]}\,e^{-j2\pi k(n-m)/N}$.
3. Sum over $k$ and move that sum inside:
   $\sum_k\lvert Y[k]\rvert^2 = \sum_n\sum_m y[n]\overline{y[m]}\Big(\sum_k e^{-j2\pi k(n-m)/N}\Big)$.
4. The inner sum is $N$ if $n = m$, else 0: $\sum_k\lvert Y[k]\rvert^2 = N\sum_n y[n]\overline{y[n]} = N\sum_n\lvert y[n]\rvert^2$.
   Divide by $N$. ∎

**Check:** $y = [1, 2, 0, -1]$: $Y = [2,\ 1 - 3j,\ 0,\ 1 + 3j]$.
$\sum y^2 = 1 + 4 + 0 + 1 = 6$; $\frac14\sum\lvert Y\rvert^2 = \frac14(4 + 10 + 0 + 10) = 6$ ✓; inverting $Y$
returns $[1, 2, 0, -1]$ ✓.
**Meaning:** the periodogram $P[k] = \frac1N\lvert Y[k]\rvert^2$ splits the signal's total
energy (its variance, if the mean is removed) across frequencies.

## Topics

[[Fourier transform]] · [[Periodogram and spectrum]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
