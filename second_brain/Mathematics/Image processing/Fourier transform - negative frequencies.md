---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transform_negative_frequencies_property.py
tags: [math/image-processing, level/2-core]
---
# Fourier transform: negative frequencies

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transform_negative_frequencies_property.py`


- Why do negative frequencies appear in the second half of the DFT,
- and why do we center the Fourier spectrum?

## 1. The basic DFT

For an $M$-point DFT:

$$F(u + M) = F(u)$$

This means that the Fourier transform is periodic with period $M$. The DFT gives us $M$ frequency samples, $u = 0, 1, 2, \dots, M-1$. But these indices can also be interpreted as positive and negative frequencies.

---

### Example: M = 6

The DFT produces indices 0 1 2 3 4 5. The natural frequency interpretation is 0, +1, +2, +3, −2, −1. Why? Because the indices in the second half can be shifted by $-M$: $4 - 6 = -2$, $5 - 6 = -1$. So:

| DFT index | Frequency |
|---|---|
| 0 | 0 |
| 1 | +1 |
| 2 | +2 |
| 3 | +3 |
| 4 | −2 |
| 5 | −1 |

### Why does u = 5 represent −1?

The DFT basis function is $e^{-j2\pi ux/M}$. For $M = 6$ and $u = 5$: $e^{-j2\pi(5)x/6}$.

Since $5 = -1 + 6$ we get:

$$e^{-j2\pi(5)x/6} = e^{-j2\pi(-1+6)x/6} = e^{j2\pi x/6}\,e^{-j2\pi x}$$

Since $x$ is an integer, $e^{-j2\pi x} = 1$. Therefore:

$$e^{-j2\pi(5)x/6} = e^{j2\pi x/6} = e^{-j2\pi(-1)x/6}$$

Therefore $u = 5$ and $u = -1$ represent exactly the same DFT frequency.

---

## 2. What does "negative frequency" mean?

Negative frequency does NOT mean that the physical frequency is actually negative. It describes the direction of rotation of a complex sinusoid.

- **Positive frequency:** $e^{j2\pi ft}$ rotates in one direction in the complex plane.
- **Negative frequency:** $e^{-j2\pi ft}$ rotates in the opposite direction.

Therefore: $+f$ = one rotational direction, $-f$ = opposite rotational direction.

---

## 3. Why do real signals have both +f and −f?

A cosine can be written using Euler's formula:

$$\cos(2\pi ft) = \tfrac12 e^{j2\pi ft} + \tfrac12 e^{-j2\pi ft}$$

Therefore a real cosine contains $+f$ and $-f$. The two complex components rotate in opposite directions. Together, they produce the real cosine.

So negative frequency is a mathematical component that is necessary for representing real signals using complex exponentials.

---

## 4. Why are negative frequencies stored at the end?

The DFT stores only $0, 1, 2, \dots, M-1$. It does not store $-M/2, \dots, -1, 0, +1, \dots, +M/2$ separately.

Because of periodicity, $F(u + M) = F(u)$, we can wrap negative frequencies into the available range. For $M = 6$:

| Negative frequency | Wrapped index |
|---|---|
| −1 | $-1 + 6 = 5$ |
| −2 | $-2 + 6 = 4$ |
| −3 | $-3 + 6 = 3$ |

This is why negative frequencies appear at the end of the DFT array.

---

## 5. The problem with this arrangement

The DFT gives us 0, +1, +2, +3, −2, −1. This is mathematically correct. But it is not the most intuitive way to look at the frequency spectrum.

The zero-frequency component is at the beginning (0), while the negative frequencies are at the end (−2, −1). So the frequency axis appears "split":

```
positive frequencies | negative frequencies
```

This makes it harder to see how the spectrum is organized around zero frequency.

---

## 6. Centering the Fourier spectrum

We can rearrange the DFT samples so that zero frequency is placed in the center. For $M = 6$:

| | | | | | | |
|---|---|---|---|---|---|---|
| Before centering | 0 | +1 | +2 | +3 | −2 | −1 |
| After centering | −3 | −2 | −1 | 0 | +1 | +2 |

Now the frequency axis is arranged naturally:

```
negative frequencies | zero | positive frequencies
```

The zero-frequency component is now at the center.

---

## 7. What does centering actually do?

Centering does NOT change the Fourier information. It only changes where the frequency samples are displayed. For example:

| | | | | | | |
|---|---|---|---|---|---|---|
| index (before) | 0 | 1 | 2 | 3 | 4 | 5 |
| frequency (before) | 0 | +1 | +2 | +3 | −2 | −1 |
| frequency (after centering) | −3 | −2 | −1 | 0 | +1 | +2 |

The same values are present. They have simply been rearranged.

---

## 8. Why is centering especially useful for images?

For a 2-D image, the zero-frequency component is normally at $(u,v) = (0,0)$, which is the corner of the Fourier spectrum. After centering, the zero-frequency component moves to the center: $(u,v) = (M/2, N/2)$.

This makes the frequency spectrum much easier to interpret. We can then see:

- Center = low frequencies
- Farther from center = higher frequencies

---

## 9. Centering also makes symmetry easy to see

For a real image, $F(-u,-v) = F^*(u,v)$. Therefore $|F(-u,-v)| = |F(u,v)|$. So the magnitude spectrum is symmetric around the origin.

Before centering, the origin is at the corner. Therefore the symmetry can look difficult to recognize. After centering, the origin is at the center. Then the symmetry becomes visually obvious:

```
                  |
          *       |       *
                  |
    *-------------0-------------*
                  |
          *       |       *
                  |
```

A point at $(u,v)$ has a matching point at $(-u,-v)$ directly opposite the center.

---

## 10. How do we center it?

For a 1-D signal, we can multiply the input by $(-1)^x$ before taking the DFT:

$$g(x) = f(x)(-1)^x$$

Since $(-1)^x = e^{j\pi x}$ we get $g(x) = f(x)e^{j\pi x}$. The Fourier transform then becomes:

$$G(u) = F(u - M/2)$$

So multiplication by $(-1)^x$ shifts the Fourier spectrum by $M/2$.

For a 2-D image:

$$g(x,y) = f(x,y)(-1)^{x+y}$$

This shifts the spectrum by $(M/2, N/2)$. Therefore the zero-frequency component moves from the corner $(0,0)$ to the center $(M/2, N/2)$. Centering gives:

```
                 high
                  |
                  |
       high ----- 0 ----- high
                  |
                  |
                 high
```

where center = zero frequency / low frequencies, farther from center = higher frequencies.

## Topics

[[Euler's formula and complex numbers]] · [[Fourier transform]] · [[Rotation]]
