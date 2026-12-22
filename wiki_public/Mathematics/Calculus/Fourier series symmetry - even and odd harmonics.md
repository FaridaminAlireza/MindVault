---
type: concept
subject: Calculus
---
# Fourier series symmetry: even and odd harmonics

Index: [[Mathematics/Calculus/index|Calculus]]

*Fourier Series Symmetry: Even and Odd Harmonics*

![[fourier_half_period.png|660]]
*Figure: Half-period symmetry and harmonics (amplitudes computed by FFT). Top: a signal that repeats every T/2 has only even harmonics (2, 4, 6, …). Bottom: a half-wave antisymmetric signal, f(t + T/2) = −f(t), has only odd harmonics (1, 3, 5, …).*

## Key idea

### 1. Case 1: $f(t + T/2) = f(t)$ (Half-period repetition)

This condition means the function repeats every $T/2$ even though the Fourier series is written with period $T$.

**Start with the cosine Fourier coefficient:**

$$a_n = \frac{2}{T} \int_0^T f(t) \cos(n\omega t)\, dt$$

**Split the integral into two halves:**

$$a_n = \frac{2}{T}\left[ \int_0^{T/2} f(t)\cos(n\omega t)\,dt + \int_{T/2}^T f(t)\cos(n\omega t)\,dt \right]$$

**Transform the second integral** using the substitution:

$$u = t - T/2$$

Then

$$\int_{T/2}^T f(t)\cos(n\omega t)\,dt = \int_0^{T/2} f(u + T/2) \cos\big(n\omega(u + T/2)\big)\, du$$

**Using the symmetry:**

$$f(u + T/2) = f(u)$$

**Now simplify the cosine.** Since

$$\omega = 2\pi / T$$

$$\cos\big(n\omega(u + T/2)\big) = \cos(n\omega u + n\pi)$$

Using the identity

$$\cos(x + n\pi) = (-1)^n \cos(x)$$

So

$$\cos\big(n\omega(u + T/2)\big) = (-1)^n \cos(n\omega u)$$

Thus the second integral becomes

$$\int_0^{T/2} f(u)(-1)^n \cos(n\omega u)\, du$$

**Now combine both halves** of the original integral:

$$a_n = \frac{2}{T}\left[ \int_0^{T/2} f(t)\cos(n\omega t)\,dt + (-1)^n \int_0^{T/2} f(t)\cos(n\omega t)\,dt \right]$$

**Factor the integral:**

$$a_n = \frac{2}{T}\big(1 + (-1)^n\big) \int_0^{T/2} f(t)\cos(n\omega t)\,dt$$

#### Result

- **If $n$ is odd:** $(-1)^n = -1$, $1 + (-1) = 0$. Therefore $a_n = 0$.
- **If $n$ is even:** $(-1)^n = 1$, $1 + 1 = 2$. Therefore
  $$a_n = \frac{4}{T} \int_0^{T/2} f(t)\cos(n\omega t)\,dt$$

The same reasoning applies to the sine coefficients $b_n$.

> **Conclusion:** If $f(t + T/2) = f(t)$, then the Fourier series contains only **EVEN** harmonics: $n = 2, 4, 6, 8, \dots$

---

### 2. Mirror Case: $f(t + T/2) = -f(t)$

This symmetry means the function flips sign every half period.

**Start again from the cosine coefficient:**

$$a_n = \frac{2}{T} \int_0^T f(t)\cos(n\omega t)\,dt$$

**Split the integral into two halves:**

$$a_n = \frac{2}{T}\left[ \int_0^{T/2} f(t)\cos(n\omega t)\,dt + \int_{T/2}^T f(t)\cos(n\omega t)\,dt \right]$$

**Use the substitution again:**

$$u = t - T/2$$

Then

$$\int_{T/2}^T f(t)\cos(n\omega t)\,dt = \int_0^{T/2} f(u + T/2) \cos\big(n\omega(u + T/2)\big)\, du$$

**Apply the symmetry:**

$$f(u + T/2) = -f(u)$$

**And use again:**

$$\cos\big(n\omega(u + T/2)\big) = \cos(n\omega u + n\pi) = (-1)^n \cos(n\omega u)$$

Thus the second integral becomes

$$\int_0^{T/2} \big[ -f(u) \big] \big[ (-1)^n \cos(n\omega u) \big]\, du = \int_0^{T/2} (-1)^{n+1} f(u)\cos(n\omega u)\, du$$

**Now combine both halves:**

$$a_n = \frac{2}{T}\left[ \int_0^{T/2} f(t)\cos(n\omega t)\,dt + (-1)^{n+1} \int_0^{T/2} f(t)\cos(n\omega t)\,dt \right]$$

**Factor the integral:**

$$a_n = \frac{2}{T}\big(1 + (-1)^{n+1}\big) \int_0^{T/2} f(t)\cos(n\omega t)\,dt$$

#### Result

- **If $n$ is even:** $(-1)^{n+1} = -1$, $1 + (-1) = 0$. Therefore $a_n = 0$.
- **If $n$ is odd:** $(-1)^{n+1} = 1$, $1 + 1 = 2$. Therefore
  $$a_n = \frac{4}{T} \int_0^{T/2} f(t)\cos(n\omega t)\,dt$$

> **Conclusion:** If $f(t + T/2) = -f(t)$, then the Fourier series contains only **ODD** harmonics: $n = 1, 3, 5, 7, \dots$

---

### Summary

| Symmetry condition | Harmonics present |
|---|---|
| $f(t + T/2) = f(t)$ | Even harmonics only |
| $f(t + T/2) = -f(t)$ | Odd harmonics only |

## Related

- [[Theory 06 - Spectral analysis#6. Harmonics|Harmonics]]
