---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/5_resampling_and_aliasing.md
part_of: "[[Theory 05 - Resampling, interpolation and aliasing]]"
tags: [stork-project/theory, level/2-core]
---
# Why the ABM makes this measurable

From [[Theory 05 - Resampling, interpolation and aliasing]] (section: 5. Why the ABM makes this measurable)

Real data has no ground-truth labels, so on real tracks you can only measure
**label stability** (agreement between 5-min and coarser labels, change of
time budget). In the ABM the true state of every 5-min step is known, so you
can measure **accuracy**: for each coarse step, compare the predicted label
with the true majority state (or the state at the step's start) over the
$M$ fine steps it spans. State which convention is used.

## Topics

[[Agent-based models]] · [[Interpolation]] · [[Sampling and aliasing]]
