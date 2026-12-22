---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
tags: [stork-project/theory, hub]
---
# Theory 09a - Proofs for note 9

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/9a_proofs_evaluation.md` · Main note: [[Theory 09 - Evaluation and uncertainty]]

**9a · Proofs for note 9 (F1, chance levels, confidence intervals, pseudo-replication)**

Uses [[Theory 01a - Proofs for note 1|1a Section 0]] (probability review), [[Theory 06a - Proofs for note 6|6a Section 6]] (permutation p-values).
Every proof writes out each step, followed by a numeric check.

## Sections

- [[Prerequisites for proofs 9a]]
- [[F1 is a harmonic mean, so it punishes the weaker of P and R]]
- [[Chance levels - why accuracy misleads]]
- [[Confidence interval across agents]]
- [[Pseudo-replication - autocorrelation inflates the variance of a mean]]
- [[Block bootstrap]]
- [[All four birds agree - a sign test]]

## Exercises

1. Show $F1 \ge \min(P, R)$ as well, so F1 lies between $\min$ and $2\min$.
2. Simulate an AR(1) series with $\rho = 0.5$ and compare the variance of its
   mean with $\sigma^2/n$ and with Section 4's formula.

## Topics

[[Bootstrap and confidence intervals]] · [[Fourier series]] · [[Hypothesis tests and p-values]] · [[Variance and standard deviation (topic)]]
