---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/12a_proofs_social_interaction.md
part_of: "[[Theory 12a - Proofs for note 12]]"
tags: [stork-project/theory, level/3-advanced]
---
# Time-shift null keeps each bird and breaks the timing

From [[Theory 12a - Proofs for note 12]] (section: 5. Time-shift null keeps each bird and breaks the timing)

**Claim.** Comparing the observed statistic with values from b's track shifted
by whole days gives a valid permutation test of "no interaction".
**Argument.**
1. Shifting b by $k$ whole days leaves each bird's own sequence unchanged: same
   places, same daily rhythm (whole days keep the time of day), same bout
   structure.
2. It changes only which moments of a are paired with which moments of b:
   it destroys the **simultaneity**.
3. If the birds don't interact, simultaneity carries no information, so the
   observed statistic is (approximately) exchangeable with the shifted ones.
4. Then the permutation p-value of [[Theory 06a - Proofs for note 6|6a Section 6]] applies:
   $p = \frac{1 + \#\{\text{shifts with statistic} \ge \text{observed}\}}{n_{\text{shifts}} + 1}$. ∎

**Caveat:** during migration, locations change from day to day, so shifted
pairs are far apart for reasons unrelated to interaction (the null is then
too easy to beat). Use short shifts or analyse migration separately.

## Topics

[[Hypothesis tests and p-values]]
