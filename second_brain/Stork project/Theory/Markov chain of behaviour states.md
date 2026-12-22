---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# Markov chain of behaviour states

From [[Theory 08 - Markov chains and agent-based models]] (section: 1. Markov chain of behaviour states)

![[markov_states.png|560]]
*Figure: The three-state Markov chain of the simulation with the GMM-calibrated transition probabilities per 5-min step (arrow width ∝ probability). Long-run time budget: 55.9 % resting, 34.2 % foraging, 9.9 % travelling.*

States $z_t \in \{R, F, T\}$ at 5-min steps. **Markov property:** the next state
depends only on the current one,
$$
P(z_{t+1} = j \mid z_t = i, z_{t-1}, \dots) = P(z_{t+1} = j \mid z_t = i) = P_{ij}
$$
$P$ is the **transition matrix** (rows sum to 1). GMM calibration (5 min):

| from \ to | R | F | T |
|---|---|---|---|
| **R** | 0.807 | 0.170 | 0.024 |
| **F** | 0.302 | 0.639 | 0.059 |
| **T** | 0.050 | 0.288 | 0.661 |

**Multi-step transitions:** $P(z_{t+n}=j \mid z_t=i) = (P^n)_{ij}$.
E.g. diag$(P^3)$ = (0.65, 0.40, 0.33): after 15 min a travelling bird is still
travelling with probability only 0.33. (This is the probability of being in T
again after 15 min, not of having stayed in T the whole time.)

## Topics

[[Agent-based models]] · [[Markov chain]] · [[Mixture models and EM]]
