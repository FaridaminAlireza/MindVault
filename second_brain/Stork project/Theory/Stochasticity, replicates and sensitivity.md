---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# Stochasticity, replicates and sensitivity

From [[Theory 08 - Markov chains and agent-based models]] (section: 10. Stochasticity, replicates and sensitivity)

- **Replicates:** one run is one random outcome. 20 agents give a distribution;
  CIs across agents quantify run-to-run variation ([[Theory 09 - Evaluation and uncertainty|note 9]]).
- **Sensitivity analysis:** vary one parameter at a time (e.g. $P_{TT}$, κ, the
  travel scale) and see whether the conclusions change. Natural next step:
  vary $P_{TT}$ to make travel bouts longer and check that the sampling effect
  shrinks, as Day 9 suggests.
- **Structural uncertainty:** different model *forms* (Markov vs semi-Markov)
  can matter more than parameter values: this project's main finding about
  the bout-length tail is exactly that.

## Topics

[[Agent-based models]] · [[Markov chain]]
