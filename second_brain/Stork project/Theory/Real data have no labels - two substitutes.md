---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/1-foundation]
---
# Real data have no labels - two substitutes

From [[Theory 09 - Evaluation and uncertainty]] (section: 7. Real data have no labels: two substitutes)

1. **Definition-free measures:** time-budget shifts vs the 5-min estimate.
2. **Agreement with a reference:** each method's own 5-min labels
   (self-consistency) or the 5-min GMM (most accurate at 5 min in
   simulation). This measures **stability**, not accuracy: two methods can
   agree and both be wrong.

**Real vs simulated** then asks: does reality show the **same direction** and
roughly the same size? Here: same direction everywhere; real drifts ≈ half the
simulated, explained by the heavy-tailed bout lengths ([[Theory 08 - Markov chains and agent-based models|note 8]]).

## Topics

[[Agent-based models]] · [[Markov chain]] · [[Mixture models and EM]]
