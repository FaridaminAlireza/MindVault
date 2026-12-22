---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_corelation_theoriem.py
tags: [math/image-processing, level/3-advanced]
---
# Correlation theorem

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_corelation_theoriem.py`

> [!warning] Check *(added)*
> With the stated definition $(f \star h)(x) = \int f(t)\,h(t+x)\,dt$, the transform is $F^*(u)H(u)$, not $F(u)H^*(u)$; $F H^*$ belongs to $\int f(t+x)h(t)\,dt$. It is a convention mismatch (Gonzalez & Woods use $f^*(t)h(t+x)$, which gives $F^*H$).

*Correlation, convolution, and their Fourier-domain theorems — based on Gonzalez & Woods, Digital Image Processing*

## 1. Correlation

**Basic idea:** Correlation measures how similar one function/image is to another as one is shifted across it.

For a 1-D continuous signal:

$$(f \star h)(x) = \int f(t)\,h(t + x)\,dt$$

For discrete signals:

$$(f \star h)[n] = \sum_k f[k]\,h[k + n]$$

The important idea is:

```
Take a pattern h
      |
      v
Move it across f
      |
      v
At each position, calculate a similarity score
```

If the pattern matches the signal strongly at a particular location, the correlation value is large.

## 2. Correlation in image processing

Suppose we have an image $f(x,y)$ and a small template/kernel $h(x,y)$. Correlation slides $h$ across the image and calculates a similarity value at every position. Conceptually:

```
Image
+-------------------------+
|                         |
|       +-------+         |
|       |   h   |         |
|       +-------+         |
|                         |
+-------------------------+
         |
         v
Calculate similarity
         |
         v
Correlation value
```

Then move the template to another location and repeat.

## 3. Application: template matching

One of the main applications of correlation is template matching. Suppose we want to find a particular object/pattern in an image.

```
Image:
+-------------------------+
|                         |
|       ^                 |
|                         |
|                 ^       |
|                         |
+-------------------------+

Template: ^
```

Correlation produces a large value where the image resembles the template most strongly. Therefore:

```
large correlation
       |
       v
strong similarity
       |
       v
possible location of the template
```

Other applications include:

- Template matching
- Pattern recognition
- Object localization
- Similarity measurement
- Image registration
- Motion estimation

> The central question in correlation is: "Where does this pattern look most like the target?"

## 4. Correlation vs filtering

These operations can look mathematically similar, but their interpretation is different.

- **Correlation asks:** "How similar is this part of the image to my template?"
- **Filtering asks:** "How should I modify or extract information from this neighborhood?"

**Examples:**

| Operation | Effect |
|---|---|
| Mean filter | smooths the image |
| Gaussian filter | smooths/reduces noise |
| Laplacian filter | emphasizes rapid intensity changes |
| Sobel filter | emphasizes edges |
| Template correlation | finds where a particular pattern occurs |

So correlation is especially associated with MATCHING, while convolution is especially associated with FILTERING.

## 5. Convolution

Convolution is closely related to correlation. For continuous 1-D signals:

$$(f * h)(x) = \int f(t)\,h(x - t)\,dt$$

For discrete signals:

$$(f * h)[n] = \sum_k f[k]\,h[n-k]$$

The important difference is:

- **Correlation:** $h[k + n]$
- **Convolution:** $h[n - k]$

The "$-k$" in convolution means that the kernel is effectively FLIPPED before it is shifted across the signal.

## 6. "Flip and slide"

This is the most useful mental model for convolution. Suppose $h = [1\ \ 2\ \ 3]$. First flip it:

```
[1  2  3]
    |
    v
[3  2  1]
```

Then slide it across the signal. At each position:

1. Multiply overlapping values
2. Add the products
3. Move the kernel
4. Repeat

Therefore:

| Convolution | Correlation |
|---|---|
| 1. Flip the kernel | 1. Keep the kernel orientation |
| 2. Slide the kernel | 2. Slide the kernel |
| 3. Multiply overlapping values | 3. Multiply overlapping values |
| 4. Add them | 4. Add them |

## 7. Simple numerical difference

Suppose $f = [1\ \ 2\ \ 3\ \ 4]$ and $h = [1\ \ 2]$.

**For convolution**, flip $h$: $[1\ \ 2] \to h_{\text{flipped}} = [2\ \ 1]$. At one position:

```
[1  2]       image
[2  1]       flipped kernel
```

$$1\cdot2 + 2\cdot1 = 2 + 2 = 4$$

**For correlation**, do not flip $h$:

```
[1  2]       image
[1  2]       kernel
```

$$1\cdot1 + 2\cdot2 = 1 + 4 = 5$$

Therefore: convolution → 4, correlation → 5. The operations can therefore produce different results.

## 8. Why the flip matters

The fundamental mathematical difference is the reversal.

- **Convolution:** $h[n-k]$
- **Correlation:** $h[n+k]$

Therefore: convolution = correlation with a flipped kernel. If we define $h_{\text{flipped}}(x,y) = h(-x,-y)$ then:

$$f * h = f \star h_{\text{flipped}}$$

So convolution and correlation are very closely related.

## 9. Why correlation and convolution sometimes give the same result

Many image-processing kernels are symmetric. Example: $h = [1\ \ 2\ \ 1]$. Flip it: $[1\ \ 2\ \ 1]$. It does not change. Therefore: correlation = convolution for this particular kernel.

A 2-D Gaussian kernel is also symmetric. For example:

$$h = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 1 \end{bmatrix}$$

Flipping it produces the same kernel. Therefore correlation and convolution give the same numerical result for this symmetric kernel.

This is why the distinction can sometimes seem unimportant when working with common image filters. But mathematically, the distinction is important.

## 10. Applications of convolution

Convolution is fundamental to image filtering. General form:

$$g(x,y) = f(x,y) * h(x,y)$$

where $f$ = input image, $h$ = filter/kernel, $g$ = filtered image.

**A. Smoothing.** image * averaging kernel → smoother image. Example:

$$h = \frac19\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$$

This replaces a pixel approximately with the average of its neighborhood.

**B. Gaussian filtering.** image * Gaussian → smoothed image, reduced noise.

**C. Edge detection.** image * Sobel-type kernel → edge information.

**D. Sharpening.** High-pass/Laplacian-type kernels can emphasize rapid changes and fine details.

Therefore convolution is used for:

- Smoothing
- Noise reduction
- Edge detection
- Sharpening
- Detail enhancement
- Other spatial filtering operations

## 11. Correlation vs convolution: main idea

Think of them this way:

| | Correlation | Convolution |
|---|---|---|
| Question | "How similar are these two patterns?" | "What does this filter do to the image?" |
| Main idea | matching | filtering |
| Mathematically | no kernel flip | kernel flip |

## 12. Convolution theorem

The convolution theorem connects spatial-domain convolution with multiplication in the Fourier domain. If $f(x) \Leftrightarrow F(u)$ and $h(x) \Leftrightarrow H(u)$, then:

$$f * h \;\Leftrightarrow\; F(u)\,H(u)$$

In words: Convolution in the spatial domain → Multiplication in the frequency domain. Therefore:

```
f * h                   F H
  |                      |
  | Fourier transform    | inverse Fourier transform
  v                      v
F H                    f * h
```

This is the CONVOLUTION THEOREM.

## 13. Correlation theorem

Correlation has a very similar Fourier-domain relationship. If $f(x) \Leftrightarrow F(u)$ and $h(x) \Leftrightarrow H(u)$, then:

$$f \star h \;\Leftrightarrow\; F(u)\,H^*(u)$$

where $H^*(u)$ means the COMPLEX CONJUGATE of $H(u)$. Therefore: Correlation in spatial domain → $F(u)H^*(u)$ in frequency domain. Compare:

| | Spatial | Frequency |
|---|---|---|
| Convolution | $f * h$ | $F\,H$ |
| Correlation | $f \star h$ | $F\,H^*$ |

The complex conjugate is the key difference.

## 14. Why does the complex conjugate appear?

Suppose $F(u) = |F(u)|\,e^{j\varphi_f}$ and $H(u) = |H(u)|\,e^{j\varphi_h}$. The complex conjugate of $H$ is:

$$H^*(u) = |H(u)|\,e^{-j\varphi_h}$$

Therefore:

$$F(u)\,H^*(u) = |F(u)|\,|H(u)|\,e^{j(\varphi_f - \varphi_h)}$$

Notice the phase difference $\varphi_f - \varphi_h$. This is consistent with the idea of correlation: correlation compares two signals/images.

The complex conjugate appears mathematically because correlation contains a reversal/sign change that leads to conjugation in the Fourier domain.

## 15. Convolution theorem vs correlation theorem

The most important comparison:

| Operation | Spatial domain | Frequency domain |
|---|---|---|
| Convolution | $f * h$ | $F\,H$ |
| Correlation | $f \star h$ | $F\,H^*$ |

Or in the reverse direction:

```
F H                      F H*
  |                        |
  v                        v
inverse FT               inverse FT
  |                        |
  v                        v
f * h                    f ⋆ h
```

The difference is:

- convolution → multiply $F$ and $H$
- correlation → multiply $F$ and complex conjugate of $H$

## 16. Why use the Fourier domain?

Spatial convolution can require many multiplications and additions, especially for large images and large kernels. Instead, we can use:

```
Image          Kernel                Image          Template
  |              |                     |               |
  v              v                     v               v
 FFT            FFT                   FFT             FFT
  |              |                     |               |
  v              v                     v               v
  F              H                     F               H
   \            /                       \             /
    Multiply: F H                        Multiply: F H*
         |                                    |
         v                                    v
    inverse FFT                          inverse FFT
         |                                    |
         v                                    v
 convolution result                   correlation result
```

So spatial convolution can be performed as FFT → multiplication → inverse FFT. This can be computationally advantageous for large images/kernels.

## 17. Connection with the DFT

There is an important issue when using the DFT. The DFT treats a finite sequence/image as PERIODIC. Therefore:

```
DFT
  |
  v
multiplication
  |
  v
inverse DFT
```

naturally gives CIRCULAR convolution/correlation. This can create unwanted wrap-around effects.

For example, something that leaves the right side of the image can effectively reappear on the left because the DFT considers the image periodic.

## 18. Zero padding for linear convolution

To obtain linear convolution using the DFT, sufficient zero-padding is needed. For two 1-D sequences of lengths $M$ and $N$, use a DFT length satisfying:

$$L \ge M + N - 1$$

For a 2-D image of size $M \times N$ and a kernel of size $P \times Q$, the required padded size is at least:

$$(M + P - 1) \times (N + Q - 1)$$

The purpose is to prevent the unwanted circular wrap-around from contaminating the desired linear convolution result.

## 20. Six key things to remember

1. **Correlation.** Correlation measures similarity while shifting one function or template across another.
2. **Convolution.** Convolution flips one function/kernel and then slides it across the other.
3. **Main difference.** Correlation: $h[n+k]$. Convolution: $h[n-k]$.
4. **Main applications.** Correlation: matching / localization. Convolution: filtering / transformation of images.
5. **Fourier theorems.** Convolution: $f * h \Leftrightarrow F\,H$. Correlation: $f \star h \Leftrightarrow F\,H^*$.
6. **DFT warning.** DFT-based multiplication gives circular convolution/correlation because the DFT treats signals/images as periodic. To obtain the desired linear result, use sufficient zero-padding.

## Topics

[[Circular statistics]] · [[Convolution]] · [[Cross-correlation]] · [[Fourier transform]] · [[Laplacian]] · [[Normal distribution (topic)]]

## See also (other sources)

- [[Cross-correlation is a convolution (used in note 12)]]
