---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/3-advanced]
---
# Hard labels of a 1-D GMM are thresholds

From [[Theory 07a - Proofs for note 7]] (section: 7. Hard labels of a 1-D GMM are thresholds)

**Claim.** Assigning each point to its most likely component splits the line
into intervals: the boundaries are the solutions of a quadratic equation.
**Proof.**
1. Point $u$ goes to the component with the largest $\pi_j\mathcal N_j(u)$, equivalently the
   largest $\log(\pi_j\mathcal N_j(u)) = \log\pi_j - \log\sigma_j - \frac12\log2\pi - \frac{(u - \mu_j)^2}{2\sigma_j^2}$.
2. The boundary $u^*$ between components 1 and 2 is where they are equal (the
   $\frac12\log2\pi$ cancels):
   $$\log\pi_1 - \log\sigma_1 - \frac{(u - \mu_1)^2}{2\sigma_1^2} = \log\pi_2 - \log\sigma_2 - \frac{(u - \mu_2)^2}{2\sigma_2^2}.$$
3. Expand $(u - \mu_j)^2 = u^2 - 2\mu_ju + \mu_j^2$ and collect powers of $u$:
   $$\Big(\frac{1}{2\sigma_2^2} - \frac{1}{2\sigma_1^2}\Big)u^2 + \Big(\frac{\mu_1}{\sigma_1^2} - \frac{\mu_2}{\sigma_2^2}\Big)u + \Big(\frac{\mu_2^2}{2\sigma_2^2} - \frac{\mu_1^2}{2\sigma_1^2} + \log\frac{\pi_1\sigma_2}{\pi_2\sigma_1}\Big) = 0,$$
   a **quadratic** in $u$ (linear if $\sigma_1 = \sigma_2$): at most two crossing points. ∎

With three ordered, well-separated components this gives two thresholds.
Back-transforming $d^* = 10^{u^*} - 1$ (the features are $u = \log_{10}(d + 1)$) gives
**9.7 m and 159 m** in this project.

## Topics

[[Mixture models and EM]]
