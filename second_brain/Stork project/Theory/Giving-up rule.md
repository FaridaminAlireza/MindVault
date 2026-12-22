---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11a_proofs_interaction_model.md
part_of: "[[Theory 11a - Proofs for note 11]]"
tags: [stork-project/theory, level/2-core]
---
# Giving-up rule

From [[Theory 11a - Proofs for note 11]] (section: 2. Giving-up rule)

**Claim.** $p_{\text{leave}}(R) = p_0 + (1 - p_0)(1 - R)^\gamma$ (with $0 \le p_0 \le 1$, $\gamma > 0$) is a probability
that rises as the patch empties.
**Proof.**
1. Endpoints: $R = 1$: $(1 - 1)^\gamma = 0$, so $p_{\text{leave}} = p_0$. $R = 0$: $(1 - 0)^\gamma = 1$, so
   $p_{\text{leave}} = p_0 + 1 - p_0 = 1$.
2. In between, $0 \le (1 - R)^\gamma \le 1$, so $p_0 \le p_{\text{leave}} \le 1$: a valid probability.
3. Derivative (chain rule, inner derivative $-1$):
   $\frac{dp_{\text{leave}}}{dR} = (1 - p_0)\cdot\gamma(1 - R)^{\gamma-1}\cdot(-1) = -\gamma(1 - p_0)(1 - R)^{\gamma-1} \le 0$.
   So leaving becomes more likely as $R$ falls. ∎

**Bout length.** If $R$ changes slowly, each step is a stay with probability
$1 - p_{\text{leave}}(R)$, so the foraging bout is geometric ([[Theory 08a - Proofs for note 8|8a Section 3]]) with mean
$\frac{1}{p_{\text{leave}}(R)}$ steps. **Example** ($p_0 = 0.05$, $\gamma = 2$):

| $R$ | $p_{\text{leave}} = 0.05 + 0.95(1 - R)^2$ | Mean bout (steps) |
|---|---|---|
| 0.9 | $0.05 + 0.95(0.01) = 0.0595$ | 16.8 |
| 0.5 | $0.05 + 0.95(0.25) = 0.2875$ | 3.5 |
| 0.1 | $0.05 + 0.95(0.81) = 0.8195$ | 1.2 |

Short in poor patches, long in rich ones. Over patches of different quality
the bout lengths are a mixture of geometrics with different means, which is
**not** geometric (heavier-tailed): one way the model departs from the Markov
baseline.

## Topics

[[Derivative]]
