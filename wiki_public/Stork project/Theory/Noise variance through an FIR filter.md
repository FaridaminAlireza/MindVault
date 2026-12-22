---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/3a_proofs_convolution.md
part_of: "[[Theory 03a - Proofs for note 3]]"
tags: [stork-project/theory, level/3-advanced]
---
# Noise variance through an FIR filter

From [[Theory 03a - Proofs for note 3]] (section: 6. Noise variance through an FIR filter: $\sigma^2\sum h^2$)

**Set-up.** Input white noise: $\mathbb E[s[n]] = 0$, $\operatorname{Var}(s[n]) = \sigma^2$, and different
samples uncorrelated: $\mathbb E[s[n]\,s[m]] = \sigma^2$ if $n = m$, else 0.
**Proof.**
1. Output: $y[n] = \sum_m h[m]\,s[n-m]$ (Section 1 form).
2. Mean: $\mathbb E[y[n]] = \sum_m h[m]\,\mathbb E[s[n-m]] = 0$ (linearity), so $\operatorname{Var}(y[n]) = \mathbb E[y[n]^2]$.
3. Square the sum by writing it as a product of two copies with different
   indices:
   $$y[n]^2 = \Big(\sum_m h[m]s[n-m]\Big)\Big(\sum_l h[l]s[n-l]\Big) = \sum_m\sum_l h[m]h[l]\,s[n-m]\,s[n-l].$$
4. Take expectations (linearity; the $h$ values are constants):
   $$\mathbb E[y[n]^2] = \sum_m\sum_l h[m]h[l]\,\mathbb E\big[s[n-m]\,s[n-l]\big].$$
5. $\mathbb E[s[n-m]\,s[n-l]] = \sigma^2$ if $n - m = n - l$, i.e. $m = l$, else 0. So only the
   terms with $l = m$ survive:
   $$\mathbb E[y[n]^2] = \sum_m h[m]h[m]\,\sigma^2 = \sigma^2\sum_m h[m]^2. \qquad\blacksquare$$

**Check:** 5-point MA: $\sum h^2 = 5\times\frac{1}{25} = 0.2$ (noise variance cut to 20 %);
SG: $\frac{9 + 144 + 289 + 144 + 9}{35^2} = \frac{595}{1225} = 0.486$ (48.6 %).

## Topics

[[Variance and standard deviation (topic)]]
