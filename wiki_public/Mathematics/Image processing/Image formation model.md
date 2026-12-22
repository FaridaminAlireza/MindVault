---
type: concept
level: 1-foundation
subject: Image processing
source: mathematical_concepts/img_illumination_and_reflectance.py
part_of: "[[Illumination and reflectance]]"
tags: [math/image-processing, level/1-foundation]
---
# Image formation model

Part 1 of [[Illumination and reflectance]] · Map: [[Image processing (map)]]


An image $f(x, y)$ can be expressed as the product of illumination and reflectance components:

$$f(x, y) = i(x, y)\,r(x, y).$$

## Introduction

In digital image processing, we often represent the brightness recorded by a camera as:

$$f(x, y) = i(x, y)\,r(x, y)$$

This is called the **illumination-reflectance model**. It describes a simple idea:

$$\text{observed image} = \text{illumination} \times \text{reflectance}$$

The two components represent different physical aspects of the scene.

| Symbol | Meaning |
|---|---|
| $i(x, y)$ | illumination falling on the scene |
| $r(x, y)$ | fraction of that illumination reflected by the object |
| $f(x, y)$ | brightness/intensity recorded in the image |

---

## Where does this equation come from?

Imagine shining a lamp onto a piece of paper. The amount of light reaching the paper depends on the illumination.

Let $i(x, y)$ = amount of light arriving at position $(x, y)$. Now suppose the paper reflects only part of that light. For example: $r(x, y) = 0.8$ means that approximately 80% of the incident light is reflected.

Therefore, the amount of light leaving the surface is:

$$\text{reflected light} = \text{incident light} \times \text{reflectance}$$

So: $f(x, y) = i(x, y)\,r(x, y)$

This is essentially a physical model of how image brightness is produced.

---

## Does f(x,y) = i(x,y)r(x,y) have a relation to frequency?

The equation itself is NOT a frequency-domain equation. However, the model becomes very useful when we move into the frequency domain, because illumination and reflectance tend to have different spatial variation.

- Slow spatial changes correspond mainly to low spatial frequencies.
- Rapid spatial changes correspond mainly to high spatial frequencies.

---

## Why is the model multiplicative?

Suppose the illumination doubles: $i \to 2i$ while reflectance stays the same. Then:

$$f = (2i)r = 2ir$$

The entire observed brightness doubles. This makes physical sense: if you shine twice as much light on the same surface, approximately twice as much light is reflected toward the camera.

Therefore multiplication is a natural way to model the interaction between illumination and surface reflectance.

---

## Why is this difficult for frequency filtering?

Frequency-domain filtering is particularly convenient for additive signals. For example:

$$f(x,y) = a(x,y) + b(x,y)$$

can conceptually be transformed into:

$$F(u,v) = A(u,v) + B(u,v)$$

So we can more directly manipulate the components. But the illumination-reflectance model is $f(x,y) = i(x,y)\,r(x,y)$. It is MULTIPLICATIVE, not additive. This makes it harder to separate the two components directly using ordinary frequency-domain filtering.

---

## This is why the logarithm is introduced

The logarithm converts multiplication into addition. Starting with $f(x,y) = i(x,y)\,r(x,y)$, take the logarithm:

$$\ln(f(x,y)) = \ln(i(x,y)\,r(x,y))$$

Using $\ln(ab) = \ln(a) + \ln(b)$ we get:

$$\ln(f(x,y)) = \ln(i(x,y)) + \ln(r(x,y))$$

Now define:

- $z(x,y) = \ln(f(x,y))$
- $p(x,y) = \ln(i(x,y))$
- $q(x,y) = \ln(r(x,y))$

Then:

$$z(x,y) = p(x,y) + q(x,y)$$

This is much easier to work with using frequency-domain filtering. We can transform it:

$$Z(u,v) = P(u,v) + Q(u,v)$$

Now we have converted the multiplicative image formation model into an additive model.

---

## In short

- $f(x,y) = i(x,y)\,r(x,y)$ is a spatial-domain physical model.
- $i(x,y)$ describes how much light reaches the surface.
- $r(x,y)$ describes how much of that light the surface reflects.
- $f(x,y)$ is the resulting image intensity.
- The equation itself is not about frequency.
- Its connection to frequency comes from the different spatial variation patterns of illumination and reflectance.
- This is the foundation of homomorphic filtering.

[[Grayscale conversion from RGB]] →

## Topics

[[Logarithm and exponential]]
