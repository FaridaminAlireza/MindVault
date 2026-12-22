---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
part_of: "[[Theory 08a - Proofs for note 8]]"
tags: [stork-project/theory, level/2-core]
---
# Stationary distribution

From [[Theory 08a - Proofs for note 8]] (section: 2. Stationary distribution)

**Definition.** $\boldsymbol\pi = (\pi_R, \pi_F, \pi_T)$ is stationary if $\boldsymbol\pi^\top P = \boldsymbol\pi^\top$ and $\sum_i\pi_i = 1$.
**Claim.** If $z_0 \sim \boldsymbol\pi$, then every $z_t \sim \boldsymbol\pi$.
**Proof.**
1. $P(z_1 = j) = \sum_iP(z_1 = j\mid z_0 = i)P(z_0 = i) = \sum_i\pi_iP_{ij} = (\boldsymbol\pi^\top P)_j = \pi_j$.
2. So $z_1 \sim \boldsymbol\pi$; repeating the argument from $z_1$ to $z_2$, and so on, gives every
   $z_t \sim \boldsymbol\pi$ (induction). ∎

So starting each simulated day from $\boldsymbol\pi$ needs no burn-in.
**Computing it.** Write $\boldsymbol\pi^\top P = \boldsymbol\pi^\top$ column by column:
- column R: $0.807\pi_R + 0.302\pi_F + 0.050\pi_T = \pi_R$,
- column F: $0.170\pi_R + 0.639\pi_F + 0.288\pi_T = \pi_F$,
- column T: $0.024\pi_R + 0.059\pi_F + 0.661\pi_T = \pi_T$.

Because each row of $P$ sums to 1, the three equations add up to
$\pi_R + \pi_F + \pi_T = \pi_R + \pi_F + \pi_T$: one of them is redundant. Keep two of
them and add $\pi_R + \pi_F + \pi_T = 1$; solving gives
$$\boldsymbol\pi = (0.559,\ 0.342,\ 0.099).$$
Check: $\boldsymbol\pi^\top P$ returns $(0.559, 0.342, 0.099)$ ✓. All entries of $P$ are positive, so
the chain is irreducible and aperiodic: $\boldsymbol\pi$ is unique and gives the long-run
time shares (56 % resting, 34 % foraging, 10 % travelling).
**Mixing:** every row of $P^{12}$ is already close to $\boldsymbol\pi$:
(0.560, 0.341, 0.098), (0.558, 0.342, 0.099), (0.550, 0.345, 0.104). After one
hour, the chain has almost forgotten where it started.
