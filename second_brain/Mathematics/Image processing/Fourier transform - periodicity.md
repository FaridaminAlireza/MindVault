---
type: concept
level: 2-core
subject: Image processing
source: mathematical_concepts/img_fourier_transform_periodicity_property.py
tags: [math/image-processing, level/2-core]
---
# Fourier transform: periodicity

Map: [[Image processing (map)]] · Source: `mathematical_concepts/img_fourier_transform_periodicity_property.py`


*2-D DFT: periodicity and conjugate symmetry*

## 1. The 2-D DFT

For an $M\times N$ image $f(x,y)$, the 2-D DFT is:

$$F(u,v) = \sum_x\sum_y f(x,y)\,e^{-j2\pi(ux/M + vy/N)}$$

where $x = 0,\dots,M-1$, $y = 0,\dots,N-1$ and $u = 0,\dots,M-1$, $v = 0,\dots,N-1$.

The inverse transform is:

$$f(x,y) = \frac{1}{MN}\sum_u\sum_v F(u,v)\,e^{j2\pi(ux/M + vy/N)}$$

---

## 2. Periodicity of the 2-D DFT

We wish to prove:

$$F(u+M,v) = F(u,v) \quad\text{and}\quad F(u,v+N) = F(u,v)$$

**Proof for the u direction.** Start with:

$$F(u+M,v) = \sum\sum f(x,y)\,e^{-j2\pi((u+M)x/M + vy/N)}$$

Expand:

$$= \sum\sum f(x,y)\,e^{-j2\pi(ux/M + vy/N)}\,e^{-j2\pi Mx/M}$$

Since $Mx/M = x$ we obtain:

$$= \sum\sum f(x,y)\,e^{-j2\pi(ux/M + vy/N)}\,e^{-j2\pi x}$$

Because $x$ is an integer: $e^{-j2\pi x} = 1$. Thus:

$$F(u+M,v) = \sum\sum f(x,y)\,e^{-j2\pi(ux/M + vy/N)} = F(u,v)$$

Therefore: $F(u+M,v) = F(u,v)$ ■

**Proof for the v direction** is done similarly.

### Result

The frequency domain repeats every $M$ samples horizontally and $N$ samples vertically. Thus:

$$F(u+kM,v+lN) = F(u,v) \quad\text{for any integers } k \text{ and } l.$$

---

## 3. Periodicity of the image

The inverse DFT implies:

$$f(x+M,y) = f(x,y) \quad\text{and}\quad f(x,y+N) = f(x,y)$$

Proof is identical. Substituting $x+M$ or $y+N$ into the inverse DFT produces factors $e^{j2\pi u}$ or $e^{j2\pi v}$, which are equal to 1.

Therefore the DFT assumes the image repeats infinitely:

```
... image image image ...
```

in both directions.

---

## 4. Conjugate symmetry

> **Complex conjugate of a number.** Complex conjugation changes the sign of the imaginary part of a complex number while keeping the real part unchanged. Example: $z = 3 + 4j \to z^* = 3 - 4j$. Geometrically, $z^*$ is the mirror image of $z$ across the real axis in the complex plane.

> **Complex conjugate of a function.** For a complex-valued function, the conjugate is obtained by taking the complex conjugate of the function value at every point. Example: $f(x) = 3 + 4j + (2 - j)x$. Then: $f^*(x) = 3 - 4j + (2 + j)x$.
>
> In general, if $f(x) = a(x) + jb(x)$ where $a(x)$ and $b(x)$ are real functions, then $f^*(x) = a(x) - jb(x)$.
>
> For the Fourier transform, if $F(u,v) = A(u,v) + jB(u,v)$ then $F^*(u,v) = A(u,v) - jB(u,v)$, which is exactly the quantity that appears in the conjugate symmetry property: $F(M-u,N-v) = F^*(u,v)$ for real-valued images.

Assume $f(x,y)$ is real-valued. Then $f^*(x,y) = f(x,y)$. We will prove:

$$F(M-u,N-v) = F^*(u,v)$$

This is the 2-D conjugate symmetry property.

### Step 1: Write F(M−u, N−v)

Substitute $(M-u,N-v)$ into the DFT:

$$F(M-u,N-v) = \sum\sum f(x,y)\,e^{-j2\pi((M-u)x/M + (N-v)y/N)}$$

Expand:

$$= \sum\sum f(x,y)\,e^{-j2\pi Mx/M}\,e^{j2\pi ux/M}\,e^{-j2\pi Ny/N}\,e^{j2\pi vy/N}$$

Since $e^{-j2\pi x} = 1$ and $e^{-j2\pi y} = 1$ we obtain:

$$F(M-u,N-v) = \sum\sum f(x,y)\,e^{j2\pi(ux/M + vy/N)}$$

### Step 2: Compute F*(u, v)

Start with:

$$F(u,v) = \sum\sum f(x,y)\,e^{-j2\pi(ux/M + vy/N)}$$

Take the complex conjugate:

$$F^*(u,v) = \sum\sum f^*(x,y)\left[e^{-j2\pi(ux/M + vy/N)}\right]^*$$

Because the image is real, $f^*(x,y) = f(x,y)$, and $[e^{-j\theta}]^* = e^{j\theta}$. Thus:

$$F^*(u,v) = \sum\sum f(x,y)\,e^{j2\pi(ux/M + vy/N)}$$

This is exactly the same expression obtained for $F(M-u,N-v)$. Therefore:

$$F(M-u,N-v) = F^*(u,v)$$

which proves conjugate symmetry. ■

---

## 5. Magnitude symmetry

Since conjugate numbers have identical magnitude:

$$|F(M-u,N-v)| = |F(u,v)|$$

Thus the magnitude spectrum is symmetric about the origin.

---

## 6. Phase symmetry

Let $F(u,v) = A\,e^{j\varphi}$. Then $F(M-u,N-v) = A\,e^{-j\varphi}$. Therefore:

- **Magnitude:** same
- **Phase:** opposite sign

Hence: $\varphi(M-u,N-v) = -\varphi(u,v)$

---

## 7. Centered spectrum view

In image processing we often shift the origin to the center using $(-1)^{x+y}$ or `fftshift`. Then the origin moves from $(0,0)$ to $(M/2,N/2)$.

The conjugate symmetry becomes visually: mirror symmetry about the center point. Every bright point at one side of the spectrum has a matching point on the opposite side.

## Topics

[[Fourier transform]]
