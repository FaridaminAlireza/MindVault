---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
part_of: "[[Theory 05a - Proofs for note 5]]"
tags: [stork-project/theory, level/2-core]
---
# Consequence - thresholds can't be scaled linearly

From [[Theory 05a - Proofs for note 5]] (section: 6. Consequence: thresholds can't be scaled linearly)

From Sections 5.1–5.3, as the interval grows by a factor $M$:
- resting displacement stays the same (Section 5.3),
- foraging grows like $\sqrt M$ to $M$, depending on $c$ (Sections 5.1–5.2),
- directed travel grows like $M$ (Section 5.2 with $c \to 1$).

A threshold "per interval" that separates states at 5 min therefore needs a
**different** multiplier for each state at coarser intervals, so no single
rescaling of 15 m / 1 km is correct for all states. ∎ (Hence the two
strategies tested on Day 8: speed thresholds and refitting.)

## Topics

[[Sampling and aliasing]]
