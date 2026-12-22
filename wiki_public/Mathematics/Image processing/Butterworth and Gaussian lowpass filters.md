---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_ideal_butterworth_gaussian_filters.py
part_of: "[[Ideal, Butterworth and Gaussian filters]]"
tags: [math/image-processing, level/2-core]
---
# Butterworth and Gaussian lowpass filters

Part 1 of [[Ideal, Butterworth and Gaussian filters]] · Map: [[Image processing (map)]]

![[lowpass_filters.png|560]]
*Figure: Lowpass transfer functions: the ideal filter cuts sharply at D₀; Butterworth filters get steeper with order n (H = 0.5 at D₀); the Gaussian falls smoothly (H = 0.61 at D₀). Highpass filters are 1 − H.*


## 1. Introduction

In frequency-domain image processing, an image is transformed into its frequency representation using the Fourier Transform. The frequency domain separates image information into:

| Low frequencies | High frequencies |
|---|---|
| Slow intensity changes | Rapid intensity changes |
| Large objects | Edges |
| General shape and illumination | Fine details |
| | Noise |

A lowpass filter is designed to preserve low frequencies while reducing high frequencies. The main goals are:

- Image smoothing
- Noise reduction
- Removal of fine details
- Preparation for later processing

Two important lowpass filters are:

- Butterworth Lowpass Filter (BLPF)
- Gaussian Lowpass Filter (GLPF)

Both work by multiplying the Fourier transform of the image by a filter function. The filtered image is obtained by:

1. Compute Fourier Transform.
2. Multiply by the filter.
3. Compute inverse Fourier Transform.

The only difference between filters is the shape of their transfer function.

---

## 2. Distance in the frequency plane

Both filters depend on distance from the center of the frequency plane. After centering the Fourier transform, the origin is located at the center of the spectrum. For any frequency point, $D(u,v)$ represents the distance from the center:

$$D(u,v) = \sqrt{(u-P/2)^2 + (v-Q/2)^2}$$

where $P$ = number of rows, $Q$ = number of columns.

**Interpretation:** Small $D$ → low frequencies. Large $D$ → high frequencies.

---

## 3. Ideal lowpass filter review

Before Butterworth and Gaussian filters, it is useful to recall the ideal lowpass filter.

**Definition:**

$$H(u,v) = \begin{cases} 1 & \text{if } D \le D_0 \\ 0 & \text{if } D > D_0 \end{cases}$$

where $D_0$ is the cutoff frequency.

**Meaning:**

- Frequencies inside the circle pass completely.
- Frequencies outside the circle are removed completely.

**Problem:** The transition is abrupt. The frequency response looks like a sharp cliff. This sharp discontinuity creates ringing artifacts in the image. The ringing occurs because a sudden cutoff in frequency produces oscillations in space.

Butterworth and Gaussian filters were introduced to solve this problem.

---

## 4. Butterworth lowpass filter

**Definition.** The Butterworth lowpass filter is:

$$H(u,v) = \frac{1}{1 + \left(D(u,v)/D_0\right)^{2n}}$$

where $D(u,v)$ = frequency distance, $D_0$ = cutoff frequency, $n$ = filter order.

---

## 5. Why this formula?

The goal is to create a smooth transition between $H = 1$ at low frequencies and $H = 0$ at high frequencies. Instead of a sudden jump, we want a gradual decrease.

- **When $D$ is much smaller than $D_0$:** $(D/D_0)$ is near zero. Therefore $H$ approximately equals 1. Low frequencies pass almost unchanged.
- **When $D$ is much larger than $D_0$:** $(D/D_0)^{2n}$ becomes very large. Therefore 1 + large number is dominated by the large number. So $H$ approaches zero. High frequencies are attenuated.

Thus the formula naturally produces: Low frequencies → pass. High frequencies → suppressed.

---

## 6. Why use the power 2n?

The exponent controls how rapidly the filter changes.

- Suppose $n = 1$: then the transition is gentle.
- Suppose $n = 10$: then the transition becomes much steeper.

As $n$ increases, Butterworth approaches the ideal filter. Therefore:

| Small $n$ | Large $n$ |
|---|---|
| Smooth transition | Sharper transition |
| Less ringing | More ringing |

The factor 2 is used so the exponent is always even. An even exponent makes the response depend only on distance magnitude. Positive and negative frequencies are treated identically.

---

## 7. Show that H = 0.5 at D = D₀

Substitute $D = D_0$ into the Butterworth formula. Then $(D/D_0) = 1$ and $1^{2n} = 1$. Therefore:

$$H = \frac{1}{1+1} = \frac12 = 0.5$$

This means: The cutoff frequency is defined as the point where the response falls to 50%.

---

## 8. Effect of Butterworth order

Order $n$ determines slope. Example:

| $n$ | Transition |
|---|---|
| 1 | Very gradual |
| 2 | Moderate |
| 10 | Very sharp |

As $n$ increases, the frequency response becomes more rectangular. This causes the filter to behave more like the ideal lowpass filter. Consequently:

- Better frequency separation
- More ringing in the image

## 9. Ringing and the Butterworth filter

Every abrupt change in frequency creates oscillations in the spatial domain. The sharper the transition:

- More oscillation
- More ringing

Therefore: Low-order Butterworth filters generally produce less ringing than high-order Butterworth filters.

---

## 10. Gaussian lowpass filter

**Definition:** The Gaussian lowpass filter is:

$$H(u,v) = e^{-D(u,v)^2/(2D_0^2)}$$

where $D(u,v)$ = distance from center, $D_0$ = cutoff parameter.

---

## 11. Why the Gaussian formula?

The Gaussian function is one of the smoothest functions in mathematics. It has no sharp corners. It decreases gradually and continuously. Desired properties:

- **At $D = 0$:** Exponent becomes zero. Since $e^0 = 1$ we obtain $H = 1$. The center frequency passes completely.
- **As $D$ increases:** $D^2$ increases. The exponent becomes more negative. The exponential becomes smaller. Thus: Higher frequencies are attenuated.
- **As $D$ approaches infinity:** Exponent approaches negative infinity. $e^{-\infty}$ approaches zero. Therefore: Very high frequencies are almost completely removed.

---

## 12. Why use D squared?

The Gaussian curve should depend only on distance magnitude. Squaring $D$ provides:

- Circular symmetry
- Positive values
- Smooth decay

The response is identical in all directions.

---

## 13. Why divide by 2D₀²?

This term controls the spread of the Gaussian.

| Large $D_0$ | Small $D_0$ |
|---|---|
| Wide Gaussian | Narrow Gaussian |
| More frequencies pass | Stronger smoothing |

Therefore $D_0$ controls the effective cutoff.

---

## 14. Proof that the Gaussian has no abrupt transition

Consider the Gaussian formula. Every derivative exists. The function is smooth everywhere. There are:

- No jumps
- No corners
- No discontinuities

Because the frequency response changes smoothly, the corresponding spatial-domain behavior is also smooth. This is the main reason Gaussian filtering produces little ringing.

---

## 15. Comparing Ideal, Butterworth, and Gaussian filters

| | Ideal | Butterworth | Gaussian |
|---|---|---|---|
| **Characteristics** | Abrupt cutoff; perfect frequency separation | Adjustable transition; controlled by order $n$ | Infinitely smooth transition |
| **Advantages** | Simple concept | Flexible; can approximate ideal filter | Minimal ringing; excellent smoothing behavior |
| **Disadvantages** | Strong ringing | High orders may still ring | Less sharp frequency separation |

---

## 16. Spatial-domain interpretation

Removing high frequencies means:

- Edges become softer
- Fine texture is reduced
- Noise decreases

| Large $D_0$ | Small $D_0$ |
|---|---|
| Weak smoothing | Strong smoothing |
| More details remain | More blur |

---

## 17. Key intuition

Think of the frequency plane as a city. The center contains slow-changing information. The outer regions contain rapid changes and fine detail. A lowpass filter acts like a gate.

- **Ideal filter:** Slams the gate shut at a specific radius.
- **Butterworth filter:** Gradually closes the gate.
- **Gaussian filter:** Closes the gate even more smoothly.

> Because nature generally behaves smoothly rather than abruptly, the Gaussian filter often produces the most visually pleasing results.

[[Highpass filters]] →

## Topics

[[Fourier transform]] · [[Frequency-domain filtering]] · [[Normal distribution (topic)]]
