---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/12a_proofs_social_interaction.md
part_of: "[[Theory 12a - Proofs for note 12]]"
tags: [stork-project/theory, level/2-core]
---
# Ranges of interaction measures

From [[Theory 12a - Proofs for note 12]] (section: 1. Ranges of the measures)

**Prox ∈ [0, 1].** Each indicator is 0 or 1, so their sum is between 0 and $n$;
dividing by $n$ gives a value in $[0, 1]$. ∎

**$C_s$ ∈ [−1, 1].**
1. Distances are non-negative: $D_E \ge 0$, $D_O \ge 0$ (and $D_E + D_O > 0$).
2. Numerator bounds: $D_E - D_O \le D_E + D_O$ (since $D_O \ge 0$) and
   $D_E - D_O \ge -(D_E + D_O)$ (since $D_E \ge 0$).
3. Divide by $D_E + D_O > 0$: $-1 \le C_s \le 1$. ∎

$C_s = 0$ iff $D_O = D_E$ (as close as random pairs of times); $C_s \to 1$ as $D_O \to 0$
(always together); negative means avoidance.
*Example:* $D_O = 50$ m, $D_E = 2000$ m: $C_s = \frac{1950}{2050} = 0.951$.

**DI ∈ [−1, 1].**
1. $\text{DI}_\theta$ is a cosine, so $-1 \le \text{DI}_\theta \le 1$.
2. For non-negative $d_a, d_b$: $\lvert d_a - d_b\rvert \le \max(d_a, d_b) \le d_a + d_b$, so
   $0 \le \frac{\lvert d_a - d_b\rvert}{d_a + d_b} \le 1$, and therefore $0 \le \text{DI}_d \le 1$ ($= 1$ iff $d_a = d_b$).
3. A number in $[-1, 1]$ times a number in $[0, 1]$ is in $[-1, 1]$; so is a mean of such
   numbers. ∎

*Example:* bearings 30° apart, steps 100 m and 80 m:
$\text{DI}_\theta = \cos30° = 0.866$, $\text{DI}_d = 1 - \frac{20}{180} = 0.889$, product 0.770.
