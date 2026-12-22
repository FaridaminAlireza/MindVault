---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transform_inverse_by_forward_transform.py
tags: [math/image-processing, level/2-core]
---
# Inverse Fourier transform via the forward transform

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transform_inverse_by_forward_transform.py`


*Computing the inverse Fourier transform using a forward transform algorithm — Gonzalez & Woods, Digital Image Processing, Chapter 4, Section 4.6.2*

## 1. The problem

We already know the 2-D forward DFT:

$$F(u,v) = \sum_{x,y} f(x,y)\,e^{-j2\pi(ux/M + vy/N)}$$

The inverse DFT is:

$$f(x,y) = \frac{1}{MN}\sum_{u,v} F(u,v)\,e^{+j2\pi(ux/M + vy/N)}$$

**The problem is:** The forward transform uses $e^{-j\dots}$ while the inverse transform uses $e^{+j\dots}$. So, if we already have an algorithm that computes the FORWARD transform, how can we use it to compute the INVERSE transform?

The book shows that we can do exactly this by using the complex conjugate.

---

## 2. Start with the inverse transform

Start with:

$$f(x,y) = \frac{1}{MN}\sum_{u,v} F(u,v)\,e^{+j2\pi(ux/M + vy/N)}$$

Multiply both sides by $MN$:

$$MN\,f(x,y) = \sum_{u,v} F(u,v)\,e^{+j2\pi(ux/M + vy/N)}$$

This is the starting point of the book's derivation.

---

## 3. Take the complex conjugate

Now take the complex conjugate of both sides:

$$[MN\,f(x,y)]^* = \left[\sum_{u,v} F(u,v)\,e^{+j2\pi(ux/M + vy/N)}\right]^*$$

Since $M$ and $N$ are real numbers:

$$MN\,f^*(x,y) = \sum_{u,v} F^*(u,v)\left[e^{+j2\pi(ux/M + vy/N)}\right]^*$$

Now use the important property:

$$\left[e^{+j\theta}\right]^* = e^{-j\theta}$$

Therefore:

$$MN\,f^*(x,y) = \sum_{u,v} F^*(u,v)\,e^{-j2\pi(ux/M + vy/N)}$$

> **This is the key step.**

---

## 4. Look at the result

We now have:

$$MN\,f^*(x,y) = \sum_{u,v} F^*(u,v)\,e^{-j2\pi(ux/M + vy/N)}$$

Now compare this with the FORWARD DFT:

$$G(x,y) = \sum_{u,v} g(u,v)\,e^{-j2\pi(ux/M + vy/N)}$$

They have EXACTLY the same form. Therefore, if we give $F^*(u,v)$ to our FORWARD DFT algorithm, the algorithm produces $MN\,f^*(x,y)$. In other words:

$$\text{Forward DFT of } F^*(u,v) = MN\,f^*(x,y)$$

This is exactly the observation made by the book.

---

## 5. So what do we do in practice?

Suppose we have $F(u,v)$ and want $f(x,y)$. The book's procedure is:

1. **Step 1.** Take the complex conjugate of the frequency-domain image: $F^*(u,v)$
2. **Step 2.** Put $F^*(u,v)$ into the SAME algorithm that calculates the forward DFT. The result is: $MN\,f^*(x,y)$
3. **Step 3.** Take the complex conjugate of the result: $[MN\,f^*(x,y)]^*$. Since $MN$ is real: $= MN\,f(x,y)$
4. **Step 4.** Divide by $MN$:

$$f(x,y) = \frac{1}{MN}\left[\text{DFT}\{F^*(u,v)\}\right]^*$$

This is the inverse Fourier transform, calculated using a forward-transform algorithm.

---

## 6. The book's idea in one line

The whole trick can be summarized mathematically as:

$$\boxed{\text{IDFT}\{F(u,v)\} = \frac{1}{MN}\left[\text{DFT}\{F^*(u,v)\}\right]^*}$$

This is the central result of Section 4.6.2.

---

## 7. Why does the conjugate help?

The entire trick works because of:

$$\left[e^{+j\theta}\right]^* = e^{-j\theta}$$

Remember: INVERSE DFT uses $e^{+j\theta}$, but the forward DFT algorithm expects $e^{-j\theta}$. So we take the complex conjugate:

$$e^{+j\theta} \;\xrightarrow{\text{conjugate}}\; e^{-j\theta}$$

Now the expression has exactly the form required by the forward DFT algorithm.

---

## 8. Think of it as a transformation of the formula

- **Before taking the conjugate:** $F(u,v)\,e^{+j\theta}$. This is the inverse-transform form.
- **After taking the conjugate:** $F^*(u,v)\,e^{-j\theta}$. This is the forward-transform form.

Therefore:

```
inverse-form
    |
    | take conjugate
    v
forward-form
```

That is the mathematical trick used by the book.

---

## 9. Important: why does the book get f*(x,y)?

This point can initially be confusing. After taking the conjugate of the inverse equation, we obtain $MN\,f^*(x,y)$, NOT $MN\,f(x,y)$. That is why the forward transform gives us the COMPLEX CONJUGATE of the desired image. Specifically:

$$\text{Forward DFT of } F^*(u,v) = MN\,f^*(x,y)$$

So we must take another conjugate:

$$[MN\,f^*(x,y)]^* = MN\,f(x,y)$$

Then divide by $MN$: $f(x,y)$.

This is why there are TWO conjugations in the procedure:

- **First conjugation:** $F(u,v) \to F^*(u,v)$
- **Second conjugation:** output $\to f(x,y)$

---

## 10. Visual summary

```
F(u,v)
    |
    | complex conjugate
    v
F*(u,v)
    |
    | FORWARD DFT
    v
MN f*(x,y)
    |
    | complex conjugate
    v
MN f(x,y)
    |
    | divide by MN
    v
f(x,y)
```

So the forward-transform algorithm has effectively been used as an inverse-transform algorithm.

---

## 11. Why this matters for FFT

This section is part of the book's "Implementation" discussion. The practical importance is that we may already have an efficient algorithm for computing the forward Fourier transform. Later, the book discusses the FAST FOURIER TRANSFORM (FFT).

Instead of creating a completely separate algorithm for the inverse transform, we can use the same forward-transform machinery. Conceptually:

```
Forward FFT:                 Inverse FFT using the same idea:

    input                        input F
      |                            |
      v                            v
     FFT                       conjugate
      |                            |
      v                            v
    output                    forward FFT
                                   |
                                   v
                               conjugate
                                   |
                                   v
                              divide by MN
                                   |
                                   v
                                inverse
```

For an $M \times N$ image:

```
IFFT2(F) = conjugate( FFT2( conjugate(F) ) ) / (MN)
```

---

## 12. Connection with the previous section on separability

This is particularly useful for a 2-D image. Earlier, the book explains that the 2-D DFT is SEPARABLE. That means:

$$\text{2-D DFT} = \text{1-D DFTs along rows} + \text{1-D DFTs along columns}$$

Therefore, a practical implementation can use 1-D forward-transform algorithms. The current section says: We can also use the SAME forward algorithm to obtain the inverse. So the implementation strategy becomes:

```
2-D inverse transform
        |
        v
conjugate the frequency image
        |
        v
2-D forward transform
        |
        v
conjugate the result
        |
        v
divide by MN
```

---

## 13. The most important part to understand

> The book's trick is: Modify the input using complex conjugation so that the inverse-transform expression becomes mathematically identical to a forward-transform expression.

## Topics

[[Fourier transform]]
