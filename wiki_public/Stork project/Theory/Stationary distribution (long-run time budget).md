---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# Stationary distribution (long-run time budget)

From [[Theory 08 - Markov chains and agent-based models]] (section: 2. Stationary distribution (long-run time budget))

A distribution $\boldsymbol\pi$ that the chain keeps unchanged:
$$
\boldsymbol\pi P = \boldsymbol\pi, \qquad \sum_i \pi_i = 1
$$
i.e. $\boldsymbol\pi$ is the **left eigenvector of $P$ with eigenvalue 1**
(= eigenvector of $P^\top$). For the matrix above: **(55.9, 34.2, 9.9) %**.
The simulation gives 55.6 / 34.7 / 9.7 %: the code reproduces the theory.
(Each simulated day starts from $\boldsymbol\pi$, so there is no burn-in.)

## Topics

[[Agent-based models]] · [[Eigenvalues and eigenvectors]] · [[Markov chain]]
