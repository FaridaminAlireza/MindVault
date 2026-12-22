---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
part_of: "[[Theory 09a - Proofs for note 9]]"
tags: [stork-project/theory, level/3-advanced]
---
# Block bootstrap

From [[Theory 09a - Proofs for note 9]] (section: 5. Block bootstrap)

**Recipe.** Resample **whole days** with replacement, recompute the statistic,
repeat many times; the spread of the recomputed values estimates its
standard error.
**Why whole days.**
1. The bootstrap principle: the resampled data stand in for new data from the
   same process, so the spread of the resampled statistic approximates its
   true sampling variability.
2. That only works if resampling keeps the dependence structure. Within a day,
   steps are autocorrelated (Section 4); resampling single steps would make them
   independent, so by Section 4 it would underestimate the variance by a factor
   of about $\frac{1+\rho}{1-\rho}$.
3. Whole days keep each day's internal autocorrelation. Days are much longer
   than bouts (the correlation time), so days are nearly independent of each
   other, which is what the bootstrap needs. ∎

## Topics

[[Bootstrap and confidence intervals]] · [[Variance and standard deviation (topic)]]
