---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11_multi_agent_interaction.md
part_of: "[[Theory 11 - Multi-agent interaction]]"
tags: [stork-project/theory, level/2-core]
---
# Leaving a patch - a giving-up rule

From [[Theory 11 - Multi-agent interaction]] (section: 3. Leaving a patch: a giving-up rule)

$$
p_{\text{leave}} = p_0 + (1-p_0)\,(1-R_p)^{\gamma}
$$
Rich patch ($R_p \approx 1$): leave rarely, at base rate $p_0$. Depleted patch: leave
almost surely. This is a simple version of the **marginal value theorem**
(Charnov 1976): leave when the local gain rate drops below what's expected
elsewhere. **Consequence:** foraging bouts are **no longer geometric**. Their
length depends on patch quality and on how many others are there.

## Topics

[[Agent-based models]]
