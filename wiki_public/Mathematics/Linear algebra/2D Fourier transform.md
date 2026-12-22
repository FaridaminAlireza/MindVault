---
type: concept
level: 3-advanced
subject: Linear algebra
source: mathematical_concepts/linalg_fourier_transfom_2D.py
tags: [math/linear-algebra, level/3-advanced]
---
# 2D Fourier transform

Map: [[Linear algebra (map)]] · Source: `mathematical_concepts/linalg_fourier_transfom_2D.py`

> [!abstract] Overview *(added)*
> The **2D discrete Fourier transform** writes an image as a sum of 2D waves (sinusoidal patterns with a horizontal and a vertical frequency). Because the 2D DFT is **separable**, it can be computed as 1D DFTs over every row and then every column. This note gives the formulas, the separability argument, frequency resolution and the power spectrum. Applications: [[Spatial vs frequency-domain filtering]]; properties: [[Fourier transform - separability]].

## 1. 1D Discrete Fourier Transform (DFT)

**Forward DFT:**

$$F(u) = \sum_{x=0}^{M-1} f(x)\, e^{-j 2\pi u x / M}$$

where:

- $f(x)$ is the original signal
- $F(u)$ is the frequency representation
- $M$ is the number of samples
- $u$ is the frequency index

**Inverse DFT:**

$$f(x) = \frac{1}{M} \sum_{u=0}^{M-1} F(u)\, e^{+j 2\pi u x / M}$$

**Interpretation:** $f(x)$ → position/spatial domain; $F(u)$ → frequency domain. The DFT changes the representation but does not lose information.

---

## 2. 2D Discrete Fourier Transform

**Forward DFT:**

$$F(u,v) = \sum_{x=0}^{M-1} \sum_{y=0}^{N-1} f(x,y)\, e^{-j 2\pi (u x/M + v y/N)}$$

**Inverse DFT:**

$$f(x,y) = \frac{1}{MN} \sum_{u=0}^{M-1} \sum_{v=0}^{N-1} F(u,v)\, e^{+j 2\pi (u x/M + v y/N)}$$

**Interpretation:**

- $f(x,y)$ → image
- $F(u,v)$ → 2D frequency content
- $u$ → horizontal frequency
- $v$ → vertical frequency

---

## 3. Separability of the 2D DFT

The exponential can be written as:

$$e^{-j 2\pi (u x/M + v y/N)} = e^{-j 2\pi u x/M} \cdot e^{-j 2\pi v y/N}$$

## 4. Rows, then columns

If we (1) apply DFT to rows, (2) apply DFT to columns, this produces exactly the same result as a full 2D DFT.

**1. Apply DFT to rows.** After transforming only rows:

$$R(u,y) = \sum_x f(x,y)\, e^{-j 2\pi u x / M}$$

$R(u,y)$ tells us: *"How much horizontal frequency $u$ exists in row $y$?"* The vertical coordinate $y$ is still untouched.

**2. Apply DFT to columns.** Now transform vertically:

$$F(u,v) = \sum_y R(u,y)\, e^{-j 2\pi v y / N}$$

For each horizontal frequency $u$, measure how that frequency changes vertically. This is how combined horizontal/vertical frequencies are captured.

---

## 5. Frequency Resolution

Suppose:

- $M$ = number of samples
- $\Delta x$ = spacing between samples
- Total sampled length: $L = M \Delta x$

**Smallest nonzero frequency:** $1/L$

The first non-constant Fourier basis contains ($u=1$) exactly one cycle across the entire observed length $L$. Frequency is cycles per unit length, so that basis has frequency $1/L$. The DFT then samples frequencies at integer multiples of this fundamental frequency.

Therefore:

$$\Delta f = \frac{1}{M \Delta x}$$

which is the spacing between neighboring DFT frequency bins.

Physical frequency corresponding to DFT index $u$:

$$f_u = \frac{u}{M \Delta x}$$

---

## 6. Complex Representation

A Fourier coefficient is complex:

$$F(u,v) = a + jb \qquad \text{or} \qquad F(u,v) = |F(u,v)|\, e^{j\phi(u,v)}$$

where $|F(u,v)|$ = magnitude, $\phi(u,v)$ = phase.

**Spectrum:** $S(u,v) = |F(u,v)|$ — how strong each frequency is.

- Large magnitude → frequency strongly present
- Small magnitude → frequency weakly present

**Phase:** $\phi(u,v) = \arctan\big(\operatorname{Imaginary}(F) / \operatorname{Real}(F)\big)$ — where the frequency pattern is positioned.

> **Magnitude:** "What pattern exists?"
> **Phase:** "Where is that pattern located?"

---

## 7. Power Spectrum

**Power:** $P(u,v) = |F(u,v)|^2$ — energy associated with each frequency.

---

## 8. Complex Conjugate Rules

If $z = a + jb$ then $z^* = a - jb$.

**Important rules:**

| Rule | |
|---|---|
| $(a+b)^* = a^* + b^*$ | $(a-b)^* = a^* - b^*$ |
| $(ab)^* = a^* b^*$ | $(a/b)^* = a^* / b^*$ |
| $(z^*)^* = z$ | $(e^{j\theta})^* = e^{-j\theta}$ |

If $a$ is real: $a^* = a$

---

## 9. Conjugate Symmetry

If $f(x,y)$ is real:

$$F(u,v) = F^*(-u,-v)$$

Equivalent finite DFT form:

$$F(u,v) = F^*(M-u,\ N-v) \quad \text{(indices interpreted modulo } M \text{ and } N)$$

**Consequences:**

- Magnitude: $|F(u,v)| = |F(-u,-v)|$
- Phase: $\text{phase}(-u,-v) = -\text{phase}(u,v)$

---

## 10. Spectrum Centering

Multiply image by $(-1)^{x+y}$. Equivalent form:

$$(-1)^{x+y} = e^{j\pi x}\, e^{j\pi y}$$

Define:

$$g(x,y) = f(x,y)\, (-1)^{x+y}$$

Its DFT becomes:

$$G(u,v) = F(u - M/2,\ v - N/2) \quad \text{(modulo } M, N)$$

**Meaning:** The entire spectrum shifts by half its width and height.

**Why This Centers the Spectrum.** Originally, DC component = $F(0,0)$. After multiplication, DC moves to $(M/2, N/2)$. Therefore:

- low frequencies move to the center
- high frequencies move toward the edges

This is why Fourier spectra are usually displayed after centering.

**But, Why DC Is Normally in the Corner.** The DFT stores frequencies using indices $0,1,2,\dots,M-1$ and $0,1,2,\dots,N-1$. The DC component is $F(0,0)$, which is the first element of the array. Therefore when displayed as an image, DC appears in the upper-left corner.

This is an indexing convention, not a physical property.

## Topics

[[Fourier transform]]
