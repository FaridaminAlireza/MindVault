---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/2-core]
---
# Four real storks - what can be concluded

From [[Theory 09 - Evaluation and uncertainty]] (section: 6. Four real storks: what can be concluded)

- **n = 4 birds, one year each, one population.** The results describe *these*
  birds; they can't estimate population averages with useful precision.
- What *is* strong: the **sign** of the bias is the same for every method and
  **every bird** (and matches the simulation). Consistency across 4 of 4
  individuals is good qualitative evidence, though not a statistical test with
  much power (if signs were random, P(all 4 match) = 1/16 per method).
- Better ways to quantify uncertainty on real data:
  - **report per bird** (done) rather than pooled only;
  - **block bootstrap**: resample **whole days** (or weeks) with replacement,
    recompute the budget shift, and take percentiles. Days keep the internal
    autocorrelation; individual points don't.

## Topics

[[Bootstrap and confidence intervals]]
