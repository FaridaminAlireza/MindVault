---
type: concept
subject: Calculus
---
# Integration rules and proofs

Index: [[Mathematics/Calculus/index|Calculus index]]

## Proof / derivation

### General integration rules and proofs

> [!abstract] ⁂
> The basic rules for indefinite integrals — constant, power, $1/x$, sum, difference, constant multiple and separable products — each with a short proof. Every proof uses the same idea: an integration rule is correct if differentiating its result gives back the original function. Related: [[Integration rules]], [[Integration rules and proofs]].

#### 1. Constant Rule

$$\int c\,dx = cx + C$$

**Proof:**

- The derivative of $cx$ is $c$, because $\frac{d}{dx}(cx) = c$.
- Integration is the reverse of differentiation.
- Therefore $\int c\,dx = cx + C$, where $C$ is the constant of integration.

**Example:** $\int 7\,dx = 7x + C$

---

#### 2. Power Rule

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C, \quad \text{for } n \ne -1$$

**Proof:**

- Let $F(x) = \dfrac{x^{n+1}}{n+1}$.
- Then $F'(x) = \dfrac{n+1}{n+1}x^n = x^n$.
- Integration is the reverse of differentiation, so $\int x^n\,dx = F(x) + C$.

**Example:** $\int x^3\,dx = x^4/4 + C$

---

#### 3. Integral of 1/x

$$\int \frac1x\,dx = \ln|x| + C$$

**Proof:**

- $\frac{d}{dx}[\ln|x|] = 1/x$ for $x \ne 0$.
- By definition of antiderivative, $\int 1/x\,dx = \ln|x| + C$.

**Example:** $\int 1/x\,dx = \ln|x| + C$

---

#### 4. Sum Rule

$$\int [f(x) + g(x)]\,dx = \int f(x)\,dx + \int g(x)\,dx$$

**Proof:**

- Differentiation is linear: $\frac{d}{dx}[F(x) + G(x)] = F'(x) + G'(x)$.
- Integration is the reverse of differentiation, so linearity holds.

**Example:** $\int (x^2 + 3x)\,dx = \int x^2\,dx + \int 3x\,dx = x^3/3 + 3x^2/2 + C$

---

#### 5. Difference Rule

$$\int [f(x) - g(x)]\,dx = \int f(x)\,dx - \int g(x)\,dx$$

**Proof:**

- Follows from linearity of integration: subtraction is addition of the negative function.

**Example:** $\int (5x^4 - x)\,dx = \int 5x^4\,dx - \int x\,dx = x^5 - x^2/2 + C$

---

#### 6. Constant Multiple Rule

$$\int k\,f(x)\,dx = k\int f(x)\,dx$$

**Proof:**

- $\frac{d}{dx}[k\,F(x)] = k\,F'(x)$.
- So if $F'(x) = f(x)$, then $\frac{d}{dx}[k\,F(x)] = k\,f(x)$.
- Therefore $\int k\,f(x)\,dx = k\int f(x)\,dx$.

**Example:** $\int 4x^3\,dx = 4\int x^3\,dx = x^4 + C$

---

#### 7. Product of Separate Integrals (Separable Integration Rule)

$$\left(\int f(x)\,dx\right)\left(\int g(y)\,dy\right) = \iint f(x)\,g(y)\,dx\,dy$$

**Proof:**

- By Fubini's theorem: if $f(x)$ and $g(y)$ are integrable over their domains,
  $$\iint f(x)\,g(y)\,dx\,dy = \left(\int f(x)\,dx\right)\left(\int g(y)\,dy\right).$$
- This works because $x$ and $y$ are independent variables.

**Example:**

$$\int_{-\infty}^{\infty} e^{-Bx^2}\,dx \cdot \int_{-\infty}^{\infty} e^{-By^2}\,dy = \iint_{-\infty}^{\infty} e^{-B(x^2 + y^2)}\,dx\,dy = \pi/B$$

---

#### 8. Integration by Substitution (Reverse Chain Rule)

$$\int f(g(x))\,g'(x)\,dx = \int f(u)\,du, \quad \text{where } u = g(x)$$

**Proof:**

- Let $u = g(x) \Rightarrow du = g'(x)\,dx$
- Then $dx = du / g'(x)$
- Substitute into the integral: $\int f(g(x))\,g'(x)\,dx = \int f(u)\,du$

**Example:** $\int 2x(x^2 + 1)^5\,dx$. Let $u = x^2 + 1 \Rightarrow du = 2x\,dx$.

$$\int 2x(x^2 + 1)^5\,dx = \int u^5\,du = u^6/6 + C = (x^2 + 1)^6/6 + C$$

---

#### 9. Integration of Exponential Functions

$$\int e^x\,dx = e^x + C, \qquad \int a^x\,dx = \frac{a^x}{\ln a} + C, \quad a > 0$$

**Proof:**

- $\frac{d}{dx}e^x = e^x$
- $\frac{d}{dx}a^x = a^x\ln(a)$
- Reverse gives the formulas above.

**Example:** $\int 2^x\,dx = 2^x/\ln(2) + C$

---

#### 10. Integration of Trigonometric Functions

| | |
|---|---|
| $\int \sin x\,dx$ | $-\cos x + C$ |
| $\int \cos x\,dx$ | $\sin x + C$ |
| $\int \sec^2 x\,dx$ | $\tan x + C$ |
| $\int \csc x\cot x\,dx$ | $-\csc x + C$ |

**Proof:**

- Directly from derivatives: $\frac{d}{dx}[-\cos x] = \sin x$, etc.

**Example:** $\int \cos x\,dx = \sin x + C$

---

#### 11. Integration of Rational Functions (Special Cases)

$$\int \frac{1}{x^2 + 1}\,dx = \arctan(x) + C, \qquad \int \frac{1}{\sqrt{1 - x^2}}\,dx = \arcsin(x) + C$$

**Proof:**

- Based on derivative identities: $\frac{d}{dx}\arctan(x) = \dfrac{1}{1 + x^2}$, $\frac{d}{dx}\arcsin(x) = \dfrac{1}{\sqrt{1 - x^2}}$

**Example:** $\int 1/(1 + x^2)\,dx = \arctan(x) + C$

---

#### 12. Definite Integral Rule (Fundamental Theorem of Calculus)

If $F'(x) = f(x)$, then

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

**Proof:**

- The derivative of $F$ is $f$, so the accumulated area from $a$ to $b$ is $F(b) - F(a)$

**Example:** $\int_0^2 x^2\,dx = (2^3/3) - (0^3/3) = 8/3$

---

#### Summary

- Integration is linear: sum, difference, constant multiple.
- Power, exponential, logarithmic, trigonometric, and rational functions have standard formulas.
- Substitution handles chain-rule type integrals.
- Multiplying separate integrals over independent variables gives a double integral.
- Definite integrals give accumulated area/volume using the antiderivative.

### Integration rule proof (extra)

*Proof of $\left(\int f(x)\,dx\right)\left(\int g(y)\,dy\right) = \iint f(x)\,g(y)\,dx\,dy$ using **Fubini's theorem***

---

#### Proof of the product-to-double-integral rule

Let

$$A = \int_a^b f(x)\,dx, \qquad B = \int_c^d g(y)\,dy$$

We want to prove:

$$A \cdot B = \int_a^b \int_c^d f(x)\,g(y)\,dy\,dx$$

---

##### Step 1 — Start from the product

$$A \cdot B = \left(\int_a^b f(x)\,dx\right)\left(\int_c^d g(y)\,dy\right)$$

Write out the product using the definition of definite integrals as limits of Riemann sums:

$$A = \lim_{n\to\infty} \sum f(x_i^*)\,\Delta x, \qquad B = \lim_{m\to\infty} \sum g(y_j^*)\,\Delta y$$

Thus:

$$A \cdot B = \lim_{n\to\infty} \sum f(x_i^*)\,\Delta x \cdot \lim_{m\to\infty} \sum g(y_j^*)\,\Delta y$$

Combine the limits:

$$A \cdot B = \lim_{n\to\infty}\lim_{m\to\infty} \sum\sum f(x_i^*)\,g(y_j^*)\,\Delta x\,\Delta y$$

This is now a **double Riemann sum** over the rectangle $[a,b] \times [c,d]$.

---

##### Step 2 — Recognize this as a double integral

The expression

$$\sum\sum f(x_i^*)\,g(y_j^*)\,\Delta x\,\Delta y$$

is exactly the Riemann sum for the function

$$h(x, y) = f(x)\,g(y)$$

over the rectangular domain in the xy-plane. Therefore:

$$A \cdot B = \int_a^b \int_c^d f(x)\,g(y)\,dy\,dx$$

This step is justified by **Fubini's theorem**, which states: If a function defined on a rectangle is integrable and can be written as $h(x,y) = f(x)g(y)$, then the double integral exists and equals the iterated integral.

---

##### Step 3 — Final form

Thus, we conclude:

$$\left(\int_a^b f(x)\,dx\right)\left(\int_c^d g(y)\,dy\right) = \int_a^b \int_c^d f(x)\,g(y)\,dy\,dx$$

Similarly:

$$= \int_c^d \int_a^b f(x)\,g(y)\,dx\,dy$$

> So the product of two 1D integrals of independent variables equals a 2D integral of their product.

---

#### Why the proof works

1. $f(x)$ and $g(y)$ depend on **different variables**. So $f(x)g(y)$ is defined on a 2D rectangle.
2. The product of Riemann sums becomes a **double sum**, which is a double integral.
3. Fubini's theorem allows converting between the double integral and iterated integrals.
4. No special property of Gaussian functions is needed — the rule works for all integrable functions.

---

#### Same function or different?

The proof NEVER used that $f = g$. Thus the rule works whether:

- $f = g$
- $f \ne g$
- $f$ and $g$ are unrelated

As long as the integrals converge.

## Related

- [[Theory 07a - Proofs for note 7#0. Prerequisites (review)|Prerequisites for proofs 7a]]
