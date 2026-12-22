---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/12a_proofs_social_interaction.md
tags: [stork-project/theory, hub]
---
# Theory 12a - Proofs for note 12

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/12a_proofs_social_interaction.md` · Main note: [[Theory 12 - Social interaction and proximity]]

**12a · Proofs for note 12 (interaction measures, leadership lag, synchrony)**

Uses [[Theory 01a - Proofs for note 1|1a Section 5]] (GPS noise, Rayleigh distribution), [[Theory 03a - Proofs for note 3|3a Section 9]]
(cross-correlation), [[Theory 05a - Proofs for note 5|5a Section 5.2]] (direction autocorrelation of a CRW),
[[Theory 06a - Proofs for note 6|6a Section 6]] (permutation p-values). Every proof writes out each step,
followed by a numeric check.

## Sections

- [[Prerequisites for proofs 12a]]
- [[Ranges of interaction measures]]
- [[Why the contact distance must exceed ~20 m]]
- [[Cross-correlation finds the leader's lag]]
- [[Synchrony ratio is 1 under independence]]
- [[Time-shift null keeps each bird and breaks the timing]]

## Exercises

1. Compute the 90th percentile of the pair-distance noise for $\sigma_{\text{fix}} = 3$ m.
2. Simulate a CRW leader and a lagged noisy follower; check the peak of
   $C_{ab}(\tau)$ ([[Theory 12 - Social interaction and proximity|note 12]]'s Try-it) and its decay $\approx c^{\lvert\tau-\tau_0\rvert}$.

## Topics

[[Cross-correlation]] · [[GPS noise]] · [[Hypothesis tests and p-values]]
