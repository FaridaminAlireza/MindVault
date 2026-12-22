---
type: concept
level: 2-core
subject: Probability and statistics
source: mathematical_concepts/stochastic_Normal_Distribution.ipynb
tags: [math/probability-statistics, level/2-core]
---
# Normal distribution (notebook)

Map: [[Probability and statistics (map)]] · Source: `mathematical_concepts/stochastic_Normal_Distribution.ipynb`

> [!abstract] Overview *(added)*
> Applications of the **normal (Gaussian) distribution** $N(\mu, \sigma^2)$. It appears everywhere because of the central limit theorem: sums of many small independent effects are approximately normal. Theory: [[Normal distribution]], [[Normal distribution and the Gaussian integral derivation]].

## Applications

1. Used to model observational or measurement errors.
2. Serves as an approximation for the probability distribution of the mean of independent random variables.

The probability density function (PDF) of the normal distribution is given by:

$$f(x) = \frac{1}{\sqrt{2\pi\sigma^2}} \, e^{-\frac{(x-\mu)^2}{2\sigma^2}}$$
where:
1. $x$ is the random variable
2. $\mu$ is the mean
3. $\sigma^2$ is the variance

The cumulative distribution function (CDF) of the normal distribution is given by:

$$\int_{-\infty}^{x} \frac{1}{\sqrt{2\pi\sigma^2}} \, e^{-\frac{(t-\mu)^2}{2\sigma^2}} \, dt$$

where:
1.  $x$ is the upper limit of integration
2.  $\mu$ is the mean
3. $\sigma^2$ is the variance

## Code

```python
# !python3 --version
# !pip3 install matplotlib
import math
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as scipy_stats


def display_plot(plt):
    plt.legend()
    plt.grid()
    plt.show()
    plt.close()

mu, sigma = 0, 0.1
samples = np.random.normal(mu, sigma, 100)

print(samples)

x = np.linspace(-4, 4, 100)
y = scipy_stats.norm.pdf(x)

plt.plot(x, y)

x = np.linspace(-4, 4, 100)
y = scipy_stats.norm.cdf(x)

plt.plot(x, y)
```

## Topics

[[GPS noise]] · [[Integration]] · [[Normal distribution (topic)]] · [[Probability density]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[A still bird's step is GPS noise - the ~3 m mode]]
