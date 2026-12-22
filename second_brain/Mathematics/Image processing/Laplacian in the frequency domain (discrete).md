---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_laplacian_frequency_domain_discrete.py
tags: [math/image-processing, level/3-advanced]
---
# Laplacian in the frequency domain (discrete)

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_laplacian_frequency_domain_discrete.py`


## 1. Introduction

The Laplacian is a second-order derivative operator. Its purpose is to measure how rapidly image intensity changes in space.

For a discrete image, we cannot take an infinitesimally small derivative. Instead, derivatives are approximated using differences between neighboring pixels. Because differences respond strongly to rapid changes, the discrete Laplacian is useful for:

- Edge enhancement
- Sharpening
- Highlighting fine detail
- Detecting regions of rapid intensity change

Unlike gradient operators, which measure change in a specific direction, the Laplacian combines the second differences in the x and y directions.

For the standard 4-neighbor Laplacian, the result is isotropic with respect to the horizontal and vertical axes of the discrete grid, although discrete rotational symmetry is not perfect.

---

## 2. The discrete spatial-domain Laplacian

For a continuous image $f(x,y)$:

$$\nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2}$$

For a discrete image $f[m,n]$, we approximate the second derivatives using second differences.

- In the x-direction: $\dfrac{\partial^2 f}{\partial x^2} \approx f[m+1,n] - 2f[m,n] + f[m-1,n]$
- In the y-direction: $\dfrac{\partial^2 f}{\partial y^2} \approx f[m,n+1] - 2f[m,n] + f[m,n-1]$

Therefore the discrete Laplacian is:

$$\nabla^2 f[m,n] = f[m+1,n] + f[m-1,n] + f[m,n+1] + f[m,n-1] - 4f[m,n]$$

---

## 3. Discrete Laplacian mask

The previous equation corresponds to:

$$h = \begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}$$

Therefore $\nabla^2 f = f * h$, where $h$ is the discrete Laplacian mask. This is a convolution operation. This immediately suggests that we can use the convolution theorem:

> convolution in spatial domain ⇔ multiplication in frequency domain

---

## 4. Why study the Laplacian in the frequency domain?

The advantage is that spatial operations such as convolution and discrete differences become multiplication in the frequency domain.

| In spatial processing | In frequency processing |
|---|---|
| Compute differences between neighboring pixels. | Transform the image to the frequency domain. |
| Combine the second differences. | Multiply by the frequency response of the discrete Laplacian. |
| Or apply a Laplacian mask. | Transform back. |

---

## 5. Discrete Fourier transform

For an $M \times N$ image, the 2D DFT is:

$$F[u,v] = \sum_{m,n} f[m,n]\,e^{-j2\pi(um/M + vn/N)}$$

The inverse DFT reconstructs the image:

$$f[m,n] = \frac{1}{MN}\sum_{u,v} F[u,v]\,e^{+j2\pi(um/M + vn/N)}$$

The important point is that the DFT represents the image as a collection of discrete frequency components.

---

## 6. Discrete differentiation

In the continuous case: $\dfrac{d}{dx} \Leftrightarrow j2\pi u$. But in the discrete case, we approximate the derivative using a difference. For example, use the forward difference:

$$g[m,n] = f[m+1,n] - f[m,n]$$

We now derive what this operation becomes in the frequency domain.

---

## 7. DFT of the discrete first difference

Take the 2D DFT:

$$G[u,v] = \text{DFT}\{f[m+1,n] - f[m,n]\}$$

By linearity:

$$G[u,v] = \text{DFT}\{f[m+1,n]\} - \text{DFT}\{f[m,n]\}$$

The second term is simply $F[u,v]$. For the first term, shifting the image by one pixel in the x-direction produces a frequency-domain multiplication factor $e^{+j2\pi u/M}$. Therefore:

$$\text{DFT}\{f[m+1,n]\} = e^{+j2\pi u/M}\,F[u,v]$$

Thus:

$$G[u,v] = \left[e^{+j2\pi u/M} - 1\right]F[u,v]$$

Therefore:

> forward difference in x ⇔ multiplication by $\left[e^{+j2\pi u/M} - 1\right]$

Similarly, for the y-direction, $f[m,n+1] - f[m,n]$ becomes $\left[e^{+j2\pi v/N} - 1\right]F[u,v]$. Therefore:

> forward difference in y ⇔ multiplication by $\left[e^{+j2\pi v/N} - 1\right]$

This is the discrete equivalent of $d/dx \Leftrightarrow j2\pi u$ and $d/dy \Leftrightarrow j2\pi v$.

---

## 8. Discrete second difference

The discrete second derivative in x is $f[m+1,n] - 2f[m,n] + f[m-1,n]$. We can obtain its frequency-domain multiplier by applying the first-difference idea twice. For the second difference:

$$D_{xx} = f[m+1,n] - 2f[m,n] + f[m-1,n]$$

Its DFT becomes:

$$\text{DFT}\{D_{xx}\} = \left[e^{+j2\pi u/M} - 2 + e^{-j2\pi u/M}\right]F[u,v]$$

Use $e^{j\theta} + e^{-j\theta} = 2\cos\theta$. Therefore:

$$\text{DFT}\{D_{xx}\} = \left[2\cos(2\pi u/M) - 2\right]F[u,v]$$

Using $\cos\theta - 1 = -2\sin^2(\theta/2)$ we obtain $2\cos\theta - 2 = -4\sin^2(\theta/2)$. Therefore:

$$\boxed{\text{DFT}\left\{\tfrac{\partial^2 f}{\partial x^2}\text{ (discrete)}\right\} = -4\sin^2(\pi u/M)\,F[u,v]}$$

Similarly:

$$\boxed{\text{DFT}\left\{\tfrac{\partial^2 f}{\partial y^2}\text{ (discrete)}\right\} = -4\sin^2(\pi v/N)\,F[u,v]}$$

This is the key difference from the continuous case.

| Continuous | Discrete |
|---|---|
| $-4\pi^2u^2$ | $-4\sin^2(\pi u/M)$ |

---

## 9. Deriving the discrete Laplacian

The discrete Laplacian is $\nabla^2 f = D_{xx} + D_{yy}$, where:

$$D_{xx} = f[m+1,n] - 2f[m,n] + f[m-1,n], \qquad D_{yy} = f[m,n+1] - 2f[m,n] + f[m,n-1]$$

Therefore:

$$\text{DFT}\{\nabla^2 f\} = \text{DFT}\{D_{xx}\} + \text{DFT}\{D_{yy}\}$$

Substitute the previous results:

$$= \left[-4\sin^2(\pi u/M)\right]F[u,v] + \left[-4\sin^2(\pi v/N)\right]F[u,v]$$

Factor out $F[u,v]$:

$$= -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]\,F[u,v]$$

Therefore:

### Discrete frequency-domain Laplacian

$$L[u,v] = -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$$

and:

$$\boxed{\text{DFT}\{\nabla^2 f\} = L[u,v]\,F[u,v]}$$

This is the discrete counterpart of the continuous result: $-4\pi^2(u^2+v^2)\,F(u,v)$.

---

## 10. Why does the discrete formula look different?

| Continuous Laplacian | Discrete Laplacian |
|---|---|
| $-4\pi^2(u^2+v^2)$ | $-4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$ |

Why? Because the discrete image does not contain continuous derivatives. It contains samples. Therefore:

- continuous derivative → discrete difference
- and consequently: continuous frequency multiplier → discrete frequency multiplier

For low frequencies, the two become very similar. Recall $\sin(x) \approx x$ for small $x$. Therefore:

$$\sin(\pi u/M) \approx \pi u/M, \qquad \sin(\pi v/N) \approx \pi v/N$$

So $-4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$ approximately becomes:

$$-4\pi^2\left[(u/M)^2 + (v/N)^2\right]$$

This is why the discrete result resembles the continuous Laplacian at low frequencies.

---

## 11. Why does the discrete Laplacian emphasize high frequencies?

The discrete multiplier is:

$$L[u,v] = -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$$

At the frequency origin, $u = 0$, $v = 0$. Therefore $\sin(0) = 0$ and $L[0,0] = 0$. Thus the constant or DC component is removed.

As we move away from the origin, the sine terms generally increase, so the magnitude of the Laplacian response increases. Therefore:

- low frequencies → weak response
- high frequencies → strong response

This is why the discrete Laplacian behaves as a highpass operator.

---

## 12. Radial interpretation

For the continuous Laplacian we could write $D^2 = u^2 + v^2$ and $H(u,v) = -4\pi^2D^2$. For the discrete Laplacian, the corresponding quantity is:

$$D_{\text{discrete}}^2 = \sin^2(\pi u/M) + \sin^2(\pi v/N)$$

Therefore:

$$H_L[u,v] = -4D_{\text{discrete}}^2 \quad\text{or}\quad H_L[u,v] = -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$$

This shows that the response depends on the discrete frequency coordinates through their sine terms. For the 4-neighbor Laplacian, the frequency response has the symmetry of the discrete grid rather than perfect continuous rotational symmetry.

---

## 13. Laplacian filter shape

At the frequency origin, $u = 0$, $v = 0$. Therefore $H_L[0,0] = 0$.

Moving away from the origin, $\sin^2(\pi u/M)$ and/or $\sin^2(\pi v/N)$ increase. Therefore the magnitude of the Laplacian response generally increases away from the origin.

Unlike a lowpass filter, the Laplacian is weakest at the center and strongly responds to higher frequencies. Because this is a discrete frequency domain, the response is periodic and bounded. This is another important difference from the continuous formula.

---

## 14. Sharpening using the Laplacian

The Laplacian highlights rapid intensity changes. To sharpen an image, we combine the original image with a Laplacian-derived image. Suppose we use:

$$\text{sharpened image} = \text{original image} - \text{Laplacian image}$$

The sign depends on the particular definition of the Laplacian mask. Our Laplacian mask is:

$$\begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}$$

Its frequency response is negative: $H_L[u,v] = -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$. Therefore:

$$G[u,v] = F[u,v] - H_L[u,v]\,F[u,v]$$

Factor out $F[u,v]$:

$$G[u,v] = \left[1 - H_L[u,v]\right]F[u,v]$$

Substitute $H_L$:

$$G[u,v] = \left\{1 + 4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]\right\}F[u,v]$$

Therefore the discrete sharpening filter is:

$$\boxed{H_{\text{sharp}}[u,v] = 1 + 4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]}$$

---

## 15. Interpreting the discrete sharpening filter

The multiplier is $H_{\text{sharp}}[u,v] = 1 + 4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$.

- **At the frequency origin** ($u = 0$, $v = 0$): $H_{\text{sharp}}[0,0] = 1$. So the DC component is preserved.
- **At low frequencies:** $\sin^2(\pi u/M)$ and $\sin^2(\pi v/N)$ are small. Therefore $H_{\text{sharp}} \approx 1$. Low frequencies remain almost unchanged.
- **At higher frequencies:** the sine terms become larger. Therefore $H_{\text{sharp}} > 1$. Higher-frequency components are amplified. Therefore fine detail, edges, texture are enhanced.

---

## 16. Connection between continuous and discrete forms

| | Continuous | Discrete |
|---|---|---|
| First derivative / forward difference | $\dfrac{d}{dx} \Leftrightarrow j2\pi u$ | $f[m+1,n] - f[m,n] \Leftrightarrow \left[e^{j2\pi u/M} - 1\right]$ |
| Second derivative / second difference | $\dfrac{d^2}{dx^2} \Leftrightarrow -4\pi^2u^2$ | $f[m+1,n] - 2f[m,n] + f[m-1,n] \Leftrightarrow -4\sin^2(\pi u/M)$ |
| Laplacian | $\nabla^2 \Leftrightarrow -4\pi^2(u^2+v^2)$ | $\nabla^2_{\text{discrete}} \Leftrightarrow -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$ |

Therefore the overall idea is unchanged:

> spatial differentiation → frequency-domain multiplication

but the exact multiplier changes because we are working with discrete samples.

---

## 17. Why the discrete Laplacian is useful

The discrete Laplacian provides a direct connection between spatial filtering and frequency filtering.

- **Spatial domain:** apply the Laplacian mask $\begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}$
- **Frequency domain:** multiply $F[u,v]$ by $-4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$

The two operations produce the same result under the corresponding DFT/circular-convolution conditions.

---

## Key properties of the discrete Laplacian filter

- It is a second-order difference operator.
- It measures local curvature/change.
- It uses neighboring pixels.
- The standard 4-neighbor version uses $\begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}$
- It is a convolution operation.
- Convolution becomes multiplication under the DFT.
- Its frequency response is: $H_L[u,v] = -4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$
- It is zero at the DC frequency.
- It suppresses low frequencies relative to higher-frequency components.
- It behaves as a highpass-type operator.
- It is useful for edge enhancement and sharpening.
- The corresponding sharpening filter is: $H_{\text{sharp}}[u,v] = 1 + 4\left[\sin^2(\pi u/M) + \sin^2(\pi v/N)\right]$
- At low frequencies, the discrete formula approaches the continuous behavior because $\sin(x) \approx x$ for small $x$.

## Topics

[[Convolution]] · [[Derivative]] · [[Fourier transform]] · [[Frequency-domain filtering]] · [[Laplacian]] · [[Rotation]]

## See also (other sources)

- [[Signals and systems - main terms]]
