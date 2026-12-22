---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
tags: [stork-project/theory, hub]
---
# Theory 03 - Convolution and LTI systems

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/3_convolution_and_lti.md` · Proofs: [[Theory 03a - Proofs for note 3]]

**3 · Review: why filtering is a convolution, $y = s * h$**

This note reviews the maths behind writing a filter as $y = s * h$: where the
formula comes from, what each term means, and how it applies to this
project's speed signal $s[n]$. [[Theory 02 - Median filter and outliers|Notes 2]] (median filter, **not** a convolution),
03 (smoothing) and 05 (spectra) build on it.

## Sections

- [[The setting - a system acting on a signal]]
- [[Signals and systems - main terms]]
- [[Derivation - from impulse response to convolution]]
- [[Convolution worked example on a speed signal]]
- [[Convolution theorem - the link to frequencies]]
- [[Convolution properties worth knowing]]
- [[Filter edge effects at segment ends]]

## Try it

```python
import numpy as np
s = np.array([0.02, 0.03, 0.02, 9.0, 0.05, 0.02, 0.03])
h_ma = np.ones(5)/5
h_sg = np.array([-3, 12, 17, 12, -3])/35
np.convolve(s, h_ma, mode="same").round(2)
np.convolve(s, h_sg, mode="same").round(2)      # note the negative values
# impulse response = response to delta
d = np.zeros(9); d[4] = 1
np.convolve(d, h_sg, mode="same")               # returns h itself
# linearity check
a, b = 2.0, -1.0; s2 = np.random.rand(7)
lhs = np.convolve(a*s + b*s2, h_ma, "same")
rhs = a*np.convolve(s, h_ma, "same") + b*np.convolve(s2, h_ma, "same")
np.allclose(lhs, rhs)                           # True; try with medfilt -> False
```

## Interview questions

- Why can an LTI system be written as a convolution? (Impulse decomposition +
  linearity + time invariance.)
- What is the impulse response, and what does it tell you about a smoother?
- Why is the median filter not a convolution? How would you show it?
- What does the convolution theorem say, and why are complex exponentials
  special for LTI systems?
- What happens to a 1-sample flight under a 5-point MA? Under SG? Under a median?
- Why can SG produce negative speeds, and why doesn't that matter for this
  project's default pipeline?

## Topics

[[Convolution]] · [[Median filter (topic)]]
