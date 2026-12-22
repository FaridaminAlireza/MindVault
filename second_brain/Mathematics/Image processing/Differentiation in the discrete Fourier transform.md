---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_differentiation_in_fouriter_transform_discrete.py
tags: [math/image-processing, level/3-advanced]
---
# Differentiation in the discrete Fourier transform

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_differentiation_in_fouriter_transform_discrete.py`


*Part 1 — Discrete differentiation and the DFT*

## 1. The basic idea

For a continuous function, $\dfrac{df(x)}{dx}$ has Fourier transform:

$$j2\pi u\,F(u)$$

In a discrete image, we cannot take an infinitesimally small derivative. Instead, we approximate the derivative using differences. For example, the forward difference is:

$$\frac{df}{dx} \approx f[x+1] - f[x]$$

We want to find the DFT of this difference.

## 2. Define the DFT

For an $N$-point discrete signal:

$$F[k] = \sum_{n=0}^{N-1} f[n]\,e^{-j2\pi kn/N}$$

Let $g[n] = f[n+1] - f[n]$. We want to find $G[k]$.

## 3. Take the DFT of the difference

By definition:

$$G[k] = \sum_{n=0}^{N-1} g[n]\,e^{-j2\pi kn/N}$$

Substitute $g[n] = f[n+1] - f[n]$. Therefore:

$$G[k] = \sum f[n+1]\,e^{-j2\pi kn/N} - \sum f[n]\,e^{-j2\pi kn/N}$$

## 4. Focus on the first sum

Consider $\sum f[n+1]\,e^{-j2\pi kn/N}$.

Make the change of variable $m = n+1$, therefore $n = m-1$. Substitute: $e^{-j2\pi kn/N}$ becomes $e^{-j2\pi k(m-1)/N}$. Separate the exponent:

$$e^{-j2\pi km/N}\,e^{+j2\pi k/N}$$

Therefore the first sum becomes:

$$e^{+j2\pi k/N}\sum f[m]\,e^{-j2\pi km/N}$$

But the sum is exactly $F[k]$. Therefore:

$$\text{first sum} = e^{+j2\pi k/N}\,F[k]$$

## 5. Put everything together

We had $G[k] = \text{first sum} - \text{second sum}$. Therefore:

$$G[k] = e^{+j2\pi k/N}\,F[k] - F[k]$$

Factor out $F[k]$:

$$G[k] = \left[e^{+j2\pi k/N} - 1\right]F[k]$$

Therefore:

$$\boxed{\text{DFT}\{f[n+1] - f[n]\} = \left[e^{+j2\pi k/N} - 1\right]F[k]}$$

This is the discrete equivalent of the continuous result:

$$\mathcal{F}\left\{\frac{df}{dx}\right\} = j2\pi u\,F(u)$$

## 6. Why is this similar to j2πu?

For small values of $k/N$:

$$e^{j\theta} - 1 \approx j\theta, \quad\text{where } \theta = 2\pi k/N$$

Therefore:

$$e^{+j2\pi k/N} - 1 \approx j2\pi k/N$$

So the discrete result approaches the continuous result:

$$G[k] \approx j2\pi(k/N)\,F[k]$$

The important idea is:

```
DIFFERENTIATION
       ↓
DIFFERENCE IN DISCRETE DOMAIN
       ↓
MULTIPLICATION IN FREQUENCY DOMAIN
```

## 7. Central difference

Another common discrete derivative is:

$$g[n] = \frac{f[n+1] - f[n-1]}{2}$$

Its DFT is:

$$G[k] = \frac{e^{+j2\pi k/N} - e^{-j2\pi k/N}}{2}\,F[k]$$

Using $e^{j\theta} - e^{-j\theta} = 2j\sin\theta$ we get:

$$G[k] = j\sin(2\pi k/N)\,F[k]$$

So:

$$\boxed{\text{DFT}\{\text{central difference}\} = j\sin(2\pi k/N)\,F[k]}$$

## 8. 2D version

For an image $f[m,n]$, a forward difference in the x-direction is:

$$g[m,n] = f[m+1,n] - f[m,n]$$

Its 2D DFT is:

$$G[u,v] = \left[e^{+j2\pi u/M} - 1\right]F[u,v]$$

Similarly, in the y-direction, $g[m,n] = f[m,n+1] - f[m,n]$ gives:

$$G[u,v] = \left[e^{+j2\pi v/N} - 1\right]F[u,v]$$

Therefore:

| Spatial operation | Frequency-domain multiplication |
|---|---|
| x-difference | $\left[e^{+j2\pi u/M} - 1\right]$ |
| y-difference | $\left[e^{+j2\pi v/N} - 1\right]$ |

## Topics

[[Derivative]] · [[Fourier transform]]
