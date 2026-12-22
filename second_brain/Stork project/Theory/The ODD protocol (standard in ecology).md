---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# The ODD protocol (standard in ecology)

From [[Theory 08 - Markov chains and agent-based models]] (section: 7. The ODD protocol (standard in ecology))

**ODD = Overview, Design concepts, Details** (Grimm et al. 2006; updated 2020)
is the standard way to describe an ABM in ecology papers. Writing one for
your simulation is a cheap, high-value addition to the README.
1. **Purpose and patterns:** generate tracks with known behaviour to score
   classifiers; patterns to match: step distribution, rule time budget.
2. **Entities, state variables, scales:** storks (position, heading, state);
   5-min steps; 18-h days; 30 days.
3. **Process overview and scheduling:** each step: switch state → draw turn
   and step → move.
4. **Design concepts:** stochasticity (all draws random), emergence (time
   budgets, bout structure), observation (5-min "GPS" sampling, downsampled).
5. **Initialisation:** state from the stationary distribution; random heading.
6. **Input data:** none (no environment).
7. **Submodels:** the Markov chain and the CRW (Part A).

## Topics

[[Agent-based models]] · [[Behaviour classification]] · [[Markov chain]] · [[Sampling and aliasing]]
