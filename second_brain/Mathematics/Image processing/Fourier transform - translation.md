---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transform_translation_property.py
tags: [math/image-processing, level/2-core]
---
# Fourier transform: translation

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transform_translation_property.py`

> [!abstract] Overview *(added)*
> **Translation property:** shifting an image in space only changes the **phase** of its Fourier transform (multiplication by $e^{-j2\pi(ux_0/M + vy_0/N)}$), not its magnitude; and multiplying an image by such a complex exponential shifts its spectrum. The second fact is used to move the zero frequency to the centre of the displayed spectrum.

## Fourier transform translation properties

This note proves the two translation properties of the 2-D DFT and explains why $(-1)^{x+y}$ appears when the frequency shift is $M/2$, $N/2$.

---

## 1. The 2-D DFT

For an $M \times N$ image $f(x,y)$, the 2-D DFT is:

$$F(u,v) = \sum_{x=0}^{M-1}\sum_{y=0}^{N-1} f(x,y)\,e^{-j2\pi(ux/M + vy/N)}$$

We use $f(x,y) \Leftrightarrow F(u,v)$ to denote a Fourier transform pair.

---

## 2. Spatial-domain translation property

Suppose we shift the image by $(x_0,y_0)$:

$$g(x,y) = f(x-x_0, y-y_0)$$

We want to find $G(u,v)$. By the definition of the DFT:

$$G(u,v) = \sum\sum g(x,y)\,e^{-j2\pi(ux/M + vy/N)}$$

Substitute $g(x,y) = f(x-x_0,y-y_0)$. Therefore:

$$G(u,v) = \sum\sum f(x-x_0,y-y_0)\,e^{-j2\pi(ux/M + vy/N)}$$

**Change of variables.** Let $x' = x - x_0$, $y' = y - y_0$. Therefore $x = x' + x_0$, $y = y' + y_0$. Substitute into the Fourier exponential:

$$G(u,v) = \sum\sum f(x',y')\,e^{-j2\pi(u(x'+x_0)/M + v(y'+y_0)/N)}$$

**Separate the exponential.** Expand:

$$u(x'+x_0)/M + v(y'+y_0)/N = ux'/M + ux_0/M + vy'/N + vy_0/N$$

Therefore:

$$G(u,v) = \sum\sum f(x',y')\,e^{-j2\pi(ux'/M + vy'/N)}\,e^{-j2\pi(ux_0/M + vy_0/N)}$$

The second exponential does not depend on $x'$ or $y'$, so it can be taken outside the summation:

$$G(u,v) = e^{-j2\pi(ux_0/M + vy_0/N)}\sum\sum f(x',y')\,e^{-j2\pi(ux'/M + vy'/N)}$$

But the remaining summation is exactly $F(u,v)$. Therefore:

$$G(u,v) = F(u,v)\,e^{-j2\pi(ux_0/M + vy_0/N)}$$

### Final result

$$\boxed{f(x-x_0, y-y_0) \;\Leftrightarrow\; F(u,v)\,e^{-j2\pi(ux_0/M + vy_0/N)}}$$

This is the SPATIAL-DOMAIN TRANSLATION PROPERTY.

### Important consequence

The extra factor is $e^{-j2\pi(ux_0/M + vy_0/N)}$. This factor has magnitude 1. Therefore:

$$|G(u,v)| = |F(u,v)|$$

> So translating an image changes the PHASE of its Fourier transform, but does not change its MAGNITUDE.

---

## 3. Frequency-domain translation property

The second property works in the opposite direction. Suppose we multiply the image by a complex exponential:

$$g(x,y) = f(x,y)\,e^{j2\pi(u_0x/M + v_0y/N)}$$

We will prove that this shifts the Fourier transform. We want to calculate $G(u,v)$.

**Start with the DFT:**

$$G(u,v) = \sum\sum g(x,y)\,e^{-j2\pi(ux/M + vy/N)}$$

Substitute $g(x,y)$:

$$G(u,v) = \sum\sum f(x,y)\,e^{j2\pi(u_0x/M + v_0y/N)}\,e^{-j2\pi(ux/M + vy/N)}$$

**Combine the exponentials.** Using $e^Ae^B = e^{A+B}$ we get:

$$G(u,v) = \sum\sum f(x,y)\,e^{j2\pi(u_0x/M + v_0y/N) - j2\pi(ux/M + vy/N)}$$

Group the $x$ terms and $y$ terms:

$$G(u,v) = \sum\sum f(x,y)\,e^{-j2\pi((u-u_0)x/M + (v-v_0)y/N)}$$

Now compare this with the definition of the Fourier transform:

$$F(a,b) = \sum\sum f(x,y)\,e^{-j2\pi(ax/M + by/N)}$$

If we identify $a = u-u_0$, $b = v-v_0$, then:

$$G(u,v) = F(u-u_0, v-v_0)$$

Therefore:

$$\boxed{f(x,y)\,e^{j2\pi(u_0x/M + v_0y/N)} \;\Leftrightarrow\; F(u-u_0, v-v_0)}$$

This is the FREQUENCY-DOMAIN TRANSLATION PROPERTY.

---

## 4. What does "frequency-domain translation" mean?

The original spectrum is $F(u,v)$. After multiplying the image by $e^{j2\pi(u_0x/M + v_0y/N)}$, the new spectrum is $F(u-u_0, v-v_0)$. So the entire Fourier spectrum is shifted by $(u_0,v_0)$. Therefore:

> multiplication by a complex exponential → translation of the Fourier spectrum

---

## 5. The special case u₀ = M/2, v₀ = N/2

Now consider $u_0 = M/2$, $v_0 = N/2$. The spatial-domain multiplication factor is $e^{j2\pi(u_0x/M + v_0y/N)}$. Substitute $u_0$ and $v_0$:

$$= e^{j2\pi((M/2)x/M + (N/2)y/N)}$$

Simplify: $(M/2)x/M = x/2$, $(N/2)y/N = y/2$. Therefore:

$$= e^{j2\pi(x/2 + y/2)} = e^{j\pi(x+y)}$$

For integer $k$: $e^{j\pi k} = (-1)^k$. Therefore:

$$e^{j\pi(x+y)} = (-1)^{x+y}$$

Hence:

$$e^{j2\pi((M/2)x/M + (N/2)y/N)} = (-1)^{x+y}$$

So the frequency-domain translation property becomes:

$$f(x,y)(-1)^{x+y} \;\Leftrightarrow\; F(u-M/2, v-N/2)$$

This is the mathematical reason for the commonly used $(-1)^{x+y}$ factor in image processing.

---

## 6. Why does (−1)^(x+y) center the Fourier spectrum?

The ordinary DFT places the zero-frequency component at $(u,v) = (0,0)$. If we multiply the image by $(-1)^{x+y}$ we are multiplying it by the complex exponential corresponding to $u_0 = M/2$, $v_0 = N/2$.

The frequency-domain translation property tells us that the spectrum is shifted by $(M/2, N/2)$. Therefore the zero-frequency component moves from $(0,0)$ to $(M/2,N/2)$. This is called CENTERING the Fourier spectrum.

---

## 7. A small example of (−1)^(x+y)

Because $x$ and $y$ are integers, $(-1)^{x+y}$ alternates between +1 and −1. For example:

| $x$ | $y$ | $x+y$ | $(-1)^{x+y}$ |
|---|---|---|---|
| 0 | 0 | 0 | +1 |
| 0 | 1 | 1 | −1 |
| 0 | 2 | 2 | +1 |
| 0 | 3 | 3 | −1 |
| 1 | 0 | 1 | −1 |
| 1 | 1 | 2 | +1 |
| 1 | 2 | 3 | −1 |
| 1 | 3 | 4 | +1 |

So the image is multiplied by a checkerboard pattern:

$$\begin{bmatrix} +1 & -1 & +1 & -1 \\ -1 & +1 & -1 & +1 \\ +1 & -1 & +1 & -1 \\ -1 & +1 & -1 & +1 \end{bmatrix}$$

This checkerboard multiplication shifts the Fourier spectrum to the center.

---

## 8. The two translation properties together

### Property 1: Shift the image

$$f(x-x_0,y-y_0) \;\Leftrightarrow\; F(u,v)\,e^{-j2\pi(ux_0/M + vy_0/N)}$$

**Meaning:** SHIFT in spatial domain → PHASE CHANGE in frequency domain. The magnitude does not change: $|G(u,v)| = |F(u,v)|$

### Property 2: Shift the spectrum

$$f(x,y)\,e^{j2\pi(u_0x/M + v_0y/N)} \;\Leftrightarrow\; F(u-u_0,v-v_0)$$

**Meaning:** MULTIPLICATION by a complex exponential → SHIFT in frequency domain.

**Special case** $u_0 = M/2$, $v_0 = N/2$ gives:

$$f(x,y)(-1)^{x+y} \;\Leftrightarrow\; F(u-M/2,v-N/2)$$

This shifts the Fourier spectrum so that the zero-frequency component is at the center.

For the spatial translation property, you can think of it literally as moving the objects in the image.

```
Original image:
+----------------+
|                |
|   ███          |
|   ███          |
|                |
+----------------+
   object

Shift to the right:
+----------------+
|                |
|          ███   |
|          ███   |
|                |
+----------------+
          object
```

$g(x,y) = f(x-x_0, y-y_0)$: the object's shape and intensity values stay the same, but its $(x,y)$ coordinates change.

## Topics

[[Euler's formula and complex numbers]] · [[Fourier transform]]
