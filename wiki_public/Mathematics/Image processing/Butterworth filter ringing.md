---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_butterworth_filter_ringing_effect.py
tags: [math/image-processing, level/3-advanced]
---
# Butterworth filter ringing

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_butterworth_filter_ringing_effect.py`

![[ringing_profiles.png|560]]
*Figure: The spatial kernels of the lowpass filters (1D cut): the ideal filter's sinc-like kernel has strong side lobes that produce ringing around edges; Butterworth of order 2 has little and the Gaussian none.*


*Butterworth lowpass filter: oscillations and the ringing effect*

## 1. Introduction

The Butterworth Lowpass Filter (BLPF) is used to reduce high-frequency components of an image. Its frequency-domain formula is:

$$H(D) = \frac{1}{1 + (D/D_0)^{2n}}$$

where $D$ = distance from the center of the frequency plane, $D_0$ = cutoff frequency, $n$ = filter order.

The important parameter here is $n$. As $n$ increases, the Butterworth filter becomes sharper and approaches the Ideal Lowpass Filter. This increasing sharpness is directly related to the ringing effect.

---

## 2. What happens as n increases?

For a small $n$, the transition from passing frequencies to suppressing frequencies is gradual. For a large $n$, the transition becomes very sharp. Conceptually:

```
Small n:

H
1 |████████
  |        ███
  |           ███
0 |--------------████
  +---------------------> D

Large n:

H
1 |██████████████████
  |                  |
  |                  |
0 |------------------████
  +---------------------> D
```

Therefore:

```
n increases
    |
    v
transition becomes sharper
    |
    v
filter approaches Ideal Lowpass Filter
```

---

## 3. Important: the frequency filter itself does not oscillate between positive and negative

The Butterworth frequency response is $H(D) = 1/[1 + (D/D_0)^{2n}]$. Since $D \ge 0$, $D_0 > 0$, and $(D/D_0)^{2n} \ge 0$, we always have:

$$H(D) \ge 0$$

Therefore, the gray-level profile through the center of the frequency-domain Butterworth filter does NOT alternate between positive and negative values. As $n$ increases, it becomes sharper, but it remains nonnegative.

So we must distinguish between two different things:

1. Frequency-domain filter $H(u,v)$
2. Spatial-domain filter $h(x,y)$

---

## 4. From frequency domain to spatial domain

The frequency-domain filter $H(u,v)$ is transformed into a spatial-domain filter by taking its inverse Fourier transform:

```
H(u,v)
   |
   | inverse Fourier transform
   v
h(x,y)
```

The function $h(x,y)$ is the spatial-domain impulse response or filter kernel. This is where positive and negative oscillations can appear.

---

## 5. Spatial-domain oscillations

For a high-order Butterworth filter, the spatial-domain impulse response can contain alternating positive and negative regions. Conceptually:

```
      positive
         +
         |
         |\
         | \
---------|--\-----/---------/--------> x
         |   \   /  \     /
         |    \_/    \___/
         |
         -
      negative
```

So the spatial-domain kernel can behave approximately like: positive, negative, positive, negative, positive, …

These oscillations become stronger as the frequency-domain cutoff becomes sharper.

---

## 6. Why does a sharp cutoff produce oscillations?

The important relationship is:

```
Sharp frequency-domain transition
    |
    v
Oscillatory spatial-domain response
```

A sudden change in frequency space requires oscillatory behavior in the spatial domain. The Ideal Lowpass Filter is the extreme example. Its frequency response is:

$$H(D) = \begin{cases} 1 & \text{if } D \le D_0 \\ 0 & \text{if } D > D_0 \end{cases}$$

There is an abrupt jump at $D_0$. When we take the inverse Fourier transform of this sharp cutoff, the spatial-domain response becomes sinc-like and oscillatory. Conceptually:

```
    +
    |
    |\
    | \
----|--\-----/\-----/\-----/------> x
    |   \   /  \   /  \   /
    |    \_/    \_/    \_/
    |
    -
```

Therefore, the sharper the frequency-domain cutoff, the stronger the tendency for oscillations in the spatial domain.

---

## 7. Connection with Butterworth order n

The Butterworth filter provides a smooth transition.

```
low n                              high n
  |                                  |
  v                                  v
smooth frequency transition        sharp frequency transition
  |                                  |
  v                                  v
weaker spatial oscillations        stronger spatial oscillations
  |                                  |
  v                                  v
less ringing                       more ringing
```

Therefore:

```
n increases
    |
    v
Butterworth becomes closer to Ideal Lowpass
    |
    v
spatial-domain oscillations become stronger
    |
    v
ringing becomes stronger
```

---

## 8. What is ringing?

Ringing is the appearance of oscillating bright and dark regions near sharp transitions in an image.

Suppose the original image contains a sharp edge:

```
0  0  0  0  100  100  100  100
```

Ideally, we would like the filtered result to remain approximately the same. But an oscillatory spatial filter can produce something like:

```
0  -5  8  95  105  98  102  100
```

Notice the values around the edge: −5, 8, 95, 105, 98, 102. The values alternate around the correct transition. There is:

- **undershoot** → negative deviation
- followed by **overshoot** → positive deviation
- followed by additional smaller oscillations.

---

## 9. Why are negative values important?

A spatial-domain filter kernel can contain negative coefficients. For example: $[-1, 2, -1]$.

When convolution is performed, these coefficients multiply neighboring pixels. The negative coefficients subtract information. The positive coefficients add information.

Therefore, an oscillatory kernel can repeatedly add, subtract, add, subtract around an image edge. This produces the overshoot and undershoot that appear as ringing.

---

## 10. Negative values are not the same thing as ringing

This distinction is important. Negative values in the spatial-domain kernel are not themselves the ringing effect. Instead:

```
negative and positive kernel values
    |
    v
oscillatory spatial response
    |
    v
overshoot and undershoot near image edges
    |
    v
visible ripples
    |
    v
RINGING
```

---

## 11. Butterworth filter and ringing

The relationship can therefore be summarized as:

```
Butterworth order n increases
    |
    v
frequency-domain transition becomes sharper
    |
    v
filter approaches Ideal Lowpass
    |
    v
spatial-domain kernel becomes more oscillatory
    |
    v
positive and negative lobes become more pronounced
    |
    v
overshoot and undershoot near edges increase
    |
    v
RINGING BECOMES STRONGER
```

---

## 12. Comparison of filter orders

| | Low-order Butterworth ($n$ small) | High-order Butterworth ($n$ large) | Ideal Lowpass ($n \to \infty$) |
|---|---|---|---|
| Frequency response | gradual transition | sharp transition | abrupt cutoff |
| Spatial response | weak oscillations | stronger positive/negative oscillations | strong oscillations |
| Image | little ringing | stronger ringing | strong ringing |

---

## 13. Gaussian filter for comparison

The Gaussian Lowpass Filter has a very smooth frequency response:

$$H(D) = e^{-D^2/(2D_0^2)}$$

There is no abrupt cutoff. Therefore its spatial-domain response is also smooth and does not have the same oscillatory behavior. Consequently:

```
Gaussian
    |
    v
very smooth frequency transition
    |
    v
no significant oscillatory spatial response
    |
    v
very little ringing
```

---

## 14. The main idea to remember

> **Do not say:** "Higher n makes the Butterworth frequency profile oscillate between positive and negative." That is incorrect.
>
> **Instead say:** "Higher n makes the Butterworth frequency response sharper. The sharper frequency response produces stronger positive and negative oscillations in its spatial-domain impulse response, which produces more ringing near sharp image transitions."

The complete chain is:

```
n increases
    |
    v
sharper frequency-domain cutoff
    |
    v
stronger spatial-domain oscillations
    |
    v
positive/negative lobes
    |
    v
overshoot/undershoot near edges
    |
    v
ringing effect
```

This distinction between the frequency-domain filter $H(u,v)$ and the spatial-domain impulse response $h(x,y)$ is essential for understanding why Butterworth filters can produce ringing.

---

## Open notes

- zero-phase shift filters
- Recall that a spatial representation of a frequency domain filter is obtained by (1) multiplying $H(u, v)$ by $(-1)^{u+v}$ for centering; (2) computing the inverse DFT; and (3) multiplying the real part of the inverse DFT by $(-1)^{u+v}$.
- spot size of a filter, in high freq ideal filter, whether different values of $D$ have different spot size of filter.

## Topics

[[Fourier transform]] · [[Frequency-domain filtering]] · [[Normal distribution (topic)]]
