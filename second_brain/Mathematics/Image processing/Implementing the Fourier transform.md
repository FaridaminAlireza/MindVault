---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transfrom_implementation.py
tags: [math/image-processing, level/2-core]
---
# Implementing the Fourier transform

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transfrom_implementation.py`


## Introduction

When working with real digital images, we must know how the transform is actually computed on a computer. The goal is to move from theory to actual computation.

- For an image of size $M \times N$, the 2-D DFT is computed for every frequency coordinate $(u,v)$.
- For each frequency coefficient, all image pixels contribute to the calculation.
- As image size grows, the number of calculations becomes very large.
- Without efficient algorithms, Fourier-based image processing would be too slow for practical use.

---

## Important Fourier transform properties

### 1. Linearity

In linear algebra, a transformation $T$ is called linear if it satisfies both:

1. **Additivity:** $T(x+y) = T(x) + T(y)$
2. **Homogeneity (Scalability):** $T(ax) = aT(x)$

for any vectors $x,y$ and scalar $a$. These two properties together imply

$$T(ax+by) = aT(x) + bT(y)$$

which is the defining property of a linear transformation.

If $f_1(x,y) \Leftrightarrow F_1(u,v)$ and $f_2(x,y) \Leftrightarrow F_2(u,v)$, then:

$$a f_1(x,y) + b f_2(x,y) \;\Leftrightarrow\; a F_1(u,v) + b F_2(u,v)$$

**Meaning:** The transform of a weighted sum is the weighted sum of the transforms. This allows separate components to be processed independently and then combined.

> **For the Fourier transform**, the inputs are usually functions (signals/images). We can write:
>
> $$\mathcal{F}\{f(x) + g(x)\} = \mathcal{F}\{f(x)\} + \mathcal{F}\{g(x)\}$$
>
> Or more compactly: $\mathcal{F}\{f + g\} = \mathcal{F}\{f\} + \mathcal{F}\{g\}$. Here:
> - $f(x)$ and $g(x)$ are functions.
> - $\mathcal{F}$ is the Fourier transform operator.
>
> The "thing" being transformed is the entire function, not the variable $x$. For example: $f(x) = \sin(x)$. Here, $x$ is the input/coordinate, while $f$ is the function itself. The Fourier transform operates on the whole function $f$, not directly on the variable $x$.

### 2. Translation (Shifting)

**Shifting property of the Fourier transform.** The shifting property says: if $f(x) \Leftrightarrow F(u)$, then shifting the function in the spatial domain, $f(x - x_0)$, produces a phase shift in the Fourier domain: $F(u)\,e^{-j2\pi ux_0}$. Therefore:

$$\mathcal{F}\{f(x - x_0)\} = F(u)\,e^{-j2\pi ux_0}$$

**Simple example.** Suppose $f(x)$ = a signal and its Fourier transform is $F(u)$. Now shift the signal to the right by 3 units: $g(x) = f(x - 3)$. Its Fourier transform becomes:

$$G(u) = F(u)\,e^{-j2\pi u\cdot3} = F(u)\,e^{-j6\pi u}$$

**Important idea.** Spatial shift, $f(x) \to f(x - x_0)$, causes a frequency-domain phase change, $F(u) \to F(u)\,e^{-j2\pi ux_0}$. The magnitude does NOT change: $|G(u)| = |F(u)|$. Only the PHASE changes.

- Moving an image or signal in space does not change which frequencies are present.
- Shifting an image in space changes the phase of its Fourier transform.

Therefore: Image position mainly affects phase information.

### 3. Frequency Shifting

Multiplying an image by $(-1)^{x+y}$ moves the Fourier spectrum origin from the upper-left corner to the center.

- **Before shifting:** Low frequencies are at the corner.
- **After shifting:** Low frequencies are at the center.

This makes the spectrum easier to visualize and filter.

### 4. Conjugate Symmetry

For real-valued images:

$$F(-u,-v) = F^*(u,v)$$

**Meaning:** Part of the spectrum contains redundant information. Knowing one side of the spectrum determines the other side.

### 5. Convolution Property

Spatial-domain convolution, $g(x,y) = f(x,y) * h(x,y)$, corresponds to:

$$G(u,v) = F(u,v)\,H(u,v)$$

**Meaning:** Convolution in the spatial domain becomes multiplication in the frequency domain. This is the foundation of frequency-domain filtering.

### 6. Multiplication Property

Multiplication in the spatial domain corresponds to convolution in the frequency domain. This is essentially the reverse of the convolution property.

---

## Implementing frequency-domain filtering

A typical frequency-domain filtering procedure is:

1. Start with image $f(x,y)$.
2. Multiply by $(-1)^{x+y}$ to center the spectrum.
3. Compute the DFT: $F(u,v)$
4. Multiply by a filter $H(u,v)$. Result: $G(u,v) = H(u,v)F(u,v)$
5. Compute the inverse DFT.
6. Multiply again by $(-1)^{x+y}$ to restore the image arrangement.
7. Take the real part and display the result.

> **The main idea is:** Spatial convolution is replaced by simple frequency-domain multiplication.

---

## Computational cost of the DFT

The direct computation of the DFT is expensive. For an image with $MN$ pixels, the amount of computation grows approximately as $(MN)^2$. This becomes extremely large for typical image sizes.

**Example:** $512 \times 512$ image, $MN = 262{,}144$. Direct DFT computation requires a very large number of arithmetic operations.

---

## Fast Fourier Transform (FFT)

The FFT is not a different transform. It computes exactly the same DFT. The difference is that it computes the result much more efficiently.

**Main idea:** Break one large transform into many smaller transforms.

- Compute the smaller transforms.
- Combine the results efficiently.
- This divide-and-conquer approach greatly reduces computation time.

### Computational advantage of FFT

| Method | Operations |
|---|---|
| Direct DFT | approximately $(MN)^2$ |
| FFT | approximately $MN\log_2(MN)$ |

This is a dramatic reduction in computational cost.

**Example:** For a $512 \times 512$ image:

- Direct DFT: Very large computational cost.
- FFT: Only a few million operations.

Because of this improvement, Fourier-based image processing becomes practical.

| Without FFT | With FFT |
|---|---|
| Frequency-domain filtering would be very slow. | Fourier transforms can be computed quickly. |
| Large image transforms would be impractical. | Large images can be processed efficiently. |
| Many image-processing applications would not be feasible. | Frequency-domain filtering becomes practical. |
| | Most modern image-processing software relies on FFT algorithms. |

## Topics

[[Convolution]] · [[Fourier transform]]

## See also (other sources)

- [[The DFT - FFT (regular sampling)]]
