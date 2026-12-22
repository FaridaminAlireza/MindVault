---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transform_scaling_property.py
tags: [math/image-processing, level/2-core]
---
# Fourier transform: scaling

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transform_scaling_property.py`

![[ft_scaling.png|560]]
*Figure: The scaling property: a box 4 times wider has a spectrum 4 times narrower (the sinc's first zero moves from 1/8 to 1/32). Stretching in space compresses in frequency.*

> [!abstract] Overview *(added)*
> **Scaling property:** squeezing an image in space spreads its spectrum, and stretching it concentrates the spectrum: $f(ax, by) \Leftrightarrow \frac{1}{\lvert ab \rvert}F(u/a, v/b)$. This is the frequency-domain side of the uncertainty principle — a signal cannot be narrow in both space and frequency.

## Fourier transform scaling property

The property is:

$$f(ax, by) \;\Leftrightarrow\; \frac{1}{|ab|}\,F(u/a, v/b)$$

For positive $a$ and $b$, this becomes:

$$f(ax, by) \;\Leftrightarrow\; \frac{1}{ab}\,F(u/a, v/b)$$

- If the image is compressed in space, its Fourier transform expands in frequency.
- If the image is expanded in space, its Fourier transform becomes compressed in frequency.

---

## 1. Start with the 2-D continuous Fourier transform

The 2-D Fourier transform is:

$$F(u,v) = \iint f(x,y)\,e^{-j2\pi(ux + vy)}\,dx\,dy$$

We want to find the Fourier transform of $g(x,y) = f(ax, by)$. So:

$$G(u,v) = \iint g(x,y)\,e^{-j2\pi(ux + vy)}\,dx\,dy$$

Substitute $g(x,y) = f(ax,by)$. Therefore:

$$G(u,v) = \iint f(ax,by)\,e^{-j2\pi(ux + vy)}\,dx\,dy$$

---

## 2. Change the variables

We want to get back to the original function $f$. Define:

$$x' = ax, \qquad y' = by$$

Therefore $x = x'/a$, $y = y'/b$. Now differentiate: $dx = dx'/a$, $dy = dy'/b$. Therefore:

$$dx\,dy = \frac{1}{ab}\,dx'\,dy'$$

for positive $a$ and $b$.

---

## 3. Substitute everything

Starting with:

$$G(u,v) = \iint f(ax,by)\,e^{-j2\pi(ux + vy)}\,dx\,dy$$

Since $ax = x'$, $by = y'$ we get:

$$G(u,v) = \iint f(x',y')\,e^{-j2\pi(ux'/a + vy'/b)}\,\frac{1}{ab}\,dx'\,dy'$$

Take the constant outside:

$$G(u,v) = \frac{1}{ab}\iint f(x',y')\,e^{-j2\pi((u/a)x' + (v/b)y')}\,dx'\,dy'$$

---

## 4. Recognize the Fourier transform

Recall the definition:

$$F(p,q) = \iint f(x',y')\,e^{-j2\pi(px' + qy')}\,dx'\,dy'$$

Compare this with:

$$\iint f(x',y')\,e^{-j2\pi((u/a)x' + (v/b)y')}\,dx'\,dy'$$

We can identify $p = u/a$, $q = v/b$. Therefore the integral is $F(u/a, v/b)$. So:

$$G(u,v) = \frac{1}{ab}\,F(u/a, v/b)$$

Therefore:

$$f(ax,by) \;\Leftrightarrow\; \frac{1}{ab}\,F(u/a,v/b)$$

More generally, if $a$ or $b$ can be negative:

$$f(ax,by) \;\Leftrightarrow\; \frac{1}{|ab|}\,F(u/a,v/b)$$

---

## 5. What does this mean?

There are TWO effects.

**A. Frequency coordinates are scaled.** The original Fourier transform is $F(u,v)$. After spatial scaling: $F(u/a,v/b)$. So the frequency coordinates are divided by $a$ and $b$.

**B. The amplitude is also scaled.** There is an additional factor $1/|ab|$. This comes from the change of variables:

$$dx\,dy = \frac{1}{|ab|}\,dx'\,dy'$$

---

## 6. Simple 1-D intuition

First consider $g(x) = f(ax)$. The Fourier transform becomes:

$$G(u) = \frac{1}{|a|}\,F(u/a)$$

Suppose $a = 2$. Then $g(x) = f(2x)$. This compresses the function in space. Its Fourier transform is:

$$G(u) = \frac12\,F(u/2)$$

Notice: $u$ becomes $u/2$. Therefore the spectrum is stretched along the frequency axis. So:

| Domain | Before | | After |
|---|---|---|---|
| Spatial | $f(x)$ | → compressed → | $f(2x)$ |
| Frequency | $F(u)$ | → expanded → | $F(u/2)$ |

---

## 7. Why do they move in opposite directions?

This is one of the most important ideas. Suppose a function becomes narrower in space. A narrow spatial function requires a wider range of frequencies to represent its rapid spatial variation. Therefore:

- narrower in space → wider in frequency
- Conversely: wider in space → narrower in frequency

This is the spatial-frequency scaling relationship.

---

## 8. 2-D example

Suppose $g(x,y) = f(2x,3y)$. Then $a = 2$, $b = 3$. The scaling property gives:

$$g(x,y) \;\Leftrightarrow\; \frac16\,F(u/2,v/3)$$

Therefore:

| Direction | Spatial scale | Frequency scale |
|---|---|---|
| $x$ | 2 | 1/2 |
| $y$ | 3 | 1/3 |

So the transformation is:

$$f(2x,3y) \;\Leftrightarrow\; \frac16\,F(u/2,v/3)$$

---

## In summary

| Operation | Effect on image | Effect on spectrum |
|---|---|---|
| Translation | moves the image | changes Fourier phase |
| Scaling | stretches/compresses the image | stretches/compresses the frequency spectrum; changes its amplitude by $1/\lvert ab\rvert$ |

The key step in the proof is the change of variables $x' = ax$, $y' = by$, which gives $x = x'/a$, $y = y'/b$ and:

$$dx\,dy = \frac{1}{|ab|}\,dx'\,dy'$$

At the same time, the Fourier exponential $e^{-j2\pi(ux + vy)}$ becomes $e^{-j2\pi((u/a)x' + (v/b)y')}$. That is exactly the Fourier transform evaluated at $(u/a,v/b)$. Therefore:

$$f(ax,by) \;\Leftrightarrow\; \frac{1}{|ab|}\,F(u/a,v/b)$$

---

The two important consequences are:

1. Spatial scaling by $a,b$ produces inverse frequency scaling by $1/a, 1/b$.
2. The change of variables produces the amplitude factor $1/|ab|$.

## Topics

[[Fourier transform]] · [[Integration]]
