---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/9_evaluation_and_uncertainty.md
tags: [stork-project/theory, hub]
---
# Theory 09 - Evaluation and uncertainty

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/9_evaluation_and_uncertainty.md` · Proofs: [[Theory 09a - Proofs for note 9]]

**9 · Evaluation and uncertainty (`experiments/`, `real_experiment/`)**

How the classifiers are scored, how certain the results are, and what can and
can't be concluded from 20 simulated agents and 4 real storks.

## Sections

- [[Confusion matrix and per-class scores]]
- [[Defining truth for a coarse step]]
- [[Bout detection, and why a high score can mislead]]
- [[Downsampling phases]]
- [[Confidence intervals - what is the unit of independence]]
- [[Four real storks - what can be concluded]]
- [[Real data have no labels - two substitutes]]
- [[Caveat on the 5-min ranking]]
- [[Sampling interval findings summary]]

## Try it

```python
import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, cohen_kappa_score
y  = np.array([0,0,0,0,0,0,1,1,1,2])         # truth: R R R R R R F F F T
yh = np.array([0,0,0,0,0,0,1,1,1,1])         # travel missed
(y == yh).mean(), f1_score(y, yh, average="macro")   # 0.9 accuracy, low macro-F1
# block bootstrap over days (sketch)
rng = np.random.default_rng(0)
daily_shift = rng.normal(-1.8, 1.0, 300)     # e.g. per-day travel-share shifts
boots = [rng.choice(daily_shift, daily_shift.size).mean() for _ in range(2000)]
np.percentile(boots, [2.5, 97.5])
```

## Interview questions

- Why macro-F1 in addition to accuracy?
- How do you define the true state of a 60-min step? Does the choice matter?
- Why can a high bout-detection score be misleading?
- What is pseudo-replication? What's your unit of independence?
- What can you conclude from 4 birds, and what can't you?
- How would you put a confidence interval on a real-data result?
- Is the GMM better than the rules? (Careful answer: Section 8.)

## Topics

[[Bootstrap and confidence intervals]]
