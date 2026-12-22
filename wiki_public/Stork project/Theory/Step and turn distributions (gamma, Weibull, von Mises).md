---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
part_of: "[[Theory 07 - Statistical classification]]"
tags: [stork-project/theory, level/2-core]
---
# Step and turn distributions (gamma, Weibull, von Mises)

From [[Theory 07 - Statistical classification]] (section: 1. The distributions)

![[von_mises_storks.png|560]]
*Figure: Von Mises densities with the concentrations fitted in this project: foraging turns (κ ≈ 0.6–0.7) are spread out, travelling turns (κ ≈ 1.1–1.8) are concentrated around straight ahead (0°).*

**Step lengths are positive and right-skewed**, so the candidates are gamma
and Weibull. **Turning angles are circular**, so the candidate is von Mises.

### Gamma (shape $k$, scale $\theta$)
$$
f(x) = \frac{x^{k-1} e^{-x/\theta}}{\Gamma(k)\,\theta^k}, \quad x > 0,
\qquad \mathbb{E}[x] = k\theta,\quad \operatorname{Var}[x] = k\theta^2
$$
- $k < 1$: density highest at 0, decreasing (many tiny steps).
- $k = 1$: exponential.
- $k > 1$: a hump away from 0. All three GMM states here have $k \approx 1.2$–$1.5$.

### Weibull (shape $k$, scale $\lambda_{\text{scale}}$)
$$
f(x) = \frac{k}{\lambda_{\text{scale}}}\Big(\frac{x}{\lambda_{\text{scale}}}\Big)^{k-1} e^{-(x/\lambda_{\text{scale}})^k},
\qquad F(x) = 1 - e^{-(x/\lambda_{\text{scale}})^k}
$$
Similar shapes to gamma; differs in the tail (lighter for $k > 1$).

### Von Mises (mean $\mu$, concentration $\kappa$): "the normal distribution on a circle"
$$
f(\phi_{\text{turn}}) = \frac{e^{\kappa\cos(\phi_{\text{turn}}-\mu)}}{2\pi I_0(\kappa)}, \quad \phi_{\text{turn}} \in (-\pi, \pi]
$$
$I_0$ is the modified Bessel function of order 0 (just a normalising
constant). $\kappa = 0$: uniform (no preferred direction). Large $\kappa$:
concentrated around $\mu$ (straight movement).
**Mean resultant length** $\bar R = \mathbb{E}[\cos(\phi_{\text{turn}}-\mu)] = I_1(\kappa)/I_0(\kappa)$:

| State (fit) | $\kappa$ | $\bar R$ | Reading |
|---|---|---|---|
| foraging (rules) | 0.63 | 0.30 | weakly directed, many reversals |
| foraging (GMM) | 0.73 | 0.34 | |
| travelling (GMM) | 1.07 | 0.47 | more directed |
| travelling (rules, ≥ 1 km) | 1.82 | 0.67 | clearly directed (long flights only) |

Limitation seen in this project: real turns have a sharp centre, heavy tails
and, for foraging, a second peak at ±180°. One von Mises can't capture that,
which is why the ABM's turns are too tortuous (46° vs 34°). A wrapped Cauchy or a
two-component mixture would fit better.

## Topics

[[Behaviour classification]] · [[Circular statistics]] · [[Mixture models and EM]]
