---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
part_of: "[[Theory 05a - Proofs for note 5]]"
tags: [stork-project/theory, level/3-advanced]
---
# Spectrum of a downsampled signal (aliasing formula)

From [[Theory 05a - Proofs for note 5]] (section: 2. Spectrum of a downsampled signal (aliasing formula))

**Claim.** Keeping every $M$-th sample, $x_M[n] = x[nM]$, gives
$$X_M(e^{j\omega}) = \frac1M\sum_{r=0}^{M-1}X\!\left(e^{j(\omega - 2\pi r)/M}\right).$$
**Proof.**
1. Define a "comb" $p[n] = \frac1M\sum_{r=0}^{M-1}e^{j2\pi rn/M}$. By the roots-of-unity fact
   (Section 0), $p[n] = 1$ when $n$ is a multiple of $M$ and 0 otherwise.
2. Let $v[n] = x[n]\,p[n]$: it keeps $x$ at multiples of $M$ and zeroes the rest.
3. **Modulation shifts the spectrum.** For any $\alpha$, the DTFT of $x[n]e^{j\alpha n}$ is
   $\sum_n x[n]e^{j\alpha n}e^{-j\omega n} = \sum_n x[n]e^{-j(\omega - \alpha)n} = X(e^{j(\omega - \alpha)})$.
4. Write $v[n] = \frac1M\sum_r x[n]e^{j(2\pi r/M)n}$ and apply Step 3 to each term with
   $\alpha = 2\pi r/M$:
   $V(e^{j\omega}) = \frac1M\sum_{r=0}^{M-1}X(e^{j(\omega - 2\pi r/M)})$.
5. Now relate $X_M$ to $V$. Since $v$ is zero except at multiples of $M$, and
   $v[nM] = x[nM] = x_M[n]$:
   $V(e^{j\omega}) = \sum_n v[n]e^{-j\omega n} = \sum_n v[nM]e^{-j\omega nM} = \sum_n x_M[n]e^{-j(\omega M)n} = X_M(e^{j\omega M})$.
6. So $X_M(e^{j\omega'}) = V(e^{j\omega'/M})$ with $\omega' = \omega M$. Substitute Step 4 at frequency
   $\omega'/M$:
   $X_M(e^{j\omega'}) = \frac1M\sum_r X\big(e^{j(\omega'/M - 2\pi r/M)}\big) = \frac1M\sum_r X\big(e^{j(\omega' - 2\pi r)/M}\big)$. ∎

**Meaning.** The $M$ copies, shifted by $2\pi r/M$, **overlap** unless $X$ is zero
above $\pi/M$: content faster than the new Nyquist rate folds onto slow
frequencies (aliasing). A tag sampling every 60 min applies no low-pass
filter first, so this folding is what happens.
**Example:** a 50-min oscillation ($f = 1/50$ min⁻¹) sampled every 60 min
($f_s = 1/60$ min⁻¹) produces exactly the same samples as a slow oscillation with
$f - f_s = \frac{1}{50} - \frac{1}{60} = \frac{1}{300}$ min⁻¹, i.e. a **5-hour** period (checked numerically: the
two sample sequences are identical).

## Topics

[[Sampling and aliasing]]
