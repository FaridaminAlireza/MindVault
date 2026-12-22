---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/12_social_interaction_and_proximity.md
tags: [stork-project/theory, hub]
---
# Theory 12 - Social interaction and proximity

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/12_social_interaction_and_proximity.md` · Proofs: [[Theory 12a - Proofs for note 12]]

**12 · Social interaction from tracking data: proximity, synchrony, leadership**

Can we measure how close storks are, how that changes, and whether they
**interact** (move together, follow each other), from GPS data? Theory, prior
work, advantages for this project, and a feasibility plan.

## Sections

- [[Social interaction - what this dataset allows]]
- [[Static vs dynamic interaction]]
- [[Dyadic interaction measures]]
- [[Proximity is not interaction - null models]]
- [[Detecting siblings from the data]]
- [[Interaction measures also suffer from the sampling interval]]
- [[Social interaction - prior work]]
- [[Social interaction extension - advantages]]
- [[Social interaction - limitations]]
- [[Social interaction - feasibility check]]

## Try it

```python
import numpy as np
rng = np.random.default_rng(0)
# two correlated walkers: b follows a with lag 2 steps and noise
T = 2000; head = np.cumsum(rng.vonmises(0, 2, T))
va = np.c_[np.cos(head), np.sin(head)]
vb = np.roll(va, 2, axis=0) + 0.3*rng.standard_normal((T, 2))
vb /= np.linalg.norm(vb, axis=1, keepdims=True)
lags = range(-6, 7)
C = [np.mean((va * np.roll(vb, -k, axis=0)).sum(1)) for k in lags]
list(lags)[int(np.argmax(C))]        # 2 -> a leads by 2 steps
```

## Interview questions

- Static vs dynamic interaction?
- Why is proximity not proof of interaction? What null model would you use?
- How does DI work? What do its two components measure?
- How do you find who leads, and why can't you do it at 5-min resolution?
- How would you detect siblings without metadata?
- What has the MPI group already shown about social behaviour in storks, and
  what could your analysis add?
- How does the sampling interval affect interaction estimates?

## References

- Flack A, Nagy M, Fiedler W, Couzin ID, Wikelski M (2018) From local
  collective behavior to global migratory patterns in white storks.
  *Science* 360:911–914. doi:10.1126/science.aap7781
- Brønnvik H et al. (2024) social route preference in white storks (see MPI
  press release "Storks fly with a little help from their friends").
- Flack group (2023) *Proc. R. Soc. B*, doi:10.1098/rspb.2023.1268 (delayed
  migration and social information).
- Rogerson K (2020) *Storks on the move*. PhD thesis, University of East Anglia.
- Long JA, Nelson TA, Webb SL, Gee KL (2014) A critical examination of
  indices of dynamic interaction for wildlife telemetry studies.
  *J. Anim. Ecol.* 83(5).
- Long JA, Nelson TA (2013) Measuring dynamic interaction in movement data.
  *Transactions in GIS*.
- Kenward RE et al.: coefficient of sociality $C_s$ (original reference
  listed in the `wildlifeDI` documentation).
- Nagy M, Ákos Z, Biro D, Vicsek T (2010) Hierarchical group dynamics in
  pigeon flocks. *Nature* 464:890–893.
- R package `wildlifeDI` (Long), CRAN.

## Topics

[[Hypothesis tests and p-values]] · [[Sampling interval]]
