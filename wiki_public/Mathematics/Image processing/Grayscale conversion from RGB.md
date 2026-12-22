---
type: concept
level: 1-foundation
subject: Image processing
source: mathematical_concepts/img_illumination_and_reflectance.py
part_of: "[[Illumination and reflectance]]"
tags: [math/image-processing, level/1-foundation]
---
# Grayscale conversion from RGB

Part 2 of [[Illumination and reflectance]] · Map: [[Image processing (map)]]


A color pixel has three channel values:

- $R$ = red channel
- $G$ = green channel
- $B$ = blue channel

**Example:** $R = 60$, $G = 20$, $B = 10$

## Method 1: Simple average

Treat all three channels equally.

$$\text{Gray} = \frac{R + G + B}{3} = \frac{60 + 20 + 10}{3} = \frac{90}{3} = 30$$

## Method 2: Weighted average

Give different importance to each channel. A common formula is:

$$\text{Gray} = 0.299R + 0.587G + 0.114B$$

For our example:

$$\text{Gray} = 0.299(60) + 0.587(20) + 0.114(10) \approx 31$$

Green receives the largest weight because human vision is more sensitive to green.

## Method 3: Maximum channel

Use the strongest channel:

$$\text{Gray} = \max(R, G, B) = \max(60, 20, 10) = 60$$

This is simple, but it does not represent perceived brightness very accurately.

## Method 4: Minimum channel

Use the weakest channel:

$$\text{Gray} = \min(R, G, B) = \min(60, 20, 10) = 10$$

This can be useful for some specific image-processing operations, but it is not a normal perceptual grayscale conversion.

## Method 5: Luminance-based conversion

Instead of thinking of grayscale as simply "averaging RGB", we can define it as an estimate of perceived brightness. Conceptually: Gray = weighted combination of R, G, B.

For example:

$$\text{Gray} = 0.2126R + 0.7152G + 0.0722B$$

Then:

$$\text{Gray} = 0.2126(60) + 0.7152(20) + 0.0722(10) \approx 28$$

## Comparison for the same pixel

Input: $R = 60$, $G = 20$, $B = 10$

| Method | Gray |
|---|---|
| Simple average | 30 |
| Weighted RGB | 31 |
| Luminance formula | 28 |
| Maximum | 60 |
| Minimum | 10 |

## Important idea

There is NOT one universal mathematical operation that "is" grayscale. Grayscale conversion is a way of reducing 3 values per pixel to 1 value per pixel. For example:

$$\text{RGB image: } R(x,y),\ G(x,y),\ B(x,y) \;\longrightarrow\; f(x,y)$$

The exact calculation depends on the chosen conversion method. For image-processing theory, the important idea is:

```
COLOR IMAGE
    |
    | combine color channels
    v
GRAYSCALE IMAGE
    |
    v
one intensity value f(x,y)
    |
    v
spatial image processing
    |
    v
Fourier transform / filtering / etc.
```

## And this connects to the illumination-reflectance model

For a grayscale image:

$$f(x,y) = i(x,y)\,r(x,y)$$

Here $f(x,y)$ is already a single image intensity value. The detailed wavelength information has been collapsed into the grayscale representation.

← [[Image formation model]]
