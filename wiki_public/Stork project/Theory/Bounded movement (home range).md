---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11_multi_agent_interaction.md
part_of: "[[Theory 11 - Multi-agent interaction]]"
tags: [stork-project/theory, level/2-core]
---
# Bounded movement (home range)

From [[Theory 11 - Multi-agent interaction]] (section: 6. Bounded movement (home range))

Agents now return to patches and the roost, so the area used stays bounded.
The ABM then has a **home range**, and coarse sampling of returning movement
behaves differently from sampling a drifting random walk: the displacement
over a long interval saturates at the commuting distance instead of growing
like $\sqrt{t}$ ([[Theory 05 - Resampling, interpolation and aliasing|note 5]]).

## Topics

[[Agent-based models]] · [[Interpolation]] · [[Random walk]] · [[Sampling and aliasing]]
