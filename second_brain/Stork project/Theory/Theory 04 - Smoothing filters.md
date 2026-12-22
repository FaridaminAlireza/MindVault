---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/4_smoothing_filters.md
tags: [stork-project/theory, hub]
---
# Theory 04 - Smoothing filters

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/4_smoothing_filters.md` · Proofs: [[Theory 04a - Proofs for note 4]]

**4 · Smoothing: moving average and Savitzky–Golay (`features/`)**

## Sections

- [[Linear filters as convolution]]
- [[Moving average (MA)]]
- [[Savitzky–Golay (SG)]]
- [[The trade-off in this project - noise vs. signal time scale]]
- [[Noise reduction, quantified]]

## Try it

```python
import numpy as np
from scipy.signal import savgol_filter, freqz
t = np.arange(20.0); y = 0.5 * t**2
savgol_filter(y, 5, 2)[2:-2] - y[2:-2]          # ~0
np.convolve(y, np.ones(5)/5, "same")[2:-2] - y[2:-2]   # +1
# frequency responses
h_ma = np.ones(5)/5
h_sg = np.array([-3,12,17,12,-3])/35
w, H1 = freqz(h_ma); _, H2 = freqz(h_sg)
# plot abs(H1), abs(H2) vs w/pi: SG passes more of the high band
```

## Interview questions

- Why is SG better than a moving average for paths?
- Show that SG is a linear filter. What are its 5-point coefficients?
- What does a 25-min window remove, in frequency terms?
- Why did you decide not to smooth? What evidence?
- When *would* smoothing be the right choice? (Noise much faster than the
  behaviour, e.g. 1 Hz bursts analysed for 5-min behaviour.)

## Open checks

- Confirm SG is applied in a local metric projection (x, y in metres) and that
  features are then computed back with exact spherical formulas.
- Confirm smoothing never crosses segment boundaries.

## Topics

[[Convolution]] · [[Distance on a sphere]] · [[Moving average]]
