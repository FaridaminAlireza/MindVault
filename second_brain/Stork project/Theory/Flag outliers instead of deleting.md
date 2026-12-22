---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/2_median_filter_and_outliers.md
part_of: "[[Theory 02 - Median filter and outliers]]"
tags: [stork-project/theory, level/1-foundation]
---
# Flag outliers instead of deleting

From [[Theory 02 - Median filter and outliers]] (section: 5. Why flag instead of delete?)

Flags keep the decision **auditable and reversible**: `fix_clean` stores each
rule's flag, so you can count, inspect and change thresholds without
re-downloading. It also allows sensitivity analysis.

## Topics

[[Median filter (topic)]] · [[Thresholds and outliers]]
