---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/6_spectral_analysis.md
tags: [stork-project/theory, hub]
---
# Theory 06 - Spectral analysis

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/6_spectral_analysis.md` · Proofs: [[Theory 06a - Proofs for note 6]]

**6 · Spectral analysis: DFT, Lomb–Scargle and the daily cycle (`signal/`)**

## Sections

- [[Daily rhythm question]]
- [[The DFT - FFT (regular sampling)]]
- [[Lomb–Scargle (irregular sampling)]]
- [[The sampling itself has a spectrum (spectral window)]]
- [[The null model - within-day rotation]]
- [[Harmonics]]
- [[Daily cycle - what it tells about behaviour]]

## Try it

```python
import numpy as np
from scipy.signal import lombscargle
rng = np.random.default_rng(0)
# 20 days, samples only 02-20 h, every 30 min, activity = plateau + noise
t = np.array([d*24 + h for d in range(20) for h in np.arange(2, 20, 0.5)])
hour = t % 24
y = ((hour > 6) & (hour < 17)).astype(float)*0.5 + 0.05 + 0.1*rng.standard_normal(t.size)
periods = np.linspace(2, 48, 2000)
p = lombscargle(t, y - y.mean(), 2*np.pi/periods, normalize=True)
periods[np.argsort(p)[-5:]]        # 24 h and harmonics
# now a null: constant activity, same sampling -> how much 24 h power?
y0 = 0.3 + 0.1*rng.standard_normal(t.size)
lombscargle(t, y0 - y0.mean(), 2*np.pi/np.array([24.0]), normalize=True)
```

## Interview questions

- Why Lomb–Scargle and not an FFT here?
- What is the spectral window, and why is it a problem with a day-only tag?
- Explain your null model. Why not just shuffle?
- Why is p = 0.005 a lower bound, not an exact p-value?
- What are the 12 h and 8 h peaks?
- What does a normalised power of 0.1 mean?

## Open checks

- Confirm the activity series is mean-subtracted before Lomb–Scargle.
- Confirm the null rotates within each day's *recorded* window (not across
  the night gap).
- Check the period grid always includes exactly 24 h and 12 h (Day 5 note).

## Topics

[[Fourier transform]] · [[Hypothesis tests and p-values]] · [[Periodogram and spectrum]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
