---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
tags: [stork-project/theory, hub]
---
# Theory 05a - Proofs for note 5

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md` · Main note: [[Theory 05 - Resampling, interpolation and aliasing]]

**5a · Proofs for note 5 (interpolation, downsampling, aliasing, displacement)**

Uses 3a (convolution, convolution theorem), [[Theory 04a - Proofs for note 4|4a Section 0]] (geometric series),
[[Theory 01a - Proofs for note 1|1a Section 5]] (noise steps). Every proof writes out each step, followed by a
numeric check.

## Sections

- [[Prerequisites for proofs 5a]]
- [[Linear interpolation]]
- [[Spectrum of a downsampled signal (aliasing formula)]]
- [[Probability that a short bout gets a fix]]
- [[Coarse steps are vector sums; the chord is never longer than the path]]
- [[Mean squared displacement (MSD)]]
- [[Consequence - thresholds can't be scaled linearly]]

## Exercises

1. Compute $\sqrt{\mathbb E\lVert\mathbf D_{12}\rVert^2} / (12d)$ for $c = 0.47$ (travelling, κ = 1.07) and compare
   with the 40 % for foraging.
2. Simulate Section 3 and check the 22 %.

## Topics

[[Convolution]] · [[Geometric distribution]] · [[Interpolation]] · [[Sampling and aliasing]]
