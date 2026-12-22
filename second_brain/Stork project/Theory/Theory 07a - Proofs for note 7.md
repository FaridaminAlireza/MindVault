---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
tags: [stork-project/theory, hub]
---
# Theory 07a - Proofs for note 7

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/7a_proofs_statistics.md` · Main note: [[Theory 07 - Statistical classification]]

**7a · Proofs for note 7 (MLE, truncation, von Mises, EM/GMM, BIC, kappa, PCA)**

Uses [[Theory 01a - Proofs for note 1|1a Section 0]] (probability review) and Section 4 (circular mean), [[Theory 04a - Proofs for note 4|4a Section 0]]
(least squares). Every proof writes out each step, followed by a numeric check.

## Sections

- [[Prerequisites for proofs 7a]]
- [[Gamma MLE]]
- [[Truncated likelihood]]
- [[Von Mises facts]]
- [[KS statistic and AIC (definitions, why they're used)]]
- [[EM for a Gaussian mixture never decreases the likelihood]]
- [[Soft (posterior-weighted) per-state fits]]
- [[Hard labels of a 1-D GMM are thresholds]]
- [[BIC]]
- [[Cohen's kappa]]
- [[PCA = eigen-decomposition of the covariance]]

## Exercises

1. Show the gamma MLE equation in Section 1 has a solution by checking the limits
   of $\log k - \psi(k)$ as $k \to 0$ and $k \to \infty$.
2. Run 3 EM iterations by hand on $u = [0, 1, 4, 5]$ and check $\ell$ increases.
3. Compute $I_1/I_0$ for κ = 1.82 and 0.63 (`scipy.special.i0, i1`).

## Topics

[[Circular statistics]] · [[Maximum likelihood]] · [[Mixture models and EM]] · [[Principal component analysis]]
