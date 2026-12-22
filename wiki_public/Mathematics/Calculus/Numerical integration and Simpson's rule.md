---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_integeration_simpson.py
part_of: "[[Simpson's rule]]"
tags: [math/calculus, level/2-core]
---
# Numerical integration and Simpson's rule

Part 1 of [[Simpson's rule]] · Map: [[Calculus (map)]]

![[simpson_rule.png|560]]
*Figure: Simpson's rule fits a parabola through each three consecutive samples and integrates the parabolas, which follows curved functions far better than straight lines.*


## 1. What is numerical integration

Numerical integration is used to approximate the definite integral

$$\int_a^b f(x)\,dx$$

when:

- the function is complicated
- the function is only known at discrete points
- an exact analytical integral is difficult or impossible

The idea is to approximate the area under the curve using simple geometric shapes.

---

## 2. Trapezoidal

The trapezoidal rule approximates the curve by straight-line segments.

For a single interval $[a, b]$:

$$T = \frac{b - a}{2}\left[f(a) + f(b)\right]$$

For multiple equal subintervals, let $h = (b - a)/n$. **Composite trapezoidal rule:**

$$T_n = \frac{h}{2}\left[f(x_0) + 2f(x_1) + 2f(x_2) + \dots + 2f(x_{n-1}) + f(x_n)\right]$$

**Error behavior:** Trapezoidal rule error is proportional to $h^2$

---

## 3. Limitation of trapezoidal rule

The trapezoidal rule uses straight lines. Straight lines do not capture curvature well. This limits accuracy, especially when the function bends.

---

## 4. Idea of Simpson's rule

Simpson's rule improves accuracy by:

- using parabolas instead of straight lines
- fitting a quadratic polynomial through three points

A quadratic needs exactly three points.

---

## 5. Grid and step size in Simpson's rule

Points are equally spaced: $x_0$, $x_1 = x_0 + h$, $x_2 = x_0 + 2h$

- $h$ is the smallest spacing between points
- Simpson's rule does NOT increase step size
- It groups two adjacent $h$-intervals together

So the integration region is $[x_0, x_2]$ = two intervals of size $h$.

---

## 6. Why Simpson's rule uses f₀, f₁, f₂

Simpson's rule fits a quadratic polynomial through $(x_0, f_0)$, $(x_1, f_1)$, $(x_2, f_2)$.

This parabola approximates the function over two intervals at once. That is why integration is performed from $x_0$ to $x_2$.

---

## 7. Derivation of the integral

1. **Step 1:** Approximate $f(x)$ by a quadratic polynomial $p(x)$ that passes through the three points.
2. **Step 2:** Use Lagrange interpolation to construct the quadratic polynomial.
3. **Step 3:** Integrate the quadratic exactly from $x_0$ to $x_2$.

After simplification, the integral becomes:

$$\int_{x_0}^{x_2} f(x)\,dx \approx \frac{h}{3}\left[f_0 + 4f_1 + f_2\right]$$

> This formula is exact for all quadratic functions.

---

## 8. Does using two intervals reduce precision?

**No. It increases precision.**

Reason:

- Trapezoidal rule uses linear approximation
- Simpson's rule uses quadratic approximation

**Error comparison:**

| Rule | Error proportional to |
|---|---|
| Trapezoidal | $h^2$ |
| Simpson | $h^4$ |

Simpson's rule converges much faster.

---

## 10. Composite Simpson's rule

For a larger interval $[a, b]$:

- The interval is divided into an even number of subintervals
- Each Simpson panel uses two subintervals

---

## 11. Why number of intervals must be even

Each Simpson segment uses two intervals. Therefore, the total number of intervals must be divisible by 2.

---

## Example

Integrate $f(x) = x^2$ from 0 to 1.

**Exact integral:**

$$I = \int_0^1 x^2\,dx = 1/3 \approx 0.333333$$

**Step size $h = 1$ (one strip):**

$$T_1 = \frac12\left[f(0) + f(1)\right] = \frac12(0 + 1) = 0.5$$

Error $= T_1 - I = 0.5 - 0.333333 = 0.166667$

**Step size $h = 0.5$ (two strips):** $x_0 = 0$, $x_1 = 0.5$, $x_2 = 1$

$$T_2 = \frac{0.5}{2}\left[f_0 + 2f_1 + f_2\right] = 0.25\left[0 + 2\cdot0.25 + 1\right] = 0.25 \cdot 1.5 = 0.375$$

Error $= T_2 - I = 0.375 - 0.333333 = 0.041667$

**Compare:**

| h | error |
|---|---|
| 1 | ≈ 0.1667 |
| 0.5 | ≈ 0.0417 ≈ 1/4 of previous error |

> This confirms error ∝ $h^2$.

[[Deriving Simpson's rule]] →

## Topics

[[Integration]] · [[Numerical integration]]
