---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
part_of: "[[Theory 06a - Proofs for note 6]]"
tags: [stork-project/theory, level/2-core]
---
# DFT resolution and Nyquist

From [[Theory 06a - Proofs for note 6]] (section: 2. Resolution and Nyquist)

**Bins.** Bin $k$ completes $k$ cycles in the record of $N$ samples, i.e. in
$N\Delta t$ seconds, so its frequency is $f_k = \frac{k}{N\Delta t}$, and neighbouring bins are
$\Delta f = \frac{1}{N\Delta t}$ apart = 1 / (record length).
**Nyquist.** For real data, bin $N - k$ carries no new information:
1. $e^{j2\pi(N-k)n/N} = e^{j2\pi n}e^{-j2\pi kn/N} = e^{-j2\pi kn/N}$ (since $e^{j2\pi n} = 1$).
2. So $Y[N - k] = \sum_n y[n]e^{-j2\pi(N-k)n/N} = \sum_n y[n]e^{j2\pi kn/N} = \overline{Y[k]}$ (for real $y$).
3. Hence only bins $0, \dots, N/2$ are distinct; the highest is $f_{N/2} = \frac{N/2}{N\Delta t} = \frac{1}{2\Delta t}$. ∎

Faster content aliases onto lower bins ([[Theory 05a - Proofs for note 5|5a Section 2]]). With 30-min bins
($\Delta t = 0.5$ h): highest frequency 1 cycle/h, shortest period **1 h**.

## Topics

[[Fourier transform]] · [[Periodogram and spectrum]] · [[Sampling and aliasing]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
