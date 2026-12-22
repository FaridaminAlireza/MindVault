---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/6_spectral_analysis.md
part_of: "[[Theory 06 - Spectral analysis]]"
tags: [stork-project/theory, level/3-advanced]
---
# The null model - within-day rotation

From [[Theory 06 - Spectral analysis]] (section: 5. The null model: within-day rotation)

For each day, rotate that day's activity sequence by a random offset (keeping
it within the day's recorded samples), then recompute the periodogram;
repeat 200 times.
- **Kept:** sampling times (so the same spectral window), and the within-day
  bout structure / autocorrelation.
- **Destroyed:** only a consistent time-of-day pattern.

A plain shuffle would destroy autocorrelation too, making the null too easy to
beat. **p-value:** $p = \frac{1 + \#\{\text{null} \ge \text{observed}\}}{1 + n}$.
With $n = 200$ and no null run reaching the observed power,
$p = 1/201 \approx 0.005$: the smallest possible, not an exact value.

**Result:** 24.0 h peak for all four storks, power 0.08–0.14 vs null 95 %
≈ 0.002 (~50–70× above).

## Topics

[[Hypothesis tests and p-values]] · [[Periodogram and spectrum]] · [[Rotation]]
