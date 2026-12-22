---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/6_spectral_analysis.md
part_of: "[[Theory 06 - Spectral analysis]]"
tags: [stork-project/theory, level/3-advanced]
---
# Lomb–Scargle (irregular sampling)

From [[Theory 06 - Spectral analysis]] (section: 3. Lomb–Scargle (irregular sampling))

Lomb–Scargle fits, for each trial frequency $\omega$, the model
$y(t) \approx A\cos\omega(t-\tau) + B\sin\omega(t-\tau)$ by least squares to the
samples that **exist**, and reports the fit quality as power:

$$
P(\omega) = \frac{1}{2}\left[
\frac{\big(\sum_j \tilde y_j \cos\omega(t_j-\tau)\big)^2}{\sum_j \cos^2\omega(t_j-\tau)}
+ \frac{\big(\sum_j \tilde y_j \sin\omega(t_j-\tau)\big)^2}{\sum_j \sin^2\omega(t_j-\tau)}
\right]
$$

with $\tilde y_j = y_j - \bar y$ and the offset $\tau$ chosen so the sine and
cosine terms are orthogonal:

$$
\tan(2\omega\tau) = \frac{\sum_j \sin 2\omega t_j}{\sum_j \cos 2\omega t_j}
$$

- For uniform, gap-free data it reduces to the classical periodogram.
- **Normalised** power (divided by the variance) ≈ fraction of variance
  explained by a sinusoid at that period: this project's 0.08–0.14 at 24 h.
- No invented night values: gaps are simply absent samples.

## Topics

[[Least squares]] · [[Orthogonality]] · [[Periodogram and spectrum]] · [[Variance and standard deviation (topic)]]
