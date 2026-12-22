---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_homomorphic_filtering.py
part_of: "[[Homomorphic filtering]]"
tags: [math/image-processing, level/3-advanced]
---
# Homomorphic filtering: concept

Part 1 of [[Homomorphic filtering]] · Map: [[Image processing (map)]]

![[homomorphic_filter.png|560]]
*Figure: A homomorphic filter applied to the log image: low frequencies (slowly varying illumination) are scaled down by γ_L < 1, high frequencies (reflectance detail) are scaled up by γ_H > 1.*


## Introduction

Homomorphic filtering is a frequency-domain image enhancement technique used to:

1. Correct non-uniform illumination.
2. Enhance image contrast.
3. Emphasize fine details and edges.

The key idea is that an image can be modeled as the product of:

$$f(x,y) = i(x,y)\cdot r(x,y)$$

where "·" means ordinary multiplication, $i(x,y)$ = illumination component, $r(x,y)$ = reflectance component.

Because the image is formed by multiplication, ordinary linear filtering cannot easily separate these two components. Homomorphic filtering transforms the multiplication into addition, making the components easier to manipulate.

---

## Illumination and reflectance components

### 1. Illumination component

The illumination component represents the amount of light falling on the scene.

**Examples:** Sunlight on a landscape. A lamp shining on an object. Shadows in an image. Brightness gradients across a photograph.

**Characteristics:**

- Changes slowly over space.
- Produces smooth intensity variations.
- Corresponds mainly to low frequencies.

**Example:** Imagine a white wall illuminated more strongly on the left than the right. Although the wall itself is uniform, the brightness changes gradually because of lighting. This gradual variation belongs to the illumination component.

### 2. Reflectance component

Reflectance describes how objects reflect light.

**Examples:** Texture of fabric. Human hair. Printed text. Tree bark. Edges between objects.

**Characteristics:**

- Changes rapidly over space.
- Produces abrupt intensity transitions.
- Corresponds mainly to high frequencies.

**Example:** Black letters printed on white paper. The transition from black to white happens suddenly. This rapid change belongs to the reflectance component.

---

## Image formation model

A common model for image formation is:

$$f(x,y) = i(x,y)\cdot r(x,y)$$

where $f(x,y)$ = observed image, $i(x,y)$ = illumination, $r(x,y)$ = reflectance.

**Interpretation:** Observed image = Lighting effects × Object properties

### Example

Suppose a page is photographed under uneven lighting.

- **Illumination:** Left side brighter than right side.
- **Reflectance:** Text printed on the page.
- **Observed image:** Brightness variation from lighting × Dark letters from printing.

The image combines both effects multiplicatively.

### Why is this a problem?

Often we want:

- More uniform brightness.
- Better visibility of details.
- Reduced shadows.

But illumination and reflectance are mixed together. Since $f = i \cdot r$, a normal filter cannot easily separate them.

---

## The logarithm trick

Take the logarithm of both sides:

$$\ln(f) = \ln(i\cdot r)$$

Using $\ln(ab) = \ln(a) + \ln(b)$ gives:

$$\ln(f) = \ln(i) + \ln(r)$$

Now multiplication becomes addition. This is the key idea behind homomorphic filtering. Define:

$$z(x,y) = \ln[f(x,y)]$$

Then:

$$z(x,y) = \ln[i(x,y)] + \ln[r(x,y)]$$

Now illumination and reflectance contribute additively. This allows linear filtering methods to be applied.

---

## Frequency interpretation

After the logarithm:

- **Low frequencies:** Mainly illumination.
- **High frequencies:** Mainly reflectance.

Therefore:

- Reduce low frequencies to suppress illumination variations.
- Boost high frequencies to enhance detail.

---

## Process of homomorphic filtering

1. Start with image: $f(x,y)$
2. Take logarithm: $z(x,y) = \ln[f(x,y)]$. Multiplication becomes addition.
3. Compute Fourier transform: $Z(u,v)$
4. Apply homomorphic filter: $S(u,v) = H(u,v)\,Z(u,v)$
5. Compute inverse Fourier transform: $s(x,y)$
6. Take exponential: $g(x,y) = \exp[s(x,y)]$. This reconstructs the image.

**Final result:**

- Reduced illumination effects.
- Enhanced contrast.
- Sharper details.

---

## Homomorphic filter function

A commonly used filter is:

$$H(u,v) = (H_{\text{high}} - H_{\text{low}})\left[1 - e^{-c\,D^2/D_0^2}\right] + H_{\text{low}}$$

where:

| Symbol | Meaning |
|---|---|
| $D$ | distance from frequency origin |
| $D_0$ | cutoff frequency |
| $c$ | controls slope |
| $H_{\text{low}}$ | gain for low frequencies |
| $H_{\text{high}}$ | gain for high frequencies |

### Meaning of parameters

- **$H_{\text{low}} < 1$:** Reduces low frequencies. Therefore: Illumination variations are suppressed.
- **$H_{\text{high}} > 1$:** Amplifies high frequencies. Therefore: Reflectance details are enhanced.
- **$D_0$:** Controls transition location. Small $D_0$: More aggressive filtering. Large $D_0$: More gradual filtering.
- **$c$:** Controls steepness. Large $c$: Sharper transition. Small $c$: Smoother transition.

---

## Filter shape

- Near frequency origin: $H \approx H_{\text{low}}$. Low frequencies are attenuated.
- Far from origin: $H \approx H_{\text{high}}$. High frequencies are amplified.

Typical behavior:

```
Gain

H_high
  |
  |                 ___________
  |               /
  |             /
  |           /
  |         /
  |_______/
  |
  +-> D
      H_low
```

---

## Why it works

| Component | Variation | Frequencies |
|---|---|---|
| Illumination | Slow variations | → Low frequencies |
| Reflectance | Rapid variations | → High frequencies |

Homomorphic filtering attenuates low frequencies and boosts high frequencies. Therefore: Lighting effects decrease, details become more visible.

## Practical examples

| Application | Problem | Result |
|---|---|---|
| 1. Document Images | Uneven page illumination. | More uniform background and clearer text. |
| 2. Medical Images | Brightness variations caused by imaging system. | Improved visibility of structures. |
| 3. Satellite Images | Lighting differences across terrain. | Enhanced surface details. |
| 4. Face Images | Shadows on the face. | More uniform brightness and stronger facial details. |

## Advantages

- Simultaneously normalizes illumination.
- Enhances contrast.
- Improves detail visibility.
- Frequency-domain implementation.
- Works well for many real-world images.

## Limitations

- Assumes illumination is mainly low-frequency.
- Assumes reflectance is mainly high-frequency.
- Can amplify noise.
- Parameter selection is important.
- Logarithm requires positive pixel values.

---

## Summary

Image model: $f(x,y) = i(x,y)\cdot r(x,y)$, where $i(x,y)$ = illumination, $r(x,y)$ = reflectance.

- **Illumination:** Slow variation. Low frequencies.
- **Reflectance:** Rapid variation. High frequencies.

Homomorphic filtering:

1. Take logarithm.
2. Convert multiplication to addition.
3. Transform to frequency domain.
4. Suppress low frequencies.
5. Enhance high frequencies.
6. Apply inverse transform.
7. Take exponential.

> **Main goal:** Reduce uneven lighting while enhancing image details and contrast.

[[Homomorphic filtering numerical example]] →

## Topics

[[Fourier transform]] · [[Logarithm and exponential]]
