---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11_multi_agent_interaction.md
part_of: "[[Theory 11 - Multi-agent interaction]]"
tags: [stork-project/theory, level/2-core]
---
# The environment - logistic regeneration with depletion

From [[Theory 11 - Multi-agent interaction]] (section: 2. The environment: logistic regeneration with depletion)

For patch $p$ with resource $R_p \in [0,1]$ and $n_p$ foragers:
$$
R_p(t+1) = R_p(t) + \underbrace{g\,R_p(1-R_p)}_{\text{logistic regrowth}} - \underbrace{c\,n_p R_p}_{\text{consumption}}
$$
- With no foragers, $R_p \to 1$ (carrying capacity).
- With $n$ foragers staying, the equilibrium is $R^* = 1 - \frac{c\,n}{g}$ (when
  $cn < g$), else 0: **the more storks, the poorer the patch**. That's
  competition.
- Small $R_p$ also regrows slowly (the $R_p$ factor): overexploited patches
  recover slowly, a classic consumer–resource feature.

## Topics

[[Agent-based models]]
