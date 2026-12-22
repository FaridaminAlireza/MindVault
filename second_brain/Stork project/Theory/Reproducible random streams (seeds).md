---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# Reproducible random streams (seeds)

From [[Theory 08 - Markov chains and agent-based models]] (section: 5. Reproducibility)

`SeedSequence(42).spawn(n_agents)` gives each agent an **independent, reproducible**
random stream: changing the number of agents doesn't change agent 1's track,
and parallel runs don't share streams.

---

### Part B: ABM as a modelling discipline

## Topics

[[Agent-based models]] · [[Markov chain]]
