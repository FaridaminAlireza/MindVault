---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
part_of: "[[Theory 07 - Statistical classification]]"
tags: [stork-project/theory, level/2-core]
---
# Fitting - maximum likelihood (MLE)

From [[Theory 07 - Statistical classification]] (section: 2. Fitting: maximum likelihood (MLE))

Given observations $x_1..x_N$ and a density $f(x;\boldsymbol\theta)$:
$$
\hat{\boldsymbol\theta} = \arg\max_{\boldsymbol\theta}\ \ell(\boldsymbol\theta),
\qquad \ell(\boldsymbol\theta) = \sum_{i=1}^{N} \log f(x_i;\boldsymbol\theta)
$$
(`scipy.stats.gamma.fit(x, floc=0)` does this numerically; `floc=0` fixes the
location at 0 so only shape and scale are fitted.)

### Comparing fits
- **AIC** $= 2p - 2\ell(\hat\theta)$ ($p$ = number of parameters): lower is better.
- **KS statistic** $D = \sup_x \lvert F_N(x) - F(x;\hat\theta)\rvert$: the largest
  vertical gap between the empirical and fitted CDF. Here, KS 0.011 for the
  travelling Weibull means the curves never differ by more than 1.1 %.
  (With $N$ in the tens of thousands the KS *p-value* rejects almost any model,
  so $D$ is used as an effect size, not a test.)

## Topics

[[Behaviour classification]] · [[Hypothesis tests and p-values]] · [[Maximum likelihood]]
