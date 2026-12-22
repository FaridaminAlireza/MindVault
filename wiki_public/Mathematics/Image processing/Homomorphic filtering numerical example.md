---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_homomorphic_filtering.py
part_of: "[[Homomorphic filtering]]"
tags: [math/image-processing, level/3-advanced]
---
# Homomorphic filtering numerical example

Part 2 of [[Homomorphic filtering]] · Map: [[Image processing (map)]]


*Small numerical example*

## 1. Start with a small image

Suppose our observed image is ($x$ →):

$$\begin{bmatrix} 20 & 30 & 40 & 50 \\ 20 & 30 & 40 & 50 \\ 20 & 30 & 40 & 50 \\ 20 & 30 & 40 & 50 \end{bmatrix}$$

This image is getting gradually brighter from left to right. For simplicity, imagine that there is also some fine detail inside the image.

The image formation model is:

$$f(x,y) = i(x,y) \times r(x,y)$$

where $i(x,y)$ = illumination, $r(x,y)$ = reflectance.

---

## 2. Take the logarithm

We calculate $z(x,y) = \ln[f(x,y)]$. For example:

| | |
|---|---|
| $\ln(20)$ | 2.996 |
| $\ln(30)$ | 3.401 |
| $\ln(40)$ | 3.689 |
| $\ln(50)$ | 3.912 |

So the image becomes approximately:

$$\begin{bmatrix} 2.996 & 3.401 & 3.689 & 3.912 \\ 2.996 & 3.401 & 3.689 & 3.912 \\ 2.996 & 3.401 & 3.689 & 3.912 \\ 2.996 & 3.401 & 3.689 & 3.912 \end{bmatrix}$$

### Why do this?

Originally $f = i \times r$. After logarithm, $\ln(f) = \ln(i \times r)$. Using $\ln(ab) = \ln(a) + \ln(b)$ we get $\ln(f) = \ln(i) + \ln(r)$. Therefore:

$$z(x,y) = \ln(i(x,y)) + \ln(r(x,y))$$

The illumination and reflectance components are now ADDITIVE.

---

## 3. Transform to the frequency domain

Now calculate the Fourier transform:

$$Z(u,v) = \mathcal{F}\{z(x,y)\}$$

We don't need to calculate every DFT value here to understand the filtering process. The important idea is:

- The slowly changing brightness (left side → right side) produces mainly LOW frequencies.
- Fine details and sharp changes produce mainly HIGH frequencies.

The center of a centered Fourier spectrum represents low frequencies. Farther away from the center represents higher frequencies.

---

## 4. Suppress low frequencies

Now we apply a homomorphic filter:

$$S(u,v) = H(u,v)\,Z(u,v)$$

Suppose we choose $H_{\text{low}} = 0.5$, $H_{\text{high}} = 2.0$. Conceptually:

- LOW FREQUENCY: $Z \times 0.5$
- HIGH FREQUENCY: $Z \times 2.0$

So low frequencies → reduced, high frequencies → increased. Since low frequencies contain mainly illumination variations, and high frequencies contain mainly reflectance/detail variations, therefore:

- illumination effect ↓
- detail/contrast ↑

---

## 5. What does the filter do?

Imagine the frequency spectrum contained a **low frequency component** with amplitude = 10 and a **high frequency component** with amplitude = 2.

After filtering:

- Low: $10 \times 0.5 = 5$
- High: $2 \times 2 = 4$

Therefore the relative contribution of the high-frequency detail becomes much larger.

| | Low | High |
|---|---|---|
| Before filtering | 10 | 2 |
| After filtering | 5 | 4 |

The illumination variation has been weakened, while the detail has been strengthened.

---

## 6. Inverse Fourier transform

Now calculate:

$$s(x,y) = \mathcal{F}^{-1}\{S(u,v)\}$$

This takes us back into the spatial domain.

> **Remember:** We are still in the LOGARITHMIC domain. So $s(x,y)$ is approximately: $s(x,y)$ = filtered $\ln(f(x,y))$

The image now has:

- reduced slow brightness variation
- enhanced rapid intensity changes

But the pixel values are still logarithmic.

---

## 7. Take the exponential

Finally:

$$g(x,y) = \exp[s(x,y)]$$

as the inverse operation of logarithm is exponential: $\exp(\ln(f)) = f$.

## The whole process

```
Original image:
      f(x,y)
        |
        | logarithm
        v
z(x,y) = ln[f(x,y)]
        |
        | Fourier transform
        v
       Z(u,v)
        |
        | multiply by H(u,v)
        |
        | low frequencies × 0.5
        | high frequencies × 2
        v
      S(u,v)
        |
        | inverse Fourier transform
        v
       s(x,y)
        |
        | exponential
        v
      g(x,y)
```

## What happened physically?

- **Before:** IMAGE = illumination × reflectance
- **After logarithm:** LOG IMAGE = log(illumination) + log(reflectance)

Then frequency filtering:

- **Low frequencies** → illumination → reduce them
- **High frequencies** → reflectance/detail → increase them

Finally: return from logarithmic values to ordinary intensity values.

---

## A very important point

The statement "low frequencies = illumination", "high frequencies = reflectance" is an APPROXIMATION.

It is not mathematically true that illumination contains ONLY low frequencies and reflectance contains ONLY high frequencies. Real images can have:

- illumination → some high-frequency components
- reflectance → some low-frequency components

> Homomorphic filtering works because illumination is USUALLY much smoother than reflectance. Therefore their frequency content tends to be different.

← [[Homomorphic filtering - concept]] · [[How the logarithm helps in homomorphic filtering]] →

## Topics

[[Fourier transform]] · [[Logarithm and exponential]]
