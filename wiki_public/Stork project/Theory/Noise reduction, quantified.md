---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/4_smoothing_filters.md
part_of: "[[Theory 04 - Smoothing filters]]"
tags: [stork-project/theory, level/2-core]
---
# Noise reduction, quantified

From [[Theory 04 - Smoothing filters]] (section: 5. Noise reduction, quantified)

For white noise with variance $\sigma^2$, an FIR filter's output variance is
$\sigma^2 \sum_m h[m]^2$:
- MA 5: $\sum h^2 = 5 \cdot (1/5)^2 = 0.2$ (noise std × 0.45)
- SG 5, p=2: $\sum h^2 = (9+144+289+144+9)/35^2 \approx 0.486$ (std × 0.70)

So SG removes **less noise** than an MA of the same length; that is the price
of not biasing curves.

## Topics

[[Variance and standard deviation (topic)]]
