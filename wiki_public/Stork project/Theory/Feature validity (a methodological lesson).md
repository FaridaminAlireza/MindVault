---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
part_of: "[[Theory 07 - Statistical classification]]"
tags: [stork-project/theory, level/2-core]
---
# Feature validity (a methodological lesson)

From [[Theory 07 - Statistical classification]] (section: 7. Feature validity (a methodological lesson))

Straightness of a still bird's 25-min window is mathematically defined but
**physically meaningless** (GPS jitter can look straight). Adding it to the
GMM produced a spurious "tiny but straight" state (κ = 0.23 agreement). A
feature must measure something real at the scale of the data.

## Topics

[[Behaviour classification]] · [[Mixture models and EM]]
