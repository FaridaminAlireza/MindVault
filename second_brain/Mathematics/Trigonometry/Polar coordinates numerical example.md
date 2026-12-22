---
type: concept
level: 1-foundation
subject: Trigonometry
source: mathematical_concepts/trig_polar_coordinates.py
part_of: "[[Polar coordinates]]"
tags: [math/trigonometry, level/1-foundation]
---
# Polar coordinates numerical example

Part 3 of [[Polar coordinates]] · Map: [[Trigonometry (map)]]

> [!abstract] Overview *(added)*
> A fully worked example of the polar arc-length formula $L = \int_\alpha^\beta \sqrt{r^2 + (dr/d\theta)^2}\,d\theta$ for the spiral $r = 2\theta$. Background: [[Polar coordinates]], [[Arc length in trigonometry and polar coordinates]].

## Fully worked numerical example

Using polar curve $r(\theta) = 2\theta$ from $\theta=0$ to $\theta=1$.

**Step A: formula**

$$ds = \sqrt{r(\theta)^2 + \left(\frac{dr}{d\theta}\right)^2}\,d\theta$$

**Step B: compute $r$ and derivative**

$$r(\theta) = 2\theta, \qquad \frac{dr}{d\theta} = 2$$

**Step C: plug into integrand**

$$\sqrt{r^2 + (dr/d\theta)^2} = \sqrt{(2\theta)^2 + 2^2} = \sqrt{4\theta^2 + 4} = 2\sqrt{\theta^2 + 1}$$

**Step D: arc length integral**

$$L = \int_0^1 2\sqrt{\theta^2 + 1}\,d\theta$$

**Step E: antiderivative**

Let $I(\theta) = \int \sqrt{\theta^2 + 1}\,d\theta$. A standard primitive is

$$I(\theta) = \frac12\left[\theta\sqrt{\theta^2+1} + \ln\left(\theta + \sqrt{\theta^2+1}\right)\right]$$

Therefore

$$\int 2\sqrt{\theta^2+1}\,d\theta = 2I(\theta) = \theta\sqrt{\theta^2+1} + \ln\left(\theta + \sqrt{\theta^2+1}\right)$$

**Step F: evaluate between 0 and 1**

At $\theta = 1$:

- term1 $= 1 \cdot \sqrt{1^2+1} = \sqrt2$
- term2 $= \ln(1 + \sqrt2)$
- value_at_1 $= \sqrt2 + \ln(1+\sqrt2)$

At $\theta = 0$:

- term1 $= 0$
- term2 $= \ln(0 + \sqrt{0+1}) = \ln(1) = 0$
- value_at_0 $= 0$

So

$$L = \text{value\_at\_1} - \text{value\_at\_0} = \sqrt2 + \ln(1+\sqrt2)$$

**Step G: numeric evaluation (digits)**

| | |
|---|---|
| $\sqrt2$ | ≈ 1.4142135623730951 |
| $1 + \sqrt2$ | ≈ 2.414213562373095 |
| $\ln(1+\sqrt2)$ | ≈ 0.8813735870195429 |
| Sum | ≈ 2.295587149392638 |

> **Final numeric result:** $L \approx 2.295587149392638$

---

## Small diagram to visualize

$$ds^2 = dr^2 + (r\,d\theta)^2$$

(short, narrow lines)

```
center O
|
|
· P   <- point at (r,θ)
|
short radial segment
dr  points outward

tiny angular move dθ
sweeps arc ≈ r·dθ
(tangent direction)
```

**Vector components of ds:**

- radial: $dr$
- tangential: $r\,d\theta$

Right triangle of infinitesimal motion:

```
radial
|\
| \   tangent ≈ r·dθ
dr |  \
|   \
|____\  (hypotenuse ds)
 r·dθ
```

therefore

$$ds^2 = (dr)^2 + (r\,d\theta)^2$$

← [[Arc length in polar coordinates - parametric vs Cartesian]]

## Topics

[[Arc length (topic)]] · [[Derivative]] · [[Logarithm and exponential]] · [[Polar coordinates (topic)]]
