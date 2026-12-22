---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/2-core]
---
# Sampling interval findings summary

From [[Theory 09 - Evaluation and uncertainty]] (section: 9. Summary of the findings in one table)

| Interval | What still works |
|---|---|
| 5 min | 3 states; short flights resolved (GMM macro-F1 0.90 in simulation) |
| 15 min | 3-state GMM usable (sim F1 0.80; real agreement 0.78); speed rules lose most flights |
| ≥ 30 min | rest vs active only; 3-state budgets biased, direction depends on method |

Practical rule: **report the sampling interval and the method with every time
budget**, and don't compare budgets across studies with different schedules.

## Topics

[[Mixture models and EM]] · [[Sampling interval]]
