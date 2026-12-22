---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
tags: [stork-project/theory, hub]
---
# Theory 06a - Proofs for note 6

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/6a_proofs_spectral.md` · Main note: [[Theory 06 - Spectral analysis]]

**6a · Proofs for note 6 (DFT, Lomb–Scargle, harmonics, permutation p-values)**

Uses [[Theory 03a - Proofs for note 3|3a Section 7]] (convolution theorem and its dual), [[Theory 04a - Proofs for note 4|4a Section 0]] (least squares,
geometric series), [[Theory 05a - Proofs for note 5|5a Section 0]] (roots of unity). Every proof writes out each
step, followed by a numeric check.

## Sections

- [[Prerequisites for proofs 6a]]
- [[DFT inversion and Parseval]]
- [[DFT resolution and Nyquist]]
- [[Spectral leakage]]
- [[Lomb–Scargle = least-squares sinusoid fit]]
- [[Harmonics of a non-sinusoidal daily pattern]]
- [[Permutation p-value - why +1]]

## Exercises

1. Verify Parseval with `np.fft.fft` on random data.
2. Generate an irregularly sampled 24-h sine; check that `lombscargle`
   normalised power equals the $R^2$ of a least-squares sine fit.
3. Recompute $\lvert c_h\rvert$ for $W = 12$ h: which harmonics vanish, and why?

## Topics

[[Convolution]] · [[Fourier series]] · [[Fourier transform]] · [[Geometric distribution]] · [[Hypothesis tests and p-values]] · [[Least squares]] · [[Periodogram and spectrum]] · [[Sampling and aliasing]]
