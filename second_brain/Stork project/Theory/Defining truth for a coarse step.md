---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/2-core]
---
# Defining truth for a coarse step

From [[Theory 09 - Evaluation and uncertainty]] (section: 2. Defining "truth" for a coarse step)

A 60-min step spans 12 true 5-min states. The project uses the **dominant
state** (ties → the more active one). That is a **convention**: other choices
(state at the start; "any travel") give different scores. Two safeguards:
- **Time-budget error** (share of each state vs truth) doesn't depend on the
  convention;
- the conclusions are about **trends across intervals**, not exact values.
