---
type: concept
level: 2-core
subject: Probability and statistics
source: mathematical_concepts/stats_normal_dist.py
tags: [math/probability-statistics, level/2-core]
---
# Normal distribution

Map: [[Probability and statistics (map)]] · Source: `mathematical_concepts/stats_normal_dist.py`

![[normal_rule.png|560]]
*Figure: The normal density with its central areas: about 68.3 % of values lie within one standard deviation of the mean, 95.4 % within two and 99.7 % within three.*



*From Bernoulli to Binomial, Poisson, and Normal Distributions*

---

## 1. Binomial distribution

**Definition:** A Binomial random variable $X$ counts the number of successes in $n$ independent Bernoulli trials, each with success probability $p$.

**Key idea:** Each trial has only two outcomes: success (1) or failure (0).

**Indicator variable representation:** Let $X_i = 1$ if trial $i$ is a success, 0 otherwise. Then:

$$X = X_1 + X_2 + \dots + X_n$$

**Expectation:** $E[X_i] = p$. Using linearity of expectation:

$$E[X] = E[X_1 + \dots + X_n] = np$$

**Variance:** $\operatorname{Var}(X_i) = p(1 - p)$. Since trials are independent:

$$\operatorname{Var}(X) = \operatorname{Var}(X_1 + \dots + X_n) = np(1 - p)$$

**Binomial probability mass function:**

$$P(X = k) = \frac{n!}{k!(n-k)!}\,p^k(1-p)^{n-k}$$

---

## 2. Poisson distribution

**Motivation:** Used to model the number of rare events occurring in a fixed time or space interval.

**Poisson as a limit of Binomial:** Start with Binomial$(n, p)$:

- Let $n \to \infty$
- Let $p \to 0$
- Keep $\lambda = np$ fixed

**Why divide the rate by $n$?** The rate $\lambda$ is per unit time. If we divide the unit into $n$ subintervals, then:

- Each subinterval has probability $p = \lambda / n$
- This ensures the expected number of events remains $\lambda$

**Poisson probability mass function:**

$$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}$$

**Mean and variance:** $E[X] = \lambda$, $\operatorname{Var}(X) = \lambda$

**Why mean equals variance?** Because Poisson counts independent rare events. Each contributes both to average count and variability in the same way.

---

## 3. Normal distribution

**Definition:** A continuous distribution describing symmetric, bell-shaped behavior.

**Parameters:** Mean $= \mu$, Variance $= \sigma^2$

**Density function shape:** Bell curve centered at $\mu$. Width controlled by $\sigma$.

---

## 4. Deriving Normal from Binomial (De Moivre–Laplace)

**Goal:** Approximate Binomial$(n, p)$ for large $n$ using a Normal distribution.

**Key insight:** For large $n$, Binomial probabilities cluster tightly around the mean $np$.

**Why $k$ is near $np$:**

- The mean of $X$ is $np$
- The variance is $np(1-p)$
- Most probability mass lies within a few standard deviations of $np$
- Far-away values are exponentially unlikely

**Important clarification:**

- $n$ is the number of trials
- $k$ is the number of successes
- $k$ varies from 0 to $n$
- $k \approx np$ means "most likely values of $k$"

---

## 5. Using logarithms

We start from:

$$P(X = k) = \frac{n!}{k!(n-k)!}\,p^k(1-p)^{n-k}$$

Take logarithms:

$$\log P(X = k) = \log n! - \log k! - \log(n-k)! + k\log p + (n-k)\log(1-p)$$

**Why logs?**

- Products become sums
- Factorials become smooth functions
- Enables Taylor expansion

---

## 6. Stirling approximation

For large $m$:

$$\log m! \approx m\log m - m + \tfrac12\log(2\pi m)$$

Apply this to $n!$, $k!$, $(n-k)!$. After simplification, many linear terms cancel.

---

## 7. Taylor expansion around the mean

Define $f(k) = \log P(X = k)$. Expand around $k = np$: $k = np + h$.

**Taylor expansion:**

$$f(k) \approx f(np) + f'(np)h + \tfrac12 f''(np)h^2$$

**Key result:** $f'(np) = 0$ because probability is maximized at the mean. So:

$$f(k) \approx f(np) - \frac{(k - np)^2}{2np(1-p)}$$

> This quadratic term determines the bell shape.

---

## 8. Returning from log-probability to probability

Since $P(X = k) = \exp(f(k))$, we get:

$$P(X = k) \approx \exp(f(np)) \cdot \exp\left(-\frac{(k - np)^2}{2np(1-p)}\right)$$

**Why $\exp(f(np))$ is a constant:**

- It does not depend on $k$
- It only scales the height of the curve
- The shape is entirely determined by the quadratic term

The constant is fixed by normalization.

---

## 9. Where π comes from

To ensure probabilities sum to 1: Sum over $k$ is approximated by an integral for large $n$. This leads to the Gaussian integral:

$$\int \exp\left(-\frac{x^2}{2\sigma^2}\right)dx = \sqrt{2\pi\sigma^2}$$

> That is where $\pi$ appears. It comes purely from normalization, not from Taylor expansion.

---

## 10. Gaussian integral proof

Define:

$$I = \int_{-\infty}^{\infty} \exp(-x^2)\,dx$$

Square it:

$$I^2 = \iint \exp(-(x^2 + y^2))\,dx\,dy$$

Switch to polar coordinates: $x = r\cos\theta$, $y = r\sin\theta$

---

## 11. Jacobian explanation

**Why Jacobian appears:**

- $dx\,dy$ represents a tiny rectangle
- In polar coordinates, area becomes a sector
- Sector area $= r\,dr\,d\theta$

**Jacobian determinant:**

$$\left|\frac{\partial(x,y)}{\partial(r,\theta)}\right| = r$$

So: $dx\,dy = r\,dr\,d\theta$

Integral becomes:

$$\int_0^{2\pi} d\theta \times \int_0^{\infty} r\exp(-r^2)\,dr$$

- The angular part gives $2\pi$
- The radial part gives $1/2$

**Result:** $I^2 = \pi$, so $I = \sqrt{\pi}$

---

## 12. Final Binomial → Normal approximation

For large $n$:

$$\text{Binomial}(n, p) \approx \text{Normal}(\text{mean} = np,\ \text{variance} = np(1-p))$$

**Approximate probability:**

$$P(X = k) \approx \frac{1}{\sqrt{2\pi np(1-p)}}\exp\left(-\frac{(k - np)^2}{2np(1-p)}\right)$$

---

## 13. How to use Normal with Binomial parameters

**Given:** $n$ trials, success probability $p$

**Compute:**

- mean $= np$
- variance $= np(1-p)$
- standard deviation $= \sqrt{np(1-p)}$

**Then:**

- Convert $k$ to a z-score: $z = \dfrac{k - np}{\sqrt{np(1-p)}}$
- Use Normal distribution tables or CDF

**Optional — Continuity correction:** Use $k \pm 0.5$ for better accuracy

---

## 14. Big picture relationship

| Distribution | Description |
|---|---|
| Bernoulli | Single trial, two outcomes |
| Binomial | Sum of many Bernoulli trials |
| Poisson | Limit of Binomial for rare events |
| Normal | Limit of Binomial (and Poisson) for large sample sizes |

> **Core idea:** When many independent random contributions are added together, the distribution becomes Normal.

---

## Binomial to Normal – intuition

**1) Why Normal appears**

- Binomial counts many independent small effects
- Each trial adds 0 or 1
- The total is a sum of many independent contributions
- By averaging effects, randomness smooths out

**2) Why symmetry appears**

- Deviations above and below the mean are equally likely
- Large deviations require many unlikely outcomes

**3) Why quadratic exponent**

- Probability decreases fastest near the peak
- Log-probability is smooth
- Any smooth peak looks quadratic when zoomed in

**4) Why variance controls width**

- Large variance → wide bell
- Small variance → narrow bell

**5) Big idea**

> Normal distribution is not special — it is inevitable. It is what randomness looks like at large scale.

---

## Binomial to Normal – formal proof outline

1. **Start with Binomial PMF**
   $$P(X = k) = \frac{n!}{k!(n-k)!}\,p^k(1-p)^{n-k}$$
2. **Take logarithm**
   $$f(k) = \log n! - \log k! - \log(n-k)! + k\log p + (n-k)\log(1-p)$$
3. **Apply Stirling approximation**
   $$\log m! \approx m\log m - m + \tfrac12\log(2\pi m)$$
4. **Simplify $f(k)$** — Obtain a smooth function of $k$
5. **Expand around the maximum** — Mean $= np$. Set $k = np + h$. Taylor expand:
   $$f(k) \approx f(np) + \tfrac12 f''(np)h^2$$
6. **Compute second derivative**
   $$f''(np) = -\frac{1}{np(1-p)}$$
7. **Exponentiate**
   $$P(X = k) \approx \exp(f(np)) \cdot \exp\left(-\frac{(k-np)^2}{2np(1-p)}\right)$$
8. **Normalize** — Use Gaussian integral:
   $$\int \exp\left(-\frac{x^2}{2\sigma^2}\right)dx = \sqrt{2\pi\sigma^2}$$
9. **Final result**
   $$\text{Binomial}(n,p) \approx \text{Normal}(\text{mean}=np,\ \text{variance}=np(1-p))$$

## Topics

[[Binomial distribution]] · [[Integration]] · [[Jacobian]] · [[Logarithm and exponential]] · [[Normal distribution (topic)]] · [[Poisson distribution (topic)]] · [[Polar coordinates (topic)]] · [[Taylor series]] · [[Variance and standard deviation (topic)]]

## See also (other sources)

- [[A still bird's step is GPS noise - the ~3 m mode]]
