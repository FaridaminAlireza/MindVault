---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/3-advanced]
---
# Gamma MLE

From [[Theory 07a - Proofs for note 7]] (section: 1. Gamma MLE)

**Step 1: log-likelihood.** $\log f(x_i) = (k-1)\log x_i - \frac{x_i}{\theta} - \log\Gamma(k) - k\log\theta$. Summing
over $i$:
$$\ell(k, \theta) = (k-1)\sum_i\log x_i - \frac{1}{\theta}\sum_i x_i - N\log\Gamma(k) - Nk\log\theta.$$

**Step 2: derivative in θ.** Only the 2nd and 4th terms depend on $\theta$:
$\frac{\partial\ell}{\partial\theta} = \frac{1}{\theta^2}\sum_ix_i - \frac{Nk}{\theta}$. Set to 0 and multiply by $\theta^2$:
$\sum_ix_i = Nk\theta$, so $\hat\theta = \frac{\bar x}{k}$ (with $\bar x = \frac1N\sum x_i$). This makes the model mean
$k\hat\theta$ equal the sample mean.

**Step 3: derivative in k.** Only the 1st, 3rd and 4th terms depend on $k$:
$\frac{\partial\ell}{\partial k} = \sum_i\log x_i - N\psi(k) - N\log\theta = 0$. Divide by $N$:
$\overline{\log x} - \psi(k) - \log\theta = 0$, where $\overline{\log x} = \frac1N\sum\log x_i$.

**Step 4: substitute $\hat\theta = \bar x/k$**, i.e. $\log\hat\theta = \log\bar x - \log k$:
$\overline{\log x} - \psi(k) - \log\bar x + \log k = 0$, so
$$\log\hat k - \psi(\hat k) = \log\bar x - \overline{\log x}. \qquad\blacksquare$$

No closed form, so it is solved numerically (`scipy.stats.gamma.fit`). By
Jensen, $\log\bar x \ge \overline{\log x}$, so the right side is ≥ 0, and a solution exists.
**Check:** $x = [1, 2, 4]$: $\bar x = 2.3333$, $\log\bar x = 0.8473$, $\overline{\log x} = 0.6931$, right side
$0.1542$. Solving gives $\hat k = 3.4012$, $\hat\theta = 2.3333/3.4012 = 0.6860$; `scipy` gives the same.

**Weighted version** (used for soft fits, Section 6): with weights $w_i$, maximise
$\sum_iw_i\log f(x_i)$. Every step is the same with $\sum_i$ replaced by $\sum_iw_i$ and $N$
by $\sum_iw_i$.

## Topics

[[Derivative]]
