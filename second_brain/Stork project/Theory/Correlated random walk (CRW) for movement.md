---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# Correlated random walk (CRW) for movement

From [[Theory 08 - Markov chains and agent-based models]] (section: 4. Correlated random walk (CRW) for movement)

![[crw_kappa.png|560]]
*Figure: Correlated random walks with von Mises turning angles: κ = 0 is a simple random walk that stays near the start (like a resting bird's GPS jitter), κ = 1 wanders (foraging-like), κ = 5 is directed (travel-like).*

Given the state $z_t$:
$$
d_t \sim \text{Gamma}(k_{z_t}, \theta_{z_t}), \qquad
\phi_{\text{turn},t} \sim \text{vonMises}(\mu_{z_t}, \kappa_{z_t})
$$
$$
\beta_{t+1} = \beta_t + \phi_{\text{turn},t} \ \ (\text{heading}), \qquad
\mathbf p_{t+1} = \mathbf p_t + d_t\,(\sin\beta_{t+1}, \cos\beta_{t+1})
$$
(compass convention: east = sin, north = cos). "Correlated" because the heading
persists: the new direction is the old one plus a turn. $\kappa = 0$ (resting)
gives a **simple** random walk (no persistence), matching GPS jitter of a
still bird. The combination of a Markov state chain and state-dependent CRW is
a **state-switching CRW**, the generating model behind a hidden Markov model
([[Theory 10 - Movement ecology context|note 10]]).

## Topics

[[Agent-based models]] · [[Hidden Markov models]] · [[Markov chain]] · [[Random walk]]
