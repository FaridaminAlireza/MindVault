---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
part_of: "[[Theory 06a - Proofs for note 6]]"
tags: [stork-project/theory, level/3-advanced]
---
# Lomb–Scargle = least-squares sinusoid fit

From [[Theory 06a - Proofs for note 6]] (section: 4. Lomb–Scargle = least-squares sinusoid fit)

**Model.** For a trial frequency $\omega$, fit $\tilde y_j \approx a\,C_j + b\,S_j$ with
$C_j = \cos\omega(t_j - \tau)$, $S_j = \sin\omega(t_j - \tau)$ and $\tilde y_j = y_j - \bar y$ (mean removed).

**Step 1: choose τ so that $C$ and $S$ are orthogonal** ($\sum_jC_jS_j = 0$).
1. Double-angle formula ([[Theory 01a - Proofs for note 1|1a Section 0]]): $\cos x\sin x = \frac12\sin2x$, so
   $\sum_jC_jS_j = \frac12\sum_j\sin2\omega(t_j - \tau)$.
2. Difference formula: $\sin2\omega(t_j - \tau) = \sin2\omega t_j\cos2\omega\tau - \cos2\omega t_j\sin2\omega\tau$.
3. Sum over $j$ ($\tau$ is a constant):
   $\sum_jC_jS_j = \frac12\big(\cos2\omega\tau\sum_j\sin2\omega t_j - \sin2\omega\tau\sum_j\cos2\omega t_j\big)$.
4. Set to 0 and rearrange: $\cos2\omega\tau\sum_j\sin2\omega t_j = \sin2\omega\tau\sum_j\cos2\omega t_j$, so
   $$\tan2\omega\tau = \frac{\sin2\omega\tau}{\cos2\omega\tau} = \frac{\sum_j\sin2\omega t_j}{\sum_j\cos2\omega t_j}. \qquad\blacksquare$$

**Step 2: coefficients.** With $\mathbf a = (C_j)$, $\mathbf b = (S_j)$ orthogonal, Section 0 gives
$\hat a = \frac{\sum_j\tilde y_jC_j}{\sum_jC_j^2}$, $\hat b = \frac{\sum_j\tilde y_jS_j}{\sum_jS_j^2}$.

**Step 3: sum of squares explained by the fit.** Fitted values
$\hat y_j = \hat aC_j + \hat bS_j$; residual $r_j = \tilde y_j - \hat y_j$.
1. $\sum\tilde y_j^2 = \sum(\hat y_j + r_j)^2 = \sum\hat y_j^2 + 2\sum\hat y_jr_j + \sum r_j^2$.
2. The middle term is 0 (residual orthogonal to the fit, Section 0). So
   $\sum\tilde y_j^2 - \sum r_j^2 = \sum\hat y_j^2$: the drop in the residual sum of squares equals
   the sum of squares of the fitted values.
3. Expand: $\sum\hat y_j^2 = \hat a^2\sum C_j^2 + 2\hat a\hat b\sum C_jS_j + \hat b^2\sum S_j^2 = \hat a^2\sum C_j^2 + \hat b^2\sum S_j^2$
   (the middle term is 0 by Step 1).
4. Substitute $\hat a$, $\hat b$: $\hat a^2\sum C_j^2 = \frac{(\sum\tilde y_jC_j)^2}{(\sum C_j^2)^2}\sum C_j^2 = \frac{(\sum\tilde y_jC_j)^2}{\sum C_j^2}$, and the
   same for $S$. So
   $$\sum\hat y_j^2 = \frac{(\sum\tilde y_jC_j)^2}{\sum C_j^2} + \frac{(\sum\tilde y_jS_j)^2}{\sum S_j^2}.$$

The Lomb–Scargle power of [[Theory 06 - Spectral analysis|note 6]] Section 3 is **half** of this:
$P(\omega) = \frac12\sum\hat y_j^2$. ∎

**Normalised power.** Divide the explained sum of squares by the total,
$\sum\tilde y_j^2$:
$$P_{\text{norm}} = \frac{\sum\hat y_j^2}{\sum\tilde y_j^2} = \frac{2P}{\sum\tilde y_j^2} = R^2,$$
the **fraction of variance explained by a sinusoid at that period** (what
`scipy.signal.lombscargle(..., normalize=True)` returns). So 0.11 at 24 h means
a 24-h sine explains ~11 % of the activity variance.
**Check:** 300 irregular times, a 24-h cosine plus noise: after choosing $\tau$,
$\sum C_jS_j = 0$ (to rounding), and $2P/\sum\tilde y^2 = 0.2796$ equals the $R^2$ of an
ordinary least-squares sine–cosine fit, $0.2796$ ✓.

**Why τ matters:** shifting all times by a constant shifts $\tau$ by the same
amount, so $C_j$, $S_j$ and the power are unchanged (time-shift invariance), and
for evenly spaced data the result equals the classical periodogram.

## Topics

[[Least squares]] · [[Orthogonality]] · [[Periodogram and spectrum]] · [[Variance and standard deviation (topic)]]
