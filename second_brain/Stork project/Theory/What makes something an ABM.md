---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# What makes something an ABM

From [[Theory 08 - Markov chains and agent-based models]] (section: 6. What makes something an ABM)

An ABM simulates **individual agents** with **state variables** (here: position,
heading, behaviour state) following **rules** (Markov switching + CRW) in an
**environment**, and studies the **patterns that emerge** at the level of
tracks or populations.

**Honest framing of this project's model:** the agents are **independent**
(no interaction with each other or with the environment). Strictly, it is an
**individual-based stochastic simulation** used as a *generative model with
known truth*. That's appropriate for its purpose (measuring classifier
accuracy), and you should describe it that way. It becomes a "full" ABM with:
- environment: resource sites / roosts (agents return; bounded movement),
- interactions: conspecific attraction (storks forage and migrate in groups),
- adaptive behaviour: state switching that depends on time of day or energy.
Your earlier ABM work (Ottawa publication, UvA courses) is where you can show
you know these richer forms.

## Topics

[[Agent-based models]] · [[Behaviour classification]] · [[Markov chain]]
