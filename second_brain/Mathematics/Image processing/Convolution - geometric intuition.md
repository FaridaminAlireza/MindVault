---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_convolution_geometrical_intuition.py
tags: [math/image-processing, level/2-core]
---
# Convolution: geometric intuition

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_convolution_geometrical_intuition.py`

![[convolution_slide.png|560]]
*Figure: Convolution as flip, slide and multiply: for each shift t the flipped kernel g(t − τ) is laid over f, and (f * g)(t) is the area under their product (green), giving one point of the output curve.*

> [!warning] Check *(added)*
> Section 9 labels are swapped: in $\sum_m f(m)h(x-m)$, $f(m)$ are the values being summed and $h(x-m)$ is the flipped, shifted kernel, so "$h(m)$ = image values" does not match the formula (likewise for the second form).

*Convolution: the "fixed filter sliding over the image" view*

We can mathematically think of convolution as:

> Keep a fixed filter/window, move it over different positions of the image, multiply corresponding values, and sum the products.

This is especially intuitive in image processing.

## 1. The usual image-processing interpretation

$f$ = image, $h$ = filter/kernel. We write:

$$g(x) = \sum_m f(m)\,h(x-m)$$

Geometrically:

```
        IMAGE f
┌───────────────────────────────┐
│                               │
│     image values              │
│                               │
└───────────────────────────────┘
            ↑
        FILTER h
```

The filter moves across the image.

---

## 2. But convolution is commutative

Convolution has the property:

$$f * h = h * f$$

Therefore $\sum f(m)\,h(x-m)$ is equivalent to $\sum h(m)\,f(x-m)$. So we can instead think $h$ = image, $f$ = filter, and write:

$$g(x) = \sum_m h(m)\,f(x-m)$$

Now your interpretation becomes:

- $f$ = fixed filter
- $h$ = image
- $x$ = position of the filter on the image
- $m$ = position within the filter/image values being multiplied

---

## 3. Simple 1-D example

Suppose the filter is $f = [1\ \ 1\ \ 1]$ and the image/signal is $h = [10\ \ 20\ \ 30\ \ 40\ \ 50\ \ 60]$.

Put the filter over the first three values:

```
[10  20  30] 40  50  60
```

Multiply corresponding values:

$$1(10) + 1(20) + 1(30) = 60$$

---

## 4. Slide the filter

Move the same filter one position to the right:

```
10 [20  30  40] 50  60
```

Now: $1(20) + 1(30) + 1(40) = 90$. Move it again:

```
10  20 [30  40  50] 60
```

Now: $1(30) + 1(40) + 1(50) = 120$. So the output is being constructed as: 60, 90, 120, …

## 5. What does x mean?

$x$ tells us WHERE the filter currently is. For example:

```
x = position 1

    [1  1  1]
     ↓  ↓  ↓
    10 20 30

x = position 2

       [1  1  1]
        ↓  ↓  ↓
    10 20 30 40

x = position 3

          [1  1  1]
           ↓  ↓  ↓
    10 20 30 40 50
```

Therefore: changing $x$ = moving/sliding the filter.

---

## 6. What does m mean?

For a particular $x$, $m$ identifies the individual values that are being multiplied. For example, at one particular $x$:

$$g(x) = \sum_m h(m)\,f(x-m)$$

The summation over $m$ means: "Take all the corresponding values, multiply them, and add the results."

## 7. 2-D image version

Now imagine a 3×3 blurring filter:

$$f = \begin{bmatrix} 1/9 & 1/9 & 1/9 \\ 1/9 & 1/9 & 1/9 \\ 1/9 & 1/9 & 1/9 \end{bmatrix}$$

and an image:

$$\begin{bmatrix} 10 & 10 & 10 & 10 & 10 \\ 10 & 10 & 10 & 10 & 10 \\ 10 & 10 & 100 & 100 & 10 \\ 10 & 10 & 100 & 100 & 10 \\ 10 & 10 & 10 & 10 & 10 \end{bmatrix}$$

Place the filter over one part of the image:

$$\begin{bmatrix} 10 & 10 & 10 \\ 10 & 100 & 100 \\ 10 & 100 & 100 \end{bmatrix}$$

Multiply corresponding values:

$$\begin{bmatrix} \tfrac19(10) & \tfrac19(10) & \tfrac19(10) \\ \tfrac19(10) & \tfrac19(100) & \tfrac19(100) \\ \tfrac19(10) & \tfrac19(100) & \tfrac19(100) \end{bmatrix}$$

Then add:

$$\text{output} = \frac{10 + 10 + 10 + 10 + 100 + 100 + 10 + 100 + 100}{9} = \frac{450}{9} = 50$$

That 50 becomes one pixel in the output image.

---

## 8. Then move to the next position

1. Move the 3×3 filter one pixel to the right.
2. Take the new 3×3 region of the image.
3. Multiply corresponding values.
4. Add them. That gives the next output pixel.
5. Then move again.

So:

```
position x1 -> calculate output pixel 1
position x2 -> calculate output pixel 2
position x3 -> calculate output pixel 3
...
```

---

## 9. Convolution is commutative

Because convolution is commutative, $f * h = h * f$, we can write

$$g(x) = \sum f(m)\,h(x-m) \quad\text{as}\quad g(x) = \sum h(m)\,f(x-m)$$

To visualize:

- $g(x) = \sum f(m)\,h(x-m)$: $h(m)$ = image values, $f(x-m)$ = filter positioned at $x$
- or $g(x) = \sum h(m)\,f(x-m)$: $h(m)$ = filter values, $f(x-m)$ = image positioned at $x$

```
[  FILTER  ]
     ↓
───────────────────────
      IMAGE
───────────────────────

    [  FILTER  ]
         ↓
───────────────────────
        IMAGE
───────────────────────
```

---

## 10. Important: the flipping issue

For convolution, mathematically there is a flip. For $f(x-m)$ the filter is effectively reversed before the sliding. However, for a symmetric blurring filter:

$$\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$$

flipping it produces exactly the same filter. Therefore you don't notice the flip.

This is why the usual image-processing picture, "Take a square filter and slide it over the image", works perfectly intuitively for a blurring filter.

---

## 11. Summary

There are two equivalent ways of thinking about the convolution: $f * h = h * f$.

> **Sliding past f means:** At each position $x$, put the filter over the corresponding part of the image, multiply matching values, and add them. Then move the filter to the next $x$.

That is the geometric meaning of "sliding past f."

## Topics

[[Convolution]]
