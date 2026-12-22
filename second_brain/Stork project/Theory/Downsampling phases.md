---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/2-core]
---
# Downsampling phases

From [[Theory 09 - Evaluation and uncertainty]] (section: 4. Downsampling phases)

Sampling every $M$-th point can start at offset 0, 1, …, $M-1$. Using **all
phases** uses all the data and removes dependence on an arbitrary start time.
Scores are averaged over phases **within each agent first**, because the
phases of one agent share the same underlying track (they're not independent).

## Topics

[[Sampling and aliasing]]
