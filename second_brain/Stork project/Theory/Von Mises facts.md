---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/2-core]
---
# Von Mises facts

From [[Theory 07a - Proofs for note 7]] (section: 3. Von Mises facts)

**Normalisation.** $\int_0^{2\pi}e^{\kappa\cos(\phi - \mu)}d\phi = 2\pi I_0(\kappa)$.
1. Substitute $\theta = \phi - \mu$ ($d\theta = d\phi$); the integral covers one full turn.
2. A periodic function integrates to the same value over any full turn, so
   $= \int_0^{2\pi}e^{\kappa\cos\theta}d\theta = 2\pi I_0(\kappa)$ (Section 0). ∎

**Mean resultant length.** $\mathbb E[\cos(\phi - \mu)] = \frac{I_1(\kappa)}{I_0(\kappa)}$.
1. Definition of expectation: $\mathbb E[\cos(\phi - \mu)] = \int_0^{2\pi}\cos(\phi - \mu)\,\frac{e^{\kappa\cos(\phi - \mu)}}{2\pi I_0(\kappa)}d\phi$.
2. Same substitution: $= \frac{1}{2\pi I_0(\kappa)}\int_0^{2\pi}\cos\theta\,e^{\kappa\cos\theta}d\theta = \frac{2\pi I_1(\kappa)}{2\pi I_0(\kappa)} = \frac{I_1(\kappa)}{I_0(\kappa)}$. ∎

$\mathbb E[\sin(\phi - \mu)] = 0$: the density is symmetric about $\mu$, and $\sin$ is odd. This
$I_1/I_0$ is the $c$ used in [[Theory 05a - Proofs for note 5|5a Section 5]]. **Numbers:** κ = 0.73 → 0.343;
κ = 1.07 → 0.471.

**MLE.**
1. $\log f(\phi_i) = \kappa\cos(\phi_i - \mu) - \log(2\pi I_0(\kappa))$, so
   $\ell(\mu, \kappa) = \kappa\sum_i\cos(\phi_i - \mu) - N\log(2\pi I_0(\kappa))$.
2. **μ:** $\frac{\partial}{\partial\mu}\cos(\phi_i - \mu) = \sin(\phi_i - \mu)$ (chain rule: inner derivative −1). So
   $\frac{\partial\ell}{\partial\mu} = \kappa\sum_i\sin(\phi_i - \mu) = 0$.
3. Expand with the difference formula: $\sin(\phi_i - \mu) = \sin\phi_i\cos\mu - \cos\phi_i\sin\mu$.
   So $\cos\mu\sum_i\sin\phi_i - \sin\mu\sum_i\cos\phi_i = 0$, i.e. $\cos\mu\sum\sin\phi_i = \sin\mu\sum\cos\phi_i$.
4. Divide by $\cos\mu\sum\cos\phi_i$: $\tan\hat\mu = \frac{\sum\sin\phi_i}{\sum\cos\phi_i}$; choosing the quadrant with
   atan2 gives $\hat\mu = \operatorname{atan2}(\sum\sin\phi_i, \sum\cos\phi_i)$: the **circular mean** (1a
   Section 4).
5. **κ:** $\frac{\partial\ell}{\partial\kappa} = \sum_i\cos(\phi_i - \hat\mu) - N\frac{I_0'(\kappa)}{I_0(\kappa)} = \sum_i\cos(\phi_i - \hat\mu) - N\frac{I_1(\kappa)}{I_0(\kappa)} = 0$.
6. At the circular mean, $\frac1N\sum_i\cos(\phi_i - \hat\mu) = \bar R$ (the mean vector, rotated so
   that it points along $\hat\mu$, has length $\bar R$). So
   $$\frac{I_1(\hat\kappa)}{I_0(\hat\kappa)} = \bar R. \qquad\blacksquare$$
κ is fitted by matching the model's mean resultant length to the data's.

## Topics

[[Angles and bearings]] · [[Circular statistics]]
