---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
part_of: "[[Theory 03 - Convolution and LTI systems]]"
tags: [stork-project/theory, level/3-advanced]
---
# Convolution theorem - the link to frequencies

From [[Theory 03 - Convolution and LTI systems]] (section: 5. Convolution theorem: the link to frequencies)

Convolution in time is **multiplication in frequency**:

$$
y = s * h \quad\Longleftrightarrow\quad Y(e^{j\omega}) = S(e^{j\omega})\,H(e^{j\omega})
$$

**Why:** a complex exponential $e^{j\omega n}$ is an **eigenfunction** of every
LTI system:

$$
\sum_k h[k]\,e^{j\omega(n-k)} = e^{j\omega n}\underbrace{\sum_k h[k]e^{-j\omega k}}_{H(e^{j\omega})}
$$

so each frequency component is just multiplied by the number $H(e^{j\omega})$.
- $\lvert H\rvert \approx 1$: that frequency passes (slow behaviour, daily trend).
- $\lvert H\rvert \approx 0$: it is removed (fast changes: noise **and** short flights).
- DC gain $H(e^{j0}) = \sum_k h[k] = 1$ for both MA and SG.

On the 5-min grid, $\omega = \pi$ ↔ a period of 2 samples (10 min). A 5-point MA
has $H = 0$ at $\omega = 2\pi/5$ (period 25 min). **A flight lasting 1–2 samples
is mostly high-frequency content, so a low-pass filter must damp it.** That is
the frequency-domain explanation of the Day 4 decision not to smooth.

The same theorem explains:
- **leakage** in spectra ([[Theory 06 - Spectral analysis|note 6]]): a finite record is $s \cdot w$ (multiplied by
  a window), so its spectrum is $S$ *convolved* with $W$;
- **aliasing** ([[Theory 05 - Resampling, interpolation and aliasing|note 5]]): sampling multiplies by an impulse train, so the
  spectrum is convolved with an impulse train → copies that overlap.

## Topics

[[Convolution]] · [[Sampling and aliasing]]
