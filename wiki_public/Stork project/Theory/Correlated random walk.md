---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
part_of: "[[Theory 08a - Proofs for note 8]]"
tags: [stork-project/theory, level/2-core]
---
# Correlated random walk

From [[Theory 08a - Proofs for note 8]] (section: 5. Correlated random walk)

**Model.** Heading recursion $\beta_{t+1} = \beta_t + \phi_{\text{turn},t}$ (turns from a von Mises with
mean 0, concentration $\kappa$), position update by step $d_t$ along $\beta_{t+1}$:
$\mathbf x_{t+1} = \mathbf x_t + d_t(\sin\beta_{t+1}, \cos\beta_{t+1})$ (east, north).
Its displacement statistics are [[Theory 05a - Proofs for note 5|5a Section 5.2]] with $c = \mathbb E[\cos\phi_{\text{turn}}] = I_1(\kappa)/I_0(\kappa)$
([[Theory 07a - Proofs for note 7|7a Section 3]]). With $\kappa = 0$, $I_1(0) = 0$, so $c = 0$: a simple random walk (resting
jitter). ∎

## Topics

[[Circular statistics]] · [[Markov chain]] · [[Random walk]] · [[Recursion]]
