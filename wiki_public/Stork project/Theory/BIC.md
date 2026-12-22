---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/2-core]
---
# BIC

From [[Theory 07a - Proofs for note 7]] (section: 8. BIC)

**Formula.** $\text{BIC} = -2\hat\ell + p\ln N$; choose the model with the smallest BIC.
**Where it comes from (Laplace approximation, sketch with all steps):**
1. The evidence for a model is $p(\text{data}) = \int L(\theta)\,\pi(\theta)\,d\theta$ (likelihood
   averaged over a prior $\pi$).
2. Near the MLE, a second-order Taylor expansion ([[Theory 01a - Proofs for note 1|1a Section 0]]) of $\ell = \log L$:
   $\ell(\theta) \approx \hat\ell - \frac12(\theta - \hat\theta)^\top H(\theta - \hat\theta)$, where $H$ (the negative second
   derivative matrix) grows like $N$: $H \approx N\,\bar H$.
3. Then $L(\theta) \approx e^{\hat\ell}e^{-\frac12(\theta - \hat\theta)^\top H(\theta - \hat\theta)}$, a Gaussian bump. Its integral is
   $e^{\hat\ell}(2\pi)^{p/2}\det(H)^{-1/2}$, and $\det(H) = N^p\det(\bar H)$.
4. Taking logs (and treating the prior as roughly constant near $\hat\theta$):
   $\log p(\text{data}) \approx \hat\ell - \frac p2\ln N + \text{(terms that don't grow with } N)$.
5. Multiply by $-2$: $-2\log p(\text{data}) \approx -2\hat\ell + p\ln N = \text{BIC}$.

**Parameter count** for a 1-D GMM with $K$ components: $K$ means + $K$ variances +
$(K - 1)$ free weights (the last is fixed by $\sum\pi_j = 1$) $= 3K - 1$. For $K = 3$: 8.
