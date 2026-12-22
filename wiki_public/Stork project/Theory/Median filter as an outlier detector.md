---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2_median_filter_and_outliers.md
part_of: "[[Theory 02 - Median filter and outliers]]"
tags: [stork-project/theory, level/2-core]
---
# Median filter as an outlier detector

From [[Theory 02 - Median filter and outliers]] (section: 3. How this project uses it (not as a smoother, as a detector))

The median is used to **flag** fixes, not to replace positions. Deviation of a
fix from its running median:

$$
e[n] = \operatorname{dist}\big(\mathbf{p}[n],\ \tilde{\mathbf{p}}[n]\big)
$$

A fix is flagged as a **median spike** if both hold:

$$
e[n] > 1\ \text{km} \quad\text{and}\quad e[n] > 3 \cdot \operatorname{dist}\big(\mathbf{p}[n-1], \mathbf{p}[n+1]\big)
$$

The **shape condition** is what makes it work: a spike is far from the median
*and* its two neighbours are close to each other (the track jumps out and
comes straight back). During a real flight turn, the neighbours are far apart
too, so the ratio stays small. Without it, a plain "deviation > 500 m" rule
flagged 3,921 fixes, mostly real flight turns (Day 3).

## Topics

[[Median filter (topic)]] · [[Thresholds and outliers]]
