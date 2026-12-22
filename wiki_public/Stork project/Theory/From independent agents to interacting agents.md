---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11_multi_agent_interaction.md
part_of: "[[Theory 11 - Multi-agent interaction]]"
tags: [stork-project/theory, level/2-core]
---
# From independent agents to interacting agents

From [[Theory 11 - Multi-agent interaction]] (section: 1. From independent agents to interacting agents)

In the Day 7 model, each agent's track depends only on its own random draws:
$$
\text{track}_i = F(\text{parameters}, \text{seed}_i)
$$
With interaction, an agent's decisions depend on **other agents** and on a
**shared environment** they change:
$$
\text{track}_i = F\big(\text{parameters}, \text{seed}_i, \{\text{track}_j\}_{j\ne i}, \text{environment}\big)
$$
That's what makes it a **multi-agent system**: outcomes such as group sizes,
patch depletion and flight lengths are **emergent**: no single rule specifies
them.

Two kinds of interaction:
| Type | Mechanism | In this model |
|---|---|---|
| **Indirect** (via the environment, "stigmergy") | agents change a shared resource, others respond to the change | foragers deplete patches; others avoid depleted patches |
| **Direct** (agent ↔ agent) | an agent responds to other agents' presence or behaviour | social attraction: patches with more storks are more attractive |

Biologically both are realistic for white storks: they forage in groups on
fields, are attracted to other storks (local enhancement), and use social
information, including during migration.

## Topics

[[Agent-based models]]
