---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_laplacian_frequency_domain_continous.py
tags: [math/image-processing, level/3-advanced]
---
# Laplacian in the frequency domain (continuous)

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_laplacian_frequency_domain_continous.py`

> [!warning] Check *(added)*
> Section 13: the sharpened transform is written $F \cdot [-4\pi^2(u^2+v^2)F]$. It should be a subtraction: $F - \big(-4\pi^2(u^2+v^2)\big)F = \big[1 + 4\pi^2(u^2+v^2)\big]F$.

## 1. Introduction

The Laplacian is a second-order derivative operator. Its purpose is to measure how rapidly image intensity changes in space. Because derivatives respond strongly to rapid changes, the Laplacian is useful for:

- Edge enhancement
- Sharpening
- Highlighting fine detail
- Detecting regions of rapid intensity change

Unlike gradient operators, which measure change in a specific direction, the Laplacian measures change equally in all directions. Therefore, it is an **isotropic** operator. "Isotropic" means: the response is independent of direction.

---

## 2. The spatial-domain Laplacian

For a continuous image $f(x,y)$ the Laplacian is defined as:

$$\nabla^2 f(x,y) = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2}$$

**Interpretation:** The Laplacian measures curvature.

**Example:**

- Suppose intensity changes slowly: 10 11 12 13 14. The slope is nearly constant. The second derivative is small. Therefore: Laplacian is small.
- Now suppose: 10 10 10 100 100. The intensity changes abruptly. The slope changes suddenly. The second derivative becomes large. Therefore: Laplacian is large.

---

## 3. Why study the Laplacian in the frequency domain?

The advantage is that differentiation becomes multiplication. Instead of calculating derivatives directly, we multiply by a simple function.

| In spatial processing | In frequency processing |
|---|---|
| Compute second derivatives. | Transform image to frequency domain. |
| Apply Laplacian masks. | Apply an equivalent frequency-domain operation. |
| | Transform back. |

---

## 4. Fourier transform property of derivatives

The key result is:

> Differentiation in space ⇔ Multiplication in frequency

This is the foundation of the Laplacian frequency-domain formula.

- For a first derivative: $\partial/\partial x$ becomes multiplication by $j2\pi u$ in the frequency domain.
- Similarly: $\partial/\partial y$ becomes multiplication by $j2\pi v$.

---

## 5. For the second derivative

*(For continuous Fourier transform)*

Let $F(u,v)$ be the Fourier transform of $f(x,y)$.

- First derivative: $\mathcal{F}[\partial f/\partial x] = j2\pi u\,F(u,v)$
- Take another derivative: $\mathcal{F}[\partial^2 f/\partial x^2] = (j2\pi u)^2\,F(u,v)$

---

## 6. Simplifying the square

Recall: $j^2 = -1$. Therefore:

$$(j2\pi u)^2 = -4\pi^2u^2$$

Thus:

$$\mathcal{F}\left[\frac{\partial^2 f}{\partial x^2}\right] = -4\pi^2u^2\,F(u,v)$$

Similarly:

$$\mathcal{F}\left[\frac{\partial^2 f}{\partial y^2}\right] = -4\pi^2v^2\,F(u,v)$$

---

## 7. Deriving the Laplacian formula

The Laplacian is $\partial^2 f/\partial x^2 + \partial^2 f/\partial y^2$. Using linearity:

$$\mathcal{F}[\nabla^2 f] = \mathcal{F}\left[\frac{\partial^2 f}{\partial x^2}\right] + \mathcal{F}\left[\frac{\partial^2 f}{\partial y^2}\right]$$

Substitute previous results:

$$= -4\pi^2u^2F(u,v) + (-4\pi^2v^2)F(u,v)$$

Factor out $F(u,v)$:

$$= -4\pi^2(u^2+v^2)\,F(u,v)$$

This is the fundamental frequency-domain Laplacian formula for continuous domain.

---

## 9. Why does this emphasize high frequencies?

Observe the factor $(u^2+v^2)$.

- **Near the center:** $u \approx 0$, $v \approx 0$. Therefore $(u^2+v^2) \approx 0$. Low frequencies are multiplied by a very small number.
- **Far from the center:** $u$ and $v$ are large. Therefore $(u^2+v^2)$ becomes large. High frequencies are amplified strongly.

Thus:

- low frequencies → weak response
- high frequencies → strong response

This is why the Laplacian behaves as a highpass operator.

---

## 10. Radial interpretation

Distance from the frequency origin is $D^2 = u^2 + v^2$. Therefore the Laplacian multiplier may also be written as:

$$-4\pi^2D^2$$

This shows that the response depends only on distance from the origin. Therefore: The Laplacian is isotropic. Its behavior is identical in all directions.

---

## 11. Laplacian filter shape

- **At the frequency origin:** $u = 0$, $v = 0$. Therefore $H = 0$.
- **Moving away from the center:** $D$ increases. Therefore $H$ increases proportionally to $D^2$.

Unlike lowpass filters, the Laplacian is weakest at the center and strongest near the outer frequencies.

---

## 12. Sharpening using the Laplacian

The Laplacian itself highlights rapid changes. To sharpen an image, combine the original image with its Laplacian. General form:

$$\text{Sharpened Image} = \text{Original Image} + \text{Laplacian Image}$$

The sign convention depends on the definition used for the Laplacian. Some texts use Original + Laplacian; others use Original − Laplacian. Both are equivalent after accounting for sign conventions.

---

## 13. Frequency-domain sharpening formula

Let $F(u,v)$ be the image transform. The Laplacian transform is $-4\pi^2(u^2+v^2)F(u,v)$. The sharpened image transform becomes:

$$G(u,v) = F(u,v) * \left[-4\pi^2(u^2+v^2)F(u,v)\right]$$

Factor out $F(u,v)$:

$$G(u,v) = \left[1 + 4\pi^2(u^2+v^2)\right]F(u,v)$$

This is the frequency-domain sharpening filter.

---

## 14. Interpreting the sharpening filter

The multiplier is $1 + 4\pi^2(u^2+v^2)$.

- **At low frequencies:** $u^2+v^2 \approx 0$. Multiplier ≈ 1. Low frequencies remain almost unchanged.
- **At high frequencies:** $u^2+v^2$ is large. Multiplier becomes much larger than 1. High frequencies are amplified. Therefore fine detail, edges, texture are enhanced.

---

## Key properties of Laplacian filter

- Isotropic.
- Depends only on distance from the origin.
- Suppresses low frequencies.
- Amplifies high frequencies.
- Acts as a highpass operator.
- Useful for image sharpening.
- Frequency-domain sharpening filter:

$$H(u,v) = 1 + 4\pi^2(u^2+v^2) \quad\text{or equivalently}\quad H(u,v) = 1 + 4\pi^2D^2$$

This filter preserves low frequencies while increasingly amplifying higher frequencies as distance from the frequency origin increases.

## Topics

[[Derivative]] · [[Fourier transform]] · [[Frequency-domain filtering]] · [[Laplacian]]
