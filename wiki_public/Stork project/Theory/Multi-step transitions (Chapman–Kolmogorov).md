---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
part_of: "[[Theory 08a - Proofs for note 8]]"
tags: [stork-project/theory, level/3-advanced]
---
# Multi-step transitions (Chapman–Kolmogorov)

From [[Theory 08a - Proofs for note 8]] (section: 1. Multi-step transitions: $P^n$ (Chapman–Kolmogorov))

**Claim.** $P(z_{t+n} = j\mid z_t = i) = (P^n)_{ij}$.
**Proof for $n = 2$.**
1. Split on the intermediate state $z_{t+1} = l$ (law of total probability,
   conditioned on $z_t = i$):
   $P(z_{t+2} = j\mid z_t = i) = \sum_lP(z_{t+2} = j\mid z_{t+1} = l, z_t = i)\,P(z_{t+1} = l\mid z_t = i)$.
2. Markov property: $P(z_{t+2} = j\mid z_{t+1} = l, z_t = i) = P(z_{t+2} = j\mid z_{t+1} = l) = P_{lj}$.
3. And $P(z_{t+1} = l\mid z_t = i) = P_{il}$. So the sum is $\sum_lP_{il}P_{lj} = (P^2)_{ij}$.
**General $n$ (induction):** if it holds for $n$, split on $z_{t+n}$ the same way:
$P(z_{t+n+1} = j\mid z_t = i) = \sum_l(P^n)_{il}P_{lj} = (P^{n+1})_{ij}$. ∎

**Check:** $P(z_{t+2} = T\mid z_t = R) = P_{RR}P_{RT} + P_{RF}P_{FT} + P_{RT}P_{TT}$
$= 0.807(0.024) + 0.170(0.059) + 0.024(0.661) = 0.0194 + 0.0100 + 0.0159 = 0.045$ ✓
(matrix power gives 0.0452).
**Corollary.** A chain observed every $M$ steps is again a Markov chain, with
matrix $P^M$ (e.g. $P^{12}$ for 60-min sampling of a 5-min chain).

## Topics

[[Markov chain]]
