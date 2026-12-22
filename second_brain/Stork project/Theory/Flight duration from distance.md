---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11a_proofs_interaction_model.md
part_of: "[[Theory 11a - Proofs for note 11]]"
tags: [stork-project/theory, level/2-core]
---
# Flight duration from distance

From [[Theory 11a - Proofs for note 11]] (section: 4. Flight duration from distance)

**Claim.** A flight to a target at distance $d$ at speed $v$ lasts
$\lceil d/(v\Delta t)\rceil$ steps of length $\Delta t$.
**Proof.** Each step covers $v\Delta t$; after $s$ steps the distance covered is $s\,v\Delta t$,
which first reaches $d$ when $s \ge d/(v\Delta t)$, i.e. $s = \lceil d/(v\Delta t)\rceil$ (round up). ∎
So the travel-bout distribution is the distribution of $d/v$ over the chosen
targets, **not** geometric ([[Theory 08a - Proofs for note 8|8a Section 3]]).
**Example:** $d = 20$ km, $v = 4$ m/s, $\Delta t = 300$ s: $20000/(4\times300) = 16.7$ → 17 steps =
85 min (83 min of actual flight). Hours-long bouts need migration
distances, which this model doesn't include.
