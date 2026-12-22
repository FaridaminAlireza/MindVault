---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/2-core]
---
# KS statistic and AIC (definitions, why they're used)

From [[Theory 07a - Proofs for note 7]] (section: 4. KS statistic and AIC (definitions, why they're used))

- **KS distance:** $D = \sup_x\lvert F_N(x) - F(x)\rvert$, the largest vertical gap between the
  empirical CDF $F_N$ and the fitted CDF $F$: an effect size between 0 and 1.
  Its p-value depends on $\sqrt N\,D$, so with $N \sim 10^5$ even $D = 0.01$ gives
  $\sqrt N D \approx 3$ and a tiny p-value. That's why the project reports $D$, not p.
- **AIC** $= 2p - 2\hat\ell$ ($p$ = number of parameters): the $-2\hat\ell$ part rewards fit, $2p$
  penalises complexity; it estimates out-of-sample fit (lower = better).

## Topics

[[Hypothesis tests and p-values]]
