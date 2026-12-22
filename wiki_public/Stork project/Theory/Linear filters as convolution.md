---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/4_smoothing_filters.md
part_of: "[[Theory 04 - Smoothing filters]]"
tags: [stork-project/theory, level/2-core]
---
# Linear filters as convolution

From [[Theory 04 - Smoothing filters]] (section: 1. Linear filters as convolution)

(Full review of the convolution, impulse response and the convolution theorem: [[Theory 03 - Convolution and LTI systems|note 3]].)

A causal or centred **FIR filter** with coefficients $h[m]$, $m=-k..k$:

$$
y[n] = (x * h)[n] = \sum_{m=-k}^{k} h[m]\, x[n-m]
$$

It is **linear and time-invariant (LTI)**, so it is fully described by its
**frequency response**

$$
H(e^{j\omega}) = \sum_{m=-k}^{k} h[m]\, e^{-j\omega m}, \qquad \omega \in [-\pi, \pi]
$$

where $\omega = 2\pi f \Delta t$ (radians per sample). On a 5-min grid,
$\omega = \pi$ is the **Nyquist frequency**: a period of 2 samples = 10 min.

## Topics

[[Convolution]] · [[Frequency-domain filtering]] · [[Sampling and aliasing]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
