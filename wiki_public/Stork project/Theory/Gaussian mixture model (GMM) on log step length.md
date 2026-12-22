---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
part_of: "[[Theory 07 - Statistical classification]]"
tags: [stork-project/theory, level/2-core]
---
# Gaussian mixture model (GMM) on log step length

From [[Theory 07 - Statistical classification]] (section: 4. Gaussian mixture model (GMM) on log step length)

### Model
With $u = \log_{10}(d + 1)$:
$$
p(u) = \sum_{j=1}^{K} \pi_j\, \mathcal{N}(u;\ \mu_j, \sigma_j^2), \qquad \sum_j \pi_j = 1
$$
A Gaussian in $\log d$ = a **log-normal** in $d$, so this is a mixture of
log-normals: natural for a quantity spanning 0.1 m to 10 km.

### EM algorithm (how it is fitted)
Repeat until the log-likelihood stops improving:
- **E-step** (soft assignment): **responsibility** of state $j$ for point $i$,
$$
r_{ij} = \frac{\pi_j\,\mathcal N(u_i;\mu_j,\sigma_j^2)}{\sum_{l}\pi_l\,\mathcal N(u_i;\mu_l,\sigma_l^2)}
$$
- **M-step** (refit with weights):
$$
\pi_j = \tfrac1N\textstyle\sum_i r_{ij},\quad
\mu_j = \frac{\sum_i r_{ij}u_i}{\sum_i r_{ij}},\quad
\sigma_j^2 = \frac{\sum_i r_{ij}(u_i-\mu_j)^2}{\sum_i r_{ij}}
$$
Each iteration never decreases the likelihood. It can reach a local
optimum, so several random starts are used (`n_init`, seeds).

$r_{ij}$ is the **posterior probability** that point $i$ is in state $j$.

### Choosing $K$: BIC
$$
\text{BIC} = -2\,\ell(\hat\theta) + p\,\ln N, \qquad p = 3K - 1 \text{ for a 1-D GMM}
$$
(K means, K variances, K−1 free weights). The $p\ln N$ term penalises
complexity. Here: ΔBIC −19,160 (1→2), −5,557 (2→3), −823 (3→4). **Elbow at
K = 3**: three states are supported.

### Hard labels = data-chosen thresholds
With one feature, "assign to the most likely component" splits the axis at
the points where neighbouring weighted densities are equal: **9.7 m and 159 m
per 5 min** (rules: 15 m, 1 km). The GMM doesn't remove thresholds; it
**chooses them from the data** and gives a probability near them.

### Weighted (soft) fits: fixing the truncation problem
To get untruncated per-state distributions, fit each state by **weighted MLE**
with the posteriors as weights:
$$
\hat\theta_j = \arg\max_\theta \sum_i r_{ij}\,\log f(x_i;\theta)
$$
Every step counts towards each state in proportion to how likely it belongs
there, so no state is cut off at a hard boundary. Result: foraging gets a
proper fit, gamma(1.48, 23.4 m), and the three fitted states mixed in GMM
proportions reproduce all 302k steps with **KS = 0.022**.

## Topics

[[Behaviour classification]] · [[Maximum likelihood]] · [[Mixture models and EM]] · [[Normal distribution (topic)]]

## See also (other sources)

- [[Variance and standard deviation]]
