---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/5_resampling_and_aliasing.md
part_of: "[[Theory 05 - Resampling, interpolation and aliasing]]"
tags: [stork-project/theory, level/1-foundation]
---
# Why resample at all

From [[Theory 05 - Resampling, interpolation and aliasing]] (section: 1. Why resample at all)

Filters ([[Theory 04 - Smoothing filters|note 4]]), the FFT ([[Theory 06 - Spectral analysis|note 6]]) and fixed thresholds "per 5 min" all
assume **uniform sampling**. The raw data mixes 1 Hz bursts, 5-min fixes and
20-min winter fixes. Resampling onto one grid gives:
- comparable statistics across birds (Mira's 274k fixes → 78k grid points);
- a clean definition of downsampling: every $M$-th grid point.

## Topics

[[Fourier transform]] · [[Interpolation]] · [[Periodogram and spectrum]] · [[Sampling and aliasing]]

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
