---
type: concept
level: 1-foundation
subject: Probability and statistics
source: mathematical_concepts/stochastic_variance.py
tags: [math/probability-statistics, level/1-foundation]
---
# Variance and standard deviation

Map: [[Probability and statistics (map)]] · Source: `mathematical_concepts/stochastic_variance.py`

![[variance_spread.png|560]]
*Figure: Two normal densities with the same mean: doubling the standard deviation spreads the values twice as far and quadruples the variance, while the peak halves so the area stays 1.*

*Variance, Standard Deviation, and the Gaussian Exponent Term*

## 1. What does variance show?

Given a dataset, we compute the mean ($\mu$) and the variance ($\sigma^2$).

**Variance** is defined as:

$$\sigma^2 = \text{average of } (x - \mu)^2 \text{ across all data points.}$$

This means variance measures how spread out the data are by averaging their squared distances from the mean.

Variance is the *average squared distance*, not the average distance. To get the typical distance from the mean, we take the square root.

**Standard deviation:**

$$\sigma = \sqrt{\sigma^2}$$

This is a more intuitive measure: standard deviation tells us roughly how far points are from the mean on average.

> **Example**
> - Mean = 6.6
> - Variance = 4.64
> - Standard deviation = $\sqrt{4.64} \approx 2.15$
>
> **Interpretation:** points are on average about 2.15 units away from 6.6.

**Summary:**

| Quantity | Meaning |
|---|---|
| Mean | center of data |
| Standard deviation | typical distance from mean |
| Variance | same idea but squared (mathematically convenient) |

## 2. Why variance instead of standard deviation in formulas?

Variance is used more commonly in probability theory and statistics because squared distances:

- are always non-negative
- emphasize outliers (bigger distance → much bigger squared value)
- allow easier algebra and optimization (especially in multivariate cases with matrices)
- naturally extend to covariance (relationships between dimensions)

So variance is a mathematically powerful measure of spread.

## 3. The Gaussian exponent term

The normal distribution probability density function includes:

$$\text{Exponent} = -\frac{(x - \mu)^2}{2\sigma^2}$$

This term determines how likely a given $x$-value is, relative to distance from $\mu$.

**Key behavior:**

- If $x$ is close to $\mu$ → exponent close to 0 → $\exp(\text{exponent})$ close to 1 (high likelihood)
- If $x$ is far from $\mu$ → exponent becomes a large negative value → $\exp(\text{exponent})$ approaches 0 (low likelihood)

**Why squared distance?** It penalizes points farther from $\mu$ more sharply.

**Why divide by $2\sigma^2$?** $\sigma^2$ scales how strongly distance affects likelihood.
- Large variance: spread-out distribution, points far from $\mu$ are still likely.
- Small variance: tight distribution, far points become extremely unlikely.

This exponent term is also known as:

- the negative quadratic form in 1D
- a simple version of the Mahalanobis distance

## 4. Standard deviation ranges and probability rules

In a normal distribution, standard deviation defines probability regions:

- Within $\pm 1\sigma$ of $\mu$: about 68% of values
- Within $\pm 2\sigma$ of $\mu$: about 95% of values
- Within $\pm 3\sigma$ of $\mu$: about 99.7% of values

This is known as the **68–95–99.7 rule**.

**Meaning:** if $\sigma$ is small, these regions are tight around $\mu$. If $\sigma$ is large, these regions stretch wide across $x$-values.

**Example with $\mu = 6.6$ and $\sigma \approx 2.15$:**

| Range | Interval | Contains |
|---|---|---|
| $\mu \pm \sigma$ | [4.45, 8.75] | ~68% of data |
| $\mu \pm 2\sigma$ | [2.30, 10.90] | ~95% of data |
| $\mu \pm 3\sigma$ | [0.15, 13.05] | ~99.7% of data |

So standard deviation gives a very intuitive "probability ruler" for the distribution.

## 5. Why is this important?

Variance and the exponent term are fundamental in:

- Data modeling
- Clustering
- Machine learning algorithms (Gaussian Mixture Models, Naive Bayes, Kalman filters)
- Error modeling and regression
- Mahalanobis distance in anomaly/outlier detection
- Multivariate normal distributions (covariance matrices)

## 6. Key Takeaways

- Variance is the average squared distance from the mean.
- Standard deviation is the typical (practical) distance from the mean.
- In Gaussian probability, distance is scaled by variance.
- The exponent $-(x - \mu)^2 / (2\sigma^2)$ controls likelihood based on how far $x$ is from $\mu$.
- The 68–95–99.7 rule helps us interpret the spread of a normal distribution.

## 7. Suggestions for further learning

- Covariance matrices (multivariate distributions)
- Mahalanobis distance (generalization of the exponent term to higher dimensions)
- Entropy and information theory (variance appears in Gaussian entropy)
- Bayesian inference with Gaussian priors
- Gaussian mixture models and Expectation-Maximization algorithm

These topics show why variance and the Gaussian formula are so important in real-world data science and AI.

## Topics

[[Covariance]] · [[Entropy]] · [[Mahalanobis distance (topic)]] · [[Maximum likelihood]] · [[Mixture models and EM]] · [[Normal distribution (topic)]] · [[Thresholds and outliers]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[EM for a Gaussian mixture never decreases the likelihood]]
- [[Gaussian mixture model (GMM) on log step length]]
