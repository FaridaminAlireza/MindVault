---
type: concept
level: 3-advanced
subject: Image processing
source: mathematical_concepts/img_homomorphic_filtering.py
part_of: "[[Homomorphic filtering]]"
tags: [math/image-processing, level/3-advanced]
---
# How the logarithm helps in homomorphic filtering

Part 3 of [[Homomorphic filtering]] · Map: [[Image processing (map)]]


## How does the logarithm help in homomorphic filtering?

> **The most important idea is:** The logarithm changes a MULTIPLICATIVE mixture into an ADDITIVE mixture. That makes the two effects much easier to manipulate with a linear filter.

## 1. The original problem

The observed image is:

$$f(x,y) = i(x,y) \times r(x,y)$$

where $i(x,y)$ = illumination, $r(x,y)$ = reflectance. We only observe $f(x,y)$. We do NOT have $i$ and $r$ separately. So the image contains two effects multiplied together: illumination × reflectance.

**For example:**

| Illumination | Reflectance | Image intensity |
|---|---|---|
| 2 | 5 | $2 \times 5 = 10$ |
| 4 (illumination changes) | 5 | $4 \times 5 = 20$ |

The observed intensity changed, even though the object (reflectance) did not change.

---

## 2. The logarithm changes the way they are mixed

Take the logarithm:

$$\ln(f) = \ln(i \times r)$$

Using $\ln(a \times b) = \ln(a) + \ln(b)$ we get:

$$\ln(f) = \ln(i) + \ln(r)$$

This is the key transformation. The information has not magically been separated. They are still mixed. But they are now mixed ADDITIVELY instead of MULTIPLICATIVELY.

---

## 3. Why is addition better?

Because our filtering operation is LINEAR. For a linear transformation $T$:

$$T(a + b) = T(a) + T(b)$$

So after taking the logarithm, $\ln(f) = \ln(i) + \ln(r)$, we can conceptually write:

$$T[\ln(f)] = T[\ln(i) + \ln(r)] = T[\ln(i)] + T[\ln(r)]$$

This is the important mathematical advantage. A linear filter can act on the SUM of the two components in a predictable way.

---

## 4. Now use their different frequencies

We still don't know which exact pixel values belong to illumination or reflectance. But we know something useful:

- **Illumination** usually changes slowly. Example: 100 → 102 → 104 → 106 → 108. Slow spatial change → low frequencies.
- **Reflectance** can change rapidly. Example: 100 → 100 → 100 → 20 → 20 → 20. Rapid spatial change → high frequencies.

Therefore:

- $\ln(i)$ → mainly low frequencies
- $\ln(r)$ → mainly high frequencies

This is what allows us to use a frequency filter.

## 5. The filter can now act on the two contributions

We take:

$$Z(u,v) = \mathcal{F}\{\ln(f)\}$$

Conceptually:

$$Z = \mathcal{F}\{\ln(i)\} + \mathcal{F}\{\ln(r)\}$$

Then apply:

$$S(u,v) = H(u,v) \times Z(u,v)$$

Suppose $H$ is small at low frequencies and $H$ is large at high frequencies. Then approximately:

- illumination contribution → reduced
- reflectance/detail contribution → enhanced

We didn't need to know $i$ and $r$ separately.

---

## 6. Why not just filter f directly?

Because originally $f = i \times r$. The two effects are MULTIPLICATIVELY mixed. A linear filter does not give us the nice relationship:

$$T(i \times r) = T(i) \times T(r)$$

That is NOT generally true. But after logarithm, $\ln(f) = \ln(i) + \ln(r)$, and for a linear filter:

$$T[\ln(i) + \ln(r)] = T[\ln(i)] + T[\ln(r)]$$

This is the real reason the logarithm is useful.

---

## In summary

> The logarithm does NOT separate illumination and reflectance. Instead, it converts their multiplicative relationship into an additive relationship, which is compatible with the linearity of Fourier-based filtering.
>
> Then we exploit the fact that illumination is usually low-frequency and reflectance/detail is usually high-frequency.

← [[Homomorphic filtering numerical example]]

## Topics

[[Logarithm and exponential]] · [[Mixture models and EM]]
