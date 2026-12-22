---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
part_of: "[[Theory 09 - Evaluation and uncertainty]]"
tags: [stork-project/theory, level/2-core]
---
# Confidence intervals - what is the unit of independence

From [[Theory 09 - Evaluation and uncertainty]] (section: 5. Confidence intervals: what is the unit of independence?)

Within one agent, consecutive steps are strongly **autocorrelated** (bouts
last several steps). 129,600 simulated steps are not 129,600 independent
observations. Treating them so (**pseudo-replication**) gives absurdly narrow
CIs. The project uses the **agent** as the unit: one score per agent, then
$$
\bar x \pm t_{0.975,\,n-1}\,\frac{s}{\sqrt n}, \qquad n = 20,\ t_{0.975,19} \approx 2.09
$$
CIs ≤ ±0.02: the simulated results are stable across agents.

## Topics

[[Bootstrap and confidence intervals]]
