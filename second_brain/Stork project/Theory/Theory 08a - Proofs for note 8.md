---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
tags: [stork-project/theory, hub]
---
# Theory 08a - Proofs for note 8

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md` · Main note: [[Theory 08 - Markov chains and agent-based models]]

**8a · Proofs for notes 8 and 10 (Markov chains, bouts, CRW, HMM forward algorithm)**

Uses [[Theory 05a - Proofs for note 5|5a Section 5]] (CRW displacement), [[Theory 07a - Proofs for note 7|7a Section 3]] (von Mises mean cosine).
Every proof writes out each step, followed by a numeric check.

## Sections

- [[Prerequisites for proofs 8a]]
- [[Multi-step transitions (Chapman–Kolmogorov)]]
- [[Stationary distribution]]
- [[Bout lengths are geometric]]
- [[Share of time spent in long bouts (length-biased sampling)]]
- [[Correlated random walk]]
- [[HMM forward algorithm (note 10)]]

## Exercises

1. Compute $P^3$ for the GMM matrix and read off the probability of being in
   T three steps after R.
2. Verify Section 4's closed form numerically for $q = 0.618$, $L_0 = 6$.

## Topics

[[Agent-based models]] · [[Circular statistics]] · [[Hidden Markov models]] · [[Markov chain]] · [[Mixture models and EM]] · [[Random walk]]
