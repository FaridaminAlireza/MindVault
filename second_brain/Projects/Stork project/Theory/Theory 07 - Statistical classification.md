---
type: theory
subject: Stork project theory
---
# Theory 07 - Statistical classification

Project: [[White stork GPS project]] · Proofs: [[Theory 07a - Proofs for note 7]]

**7 · Statistical classification (`classify/`)**

How behaviour states are defined from step lengths (and turning angles), and how the per-state distributions that calibrate the ABM are fitted.

---

## 1. The distributions

![[von_mises_storks.png]]

*Figure: Von Mises densities with the concentrations fitted in this project: foraging turns (κ ≈ 0.6–0.7) are spread out, travelling turns (κ ≈ 1.1–1.8) are concentrated around straight ahead (0°).*

**Step lengths are positive and right-skewed**, so the candidates are gamma and Weibull. **Turning angles are circular**, so the candidate is von Mises.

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

$I_0$ is the modified Bessel function of order 0 (just a normalising constant). $\kappa = 0$: uniform (no preferred direction). Large $\kappa$: concentrated around $\mu$ (straight movement). **Mean resultant length** $\bar R = \mathbb{E}[\cos(\phi_{\text{turn}}-\mu)] = I_1(\kappa)/I_0(\kappa)$:

| State (fit) | $\kappa$ | $\bar R$ | Reading |
|---|---|---|---|
| foraging (rules) | 0.63 | 0.30 | weakly directed, many reversals |
| foraging (GMM) | 0.73 | 0.34 | |
| travelling (GMM) | 1.07 | 0.47 | more directed |
| travelling (rules, ≥ 1 km) | 1.82 | 0.67 | clearly directed (long flights only) |

Limitation seen in this project: real turns have a sharp centre, heavy tails and, for foraging, a second peak at ±180°. One von Mises can't capture that, which is why the ABM's turns are too tortuous (46° vs 34°). A wrapped Cauchy or a two-component mixture would fit better.

---

## 2. Fitting: maximum likelihood (MLE)

Given observations $x_1..x_N$ and a density $f(x;\boldsymbol\theta)$:

$$
\hat{\boldsymbol\theta} = \arg\max_{\boldsymbol\theta}\ \ell(\boldsymbol\theta),
\qquad \ell(\boldsymbol\theta) = \sum_{i=1}^{N} \log f(x_i;\boldsymbol\theta)
$$

(`scipy.stats.gamma.fit(x, floc=0)` does this numerically; `floc=0` fixes the location at 0 so only shape and scale are fitted.)

### Comparing fits

- **AIC** $= 2p - 2\ell(\hat\theta)$ ($p$ = number of parameters): lower is better.
- **KS statistic** $D = \sup_x \lvert F_N(x) - F(x;\hat\theta)\rvert$: the largest vertical gap between the empirical and fitted CDF. Here, KS 0.011 for the travelling Weibull means the curves never differ by more than 1.1 %. (With $N$ in the tens of thousands the KS *p-value* rejects almost any model, so $D$ is used as an effect size, not a test.)

---

## 3. Truncated likelihood (why the rule-based foraging fit failed)

Under fixed rules, "foraging" steps exist **only** between 15 m and 1 km. The right density for data observed only in $[a, b]$ is the truncated one:

$$
f_{[a,b]}(x) = \frac{f(x)}{F(b) - F(a)}, \qquad a \le x \le b
$$

Ignoring the denominator forces the fit to explain the missing mass, which biases the parameters (foraging KS 0.20 without it).

With truncation, resting (< 15 m) and travelling (≥ 1 km) fit well, but **foraging collapses** (shape → 0). The steps keep rising towards the 15 m cut and continue smoothly into "resting": the threshold **cuts one continuous distribution in two**, and the piece in [15 m, 1 km] isn't gamma- or Weibull-shaped. This is a statistical argument against fixed thresholds, and the reason for the GMM.

---

## 4. Gaussian mixture model (GMM) on log step length

### Model

With $u = \log_{10}(d + 1)$:

$$
p(u) = \sum_{j=1}^{K} \pi_j\, \mathcal{N}(u;\ \mu_j, \sigma_j^2), \qquad \sum_j \pi_j = 1
$$

A Gaussian in $\log d$ = a **log-normal** in $d$, so this is a mixture of log-normals: natural for a quantity spanning 0.1 m to 10 km.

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

Each iteration never decreases the likelihood. It can reach a local optimum, so several random starts are used (`n_init`, seeds).

$r_{ij}$ is the **posterior probability** that point $i$ is in state $j$.

### Choosing $K$: BIC

$$
\text{BIC} = -2\,\ell(\hat\theta) + p\,\ln N, \qquad p = 3K - 1 \text{ for a 1-D GMM}
$$

(K means, K variances, K−1 free weights). The $p\ln N$ term penalises complexity. Here: ΔBIC −19,160 (1→2), −5,557 (2→3), −823 (3→4). **Elbow at K = 3**: three states are supported.

### Hard labels = data-chosen thresholds

With one feature, "assign to the most likely component" splits the axis at the points where neighbouring weighted densities are equal: **9.7 m and 159 m per 5 min** (rules: 15 m, 1 km). The GMM doesn't remove thresholds; it **chooses them from the data** and gives a probability near them.

### Weighted (soft) fits: fixing the truncation problem

To get untruncated per-state distributions, fit each state by **weighted MLE** with the posteriors as weights:

$$
\hat\theta_j = \arg\max_\theta \sum_i r_{ij}\,\log f(x_i;\theta)
$$

Every step counts towards each state in proportion to how likely it belongs there, so no state is cut off at a hard boundary. Result: foraging gets a proper fit, gamma(1.48, 23.4 m), and the three fitted states mixed in GMM proportions reproduce all 302k steps with **KS = 0.022**.

---

## 5. Agreement between methods: Cohen's kappa

Raw agreement $p_o$ can be high by chance when one class dominates (resting is ~60 %). Kappa corrects for chance agreement $p_e$:

$$
\kappa = \frac{p_o - p_e}{1 - p_e}, \qquad
p_e = \sum_{c} p^{(A)}_c\,p^{(B)}_c
$$

($p^{(A)}_c$ = share of class $c$ under method A). Rules vs GMM: $p_o$ = 86.1 %, $\kappa = 0.74$ ("substantial"). They disagree **only** near the boundaries (10–15 m and 159 m–1 km).

---

## 6. PCA (principal component analysis)

Standardise features (mean 0, sd 1), form the covariance (= correlation) matrix $C = \frac{1}{N-1}Z^\top Z$, and solve

$$
C\,\mathbf v_j = \lambda_{\text{eig},j} \mathbf v_j
$$

The eigenvectors $\mathbf v_j$ are the principal directions (**loadings**); the eigenvalues $\lambda_{\text{eig},j}$ are the variance along them; explained variance $= \lambda_{\text{eig},j} / \sum_l \lambda_{\text{eig},l}$. Here: PC1 (70.6 %) loads on all of log step, log window step and straightness = **overall movement intensity**; PC2 (24.5 %) is mostly straightness = **straight vs tortuous** at a given intensity. Why standardise: otherwise the feature with the largest units dominates.

---

## 7. Feature validity (a methodological lesson)

Straightness of a still bird's 25-min window is mathematically defined but **physically meaningless** (GPS jitter can look straight). Adding it to the GMM produced a spurious "tiny but straight" state (κ = 0.23 agreement). A feature must measure something real at the scale of the data.

---

## Try it

```python
import numpy as np
from scipy import stats
from sklearn.mixture import GaussianMixture
rng = np.random.default_rng(0)
d = np.r_[stats.gamma.rvs(1.5, scale=2.5, size=6000, random_state=1),
          stats.gamma.rvs(1.5, scale=23, size=3500, random_state=2),
          stats.gamma.rvs(1.2, scale=990, size=1000, random_state=3)]
u = np.log10(d + 1)[:, None]
for K in (1, 2, 3, 4):
    print(K, GaussianMixture(K, n_init=3, random_state=0).fit(u).bic(u).round())
g = GaussianMixture(3, n_init=3, random_state=0).fit(u)
r = g.predict_proba(u)                       # responsibilities
# truncated vs naive fit of the middle state:
mid = d[(d >= 15) & (d < 1000)]
stats.gamma.fit(mid, floc=0)                 # biased: ignores truncation
```

---

## Interview questions

- Why gamma/Weibull for steps and von Mises for turns?
- What does κ mean? What is $\bar R$?
- Why did the rule-based foraging fit fail? What is a truncated likelihood?
- Explain EM in two sentences. What is a responsibility?
- How did you choose three states?
- Why is a 1-D GMM with hard labels "just thresholds", and why is it still better?
- What are soft (weighted) fits, and why do they matter for the ABM?
- Why kappa and not raw agreement?
- What do PC1 and PC2 mean?

## See also (other sources)

- [[Variance and standard deviation]]
- [[Principal component analysis (PCA)]]
- [[Covariance and covariance matrices#Covariance - definition and matrices|Covariance - definition and matrices]]
- [[Determinant - geometric interpretation]]
