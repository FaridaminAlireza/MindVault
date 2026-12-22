---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# Verification, calibration, validation (three different things)

From [[Theory 08 - Markov chains and agent-based models]] (section: 8. Verification, calibration, validation (three different things))

| Term | Question | In this project |
|---|---|---|
| **Verification** | Does the code do what the model says? | 11 tests: shares = $\boldsymbol\pi$, transitions = $P$, steps refit to the input gammas (KS < 0.02), κ recovered |
| **Calibration** | Set parameters from data | GMM soft fits + GMM transition matrix |
| **Validation** | Does the model reproduce patterns it was **not** fitted to? | rule-based time budget: real 64.7 / 31.1 / 4.3 % vs simulated 64.8 / 30.9 / 4.3 %; step distribution over 5 orders of magnitude |

Validating against a pattern the model never saw is what makes the check
convincing.

## Topics

[[Agent-based models]] · [[Markov chain]] · [[Mixture models and EM]]
