---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_ideal_butterworth_gaussian_filters.py
part_of: "[[Ideal, Butterworth and Gaussian filters]]"
tags: [math/image-processing, level/2-core]
---
# Highpass filters

Part 2 of [[Ideal, Butterworth and Gaussian filters]] · Map: [[Image processing (map)]]

![[highpass_filters.png|560]]
*Figure: Highpass filters are one minus the matching lowpass filter: they block the low frequencies (smooth regions) near the centre of the spectrum and pass edges and fine detail.*


*Highpass filters: formulas and key properties*

## 1. Purpose

A highpass filter does the opposite of a lowpass filter. It attenuates low frequencies and preserves high frequencies. As a result:

- Edges become more visible.
- Fine details are enhanced.
- Slow intensity variations are reduced.
- Sharp transitions are emphasized.

---

## 2. General relationship with lowpass filters

Most highpass filters are obtained directly from their lowpass counterparts:

$$\text{HPF}(D) = 1 - \text{LPF}(D)$$

where HPF = highpass filter, LPF = corresponding lowpass filter.

**Consequences:**

- At $D = 0$: LPF = 1, therefore HPF = 0. The DC component (average image intensity) is removed.
- As $D$ becomes large: LPF approaches 0, therefore HPF approaches 1. High frequencies pass.

---

## 3. Ideal highpass filter (IHPF)

**Formula:**

$$H(D) = \begin{cases} 0 & \text{if } D \le D_0 \\ 1 & \text{if } D > D_0 \end{cases}$$

where $D_0$ = cutoff frequency.

**Characteristics:**

- Removes all frequencies inside the cutoff circle.
- Passes all frequencies outside the cutoff circle.
- Produces the strongest ringing among highpass filters.

---

## 4. Butterworth highpass filter (BHPF)

Obtained from the Butterworth lowpass filter:

$$H(D) = 1 - \frac{1}{1 + (D/D_0)^{2n}}$$

Equivalent form:

$$H(D) = \frac{1}{1 + (D_0/D)^{2n}}$$

where $D_0$ = cutoff frequency, $n$ = filter order.

**Properties:**

| $D$ | $H$ |
|---|---|
| $D = 0$ | $0$ |
| $D = D_0$ | $0.5$ |
| very large $D$ | approaches 1 |

**Increasing $n$:**

- Makes the transition sharper.
- Makes the filter more similar to the Ideal Highpass Filter.
- Increases ringing.

---

## 5. Gaussian highpass filter (GHPF)

Obtained from the Gaussian lowpass filter:

$$H(D) = 1 - e^{-D^2/(2D_0^2)}$$

**Properties:**

- At $D = 0$: $H = 0$
- At large $D$: $H$ approaches 1

**Characteristics:**

- Smoothest transition among common highpass filters.
- Produces the least ringing.
- Frequently preferred when edge enhancement is desired without strong artifacts.

---

## 6. Effect of cutoff frequency D₀

| Small $D_0$ | Large $D_0$ |
|---|---|
| More frequencies pass. | Fewer frequencies pass. |
| Stronger sharpening. | Weaker sharpening. |
| More noise may be enhanced. | Less noise amplification. |

---

## 7. Effect on image content

| Low frequencies contain | High frequencies contain |
|---|---|
| Average brightness | Edges |
| Large smooth regions | Fine texture |
| Illumination variations | Small details |
| | Noise |

Therefore: Highpass filtering removes much of the smooth background information and emphasizes abrupt changes.

---

## 9. Key points

Highpass filters suppress low frequencies and preserve high frequencies.

- **Ideal Highpass:** Sharpest transition. Strongest ringing.
- **Butterworth Highpass:** Adjustable sharpness using $n$. Moderate ringing.
- **Gaussian Highpass:** Smoothest transition. Least ringing.

> Increasing $n$ in a Butterworth Highpass Filter makes the transition sharper and increases ringing, just as in the Butterworth Lowpass Filter.

| Filter | Frequency Transition | Spatial Oscillation | Ringing |
|---|---|---|---|
| Ideal LPF/HPF | Abrupt | Strong | Strong |
| Butterworth (low n) | Smooth | Weak | Little |
| Butterworth (high n) | Sharp | Stronger | More |
| Gaussian | Smoothest | Minimal | Minimal |

← [[Butterworth and Gaussian lowpass filters]]

## Topics

[[Frequency-domain filtering]] · [[Normal distribution (topic)]]
