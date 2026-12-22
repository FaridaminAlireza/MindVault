---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
part_of: "[[Theory 03 - Convolution and LTI systems]]"
tags: [stork-project/theory, level/2-core]
---
# Convolution properties worth knowing

From [[Theory 03 - Convolution and LTI systems]] (section: 6. Properties worth knowing)

| Property | Statement | Use |
|---|---|---|
| Commutative | $s*h = h*s$ | either view: "signal through filter" or "filter through signal" |
| Associative | $(s*h_1)*h_2 = s*(h_1*h_2)$ | two filters in series = one filter with kernel $h_1*h_2$ |
| Distributive | $s*(h_1+h_2) = s*h_1 + s*h_2$ | parallel filters add |
| Identity | $s*\delta = s$ | "no filter" |
| Shift | $s*\delta[\cdot-n_0] = s[n-n_0]$ | a pure delay is a convolution |
| Output length (full) | $N + L - 1$ for lengths $N$, $L$ | why `np.convolve` has modes `full`/`same`/`valid` |
| Noise variance (white input, var $\sigma^2$) | $\sigma^2\sum_k h[k]^2$ | MA5: ×0.20; SG5: ×0.49 ([[Theory 04 - Smoothing filters|note 4]]) |

## Topics

[[Convolution]] · [[Variance and standard deviation (topic)]]
