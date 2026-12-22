---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transform_symmetry_property.py
tags: [math/image-processing, level/2-core]
---
# Fourier transform: symmetry

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transform_symmetry_property.py`

> [!abstract] Overview *(added)*
> For a **real** image, the Fourier transform is conjugate-symmetric, $F(-u, -v) = F^*(u, v)$: the magnitude spectrum is symmetric about the origin, so half of it carries all the information. The note explains why, and what the **phase** encodes.

## Why is there symmetry around the origin?

The important point is:

$$F(-u,-v) = F^*(u,v)$$

This does NOT mean that $F(-u,-v)$ and $F(u,v)$ are the same complex number. They are **complex conjugates**.

**For example:**

- $F(u,v) = 3 + 4j$
- Then: $F^*(u,v) = 3 - 4j$
- Therefore: $F(-u,-v) = 3 - 4j$

These are different complex numbers. But their magnitudes are the same:

$$|F(u,v)| = \sqrt{3^2 + 4^2} = 5, \qquad |F(-u,-v)| = \sqrt{3^2 + (-4)^2} = 5$$

Therefore: $|F(-u,-v)| = |F(u,v)|$

> **THIS** is what we mean by symmetry around the origin.

For every frequency point $(u,v)$ there is an opposite point $(-u,-v)$, and these two points have the same magnitude. So, in the magnitude spectrum:

$$(u,v) \;\longleftrightarrow\; (-u,-v)$$

have equal brightness/intensity. The complex values themselves are not equal. They are conjugates: $F(-u,-v) = F^*(u,v)$

## Phase

If $F(u,v) = A\,e^{j\varphi}$ then $F(-u,-v) = A\,e^{-j\varphi}$.

So:

- **Magnitude:** same
- **Phase:** opposite sign

Therefore:

| Spectrum | Relation | Name |
|---|---|---|
| Complex spectrum | $F(-u,-v) = F^*(u,v)$ | conjugate symmetry |
| Magnitude spectrum | $\lvert F(-u,-v)\rvert = \lvert F(u,v)\rvert$ | symmetry around the origin |

> So when we say that the Fourier spectrum of a real image is symmetric around the origin, we usually mean that its MAGNITUDE spectrum is symmetric.

## Topics

[[Euler's formula and complex numbers]] · [[Fourier transform]]
