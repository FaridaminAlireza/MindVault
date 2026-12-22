---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
tags: [stork-project/theory, hub]
---
# Theory 07 - Statistical classification

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/7_statistical_classification.md` · Proofs: [[Theory 07a - Proofs for note 7]]

**7 · Statistical classification (`classify/`)**

How behaviour states are defined from step lengths (and turning angles), and
how the per-state distributions that calibrate the ABM are fitted.

## Sections

- [[Step and turn distributions (gamma, Weibull, von Mises)]]
- [[Fitting - maximum likelihood (MLE)]]
- [[Truncated likelihood (why the rule-based foraging fit failed)]]
- [[Gaussian mixture model (GMM) on log step length]]
- [[Agreement between methods - Cohen's kappa]]
- [[PCA (principal component analysis)]]
- [[Feature validity (a methodological lesson)]]

## Try it

```python
import numpy as np
from scipy import stats
from sklearn.mixture import GaussianMixture
rng = np.random.default_rng(0)
d = np.r_[stats.gamma.rvs(1.5, scale=2.5, size=6000, random_state=1),
          stats.gamma.rvs(1.5, scale=23, size=3500, random_state=2),
          stats.gamma.rvs(1.2, scale=990, size=1000, random_state=3)]
u = np.log10(d + 1)[:, None]
for K in (1, 2, 3, 4):
    print(K, GaussianMixture(K, n_init=3, random_state=0).fit(u).bic(u).round())
g = GaussianMixture(3, n_init=3, random_state=0).fit(u)
r = g.predict_proba(u)                       # responsibilities
# truncated vs naive fit of the middle state:
mid = d[(d >= 15) & (d < 1000)]
stats.gamma.fit(mid, floc=0)                 # biased: ignores truncation
```

## Interview questions

- Why gamma/Weibull for steps and von Mises for turns?
- What does κ mean? What is $\bar R$?
- Why did the rule-based foraging fit fail? What is a truncated likelihood?
- Explain EM in two sentences. What is a responsibility?
- How did you choose three states?
- Why is a 1-D GMM with hard labels "just thresholds", and why is it still better?
- What are soft (weighted) fits, and why do they matter for the ABM?
- Why kappa and not raw agreement?
- What do PC1 and PC2 mean?

## Topics

[[Agent-based models]] · [[Behaviour classification]] · [[Circular statistics]] · [[Maximum likelihood]] · [[Mixture models and EM]] · [[Principal component analysis]]
