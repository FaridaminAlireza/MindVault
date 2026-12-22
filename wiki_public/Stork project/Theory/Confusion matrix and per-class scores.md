---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/1-foundation]
---
# Confusion matrix and per-class scores

From [[Theory 09 - Evaluation and uncertainty]] (section: 1. Confusion matrix and per-class scores)

For true class $c$ and predicted class $\hat c$, the **confusion matrix**
$C_{c\hat c}$ counts points. For one class:
- **Precision** $= \frac{TP}{TP+FP}$: of the points labelled "travel", how many were travel?
- **Recall** $= \frac{TP}{TP+FN}$: of the true travel, how much was found?
- **F1** $= \frac{2\,\text{Precision}\cdot\text{Recall}}{\text{Precision}+\text{Recall}}$: harmonic mean; low if either is low.
- **Accuracy** $= \frac{\sum_c C_{cc}}{\sum C}$: share correct overall.
- **Macro-F1** $= \frac{1}{3}(F1_R + F1_F + F1_T)$: every class counts equally.

**Why macro-F1 and not only accuracy:** resting is ~56 % of the time, so a
method that loses travelling completely can still have decent accuracy.
Example (Day 8): speed rules at 60 min have accuracy 0.60 but travel F1 0.02.
For 3 classes, random guessing gives macro-F1 around 0.33: at 60 min all
methods (0.29–0.41) are near that.

## Topics

[[Fourier series]]
