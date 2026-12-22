---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11_multi_agent_interaction.md
part_of: "[[Theory 11 - Multi-agent interaction]]"
tags: [stork-project/theory, level/2-core]
---
# Interacting agents - consequences for the experiment design

From [[Theory 11 - Multi-agent interaction]] (section: 7. Consequences for the experiment design)

- **Agents are no longer independent:** they share patches. The unit of
  independence for confidence intervals becomes the **replicate environment**
  (a full run with its own seed), not the agent ([[Theory 09 - Evaluation and uncertainty|note 9]], pseudo-replication).
- **Truth is still known**, so the Day 8 accuracy machinery works unchanged.
- **Hypothesis to test:** longer, distance-determined flights and aggregation
  make travel bouts more regular and longer, so **the sampling-interval bias
  shrinks** compared with the memoryless model, moving towards the real-data
  result (≈ half the simulated bias).

## Topics

[[Agent-based models]] · [[Bootstrap and confidence intervals]]
