---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/3-advanced]
---
# EM for a Gaussian mixture never decreases the likelihood

From [[Theory 07a - Proofs for note 7]] (section: 5. EM for a Gaussian mixture never decreases the likelihood)

**Set-up.** $K$ components, weights $\pi_j$ ($\sum\pi_j = 1$), means $\mu_j$, variances $\sigma_j^2$.
Write $\mathcal N_j(u) = \mathcal N(u;\mu_j, \sigma_j^2)$. Log-likelihood:
$\ell(\theta) = \sum_i\log\sum_j\pi_j\mathcal N_j(u_i)$. The log of a sum has no closed-form maximum;
EM goes around this.

**Step 1 (a lower bound).** Pick any weights $r_{ij} \ge 0$ with $\sum_jr_{ij} = 1$ for each $i$.
Multiply and divide by $r_{ij}$ inside the sum, then apply Jensen with weights
$r_{ij}$ and $z_j = \pi_j\mathcal N_j(u_i)/r_{ij}$:
$$\log\sum_j\pi_j\mathcal N_j(u_i) = \log\sum_jr_{ij}\frac{\pi_j\mathcal N_j(u_i)}{r_{ij}} \ \ge\ \sum_jr_{ij}\log\frac{\pi_j\mathcal N_j(u_i)}{r_{ij}}.$$
Sum over $i$ and call the right side $Q(\theta, r)$: $\ell(\theta) \ge Q(\theta, r)$ for every $\theta$ and $r$.

**Step 2 (E-step: make the bound touch).** Jensen is an equality when all
$z_j = \pi_j\mathcal N_j(u_i)/r_{ij}$ are equal across $j$, i.e. $r_{ij} \propto \pi_j\mathcal N_j(u_i)$. Normalising so
$\sum_jr_{ij} = 1$:
$$r_{ij} = \frac{\pi_j\mathcal N_j(u_i)}{\sum_l\pi_l\mathcal N_l(u_i)},$$
the **responsibilities** (the posterior probability that point $i$ came from
component $j$). With these, computed at the current parameters $\theta^{\text{old}}$,
$\ell(\theta^{\text{old}}) = Q(\theta^{\text{old}}, r)$.

**Step 3 (M-step: push the bound up).** Keep $r$ fixed and choose $\theta^{\text{new}}$ to
maximise $Q(\cdot, r)$. Then, in order: Step 1, the M-step's choice, Step 2:
$$\ell(\theta^{\text{new}}) \ \ge\ Q(\theta^{\text{new}}, r) \ \ge\ Q(\theta^{\text{old}}, r) \ =\ \ell(\theta^{\text{old}}). \qquad\blacksquare$$

**M-step formulas.** Split the log in $Q$:
$Q = \sum_i\sum_jr_{ij}\log\pi_j + \sum_i\sum_jr_{ij}\log\mathcal N_j(u_i) - \sum_i\sum_jr_{ij}\log r_{ij}$; the last term
doesn't depend on $\theta$. With $\log\mathcal N_j(u) = -\frac12\log(2\pi) - \frac12\log\sigma_j^2 - \frac{(u - \mu_j)^2}{2\sigma_j^2}$:
- **Weights.** Maximise $\sum_jN_j\log\pi_j$, where $N_j = \sum_ir_{ij}$, subject to $\sum_j\pi_j = 1$.
  Lagrange: $\frac{\partial}{\partial\pi_j}$: $\frac{N_j}{\pi_j} = \lambda_{\text{Lagr}}$, so $\pi_j = N_j/\lambda_{\text{Lagr}}$. Sum over $j$:
  $1 = \sum_jN_j/\lambda_{\text{Lagr}} = N/\lambda_{\text{Lagr}}$ (since $\sum_j\sum_ir_{ij} = \sum_i1 = N$), so $\lambda_{\text{Lagr}} = N$ and
  $\pi_j = \frac{N_j}{N}$.
- **Means.** $\frac{\partial Q}{\partial\mu_j} = \sum_ir_{ij}\frac{u_i - \mu_j}{\sigma_j^2} = 0$ ⇒ $\sum_ir_{ij}u_i = \mu_j\sum_ir_{ij}$ ⇒
  $\mu_j = \frac{\sum_ir_{ij}u_i}{N_j}$ (a responsibility-weighted mean).
- **Variances.** Write $v = \sigma_j^2$. $\frac{\partial Q}{\partial v} = \sum_ir_{ij}\Big(-\frac{1}{2v} + \frac{(u_i - \mu_j)^2}{2v^2}\Big) = 0$.
  Multiply by $2v^2$: $-v\,N_j + \sum_ir_{ij}(u_i - \mu_j)^2 = 0$ ⇒ $\sigma_j^2 = \frac{\sum_ir_{ij}(u_i - \mu_j)^2}{N_j}$. ∎

**Check:** 6 numbers $u = [0, 0.3, 0.5, 2.0, 2.4, 2.9]$, two components started at
$\pi = (0.5, 0.5)$, $\mu = (0.5, 1.5)$, $\sigma = (1, 1)$. Log-likelihood $-9.464$ → $-9.101$ →
$-8.977$ → $-8.592$ over three EM iterations, never decreasing ✓ (means move to
0.50 and 2.00).

## Topics

[[Maximum likelihood]] · [[Mixture models and EM]] · [[Normal distribution (topic)]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[Variance and standard deviation]]
- [[Variance, covariance and covariance functions]]
