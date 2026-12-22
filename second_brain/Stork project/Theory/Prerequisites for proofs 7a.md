---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 7a

From [[Theory 07a - Proofs for note 7]] (section: 0. Prerequisites (review))

- **Likelihood.** For independent observations $x_1, \dots, x_N$ from a density
  $f(x;\theta)$, the likelihood is $L(\theta) = \prod_i f(x_i;\theta)$. Taking logs turns the
  product into a sum: $\ell(\theta) = \log L = \sum_i\log f(x_i;\theta)$. The **maximum
  likelihood estimate (MLE)** $\hat\theta$ maximises $\ell$; we find it by setting the
  derivatives to 0. (log is increasing, so maximising $\ell$ = maximising $L$.)
- **Densities used:**
  - Gamma (shape $k$, scale $\theta$): $f(x) = \frac{x^{k-1}e^{-x/\theta}}{\Gamma(k)\,\theta^k}$, $x > 0$; mean $k\theta$.
  - Von Mises (mean $\mu$, concentration $\kappa$): $f(\phi) = \frac{e^{\kappa\cos(\phi - \mu)}}{2\pi I_0(\kappa)}$ on a circle.
  - Normal: [[Theory 01a - Proofs for note 1|1a Section 0]].
- **Gamma and digamma functions:** $\Gamma(k) = \int_0^\infty t^{k-1}e^{-t}dt$ (so $\Gamma(n) = (n-1)!$),
  $\psi(k) = \frac{d}{dk}\log\Gamma(k)$.
- **Modified Bessel functions (integral form):**
  $I_0(\kappa) = \frac1{2\pi}\int_0^{2\pi}e^{\kappa\cos\theta}d\theta$, $I_1(\kappa) = \frac1{2\pi}\int_0^{2\pi}\cos\theta\,e^{\kappa\cos\theta}d\theta$.
  Differentiating under the integral, $\frac{d}{d\kappa}e^{\kappa\cos\theta} = \cos\theta\,e^{\kappa\cos\theta}$, so $I_0'(\kappa) = I_1(\kappa)$.
- **Conditional probability:** $P(A\mid B) = P(A\cap B)/P(B)$.
- **Jensen's inequality:** $\log$ is concave (curves downward), so for weights
  $w_j \ge 0$ with $\sum_jw_j = 1$ and positive $z_j$: $\log\sum_jw_jz_j \ge \sum_jw_j\log z_j$, with
  equality iff all $z_j$ with $w_j > 0$ are equal. ("The log of an average ≥ the
  average of the logs.")
- **Lagrange multipliers:** to maximise $f(\mathbf x)$ subject to $g(\mathbf x) = 0$, solve
  $\nabla f = \lambda_{\text{Lagr}}\nabla g$ together with $g = 0$. (At the best point, the objective can't
  increase along the constraint, so the two gradients are parallel.)

## Topics

[[Derivative]] · [[Integration]] · [[Maximum likelihood]]

## See also (other sources)

- [[Integration vs differentiation of signals]]
- [[Introduction to integration]]
- [[General integration rules and proofs]]
