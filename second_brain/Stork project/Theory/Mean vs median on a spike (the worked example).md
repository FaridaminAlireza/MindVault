---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/1-foundation]
---
# Mean vs median on a spike (the worked example)

From [[Theory 02a - Proofs for note 2]] (section: 7. Mean vs median on a spike (the worked example))

![[median_vs_mean_spike.png|560]]
*Figure: The worked example x = [0, 0, 0, 50, 0, 0, 0]: the window-5 median returns all zeros (the spike is never the middle value), while the moving average spreads it into five samples of 10 (zero-padded ends).*

*Uses: convolution ([[Theory 03 - Convolution and LTI systems|note 3]]).*

**Moving average** with $h[m] = \frac{1}{2k+1}$ for $m = -k..k$, applied to a spike
$s[n] = A\,\delta[n - n_0]$ (height $A$ at $n_0$, 0 elsewhere):
1. Convolution ([[Theory 03a - Proofs for note 3|3a Section 1]] form): $y[n] = \sum_m h[m]\,s[n - m] = \sum_m h[m]\,A\,\delta[n - m - n_0]$.
2. $\delta[n - m - n_0] = 1$ only when $m = n - n_0$; every other term is 0.
3. So $y[n] = A\,h[n - n_0]$, which is $\frac{A}{2k+1}$ when $\lvert n - n_0\rvert \le k$ and 0 otherwise:
$$
y[n] = \begin{cases} \frac{A}{2k+1} & \lvert n - n_0\rvert \le k \\ 0 & \text{otherwise}\end{cases}
$$
So a spike of height 50 with $k = 2$ becomes **10 on 5 samples**: smeared, not
removed ([[Theory 02 - Median filter and outliers|note 2]]'s example `[0,10,10,10,10,10,0]` with zero-padded edges).
Total "mass" is conserved: $5 \times 10 = 50$ (DC gain 1).

**Median:** by Corollary 2a, the output is 0 everywhere. ∎

## Topics

[[Convolution]]
