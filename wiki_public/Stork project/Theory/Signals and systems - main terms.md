---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
part_of: "[[Theory 03 - Convolution and LTI systems]]"
tags: [stork-project/theory, level/1-foundation]
---
# Signals and systems - main terms

From [[Theory 03 - Convolution and LTI systems]] (section: 2. Main terms)

| Term | Definition | In this project |
|---|---|---|
| **Signal** | a sequence $s[n]$, one value per sample index $n$ | speed, step length, lat/lon per 5-min point |
| **Unit impulse** $\delta[n]$ | $\delta[0]=1$, $\delta[n]=0$ otherwise | a single "spike" at one time step |
| **Linearity** | $\mathcal{T}\{a s_1 + b s_2\} = a\,\mathcal{T}\{s_1\} + b\,\mathcal{T}\{s_2\}$ | doubling speeds doubles the smoothed speeds |
| **Time invariance** | if $s[n] \to y[n]$ then $s[n-n_0] \to y[n-n_0]$ | the filter behaves the same at 08:00 and 15:00 |
| **Impulse response** $h[n]$ | the output when the input is $\delta[n]$: $h = \mathcal{T}\{\delta\}$ | what the filter does to a single isolated spike |
| **Kernel / filter coefficients** | another name for $h[m]$ | MA: $\tfrac15(1,1,1,1,1)$; SG: $\tfrac1{35}(-3,12,17,12,-3)$ |
| **Convolution** | $(s*h)[n] = \sum_m s[m]\,h[n-m]$ | sliding weighted sum over the window |
| **FIR** (finite impulse response) | $h[m] \ne 0$ only for finitely many $m$ | both MA and SG: 5 nonzero taps |
| **Causal** | $h[m] = 0$ for $m < 0$ (uses only past and present) | not ours: our filters are **centred** (use future points too) |
| **Symmetric / zero-phase** | $h[m] = h[-m]$ | MA and SG: no time shift of features |
| **DC gain** | $\sum_m h[m]$: output for a constant input of 1 | must be 1 for a smoother (constants unchanged) |
| **Frequency response** $H(e^{j\omega})$ | $\sum_m h[m]e^{-j\omega m}$: how much each frequency passes | low-pass: slow changes pass, fast are damped |
| **Edge / boundary effects** | the window runs past the data at the ends | handled per segment; first/last $k$ points are less reliable |

## Topics

[[Convolution]] · [[Frequency-domain filtering]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
- [[Laplacian in the frequency domain (discrete)]]
