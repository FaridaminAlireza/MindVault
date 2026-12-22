---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
part_of: "[[Theory 06a - Proofs for note 6]]"
tags: [stork-project/theory, level/3-advanced]
---
# Spectral leakage

From [[Theory 06a - Proofs for note 6]] (section: 3. Leakage)

1. A finite record is the (infinite) signal times a rectangular window:
   $x_{\text{rec}}[n] = x[n]\,w[n]$ with $w[n] = 1$ inside the record, 0 outside.
2. By the dual convolution theorem ([[Theory 03a - Proofs for note 3|3a Section 7]]), the spectrum of a product is
   the (periodic) convolution of the spectra: $X_{\text{rec}} = \frac{1}{2\pi}X \circledast W$.
3. $W$ is a Dirichlet kernel ([[Theory 04a - Proofs for note 4|4a Section 1]]): a main lobe plus side lobes.
4. Convolving a single spectral line (a pure sinusoid) with $W$ copies $W$ to
   that frequency: a peak with side lobes that **leak** into neighbouring
   frequencies. ∎

The nightly gaps make $w$ a comb (on by day, off by night). Its spectrum has
peaks at 1, 2, 3 … cycles/day, so even pure noise sampled this way shows
power at those periods: the **spectral window** problem of [[Theory 06 - Spectral analysis|note 6]] Section 4.

## Topics

[[Convolution]] · [[Periodogram and spectrum]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
