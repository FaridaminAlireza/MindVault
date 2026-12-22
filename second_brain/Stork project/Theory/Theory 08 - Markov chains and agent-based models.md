---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/8_markov_chains_and_abm.md
tags: [stork-project/theory, hub]
---
# Theory 08 - Markov chains and agent-based models

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/8_markov_chains_and_abm.md` · Proofs: [[Theory 08a - Proofs for note 8]]

**8 · Markov chains and agent-based modelling (`simulation/`)**

Two parts: the **maths** of the simulator (Markov chains, correlated random
walks), and the **modelling standards** ecologists use to describe and check
an agent-based model (ABM). You need both for interviews in ecology groups.

---

### Part A: the maths

## Sections

- [[Markov chain of behaviour states]]
- [[Stationary distribution (long-run time budget)]]
- [[Bout lengths are geometric (memoryless)]]
- [[Correlated random walk (CRW) for movement]]
- [[Reproducible random streams (seeds)]]
- [[What makes something an ABM]]
- [[The ODD protocol (standard in ecology)]]
- [[Verification, calibration, validation (three different things)]]
- [[Pattern-oriented modelling (POM)]]
- [[Stochasticity, replicates and sensitivity]]

## Try it

```python
import numpy as np
P = np.array([[.807,.170,.024],[.302,.639,.059],[.050,.288,.661]])
w, v = np.linalg.eig(P.T); pi = np.real(v[:, np.argmin(abs(w-1))]); pi/pi.sum()
1/(1-np.diag(P))*5                        # mean bouts in minutes
np.linalg.matrix_power(P, 12)             # 60-min transition matrix
# memorylessness: share of travel time in bouts >= 12 steps
q = .661; L = np.arange(1, 500); p = (1-q)*q**(L-1)
(L[L>=12]*p[L>=12]).sum() / (L*p).sum()   # ~5 %: real storks 23.5 %
```

## Interview questions

- What is the Markov property? What is a stationary distribution, and how do
  you compute it?
- Why are bout lengths geometric, and why is that a problem for storks?
- What is a correlated random walk? What does κ = 0 mean?
- Is your model really an ABM? (Honest answer + how to extend it.)
- Verification vs validation: which tests do which?
- What is ODD? What is pattern-oriented modelling?
- What would you change in the model first, and why? (Semi-Markov bouts.)

## Topics

[[Agent-based models]] · [[Markov chain]] · [[Random walk]]
