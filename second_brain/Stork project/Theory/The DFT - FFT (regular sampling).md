---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/6_spectral_analysis.md
part_of: "[[Theory 06 - Spectral analysis]]"
tags: [stork-project/theory, level/2-core]
---
# The DFT - FFT (regular sampling)

From [[Theory 06 - Spectral analysis]] (section: 2. The DFT / FFT (regular sampling))

For $N$ uniformly spaced samples $y[n]$:

$$
Y[k] = \sum_{n=0}^{N-1} y[n]\, e^{-j 2\pi k n / N},
\qquad f_k = \frac{k}{N\,\Delta t}
$$

**Periodogram:** $P[k] = \frac{1}{N}\lvert Y[k]\rvert^2$ (power at frequency $f_k$).
**Parseval:** $\sum_n y[n]^2 = \frac{1}{N}\sum_k \lvert Y[k]\rvert^2$, so power
partitions the variance across frequencies.

Key facts:
- **Resolution:** $\Delta f = 1/(N\Delta t)$ = 1 / total duration. One year of
  data resolves periods near 24 h very finely.
- **Nyquist:** $f_{\max} = 1/(2\Delta t)$. With 30-min bins: shortest period
  1 h (the analysis uses ≥ 2 h).
- **Leakage:** a finite record = signal × rectangular window, so each peak is
  convolved with a sinc and leaks into neighbours.
- **Requires uniform, gap-free samples.** The nightly 6-h gap would need
  invented values (zeros or interpolation), which **creates** a 24-h pattern
  by itself.

## Topics

[[Convolution]] · [[Fourier transform]] · [[Interpolation]] · [[Periodogram and spectrum]] · [[Sampling and aliasing]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
- [[Implementing the Fourier transform]]
