---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/2-core]
---
# Bout detection, and why a high score can mislead

From [[Theory 09 - Evaluation and uncertainty]] (section: 3. Bout detection, and why a high score can mislead)

**Bout detection** = share of true bouts that at least one overlapping coarse
step labels correctly. It rewards over-labelling: a method that calls
everything "travel" detects every travel bout. At 60 min, GMM and unadapted
rules detect 74–88 % of travel bouts but have travel F1 only 0.35–0.40 and
over-count travel by +19 to +26 pp. **Always read detection together with
precision, F1 or budget error.**

## Topics

[[Mixture models and EM]]
