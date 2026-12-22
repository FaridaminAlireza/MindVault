---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/3-advanced]
---
# Soft (posterior-weighted) per-state fits

From [[Theory 07a - Proofs for note 7]] (section: 6. Soft (posterior-weighted) per-state fits)

Fitting state $j$'s gamma by maximising $\sum_ir_{ij}\log f(d_i;\theta_j)$ (the weighted
version of Section 1, with weights $r_{ij}$) is exactly the M-step of Section 5 for a
mixture of **gammas**, with responsibilities taken from the log-normal GMM.
Every observation contributes to every state with weight $r_{ij}$, so no state is
cut off at a hard boundary and Section 2's truncation never arises. ∎

## Topics

[[Mixture models and EM]]
