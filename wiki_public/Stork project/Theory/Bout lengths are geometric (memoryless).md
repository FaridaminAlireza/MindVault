---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
part_of: "[[Theory 08 - Markov chains and agent-based models]]"
tags: [stork-project/theory, level/2-core]
---
# Bout lengths are geometric (memoryless)

From [[Theory 08 - Markov chains and agent-based models]] (section: 3. Bout lengths are geometric (memoryless))

Stay in state $i$ with probability $q = P_{ii}$ each step. The bout length $L$ (in steps):

$$
P(L = \ell) = (1-q)\,q^{\ell-1}, \qquad \mathbb E[L] = \frac{1}{1-q}, \qquad P(L \ge \ell) = q^{\ell-1}
$$

| State | $q$ | Mean bout | Mean bout (5-min steps) |
|---|---|---|---|
| R | 0.807 | 5.18 steps | **25.9 min** |
| F | 0.639 | 2.77 steps | **13.9 min** |
| T | 0.661 | 2.95 steps | **14.8 min** |

### Memoryless

**Memoryless:** the chance a bout ends next step doesn't depend on how long it has lasted.

Consequence: long bouts are **exponentially rare**. For travel,

$$P(L \ge 12 \text{ steps} = 60\text{ min}) = 0.661^{11} \approx 1\%$$

### Limitation

> **This is the key limitation found on Day 9.** Real stork travel has a **heavy tail** (hours-long migration flights; longest 400 min; 23.5 % of travel time in bouts ≥ 60 min, vs 3.7 % in the simulation). A geometric distribution can't produce that.

**Fix (if extended):** a **semi-Markov** model, where bout lengths come from an explicit distribution (e.g. a mixture of short local flights and long migration flights) instead of from $q$.

## Topics

[[Agent-based models]] · [[Markov chain]]
