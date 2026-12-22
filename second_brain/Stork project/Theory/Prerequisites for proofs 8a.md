---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
part_of: "[[Theory 08a - Proofs for note 8]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 8a

From [[Theory 08a - Proofs for note 8]] (section: 0. Prerequisites (review))

- **The chain used throughout** (GMM, 5-min steps, states R = resting,
  F = foraging, T = travelling; DATA_SUMMARY "Behaviour classification: GMM"):
  $$P = \begin{pmatrix}P_{RR}&P_{RF}&P_{RT}\\P_{FR}&P_{FF}&P_{FT}\\P_{TR}&P_{TF}&P_{TT}\end{pmatrix} = \begin{pmatrix}0.807&0.170&0.024\\0.302&0.639&0.059\\0.050&0.288&0.661\end{pmatrix},$$
  $P_{ij} = P(z_{t+1} = j\mid z_t = i)$. Each row sums to 1 (up to rounding: the printed
  rows sum to 1.001, 1.000, 0.999; computations below re-normalise them).
- **Law of total probability:** if $B_1, B_2, \dots$ split all possibilities into
  non-overlapping cases, $P(A) = \sum_lP(A\mid B_l)\,P(B_l)$. Conditioned on $C$ too:
  $P(A\mid C) = \sum_lP(A\mid B_l, C)\,P(B_l\mid C)$.
- **Markov property:** the next state depends only on the current one:
  $P(z_{t+1}\mid z_t, z_{t-1}, \dots) = P(z_{t+1}\mid z_t)$.
- **Matrix product:** $(AB)_{ij} = \sum_lA_{il}B_{lj}$; a row vector times a matrix:
  $(\mathbf v^\top P)_j = \sum_iv_iP_{ij}$.
- **Geometric series and its derivative** ($\lvert q\rvert < 1$): $\sum_{\ell\ge0}q^\ell = \frac{1}{1-q}$;
  differentiating term by term, $\sum_{\ell\ge1}\ell q^{\ell-1} = \frac{d}{dq}\frac{1}{1-q} = \frac{1}{(1-q)^2}$.
- **Ergodic theorem for Markov chains** (stated, not proved): for a finite chain
  that can reach every state from every state (irreducible) and doesn't cycle
  with a fixed period (aperiodic), the stationary distribution $\boldsymbol\pi$ is unique
  and the long-run fraction of time in state $i$ tends to $\pi_i$.

## Topics

[[Derivative]] · [[Markov chain]] · [[Mixture models and EM]]
