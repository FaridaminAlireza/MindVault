---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_fourier_series_ex_period_4.py
tags: [math/calculus, level/2-core]
---
# Fourier series example with period 4

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_fourier_series_ex_period_4.py`

![[fourier_period4.png|560]]
*Figure: Partial sums 1/2 + Σ 2/(nπ)·sin(nπt/2) over odd n for the period-4 step function; the overshoot near the jumps (Gibbs phenomenon) stays about 9 % however many terms are added.*


*Example: Fourier Series with Period T = 4*

Function definition over one period:

$$f(t) = \begin{cases} 0 & -2 < t < 0 \\ 1 & 0 < t < 2 \end{cases}$$

The function repeats every 4 units ($T = 4$).

---

## 1. General Fourier Series Formula

For a function with period $T$:

$$f(t) = \frac{a_0}{2} + \sum \left[a_n\cos(n\omega_0 t) + b_n\sin(n\omega_0 t)\right]$$

where the fundamental angular frequency is:

$$\omega_0 = \frac{2\pi}{T}$$

---

## 2. Substitute T = 4

$$\omega_0 = \frac{2\pi}{4} = \frac{\pi}{2}$$

So the Fourier series terms will use $\cos(n\pi t/2)$ and $\sin(n\pi t/2)$. This is how the period $T = 4$ enters the series.

---

## 3. Compute a₀

**Formula:**

$$a_0 = \frac{2}{T}\int_{-T/2}^{T/2} f(t)\,dt$$

Since $T = 4$:

$$a_0 = \frac{2}{4}\int_{-2}^{2} f(t)\,dt = \frac12\int_{-2}^{2} f(t)\,dt$$

Split the integral:

$$a_0 = \frac12\left[\int_{-2}^{0} 0\,dt + \int_0^2 1\,dt\right]$$

First integral = 0, second integral = 2. So:

$$a_0 = \frac12(2) = 1$$

**Constant term:** $a_0/2 = 1/2$

---

## 4. Compute aₙ

**Formula:**

$$a_n = \frac{2}{T}\int_{-T/2}^{T/2} f(t)\cos(n\omega_0 t)\,dt$$

Substitute $T = 4$:

$$a_n = \frac12\int_{-2}^{2} f(t)\cos(n\pi t/2)\,dt$$

Split integral:

$$a_n = \frac12\left[\int_{-2}^{0} 0\,dt + \int_0^2 \cos(n\pi t/2)\,dt\right]$$

So:

$$a_n = \frac12\int_0^2 \cos(n\pi t/2)\,dt$$

Integrate: $\int \cos(at)\,dt = \sin(at)/a$, here $a = n\pi/2$. Evaluate from 0 to 2: $\sin(n\pi) = 0$, $\sin(0) = 0$. Therefore:

$$a_n = 0$$

---

## 5. Compute bₙ

**Formula:**

$$b_n = \frac{2}{T}\int_{-T/2}^{T/2} f(t)\sin(n\omega_0 t)\,dt$$

Substitute $T = 4$:

$$b_n = \frac12\int_{-2}^{2} f(t)\sin(n\pi t/2)\,dt$$

Split integral:

$$b_n = \frac12\left[\int_{-2}^{0} 0\,dt + \int_0^2 \sin(n\pi t/2)\,dt\right]$$

So:

$$b_n = \frac12\int_0^2 \sin(n\pi t/2)\,dt$$

Integrate: $\int \sin(at)\,dt = -\cos(at)/a$. Evaluate from 0 to 2: $\cos(n\pi) = (-1)^n$, $\cos(0) = 1$. So:

$$b_n = \frac12\left[-\frac{(-1)^n - 1}{n\pi/2}\right]$$

Simplify:

$$b_n = \frac{1 - (-1)^n}{n\pi}$$

---

## 6. Final Fourier Series

$$f(t) = \frac12 + \sum \frac{1 - (-1)^n}{n\pi}\sin(n\pi t/2)$$

---

## 7. Simplified Pattern

- If $n$ is even: $b_n = 0$
- If $n$ is odd: $b_n = 2/(n\pi)$

So the Fourier series becomes:

$$f(t) = \frac12 + \frac{2}{\pi}\left[\sin(\pi t/2) + \frac13\sin(3\pi t/2) + \frac15\sin(5\pi t/2) + \dots\right]$$

---

## 8. Where T = 4 Appears

The period $T = 4$ affects three things:

| | |
|---|---|
| 1) Fundamental frequency | $\omega_0 = 2\pi/T = \pi/2$ |
| 2) Coefficient factor | $2/T = 1/2$ |
| 3) Integration limits | $[-T/2, T/2] = [-2, 2]$ |

These changes adapt the general Fourier series to a period of 4.

## Topics

[[Fourier series]] · [[Integration]]

## See also (other sources)

- [[Harmonics]]
