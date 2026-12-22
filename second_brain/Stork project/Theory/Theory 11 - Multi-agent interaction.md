---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/11_multi_agent_interaction.md
tags: [stork-project/theory, hub]
---
# Theory 11 - Multi-agent interaction

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/11_multi_agent_interaction.md` · Proofs: [[Theory 11a - Proofs for note 11]]

**11 · Multi-agent interaction in the ABM**

Theory for the extension in `docs/ABM_INTERACTION_BRIEF.md`. Builds on [[Theory 08 - Markov chains and agent-based models|note 8]].

## Sections

- [[From independent agents to interacting agents]]
- [[The environment - logistic regeneration with depletion]]
- [[Leaving a patch - a giving-up rule]]
- [[Choosing where to go - a weighted (softmax-like) choice]]
- [[Emergent flight durations (why this targets the bout-length tail)]]
- [[Bounded movement (home range)]]
- [[Interacting agents - consequences for the experiment design]]
- [[ODD additions for the interaction model]]
- [[Interaction model verification checks]]

## Try it

```python
import numpy as np
g, c = 0.05, 0.02
for n in (0, 1, 3, 5):
    R = 1.0
    for _ in range(500):
        R = np.clip(R + g*R*(1-R) - c*n*R, 0, 1)
    print(n, round(R, 3), "theory", max(0, 1 - c*n/g))
# target choice
R = np.array([1, .5, .9]); n = np.array([0, 4, 1]); d = np.array([2., 1., 6.])
for alpha in (0, 1, 3):
    w = R * (1 + alpha*n) * np.exp(-d/3); print(alpha, (w/w.sum()).round(2))
```

## Interview questions

- What makes your model a multi-agent system now?
- Direct vs indirect interaction: examples from your model?
- What positive and negative feedbacks are there, and what do they produce?
- Why are flight durations no longer geometric?
- Why does the unit of independence change, and what do you use instead?
- What does the interaction model still not explain? (Migration, the daily cycle.)

## Topics

[[Agent-based models]]
