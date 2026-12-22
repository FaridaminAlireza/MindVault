---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
part_of: "[[Theory 06a - Proofs for note 6]]"
tags: [stork-project/theory, level/2-core]
---
# Permutation p-value - why +1

From [[Theory 06a - Proofs for note 6]] (section: 6. Permutation (null-model) p-value: why "+1")

**Claim.** If, under the null hypothesis, the observed statistic $T_0$ and the
$n$ null statistics $T_1, \dots, T_n$ are exchangeable (and have no ties), then
$$p = \frac{1 + \#\{i \ge 1: T_i \ge T_0\}}{n + 1}$$
satisfies $P(p \le \alpha) \le \alpha$ for every $\alpha$: it never rejects too often.
**Proof.**
1. Let $\rho$ be the rank of $T_0$ from the top among all $n + 1$ values ($\rho = 1$: largest).
   Then $\#\{i \ge 1: T_i \ge T_0\} = \rho - 1$, so $p = \frac{\rho}{n+1}$.
2. Exchangeability: relabelling the $n + 1$ values doesn't change their joint
   distribution, so $T_0$ is equally likely to hold each rank:
   $P(\rho = r) = \frac{1}{n+1}$ for $r = 1, \dots, n+1$.
3. $p \le \alpha$ ⇔ $\rho \le \alpha(n+1)$. Let $r^* = \lfloor\alpha(n+1)\rfloor$ (largest whole number
   $\le \alpha(n+1)$). Then $P(p \le \alpha) = P(\rho \le r^*) = \frac{r^*}{n+1} \le \frac{\alpha(n+1)}{n+1} = \alpha$. ∎

Without the "+1" (i.e. $p = \rho'/n$ counting only nulls), a result with no null
above it would get $p = 0$, which overstates the evidence.
**Example:** $n = 200$ and no null reaches $T_0$: $\rho = 1$, $p = 1/201 \approx 0.005$, the
smallest possible value (a bound, not an exact p-value). The **within-day
rotation** null keeps sampling times and bout structure, so exchangeability
holds approximately for everything except the time-of-day pattern being
tested: that's why it's a fair null.

## Topics

[[Hypothesis tests and p-values]] · [[Span and rank (topic)]]
