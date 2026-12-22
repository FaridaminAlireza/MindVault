---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
part_of: "[[Theory 07 - Statistical classification]]"
tags: [stork-project/theory, level/3-advanced]
---
# Truncated likelihood (why the rule-based foraging fit failed)

From [[Theory 07 - Statistical classification]] (section: 3. Truncated likelihood (why the rule-based foraging fit failed))

Under fixed rules, "foraging" steps exist **only** between 15 m and 1 km. The
right density for data observed only in $[a, b]$ is the truncated one:
$$
f_{[a,b]}(x) = \frac{f(x)}{F(b) - F(a)}, \qquad a \le x \le b
$$
Ignoring the denominator forces the fit to explain the missing mass, which
biases the parameters (foraging KS 0.20 without it).

With truncation, resting (< 15 m) and travelling (≥ 1 km) fit well, but
**foraging collapses** (shape → 0). The steps keep rising towards the 15 m
cut and continue smoothly into "resting": the threshold **cuts one continuous
distribution in two**, and the piece in [15 m, 1 km] isn't gamma- or
Weibull-shaped. This is a statistical argument against fixed thresholds, and
the reason for the GMM.

## Topics

[[Behaviour classification]] · [[Maximum likelihood]] · [[Mixture models and EM]]
