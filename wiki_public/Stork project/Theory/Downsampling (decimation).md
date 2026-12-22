---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/5_resampling_and_aliasing.md
part_of: "[[Theory 05 - Resampling, interpolation and aliasing]]"
tags: [stork-project/theory, level/1-foundation]
---
# Downsampling (decimation)

From [[Theory 05 - Resampling, interpolation and aliasing]] (section: 3. Downsampling (decimation))

![[aliasing_sine.png|560]]
*Figure: Aliasing: a rhythm with a 50-min period sampled every 60 min (above the Nyquist limit of 2 samples per period) looks like a 300-min rhythm, because 1/50 − 1/60 = 1/300 per minute.*

With grid step $\Delta t = 5$ min, sampling every $M$-th point:

$$
\mathbf{p}_M[n] = \mathbf{p}[nM], \qquad \Delta t_M = M\,\Delta t,
\quad M \in \{1, 3, 6, 12\} \;\Rightarrow\; 5, 15, 30, 60\ \text{min}
$$

### Classical aliasing (Signals & Systems)
The spectrum of the decimated signal is

$$
X_M(e^{j\omega}) = \frac{1}{M}\sum_{r=0}^{M-1} X\!\left(e^{j(\omega - 2\pi r)/M}\right)
$$

Any content above the new Nyquist frequency $\pi/M$ **folds back** onto lower
frequencies. A standard decimator first low-pass filters (anti-aliasing);
**GPS downsampling does not** (a tag sampling every 60 min simply takes one
fix), so the experiment deliberately reproduces the un-filtered case.
New Nyquist periods: 10 min (5-min data) → 30, 60, 120 min.

## Topics

[[Frequency-domain filtering]] · [[Interpolation]] · [[Sampling and aliasing]]
