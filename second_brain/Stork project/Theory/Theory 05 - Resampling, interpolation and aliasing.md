---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/5_resampling_and_aliasing.md
tags: [stork-project/theory, hub]
---
# Theory 05 - Resampling, interpolation and aliasing

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/5_resampling_and_aliasing.md` · Proofs: [[Theory 05a - Proofs for note 5]]

**5 · Resampling, interpolation and aliasing (`clean/`, `experiments/`)**

This note covers the core of the research question:
**how does the GPS sampling interval affect behaviour classification?**

## Sections

- [[Why resample at all]]
- [[Linear interpolation onto a clock-aligned grid]]
- [[Downsampling (decimation)]]
- [[Aliasing for behaviour - what actually goes wrong]]
- [[Why the ABM makes this measurable]]
- [[Sampling interval - prediction before results]]

## Try it

```python
import numpy as np
rng = np.random.default_rng(0)
# correlated random walk, 600 steps of 30 m, von Mises kappa = 1
k = 1.0; d = 30
turn = rng.vonmises(0, k, 600); head = np.cumsum(turn)
xy = np.c_[np.cumsum(d*np.cos(head)), np.cumsum(d*np.sin(head))]
for M in (1, 3, 6, 12):
    sub = xy[::M]
    print(M, np.linalg.norm(np.diff(sub, axis=0), axis=1).mean() / M)
# metres per 5-min-equivalent: shrinks with M -> apparent speed drops
```

## Interview questions

- What does linear interpolation assume, and where is it wrong?
- Why not interpolate across nights?
- What is aliasing, and why is GPS downsampling "aliasing without an
  anti-aliasing filter"?
- If a travelling bout lasts 13 min, what fraction of bouts does 60-min
  sampling detect?
- Why can't you scale the 15 m threshold by 3 for 15-min data?
- How does the ABM turn "label stability" into "accuracy"?

## Open checks: how the project answered them (Days 8–9)

- **Thresholds at coarser rates:** both options were tested. `rules_speed`
  keeps the 5-min thresholds as **speeds**; `rules_fixed` keeps them as
  **metres per step** unchanged; `gmm` is **refitted** at each interval.
- **Truth of a coarse step (ABM):** the **dominant** true state over the
  fine steps it spans (ties → the more active state); time-budget error is
  reported as a convention-free check ([[Theory 09 - Evaluation and uncertainty|note 9]]).
- **Segments:** downsampling happens within each daily segment.
- **Phases:** **all** $M$ offsets are used, averaged within each agent.

**Result vs the Section 6 prediction.** Travelling is lost first (mean bout ~15 min),
resting survives best. The bias direction depends on the method, exactly as
Section 4 predicts: speed thresholds **under**-count travel (path shortening makes
coarse movement look slow), while unadapted metre thresholds and the
refitted GMM **over**-count it (coarse steps are long because more time
passed). Real storks show the same directions, at about half the size,
because real travel bouts have a heavy tail ([[Theory 08 - Markov chains and agent-based models|note 8]]).

## Topics

[[Agent-based models]] · [[Interpolation]] · [[Mixture models and EM]] · [[Sampling and aliasing]] · [[Sampling interval]]
