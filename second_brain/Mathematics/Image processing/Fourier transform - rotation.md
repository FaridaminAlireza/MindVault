---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transform_rotation_property.py
tags: [math/image-processing, level/2-core]
---
# Fourier transform: rotation

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transform_rotation_property.py`

> [!abstract] Overview *(added)*
> **Rotation property:** rotating an image by an angle $\theta_0$ rotates its Fourier spectrum by the same angle. The note proves it by writing both the image and its transform in polar coordinates. Related: [[Fourier transform - translation]], [[Fourier transform - scaling]].

## Rotation

Suppose we use polar coordinates.

| Spatial coordinates | Frequency coordinates |
|---|---|
| $x = r\cos\theta$ | $u = w\cos\varphi$ |
| $y = r\sin\theta$ | $v = w\sin\varphi$ |
| $r$ = distance from the spatial origin | $w$ = distance from the frequency origin |
| $\theta$ = spatial angle | $\varphi$ = frequency angle |

The Fourier transform pair is $f(x,y) \Leftrightarrow F(u,v)$. In polar coordinates: $f(r,\theta) \Leftrightarrow F(w,\varphi)$.

The rotation property says:

$$f(r, \theta + \theta_0) \;\Leftrightarrow\; F(w, \varphi + \theta_0)$$

> **In words:** If the image is rotated by $\theta_0$, its Fourier transform is also rotated by $\theta_0$.

---

## 1. Start with the 2-D Fourier transform

The continuous 2-D Fourier transform is:

$$F(u,v) = \iint f(x,y)\,e^{-j2\pi(ux + vy)}\,dx\,dy$$

We want to understand what happens when the image is rotated. Define a rotated image:

$$g(r,\theta) = f(r, \theta - \theta_0)$$

This means that the original image has been rotated by $\theta_0$. We want to find its Fourier transform.

---

## 2. Write the Fourier transform in polar coordinates

The 2-D Fourier transform can be written in polar coordinates. Recall $x = r\cos\theta$, $y = r\sin\theta$ and $u = w\cos\varphi$, $v = w\sin\varphi$. The area element changes as:

$$dx\,dy = r\,dr\,d\theta$$

So:

$$F(w,\varphi) = F(w\cos\varphi, w\sin\varphi) = \iint f(r,\theta)\,e^{-j2\pi(ux + vy)}\,r\,dr\,d\theta$$

Now substitute $u = w\cos\varphi$, $v = w\sin\varphi$ and $x = r\cos\theta$, $y = r\sin\theta$. Then:

$$ux + vy = (w\cos\varphi)(r\cos\theta) + (w\sin\varphi)(r\sin\theta)$$

Factor out $wr$:

$$= wr[\cos\varphi\cos\theta + \sin\varphi\sin\theta]$$

Use the trigonometric identity $\cos(A-B) = \cos A\cos B + \sin A\sin B$. Therefore:

$$ux + vy = wr\cos(\theta - \varphi)$$

So the Fourier transform becomes:

$$F(w,\varphi) = F(w\cos\varphi, w\sin\varphi) = \iint f(r,\theta)\,e^{-j2\pi wr\cos(\theta-\varphi)}\,r\,dr\,d\theta$$

This form is very useful because the Fourier transform depends on the DIFFERENCE between the two angles: $\theta - \varphi$.

---

## 3. Now rotate the image

Start with the 2-D Fourier transform in polar coordinates:

$$F(w,\varphi) = \iint f(r,\theta)\,e^{-j2\pi wr\cos(\theta - \varphi)}\,r\,dr\,d\theta$$

Now look at the Fourier transform at a rotated frequency angle, $F(w, \varphi + \theta_0)$. Substitute $\varphi + \theta_0$ into the formula:

$$F(w, \varphi + \theta_0) = \iint f(r,\theta)\,e^{-j2\pi wr\cos(\theta - (\varphi + \theta_0))}\,r\,dr\,d\theta$$

Simplify the cosine: $\theta - (\varphi + \theta_0) = \theta - \theta_0 - \varphi$. Therefore:

$$F(w, \varphi + \theta_0) = \iint f(r,\theta)\,e^{-j2\pi wr\cos((\theta - \theta_0) - \varphi)}\,r\,dr\,d\theta$$

Now make a change of variable: $\theta' = \theta - \theta_0$. Therefore $\theta = \theta' + \theta_0$ and $d\theta = d\theta'$. So:

$$F(w, \varphi + \theta_0) = \iint f(r, \theta' + \theta_0)\,e^{-j2\pi wr\cos(\theta' - \varphi)}\,r\,dr\,d\theta'$$

Now define the rotated image:

$$g(r,\theta') = f(r, \theta' + \theta_0)$$

Therefore:

$$F(w, \varphi + \theta_0) = \iint g(r,\theta')\,e^{-j2\pi wr\cos(\theta' - \varphi)}\,r\,dr\,d\theta'$$

But this integral is exactly the Fourier transform of $g$: $G(w,\varphi)$. Therefore:

$$G(w,\varphi) = F(w, \varphi + \theta_0)$$

So $g(r,\theta) = f(r,\theta + \theta_0)$ corresponds to $G(w,\varphi) = F(w,\varphi + \theta_0)$.

> **In words:** A rotation by $-\theta_0$ in the spatial domain produces the same rotation by $-\theta_0$ in the frequency domain.

Equivalently, $g(r,\theta) = f(r,\theta - \theta_0)$ gives $G(w,\varphi) = F(w,\varphi - \theta_0)$, which represents a counterclockwise rotation by $\theta_0$ in both domains.

---

## 5. What does this mean?

We defined the rotated image as $g(r,\theta) = f(r,\theta-\theta_0)$. This represents rotating the image counterclockwise by $\theta_0$. The Fourier transform becomes:

$$G(w,\varphi) = F(w,\varphi-\theta_0)$$

Therefore the Fourier transform is rotated by the SAME angle.

---

## 6. Why does the same angle appear?

The important expression in the Fourier transform is $\cos(\theta - \varphi)$. Notice that it depends only on the ANGULAR DIFFERENCE: $\theta - \varphi$.

If we rotate the image by $\theta_0$, $\theta$ becomes $\theta' + \theta_0$. To keep the same angular difference, the frequency angle must effectively change by the same amount. That is why $\theta \to \theta + \theta_0$ is accompanied by $\varphi \to \varphi + \theta_0$. Therefore:

$$f(r,\theta+\theta_0) \;\Leftrightarrow\; F(w,\varphi+\theta_0)$$

---

## 7. Matching the book's form

Some books write the property approximately as:

$$f(r, \theta + \theta_0) \;\Leftrightarrow\; F(w, \varphi + \theta_0)$$

The difference is simply the sign convention used to describe the rotation. The important relationship is:

> **Spatial rotation angle = frequency-domain rotation angle**

---

## Summary

Rotate the image, $f(r,\theta) \to f(r,\theta-\theta_0)$, and the Fourier transform rotates by the same angle:

$$F(w,\varphi) \to F(w,\varphi-\theta_0)$$

## Topics

[[Fourier transform]] · [[Integration]] · [[Polar coordinates (topic)]] · [[Rotation]]
