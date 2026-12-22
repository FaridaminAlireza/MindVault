---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/12_social_interaction_and_proximity.md
part_of: "[[Theory 12 - Social interaction and proximity]]"
tags: [stork-project/theory, level/2-core]
---
# Social interaction - feasibility check

From [[Theory 12 - Social interaction and proximity]] (section: 10. Feasibility check (hours, before building anything))

1. Fetch deployment/individual metadata for all 18 storks (tagging
   location/date, ring ids, comments).
2. Nest-period positions → sibling candidates.
3. **Temporal overlap table:** which pairs have simultaneous fixes, for how
   long (wildlifeDI's `checkTO` does this in R).
4. **Spatial overlap:** for overlapping pairs, distribution of $D_{ab}(t)$ and
   number of days with any fix < 1 km.
5. Decide: if ≥ 2–3 pairs overlap for weeks with frequent proximity → build
   the analysis (Prox, $C_s$, DI, synchrony, time-shift null, network,
   sampling-interval effect). If not → report "insufficient overlap" in one
   paragraph and stop.
