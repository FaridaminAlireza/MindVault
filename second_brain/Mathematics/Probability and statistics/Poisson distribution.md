---
type: concept
level: 2-core
subject: Probability and statistics
source: mathematical_concepts/stats_poisson_dist.py
tags: [math/probability-statistics, level/2-core]
---
# Poisson distribution

Map: [[Probability and statistics (map)]] · Source: `mathematical_concepts/stats_poisson_dist.py`

![[poisson.png|560]]
*Figure: Poisson probabilities for mean rates λ = 1, 4 and 10: the distribution is centred near λ, its variance also equals λ, and it becomes more symmetric as λ grows.*


*Poisson distribution (from Bernoulli)*

## 1. Background and motivation

The Poisson distribution models the number of times an event occurs in a fixed interval of time or space.

Typical examples:

- Number of emails received per hour
- Number of phone calls per minute
- Number of radioactive decays per second
- Number of defects on a sheet of material

> **The key idea:** Events are rare, occur independently, and we only care about how many occur in a given interval.

---

## 2. Bernoulli random variable

A Bernoulli random variable models a single trial with two outcomes. Let $X \sim \text{Bernoulli}(p)$.

**Possible values:**

- $X = 1$ (success) with probability $p$
- $X = 0$ (failure) with probability $1 - p$

**Expectation:** $E[X] = p$

**Variance:** $\operatorname{Var}(X) = p(1 - p)$

---

## 3. Binomial distribution (from Bernoulli)

A Binomial random variable counts the number of successes in $n$ independent Bernoulli trials. Let

$$X = X_1 + X_2 + \dots + X_n$$

where each $X_i \sim \text{Bernoulli}(p)$, independent. Then $X \sim \text{Binomial}(n, p)$.

**Probability mass function:**

$$P(X = k) = C(n, k)\,p^k(1 - p)^{n - k}$$

**Expectation:** $E[X] = np$

**Variance:** $\operatorname{Var}(X) = np(1 - p)$

---

## 4. Why we move from Binomial to Poisson

Binomial assumes:

- A fixed number of trials
- Each trial has the same probability

But in many real-world problems:

- Time is continuous
- Number of opportunities is very large
- Probability per opportunity is very small

This motivates taking a limit of the Binomial distribution.

---

## 5. Dividing time into small intervals

Assume we observe events over 1 unit of time. Divide this interval into $n$ equal subintervals: each subinterval has length $1/n$.

Assume:

- At most one event can occur in a very small subinterval
- Events in different subintervals are independent

Each subinterval is treated as a Bernoulli trial.

---

## 6. Why the probability is λ / n

Let $\lambda$ be the event rate: $\lambda$ = expected number of events per unit time.

If we look at an interval of length $1/n$: expected number of events in that interval is

$$\lambda \cdot \frac1n = \frac{\lambda}{n}$$

For very small intervals:

- Probability of one event ≈ expected number of events
- Probability of two or more events ≈ 0

Thus:

$$p_n = \frac{\lambda}{n}$$

This is why we divide $\lambda$ by $n$, even though $\lambda$ is already "per unit time".

If we did NOT divide by $n$:

- Expected events would grow without bound
- No meaningful limiting distribution would exist

---

## 7. Binomial model used for the limit

Let $X_n \sim \text{Binomial}(n, \lambda/n)$. This models:

- $n$ tiny intervals
- each interval has a small chance of an event

**Expectation:** $E[X_n] = n \cdot (\lambda/n) = \lambda$

**Variance:** $\operatorname{Var}(X_n) = n \cdot (\lambda/n)(1 - \lambda/n) = \lambda(1 - \lambda/n)$

---

## 8. Taking the Poisson limit

We now let $n \to \infty$. The probability mass function of $X_n$ is:

$$P(X_n = k) = C(n, k)\left(\frac{\lambda}{n}\right)^k\left(1 - \frac{\lambda}{n}\right)^{n - k}$$

As $n \to \infty$:

- $C(n, k)(1/n)^k \to 1/k!$
- $(1 - \lambda/n)^n \to e^{-\lambda}$
- $(1 - \lambda/n)^{-k} \to 1$

Combining all limits:

$$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}$$

---

## 9. Poisson distribution (definition)

A random variable $X$ has a Poisson distribution with parameter $\lambda > 0$ if:

$$P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \quad \text{for } k = 0, 1, 2, \dots$$

---

## 10. Why this is a valid distribution

**Non-negativity:** All terms are non-negative.

**Sum to 1:** Sum over $k$ from 0 to infinity:

$$e^{-\lambda}\sum \frac{\lambda^k}{k!} = e^{-\lambda} \cdot e^{\lambda} = 1$$

---

## 11. Expectation of Poisson

$$E[X] = \sum k\,\frac{\lambda^k e^{-\lambda}}{k!}$$

Rewrite:

$$k \cdot \frac{\lambda^k}{k!} = \lambda \cdot \frac{\lambda^{k-1}}{(k-1)!}$$

Thus:

$$E[X] = \lambda e^{-\lambda}\sum \frac{\lambda^j}{j!} = \lambda e^{-\lambda}e^{\lambda} = \lambda$$

---

## 12. Variance of Poisson

Use $\operatorname{Var}(X) = E[X^2] - (E[X])^2$.

First compute: $E[X(X - 1)] = \lambda^2$

Then: $E[X^2] = E[X(X - 1)] + E[X] = \lambda^2 + \lambda$

Thus:

$$\operatorname{Var}(X) = (\lambda^2 + \lambda) - \lambda^2 = \lambda$$

---

## 13. Why mean = variance = λ

**Key reasons:**

- Events occur independently
- No clustering or regular spacing
- Only randomness is whether events occur at all

**From the Binomial limit:** Mean → $\lambda$, Variance → $\lambda$

**From structure:** Poisson is a sum of infinitely many Bernoulli variables with tiny probabilities: each contributes equally to mean and variance.

---

## 14. Interpretation of λ

$\lambda$ is:

- Expected number of events per unit interval
- The mean of the distribution
- The variance of the distribution

If $\lambda = 5$: on average, 5 events occur. Typical fluctuations are of size $\sqrt5$.

---

## 15. Examples

**Example 1: Emails** — $\lambda = 2$ emails/hour

- Probability of exactly 3 emails: $P(X = 3) = \dfrac{2^3e^{-2}}{3!} \approx 0.18$
- Probability of no emails: $P(X = 0) = e^{-2} \approx 0.135$

**Example 2: Radioactive decay** — $\lambda = 4$ decays/minute

- Mean = 4
- Variance = 4
- Standard deviation = 2

---

## 16. Poisson vs Binomial

| Binomial | Poisson |
|---|---|
| Fixed number of trials | Random number of events |
| Probability $p$ | Rate $\lambda$ |
| Finite $n$ | Limit of Binomial as $n \to \infty$, $p \to 0$, $np \to \lambda$ |

---

## 17. When Poisson is not appropriate

Poisson fails when:

- Events are dependent
- Events cluster (variance > mean)
- Events are too regular (variance < mean)
- Rate $\lambda$ is not constant

---

## 18. Big picture connection

> Bernoulli → Binomial → Poisson

| | |
|---|---|
| Bernoulli | Single yes/no event |
| Binomial | Count of successes in finite trials |
| Poisson | Count of events in continuous time/space via a limit |

## Topics

[[Binomial distribution]] · [[Poisson distribution (topic)]] · [[Variance and standard deviation (topic)]]
