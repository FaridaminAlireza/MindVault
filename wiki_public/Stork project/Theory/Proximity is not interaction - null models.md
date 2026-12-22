---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/12_social_interaction_and_proximity.md
part_of: "[[Theory 12 - Social interaction and proximity]]"
tags: [stork-project/theory, level/3-advanced]
---
# Proximity is not interaction - null models

From [[Theory 12 - Social interaction and proximity]] (section: 4. Proximity is not interaction: null models)

Two storks can be close because they like the same fields (static overlap),
not because they respond to each other. Test against a **null** that keeps
each bird's own space use but breaks their timing:
- **Time-shift null:** pair a's track with b's track shifted by $k$ whole days
  ($k = \pm1, \pm2, \dots$), keeping time of day. Same places, same daily
  rhythm, no simultaneity.
- p-value as in [[Theory 06 - Spectral analysis|note 6]]: $p = \frac{1 + \#\{\text{null} \ge \text{obs}\}}{1 + n_{\text{null}}}$.

This mirrors the within-day rotation null used for the daily cycle.
Caveat: during migration, places change daily, so shifted pairs are often far
apart for trivial reasons. Use short shifts (±1–3 days) or analyse migration
separately.

## Topics

[[Hypothesis tests and p-values]] · [[Periodogram and spectrum]] · [[Rotation]]
