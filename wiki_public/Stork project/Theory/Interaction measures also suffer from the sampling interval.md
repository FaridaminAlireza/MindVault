---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/12_social_interaction_and_proximity.md
part_of: "[[Theory 12 - Social interaction and proximity]]"
tags: [stork-project/theory, level/2-core]
---
# Interaction measures also suffer from the sampling interval

From [[Theory 12 - Social interaction and proximity]] (section: 6. Interaction measures also suffer from the sampling interval)

Long et al. (2014) simulated correlated random walks with and without
interaction at different sampling resolutions and showed that dynamic
interaction indices differ in how well they detect interaction as resolution
changes. Brief contacts (a 10-min joint flight) **alias** exactly like brief
travel bouts ([[Theory 05 - Resampling, interpolation and aliasing|note 5]]): at 60 min most vanish. Your pipeline's downsampling
machinery can measure this directly for storks.

## Topics

[[Interpolation]] · [[Random walk]] · [[Sampling and aliasing]] · [[Sampling interval]]
