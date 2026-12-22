---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_spatial_and_frequency_filtering.py
tags: [math/image-processing, level/2-core]
---
# Spatial vs frequency-domain filtering

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_spatial_and_frequency_filtering.py`


*Part: spatial and frequency domain filtering*

## Introduction

A filter can be described in two equivalent ways:

1. In the spatial domain, using a filter function or kernel $h(x,y)$.
2. In the frequency domain, using a frequency response $H(u,v)$.

The two descriptions are related by the Fourier transform:

$$h(x,y) \;\Leftrightarrow\; H(u,v)$$

This means that a spatial filter and its frequency-domain representation are two descriptions of the same filter.

## 1. Spatial filtering as convolution

If $f(x,y)$ is an image and $h(x,y)$ is a spatial filter, the filtered image is:

$$g(x,y) = f(x,y) * h(x,y)$$

Here, $*$ means convolution. For a discrete image, convolution can be written conceptually as:

$$g(x,y) = \sum_{m,n} f(m,n)\,h(x-m,y-n)$$

The basic operation is:

1. Take a value from the image.
2. Multiply it by the corresponding value of the shifted filter.
3. Add the products.
4. Repeat this at every image location.

This is the usual sliding-window interpretation of convolution.

---

## 2. Viewing an image as a collection of impulses

An image can also be viewed as a collection of impulses. Each pixel is treated as an impulse whose strength is equal to its gray-level value. For an image containing several nonzero pixels:

$$f(x,y) = \sum_k a_k\,\delta(x-x_k,y-y_k)$$

where $a_k$ = intensity of pixel $k$, $(x_k,y_k)$ = position of pixel $k$, $\delta$ = impulse function.

**For example**, if an image contains two bright pixels — pixel 1: intensity 2 at position (1,0); pixel 2: intensity 1 at position (2,2) — then:

$$f(x,y) = 2\,\delta(x-1,y) + \delta(x-2,y-2)$$

---

## 3. Convolution of an image with a filter

Start with the normal convolution, $g(x,y) = f(x,y) * h(x,y)$. Substitute the impulse representation of the image:

$$g(x,y) = \left[\sum_k a_k\,\delta(x-x_k,y-y_k)\right] * h(x,y)$$

Using the distributive property of convolution:

$$g(x,y) = \sum_k a_k\left[\delta(x-x_k,y-y_k) * h(x,y)\right]$$

Now use the impulse property:

$$\delta(x-x_k,y-y_k) * h(x,y) = h(x-x_k,y-y_k)$$

Therefore:

$$g(x,y) = \sum_k a_k\,h(x-x_k,y-y_k)$$

### What this formula means

The formula $g(x,y) = \sum_k a_k\,h(x-x_k,y-y_k)$ can be understood in four steps:

1. Find a pixel with intensity $a_k$.
2. Take a copy of the filter $h$.
3. Shift that copy so that it is centered at the pixel position $(x_k,y_k)$.
4. Multiply the copy by the pixel intensity $a_k$.

Then repeat this for every pixel and add all the copies together.

### This produces blurring

Suppose $h(x,y)$ is a blurring filter. A single impulse is a very sharp point: $\delta(x,y)$. After convolution:

$$\delta(x,y) * h(x,y) = h(x,y)$$

Therefore, a single sharp pixel becomes the shape of the filter. If $h$ is spread out, the originally sharp pixel becomes spread out.

For an entire image, every pixel produces a shifted copy of $h$: $g(x,y) = \sum_k a_k\,h(x-x_k,y-y_k)$. The copies overlap and add together. This produces the blurred image.

---

## 4. The impulse response

The response of a filter to an impulse is particularly important. If the input is $f(x,y) = \delta(x,y)$, then $g(x,y) = \delta(x,y) * h(x,y)$ and therefore $g(x,y) = h(x,y)$.

So $h(x,y)$ is called the **impulse response** of the system. This is why examining what a filter does to a single impulse tells us a great deal about the filter itself.

---

## 5. Connection between spatial and frequency domain filters

Suppose $f(x,y) \Leftrightarrow F(u,v)$ and $h(x,y) \Leftrightarrow H(u,v)$. The convolution theorem states:

$$f(x,y) * h(x,y) \;\Leftrightarrow\; F(u,v)\,H(u,v)$$

Therefore: spatial convolution → frequency-domain multiplication. So filtering can be performed in either domain:

- **Spatial domain:** $g(x,y) = f(x,y) * h(x,y)$
- **Frequency domain:** $G(u,v) = F(u,v)\,H(u,v)$

A frequency-domain filter $H(u,v)$ corresponds to a spatial-domain filter $h(x,y)$. They are Fourier transform pairs: $h(x,y) \Leftrightarrow H(u,v)$.

Therefore, if we design a filter in the frequency domain, we can obtain its spatial-domain filter by taking the inverse Fourier transform:

$$h(x,y) = \mathcal{F}^{-1}\{H(u,v)\}$$

Conversely: $H(u,v) = \mathcal{F}\{h(x,y)\}$.

---

## 6. Why frequency-domain filtering can be faster

Direct spatial convolution can require many multiplications and additions. For a 1D signal with $N$ points and a filter with $M$ points, the direct approach is roughly proportional to $N \times M$. For large filters, this can become expensive.

Using the FFT, frequency-domain filtering involves approximately:

```
FFT of image -> FFT of filter -> multiply the two spectra -> inverse FFT
```

The FFT has approximately $N\log N$ computational complexity rather than $N^2$ for a direct Fourier transform.

### When spatial filtering may still be better

Frequency-domain filtering is not automatically faster for every filter. For very small spatial kernels, such as 3×3, 5×5, 7×7, direct spatial filtering can be very efficient. For very large filters, frequency-domain filtering becomes increasingly attractive.

Therefore, the choice depends on the image size, filter size, implementation, and hardware.

---

## 7. The frequency domain as a laboratory

The frequency domain is useful not only because of computational efficiency. It also provides a way to understand the structure of an image.

| Low spatial frequencies are associated mainly with | High spatial frequencies are associated mainly with |
|---|---|
| smooth intensity variations | edges |
| large-scale structures | fine details |
| gradual changes | fine texture |
| | rapid intensity changes |

Therefore, frequency-domain filtering allows us to ask:

- Which frequencies should I keep?
- Which frequencies should I remove?
- Which frequencies should I strengthen?

**For example:**

- **Low-pass filtering:** keep low frequencies and suppress high frequencies.
- **High-pass filtering:** suppress low frequencies and keep or emphasize high frequencies.

---

## 8. The ideal low-pass filter

An ideal low-pass filter makes an abrupt decision: $H(u,v) = 1$ inside the cutoff, $H(u,v) = 0$ outside the cutoff. The cutoff is usually described using the distance from the center of the frequency domain:

$$D = \sqrt{(u-u_0)^2 + (v-v_0)^2}$$

Then:

$$H(u,v) = \begin{cases} 1 & \text{if } D \le D_0 \\ 0 & \text{if } D > D_0 \end{cases}$$

Here $D_0$ = cutoff frequency. The filter therefore keeps frequencies inside a circle and removes frequencies outside it.

### Why an ideal low-pass filter produces ringing

The problem with the ideal low-pass filter is its abrupt transition from 1 inside the cutoff to 0 outside the cutoff. An abrupt cutoff in the frequency domain produces an oscillating spatial-domain impulse response. In the 1D case, the impulse response has the form:

$$h(x) = \frac{\sin(2\pi D_0x)}{\pi x}$$

This is a sinc-like function. Instead of smoothly decreasing to zero, it oscillates: positive, negative, positive, negative, … These oscillations are responsible for ringing.

---

## 9. Ringing in an image

Consider a sharp edge.

- **Without ringing:** dark → smooth transition → bright
- **With ringing:** dark → undershoot → overshoot → transition → bright

The oscillations appear around the sharp transition. In a 2D image, these oscillations can appear as bright and dark rings around structures or edges. The important relationship is:

> sharper frequency cutoff → stronger spatial oscillations → more ringing

A smoother frequency-domain transition generally produces less ringing.

### A five-impulse example produces ringing

Suppose the image consists of five bright pixels on a black background. Each pixel is treated as an impulse:

$$f(x,y) = \sum_{k=1}^{5} a_k\,\delta(x-x_k,y-y_k)$$

After filtering:

$$g(x,y) = \sum_{k=1}^{5} a_k\,h(x-x_k,y-y_k)$$

If $h$ is an ideal low-pass filter's impulse response, then each pixel produces a shifted and scaled oscillating function. Therefore, the output is the sum of five oscillating copies.

When these copies overlap, their oscillations can interfere with one another. If the ringing is strong enough, the interference creates visible distortion.

---

## 10. Power spectrum

The Fourier transform of an image is generally complex: $F(u,v)$ = real part + imaginary part.

- The **magnitude spectrum** is: $M(u,v) = |F(u,v)|$
- The **power spectrum** is: $P(u,v) = |F(u,v)|^2$

The power spectrum tells us how strongly different spatial frequencies are present in the image. It is not simply a binary map.

- If $P(u,v) = 0$, that frequency has no power.
- If $P$ is small, the frequency component is weak.
- If $P$ is large, the frequency component is strong.

---

## 11. Why the Fourier image is usually black and white

The actual Fourier transform $F(u,v)$ is generally complex-valued. However, when we display the magnitude or power spectrum as an image, we map numerical values to grayscale. For example: low value → dark, high value → bright.

Therefore, a black-and-white Fourier spectrum does not mean that its values are only 0 and 1. The grayscale image is simply a visual representation of numerical frequency values.

---

## 12. Power in a region of the frequency domain

A particular region of the frequency domain contains a range of frequencies. For example, a circular ring can represent a range of distances from the center. The total power in that region can be calculated as:

$$\text{total power} = \sum_{\text{region}} |F(u,v)|^2$$

This tells us how much image energy is contained in that range of spatial frequencies. A radial analysis can therefore divide the frequency domain into concentric rings:

| Ring | Frequencies |
|---|---|
| ring 1 | very low frequencies |
| ring 2 | low frequencies |
| ring 3 | medium frequencies |
| ring 4 | high frequencies |
| … | … |

and measure the power in each ring. This produces a radial description of how the image's energy is distributed across spatial frequencies.

## Topics

[[Convolution]] · [[Fourier transform]] · [[Frequency-domain filtering]] · [[Periodogram and spectrum]]

## See also (other sources)

- [[DFT inversion and Parseval]]
- [[Spectral leakage]]
- [[Signals and systems - main terms]]
